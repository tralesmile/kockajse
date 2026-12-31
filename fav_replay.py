"""Every favourite the bot priced, settled for free, and the daily single replayed on them.

The pick and shadow logs hold results for only the bets some rule chose (780 of 7,500 archived
match-winner prices on 17 Dec 2026), so a new way of choosing the daily single had to wait weeks
for its own results. This script reads the price archive (data/odds), asks ESPN (espn.py) for the
score of every priced match with a favourite, and writes

  data/results_all.csv  one row per finished match (new rows only; a recorded score never changes)
  data/fav_replay.md    calibration of each chance method on all favourites, and every ranking
                        rule replayed on every archived day against the real rule

ESPN is reachable from GitHub Actions, not from the review sandbox: the "Favourite replay"
workflow runs it daily. No Odds API or Gemini requests.

    python fav_replay.py            collect new results, then write the report
    python fav_replay.py --report   only write the report
"""
import csv
import gzip
import json
import math
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import bot
import draw_void
import espn
import regrade

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIELDS = ["event_id", "sport_key", "home", "away", "start", "home_score", "away_score",
          "note", "source", "added"]
OUT_OF_SAMPLE = "2026-12-17"  # rules above were written this day: later days are a fair test
RETRY_DAYS = 10      # how long a match without a score is asked for again
FAVOURITE = 1.6      # an event is collected when some side's average price is below this


def read_snapshots(folder=None):
    """[(day, fetched datetime, [event in the feed's shape])] from the price archive."""
    out = []
    for path in sorted(Path(folder or DATA / "odds").glob("*.json.gz")):
        with gzip.open(path, "rt") as fh:
            data = json.load(fh)
        events = []
        for e in data.get("events", []):
            books = [{"key": key, "markets": [
                {"key": mk, "outcomes": [
                    dict(name=n, price=price, **({"point": pt} if pt is not None else {}))
                    for n, pt, price in outs]}
                for mk, outs in markets.items()]} for key, markets in e.get("books", {}).items()]
            events.append({"id": e["id"], "sport_key": e["sport_key"],
                           "sport_title": e["sport_key"], "home_team": e["home"],
                           "away_team": e["away"], "commence_time": e["start"],
                           "bookmakers": books})
        out.append((path.name[:10], bot.parse_time(data["fetched"]), events))
    return out


def day_pools(snapshots):
    """[(day, match-winner candidates the morning run could choose from)], built as the daily
    run builds its safe-single pool: enough bookmakers, average price within the limits, start
    within the day's window."""
    lo = min(bot.CONFIG.get("value_min_odds", 1.05), 1.01)
    out = []
    for day, fetched, events in snapshots:
        first = fetched + timedelta(minutes=bot.CONFIG["min_minutes_before_start"])
        local = fetched.astimezone(bot.TZ).replace(hour=0, minute=0, second=0, microsecond=0)
        last = local + timedelta(days=1, hours=bot.CONFIG["last_start_hour_local"])
        pool = []
        for e in events:
            if not first <= bot.parse_time(e["commence_time"]) <= last:
                continue
            pool.extend(c for c in bot.candidates_from_event(e, min_odds=lo)
                        if c["market"] == "h2h")
        out.append((day, pool))
    return out


def wanted_events(pools):
    """{event_id: (sport_key, home, away, start)} of every match with a favourite."""
    out = {}
    for _, pool in pools:
        for c in pool:
            if c["odds"] <= FAVOURITE:
                out[c["event_id"]] = (c["sport_key"], c["home"], c["away"], c["start"])
    return out


def read_results(path=None):
    path = Path(path or DATA / "results_all.csv")
    if not path.exists():
        return {}
    with path.open() as fh:
        return {r["event_id"]: r for r in csv.DictReader(fh)}


def collect(events, known, now, finder=None):
    """New result rows for the events without one that have finished long enough ago."""
    backfill = not known
    todo = {}
    for eid, row in events.items():
        start = bot.parse_time(row[3])
        age = now - start
        if (eid not in known and espn.paths(row[0]) and age >= timedelta(hours=4)
                and (backfill or age <= timedelta(days=RETRY_DAYS))):
            todo[eid] = row
    found = (finder or espn.find_scores)(todo) if todo else {}
    rows = []
    for eid, score in found.items():
        key, home, away, start = todo[eid]
        rows.append({"event_id": eid, "sport_key": key, "home": home, "away": away,
                     "start": start, "home_score": f"{score[0]:g}",
                     "away_score": f"{score[1]:g}", "note": score[2], "source": "espn",
                     "added": f"{now:%Y-%m-%d}"})
    return rows, len(todo)


def write_results(known, rows, path=None):
    path = Path(path or DATA / "results_all.csv")
    everything = dict(known)
    for r in rows:
        everything.setdefault(r["event_id"], r)
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(sorted(everything.values(), key=lambda r: (r["start"], r["event_id"])))
    return everything


def logged_outcomes():
    """{(event_id, side): won} from the pick and shadow logs (corrected as the reports correct
    them): the only source for sports ESPN does not cover, such as handball."""
    out = {}
    for name, kind in (("picks.csv", "pick"), ("shadow.csv", "shadow")):
        path = DATA / name
        if not path.exists():
            continue
        with path.open() as fh:
            rows = list(csv.DictReader(fh))
        rows = draw_void.correct(regrade.correct(rows, DATA), kind, DATA / "odds")
        for r in rows:
            if r.get("market") == "h2h" and r.get("result") in ("won", "lost"):
                out[(r["event_id"], r["sel"])] = r["result"] == "won"
    return out


def settle(c, results, logged):
    """True or False when the candidate's result is known, else None."""
    row = results.get(c["event_id"])
    if row:
        score = (float(row["home_score"]), float(row["away_score"]))
        return espn.outcome(score, row["home"], row["away"], c["sel"]) == "won"
    return logged.get((c["event_id"], c["sel"]))


# ------------------------------------------------------------ rules ----
def _sharp_or_consensus(c):
    return c.get("sharp") if c.get("sharp") is not None else c.get("consensus")


def _minimum(c):
    return min(v for v in (bot.calibrated_prob(c), c.get("sharp"), c.get("consensus"),
                           c.get("power_prob")) if v)


def _capped(c, gap=0.02):
    return min(bot.calibrated_prob(c), c["consensus"] + gap)


def _handball_plain(c):
    if c["sport_key"].startswith("handball"):
        return _sharp_or_consensus(c)
    return bot.calibrated_prob(c)


def _haircut(c, cut=0.03):
    """Calibrated chance, minus 3 points for football and tennis, where the replay's 80%+
    favourites won 4.7 and 16.7 points under it (small samples: a lead, not proof)."""
    p = bot.calibrated_prob(c)
    if p and c["sport_key"].startswith(("soccer", "tennis")):
        return p - cut
    return p


def _not_november_college(c):
    """College basketball favourites won 2.4 points under their power chance in November
    over 2024-26 (17 Dec evening study); every other sport stays in."""
    return not (c["sport_key"] == "basketball_ncaab" and str(c.get("start", ""))[5:7] == "11")


def _disagreement_penalised(c):
    """Model-uncertainty penalty (finance: rank by value minus a risk term): the calibrated
    chance minus half the spread between the sources' chances (calibrated, sharp, average,
    power). A favourite every source agrees on keeps its chance, a disputed one loses."""
    vals = [v for v in (bot.calibrated_prob(c), c.get("sharp"), c.get("consensus"),
                        c.get("power_prob")) if v]
    return bot.calibrated_prob(c) - 0.5 * (max(vals) - min(vals)) if vals else None


def _lower_bound(c, z=1.0):
    """Lower confidence bound (finance/Kelly style): the calibrated chance minus z standard
    errors of an average over the bookmakers that priced the match, so a thinly priced
    favourite is ranked below an equally likely, well priced one."""
    p = bot.calibrated_prob(c)
    n = max(c.get("books") or 1, 1)
    return p - z * (p * (1 - p) / n) ** 0.5 if p else None


def _median_source(c):
    """Median of the sources' chances (calibrated, sharp, average, power): robust to one
    source being off."""
    vals = sorted(v for v in (bot.calibrated_prob(c), c.get("sharp"), c.get("consensus"),
                              c.get("power_prob")) if v)
    if not vals:
        return None
    m = len(vals) // 2
    return vals[m] if len(vals) % 2 else (vals[m - 1] + vals[m]) / 2


def _well_covered(c, minimum=12):
    """Matches priced by at least `minimum` bookmakers: a thin market is easier to get wrong."""
    return (c.get("books") or 0) >= minimum


def _all_sources_agree(c, floor=0.85):
    """Agreement gate (committee / unanimity voting): only favourites whose LOWEST source
    chance (calibrated, sharp, average, power) is at least `floor` are eligible. Unlike the
    'lowest chance' ranking it can leave a day without a bet instead of taking a weaker pick."""
    return _minimum(c) >= floor


def _tight_sources(c, width=0.03):
    """Precision gate (measurement-error view): only favourites whose four source chances
    (calibrated, sharp, average, power) lie within `width` of each other. A level of
    agreement says nothing about whether the level is high, so it differs from the
    unanimity gate (a floor) and from the disagreement penalty (a ranking)."""
    vals = [v for v in (bot.calibrated_prob(c), c.get("sharp"), c.get("consensus"),
                        c.get("power_prob")) if v]
    return bool(vals) and max(vals) - min(vals) <= width


DEPTH_NAME = "deep days only: 3+ different matches at 85%+ (else no bet)"


DEPTH2_NAME = "deep days, 2+ matches at 85%+ (threshold check, else no bet)"
DEPTH5_NAME = "deep days, 5+ matches at 85%+ (threshold check, else no bet)"


def _deep_day(pool, need=3, floor=0.85):
    """Pool-level gate (winner's-curse view): a day whose best favourite stands alone is more
    likely to owe its top rank to a mis-priced chance than a day with several equally safe
    favourites. True when at least `need` different matches reach `floor` (calibrated)."""
    return len({c["event_id"] for c in pool if (bot.calibrated_prob(c) or 0) >= floor}) >= need


def _bucketed(c, late):
    """Timing view (price freshness): chances are cut into 2-point buckets and, inside the top
    bucket, the match that kicks off earliest (late=False) or latest (late=True) wins. A match
    that starts soon has had less time for its price to drift away from what the sharp books
    showed this morning; a late one has had more time for news to be priced in."""
    p = bot.calibrated_prob(c)
    if not p:
        return p
    t = bot.parse_time(c["start"])
    hours = t.hour + t.minute / 60
    return int(p * 50) / 50 + 0.0005 * (hours if late else 24 - hours)


BBALL_DEPTH_NAME = "basketball only on deep days (3+ matches at 85%+ in any sport, else no bet)"
DEPTH_NEED = {DEPTH_NAME: 3, BBALL_DEPTH_NAME: 3, DEPTH2_NAME: 2, DEPTH5_NAME: 5}
DEPTH90_NAME = "deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet)"
DEPTH_NEED[DEPTH90_NAME] = 2
DEPTH_FLOOR = {DEPTH90_NAME: 0.90}
MIXED_NAME = "deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet)"
DEPTH_NEED[MIXED_NAME] = 2


def _mixed_day(pool, floor=0.85):
    """Diversification view: the same-sport favourites can share one pricing error (a league-wide
    mis-calibration), so a deep day is trusted more when its safe matches span two sports."""
    safe = [c for c in pool if (bot.calibrated_prob(c) or 0) >= floor]
    return len({c["event_id"] for c in safe}) >= 2 and len({c["sport_key"].split("_")[0] for c in safe}) >= 2


STACK_NAME = "stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet)"
DEPTH_NEED[STACK_NAME] = 3
def _sure85(c):
    return (bot.calibrated_prob(c) or 0) >= 0.85


def _sure_sport_floor(c, football=0.90):
    """Sport-specific bar (27 Dec evening): the pick-level 85% gate, but football and tennis
    favourites need `football` (90%). Football 80%+ favourites won 82.6% and tennis 66.7% in the
    favourite replay against 86% for basketball, so one bar for all sports may be too low there."""
    p = bot.calibrated_prob(c) or 0
    if c["sport_key"].startswith(("soccer", "tennis")):
        return p >= football
    return p >= 0.85


REST_NAME = "rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue)"
_SCHEDULE = None


def _schedule():
    """{team: sorted start times} of every settled match in results_all.csv (28 Dec 2026)."""
    global _SCHEDULE
    if _SCHEDULE is None:
        _SCHEDULE = {}
        for r in read_results().values():
            for team in (r["home"], r["away"]):
                _SCHEDULE.setdefault(team, []).append(bot.parse_time(r["start"]))
        for v in _SCHEDULE.values():
            v.sort()
    return _SCHEDULE


def _rested(c, hours=30, schedule=None):
    """Fatigue view (sports analytics: back-to-back and short-rest games cost the tired side a few
    points): the favourite's own previous match, if the archive has one, must have started more
    than `hours` before this kick-off. Only matches the bot priced and ESPN settled are known, so
    a missing match counts as rest: the rule can only remove picks, never add one."""
    sched = (schedule if schedule is not None else _schedule()).get(c["sel"], [])
    start = bot.parse_time(c["start"])
    return not any(timedelta(0) < start - t < timedelta(hours=hours) for t in sched)


SURE_DEEP2_NAME = "sure pick on a day with 2+ matches at 85%+ (31 Dec: both gates stacked, else no bet)"
DEPTH_NEED[SURE_DEEP2_NAME] = 2
SURE_NAME = "sure pick: the day's best favourite only if its own chance is 85%+ (else no bet)"
SURE_SPORT_NAME = "sure pick, football and tennis need 90%+ (else no bet)"
REAL = "real rule (calibrated chance)"
# name -> (chance used to rank, price floor, candidate filter)
RULES = {
    REAL: (bot.calibrated_prob, 1.05, None),
    "without the point spread": (bot.blended_prob, 1.05, None),
    "power chance everywhere": (lambda c: c.get("power_prob"), 1.05, None),
    "sharp price, no power step": (_sharp_or_consensus, 1.05, None),
    "average of all bookmakers": (lambda c: c.get("consensus"), 1.05, None),
    "lowest chance any source gives": (_minimum, 1.05, None),
    "at most 2 points above the average bookmaker": (_capped, 1.05, None),
    "handball without the power step": (_handball_plain, 1.05, None),
    "shortest average price": (lambda c: 1 / c["mean_odds"], 1.05, None),
    "lead bookmakers' tilt": (lambda c: c.get("lead_prob"), 1.05, None),
    "college basketball left out": (bot.calibrated_prob, 1.05,
                                    lambda c: c["sport_key"] != "basketball_ncaab"),
    "handball left out": (bot.calibrated_prob, 1.05,
                          lambda c: not c["sport_key"].startswith("handball")),
    "home favourites only": (bot.calibrated_prob, 1.05, lambda c: c["sel"] == c["home"]),
    "price 1.07 or shorter first": (lambda c: c["mean_odds"] <= 1.075 and 1 + bot.calibrated_prob(c)
                                    or bot.calibrated_prob(c), 1.05, None),
    "only matches the sharp bookmaker prices": (bot.calibrated_prob, 1.05,
                                                lambda c: c.get("sharp") is not None),
    "football and tennis chance cut by 3 points": (_haircut, 1.05, None),
    "tennis left out": (bot.calibrated_prob, 1.05, lambda c: not c["sport_key"].startswith("tennis")),
    "football left out": (bot.calibrated_prob, 1.05, lambda c: not c["sport_key"].startswith("soccer")),
    "basketball only (college and NBA)": (bot.calibrated_prob, 1.05,
                                          lambda c: c["sport_key"].startswith("basketball")),
    "no college basketball in November": (bot.calibrated_prob, 1.05, _not_november_college),
    "chance minus half the source disagreement": (_disagreement_penalised, 1.05, None),
    "lower confidence bound (chance minus one standard error over the bookmakers)": (_lower_bound, 1.05, None),
    "median of the sources' chances": (_median_source, 1.05, None),
    "unanimous sources: every source gives 85%+ (else no bet)": (bot.calibrated_prob, 1.05, _all_sources_agree),
    "tight sources: all four chances within 3 points (else no bet)": (bot.calibrated_prob, 1.05, _tight_sources),
    DEPTH_NAME: (bot.calibrated_prob, 1.05, None),
    STACK_NAME: (bot.calibrated_prob, 1.05, _all_sources_agree),
    BBALL_DEPTH_NAME: (bot.calibrated_prob, 1.05, lambda c: c["sport_key"].startswith("basketball")),
    DEPTH2_NAME: (bot.calibrated_prob, 1.05, None),
    DEPTH5_NAME: (bot.calibrated_prob, 1.05, None),
    DEPTH90_NAME: (bot.calibrated_prob, 1.05, None),
    MIXED_NAME: (bot.calibrated_prob, 1.05, None),
    REST_NAME: (bot.calibrated_prob, 1.05, _rested),
    SURE_NAME: (bot.calibrated_prob, 1.05, _sure85),
    SURE_DEEP2_NAME: (bot.calibrated_prob, 1.05, _sure85),
    SURE_SPORT_NAME: (bot.calibrated_prob, 1.05, _sure_sport_floor),
    "earliest kick-off within 2 points of the top chance": (lambda c: _bucketed(c, False), 1.05, None),
    "latest kick-off within 2 points of the top chance": (lambda c: _bucketed(c, True), 1.05, None),
    "well covered: priced by 12+ bookmakers": (bot.calibrated_prob, 1.05, _well_covered),
    "real rule, floor 1.02": (bot.calibrated_prob, 1.02, None),
    "real rule, floor 1.10": (bot.calibrated_prob, 1.10, None),
}


def choose(pool, rule):
    """The one bet a rule takes from a day's pool (same order as bot.build_safe_single: the
    highest chance to four places, ties to the better taxed return), or None."""
    chance, floor, keep = RULES[rule]
    if rule == MIXED_NAME and not _mixed_day(pool):
        return None
    if rule in DEPTH_NEED and rule != MIXED_NAME and not _deep_day(pool, DEPTH_NEED[rule], DEPTH_FLOOR.get(rule, 0.85)):
        return None
    cfg = bot.CONFIG.get("real_ticket") or {}
    best, best_key = None, None
    for c in pool:
        if keep and not keep(c):
            continue
        p = chance(c)
        if not p or p < cfg.get("min_chance", 0.70) or not floor <= c["odds"] <= 2.0:
            continue
        key = (round(p, 4), bot.taxed_return(p, c["odds"]))
        if best_key is None or key > best_key:
            best, best_key = c, key
    return best


def replay(pools, results, logged):
    """{rule: {day: (candidate, won)}} for the days the rule's pick has a known result."""
    out = {name: {} for name in RULES}
    for day, pool in pools:
        for name in RULES:
            c = choose(pool, name)
            if c is None:
                continue
            won = settle(c, results, logged)
            if won is not None:
                out[name][day] = (c, won)
    return out


def split_table(played, gate_name=None):
    """Is the depth gate's lead out of sample? The real rule and the gate on the first and
    second half of the settled days, and on the days the gate skips or bets."""
    gate_name = gate_name or DEPTH_NAME
    real, gate = played[REAL], played.get(gate_name, {})
    days = sorted(real)
    half = len(days) // 2
    parts = (("first half", days[:half]), ("second half", days[half:]),
             ("days the gate skips", [d for d in days if d not in gate]),
             ("days the gate bets", [d for d in days if d in gate]))
    lines = ["| Days | Count | Real rule won | Gate won |", "|---|---|---|---|"]
    for label, ds in parts:
        rw = sum(real[d][1] for d in ds)
        gd = [d for d in ds if d in gate]
        gw = sum(gate[d][1] for d in gd)
        gtxt = f"{gw} of {len(gd)}" if gd else "no bet"
        lines.append(f"| {label} | {len(ds)} | {rw} of {len(ds)} | {gtxt} |")
    return lines


def abstention_null(played):
    """Is a skipping rule's lead more than luck? For each rule that only drops days of the real
    rule (a pure gate), the chance that skipping that many days AT RANDOM would have dodged at
    least as many of the real rule's losses (hypergeometric), and the same chance after allowing
    for the number of gates tried (Bonferroni)."""
    from math import comb
    real = played[REAL]
    days = sorted(real)
    n, losses = len(days), sum(1 for d in days if not real[d][1])
    gates = [(name, p) for name, p in played.items() if name != REAL and p
             and set(p) < set(real) and all(c["event_id"] == real[d][0]["event_id"]
                                            and c["sel"] == real[d][0]["sel"] for d, (c, _) in p.items())]
    lines = ["| Gate | Days skipped | Real-rule losses on them | Chance random skipping does as well | After allowing for "
             f"{len(gates)} gates |", "|---|---|---|---|---|"]
    for name, p in gates:
        skipped = [d for d in days if d not in p]
        k = sum(1 for d in skipped if not real[d][1])
        tail = sum(comb(losses, i) * comb(n - losses, len(skipped) - i)
                   for i in range(k, min(losses, len(skipped)) + 1)) / comb(n, len(skipped))
        lines.append(f"| {name} | {len(skipped)} | {k} of {losses} | {tail:.3f} | {min(1.0, tail * len(gates)):.3f} |")
    return lines


GATES = (0.0, 0.85, 0.88, 0.90, 0.92, 0.93)


def gate_table(picks, days):
    """The real rule's days again, betting only when its pick's claimed chance reaches a
    gate (selective betting: fewer bets for a higher hit rate)."""
    tax = bot.CONFIG["tax_rate"]
    lines = ["| Bet only when the chance is at least | Days with a bet | Share of days | Won "
             "| Win rate | Mean claimed chance | Return after tax per bet |",
             "|---|---|---|---|---|---|---|"]
    for gate in GATES:
        part = [(c, won) for c, won in picks.values() if bot.calibrated_prob(c) >= gate]
        n = len(part)
        if not n:
            lines.append(f"| {gate:.0%} | 0 | 0% | - | - | - | - |")
            continue
        wins = sum(won for _, won in part)
        claimed = sum(bot.calibrated_prob(c) for c, _ in part) / n
        ret = sum(((1 + (c["odds"] - 1) * (1 - tax)) if won else 0) - 1 for c, won in part) / n
        label = "any (today's rule)" if not gate else f"{gate:.0%}"
        lines.append(f"| {label} | {n} | {n / days:.0%} | {wins} | {wins / n:.1%} "
                     f"| {claimed:.1%} | {ret:+.1%} |")
    return lines


def favourites_by_day(pools, results, logged, floor=0.70):
    """[(day, candidate, won)] like settled_favourites, in day order, with the first day seen."""
    seen, out = set(), []
    for day, pool in pools:
        for c in pool:
            key = (c["event_id"], c["sel"])
            if key in seen or (bot.calibrated_prob(c) or 0) < floor:
                continue
            seen.add(key)
            won = settle(c, results, logged)
            if won is not None:
                out.append((day, c, won))
    return out


def sport_group(c):
    k = c["sport_key"]
    return k.split("_")[0] if not k.startswith("basketball") else k


WALK_MIN = 30
WALK_Z = (None, 2.0, 1.5, 1.0)


def walkforward_table(picks, fav_rows):
    """Learned abstention (selective prediction): on each day, look only at favourites of 70%+
    in the pick's sport group that were played on EARLIER days; when they won clearly less than
    claimed (z below minus the cut, at least WALK_MIN of them) the day goes without a bet."""
    tax = bot.CONFIG["tax_rate"]
    lines = ["| Skip a day when its sport's earlier favourites fell short by z | Days with a bet "
             "| Won | Win rate | Mean claimed chance | Return after tax per bet |",
             "|---|---|---|---|---|---|"]
    for cut in WALK_Z:
        part = []
        for day, (c, won) in sorted(picks.items()):
            g = sport_group(c)
            prior = [(r, w) for d, r, w in fav_rows if d < day and sport_group(r) == g]
            skip = False
            if cut is not None and len(prior) >= WALK_MIN:
                ps = [bot.calibrated_prob(r) for r, _ in prior]
                var = sum(p * (1 - p) for p in ps)
                z = (sum(w for _, w in prior) - sum(ps)) / var ** 0.5 if var else 0
                skip = z < -cut
            if not skip:
                part.append((c, won))
        n = len(part)
        label = "never (today's rule)" if cut is None else f"{-cut:g}"
        if not n:
            lines.append(f"| {label} | 0 | - | - | - | - |")
            continue
        wins = sum(w for _, w in part)
        claimed = sum(bot.calibrated_prob(c) for c, _ in part) / n
        ret = sum(((1 + (c["odds"] - 1) * (1 - tax)) if w else 0) - 1 for c, w in part) / n
        lines.append(f"| {label} | {n} | {wins} | {wins / n:.1%} | {claimed:.1%} | {ret:+.1%} |")
    return lines


SHRINK_K = 30


def group_factors(prior, k=SHRINK_K):
    """Per sport group: (wins + k) / (claimed + k) over earlier favourites, a Bayesian
    shrinkage of how much the calibrated chance over- or under-states reality (1.0 = right)."""
    sums = {}
    for r, w in prior:
        g = sport_group(r)
        a = sums.setdefault(g, [0.0, 0.0])
        a[0] += w
        a[1] += bot.calibrated_prob(r)
    return {g: (a[0] + k) / (a[1] + k) for g, a in sums.items()}


def shrunk_pick(pool, factors):
    """The real rule's pick with each chance multiplied by its sport group's walk-forward factor."""
    cfg = bot.CONFIG.get("real_ticket") or {}
    best, best_key = None, None
    for c in pool:
        p = bot.calibrated_prob(c)
        if not p or not 1.05 <= c["odds"] <= 2.0:
            continue
        p = min(p * factors.get(sport_group(c), 1.0), 0.999)
        if p < cfg.get("min_chance", 0.70):
            continue
        key = (round(p, 4), bot.taxed_return(p, c["odds"]))
        if best_key is None or key > best_key:
            best, best_key = c, key
    return best


def shrink_table(pools, results, logged, real_picks):
    """Walk-forward per-sport recalibration (empirical Bayes) as the ranking chance: each day
    uses only favourites from EARLIER days. Compared with the real rule on the same days."""
    fav = favourites_by_day(pools, results, logged)
    tax = bot.CONFIG["tax_rate"]
    n = wins = diff = dw = rw = 0
    ret = 0.0
    for day, pool in pools:
        c = shrunk_pick(pool, group_factors([(r, w) for d, r, w in fav if d < day]))
        if c is None:
            continue
        won = settle(c, results, logged)
        if won is None:
            continue
        n += 1
        wins += won
        ret += ((1 + (c["odds"] - 1) * (1 - tax)) if won else 0) - 1
        real = real_picks.get(day)
        if real and (real[0]["event_id"], real[0]["sel"]) != (c["event_id"], c["sel"]):
            diff += 1
            dw += won
            rw += real[1]
    if not n:
        return ["| none | 0 | - | - | - | - |"]
    return ["| walk-forward sport shrinkage (k=%d) | %d | %d | %.1f%% | %+.1f%% | %d | %d v %d |"
            % (SHRINK_K, n, wins, 100 * wins / n, 100 * ret / n, diff, dw, rw)]


def rule_table(played, days):
    tax = bot.CONFIG["tax_rate"]
    lines = ["| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax "
             "| Days with another bet than the real rule | Wins there: rule v real |",
             "|---|---|---|---|---|---|---|---|"]
    real = played[REAL]
    for name, picks in played.items():
        n = len(picks)
        if not n:
            lines.append(f"| {name} | 0 | - | - | - | - | - | - |")
            continue
        wins = sum(won for _, won in picks.values())
        claimed = sum(RULES[name][0](c) % 1 for c, _ in picks.values()) / n
        ret = sum(((1 + (c["odds"] - 1) * (1 - tax)) if won else 0) - 1
                  for c, won in picks.values()) / n
        differ = [d for d, (c, _) in picks.items() if d in real
                  and (c["event_id"], c["sel"]) != (real[d][0]["event_id"], real[d][0]["sel"])]
        pair = f"{sum(picks[d][1] for d in differ)} v {sum(real[d][1] for d in differ)}"
        lines.append(f"| {name} | {n} of {days} | {wins} | {wins / n:.1%} | {claimed:.1%} "
                     f"| {ret:+.1%} | {len(differ)} | {pair if differ else '-'} |")
    return lines


METHODS = [("calibrated", bot.calibrated_prob), ("power", lambda c: c.get("power_prob")),
           ("sharp", _sharp_or_consensus), ("average", lambda c: c.get("consensus"))]


def settled_favourites(pools, results, logged, floor=0.70):
    """One (candidate, won) per match side with a calibrated chance of at least floor, at the
    first price the bot saw."""
    seen, out = set(), []
    for _, pool in pools:
        for c in pool:
            key = (c["event_id"], c["sel"])
            if key in seen or (bot.calibrated_prob(c) or 0) < floor:
                continue
            seen.add(key)
            won = settle(c, results, logged)
            if won is not None:
                out.append((c, won))
    return out


def calibration_table(rows):
    """Won minus claimed (points) with z for each chance method, by sport and by band."""
    groups = [("all favourites 70%+", lambda c: True)]
    groups += [(f"{lo:.0%}-{hi:.0%}", lambda c, lo=lo, hi=hi:
                lo <= bot.calibrated_prob(c) < hi)
               for lo, hi in ((0.70, 0.80), (0.80, 0.85), (0.85, 0.90), (0.90, 1.01))]
    groups += [(key, lambda c, key=key: c["sport_key"].startswith(key) and
                bot.calibrated_prob(c) >= 0.8)
               for key in ("basketball_ncaab", "basketball_nba", "soccer", "handball", "tennis")]
    lines = ["| Group (calibrated chance) | Matches | Won | "
             + " | ".join(f"Won minus {m} (z)" for m, _ in METHODS) + " |",
             "|---|---|---|" + "---|" * len(METHODS)]
    for label, keep in groups:
        part = [(c, w) for c, w in rows if keep(c)]
        if not part:
            continue
        n, wins = len(part), sum(w for _, w in part)
        cells = []
        for _, chance in METHODS:
            ps = [chance(c) for c, _ in part]
            sd = math.sqrt(sum(p * (1 - p) for p in ps)) or 1
            cells.append(f"{(wins - sum(ps)) / n * 100:+.1f} ({(wins - sum(ps)) / sd:+.1f})")
        name = label if "%" in label else f"{label}, 80%+"
        lines.append(f"| {name} | {n} | {wins / n:.1%} | " + " | ".join(cells) + " |")
    return lines


def brier_table(rows, floor=0.80):
    """Which chance source predicts best? Brier score (mean squared error, lower is better) of each
    source and of their plain mean on every settled favourite, and on those at 'floor' or more.
    A Brier-weighted blend can only beat the best source by about the gap between them; if the gaps
    are in the fourth decimal there is nothing to weight (27 Dec 2026: 1,732 favourites, 0.1812 to
    0.1819), and picking among near-identical sources only adds selection noise."""
    sources = METHODS + [("lead books", lambda c: c.get("lead_prob"))]

    def mean4(c):
        vals = [f(c) for _, f in sources]
        return sum(vals) / len(vals)

    rows = [(c, w) for c, w in rows if all(f(c) for _, f in sources)]
    lines = ["| Source | All favourites: Brier | " + f"{floor:.0%}+ favourites: Brier | Mean claimed | Won |",
             "|---|---|---|---|---|"]
    top = [(c, w) for c, w in rows if (bot.calibrated_prob(c) or 0) >= floor]
    for name, f in sources + [("plain mean of the five", mean4)]:
        b_all = sum((f(c) - w) ** 2 for c, w in rows) / len(rows) if rows else float("nan")
        b_top = sum((f(c) - w) ** 2 for c, w in top) / len(top) if top else float("nan")
        claimed = sum(f(c) for c, _ in top) / len(top) if top else float("nan")
        won = sum(w for _, w in top) / len(top) if top else float("nan")
        lines.append(f"| {name} | {b_all:.4f} | {b_top:.4f} | {claimed:.1%} | {won:.1%} |")
    return lines


PRICE_BANDS = ((1.0, 1.07), (1.07, 1.12), (1.12, 1.18), (1.18, 1.25), (1.25, 1.6))


def price_table(rows):
    """Realised win rate and return after tax by average price, every settled favourite."""
    tax = bot.CONFIG["tax_rate"]
    lines = ["| Average price | Matches | Won | Calibrated chance | Return after tax |",
             "|---|---|---|---|---|"]
    for lo, hi in PRICE_BANDS:
        part = [(c, w) for c, w in rows if lo <= c["odds"] < hi]
        if not part:
            continue
        n = len(part)
        ret = sum(((1 + (c["odds"] - 1) * (1 - tax)) if w else 0) - 1 for c, w in part) / n
        lines.append(f"| {lo:.2f} to under {hi:.2f} | {n} | {sum(w for _, w in part) / n:.1%} "
                     f"| {sum(bot.calibrated_prob(c) for c, _ in part) / n:.1%} | {ret:+.1%} |")
    return lines


def report(pools, results, logged, errors=()):
    rows = settled_favourites(pools, results, logged)
    lines = ["# Favourite replay", "",
             "Built by fav_replay.py. Every match the bot priced that had a favourite, with "
             "its result from ESPN (handball and other sports ESPN lacks: only from the bot's "
             "own logs, so those rows are the bets some rule chose).", "",
             "## The daily single, replayed with other ranking rules", "",
             "Morning prices of each archived day; one bet a day; average price; 15% tax. "
             "The rules were written after many of these days, and the real rule changed "
             "during them, so treat differences as leads to test, not proof. Days with "
             "different bets are what count: fewer than about 20 cannot separate two rules.",
             ""]
    played = replay(pools, results, logged)
    lines += rule_table(played, len(pools))
    lines += ["", "## Betting only on strong days", "",
              "The real rule's pick, skipped when its chance is under the gate. Days skipped "
              "are days without a bet. With only a few losses the won share is largely luck: the "
              "mean claimed chance is the better guide to what a gate buys.", ""]
    lines += gate_table(played[REAL], len(played[REAL]) or 1)
    lines += ["", "## Is the depth gate's lead out of sample?", "",
              "The real rule and the depth gate (3+ matches at 85%+) on the first and second half "
              "of the settled days, and on the days the gate skips or bets. If the real rule "
              "loses mainly on skipped days, abstaining there is what lifts the rate.", ""]
    lines += split_table(played)
    lines += ["", "## Is a skipping rule's lead more than luck?", "",
              "Pure gates only (same bet as the real rule, or no bet). If skipping days at random "
              "would often dodge as many losses, the lead is not evidence.", ""]
    lines += abstention_null(played)
    lines += ["", "## Learned abstention (walk-forward)", "",
              "The real rule's pick, skipped when favourites of 70%+ in the same sport group on "
              "earlier days won clearly less than claimed (needs 30 of them). No day looks at "
              "its own or later results.", ""]
    lines += walkforward_table(played[REAL], favourites_by_day(pools, results, logged))
    lines += ["", "## Walk-forward per-sport recalibration as the ranking chance", "",
              "Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier "
              "favourites in its sport group, then picks as the real rule does.", "",
              "| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | "
              "Wins there: rule v real |", "|---|---|---|---|---|---|---|"]
    lines += shrink_table(pools, results, logged, played[REAL])
    fresh = {name: {d: v for d, v in picks.items() if d >= OUT_OF_SAMPLE}
             for name, picks in played.items()}
    lines += ["", f"### Only days from {OUT_OF_SAMPLE} (a fair test of every rule above)", ""]
    lines += rule_table(fresh, sum(day >= OUT_OF_SAMPLE for day, _ in pools))
    lines += ["", "## Every settled favourite by average price", ""]
    lines += price_table(rows)
    lines += ["", "## Are the chances right? Every settled favourite", "",
              "Positive: favourites won more often than the method said. z beyond 2 either "
              "way deserves a look.", ""]
    lines += calibration_table(rows)
    lines += ["", "## Which source predicts best? Brier scores", "",
              "Lower is better. If the sources differ only in the fourth decimal, a blend weighted by "
              "past accuracy has nothing to add.", ""]
    lines += brier_table(rows)
    if errors:
        lines += ["", f"Failed ESPN requests in the last run: {len(errors)}"]
    return "\n".join(lines) + "\n"


def main(argv=()):
    pools = day_pools(read_snapshots())
    known = read_results()
    if "--report" not in argv:
        rows, asked = collect(wanted_events(pools), known, datetime.now(timezone.utc))
        print(f"Asked ESPN for {asked} matches, found {len(rows)}.")
        known = write_results(known, rows)
    text = report(pools, known, logged_outcomes(), espn.ERRORS)
    (DATA / "fav_replay.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main(sys.argv[1:])
