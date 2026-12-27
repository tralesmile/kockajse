"""Two standing audits that tell the reviews (and the owner) whether two parts of the bot earn
their keep. Both read recorded data only and never change it. Run: python audit.py

1. AI value audit. The ticket chance is the sharp (Pinnacle, power method) chance shifted
   `ai_weight` of the way toward the AI's own chance. On 392 settled picks (10 Nov 2026) the
   shift did not help: Brier 0.23024 without it, 0.23052 with the 20% shift, correlation of the
   AI's disagreement with the outcome -0.02. This audit repeats that test every day, with a
   standard error, so a change of the weight rests on evidence rather than on one review.
2. Bookmaker lead-lag. For matches with a captured closing price, how far is each bookmaker's
   first price of the day (margin removed, power method) from Pinnacle's closing chance?
   Idea: price-discovery "information share" (Hasbrouck) and Oikonomidis (2013): some books lead,
   others copy. A book that predicts the close better than Pinnacle's own morning price would
   be a better reference for the ticket. First reading (40 matches): no book beat Pinnacle
   beyond noise, an average of all books was marginally nearer (paired gain 0.0005 +- 0.0014).
"""
import csv
import glob
import gzip
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MIN_PICKS = 30
MIN_MATCHES = 15


def _f(text):
    try:
        value = float(text)
    except (TypeError, ValueError):
        return None
    return value if math.isfinite(value) else None


def _read(path):
    path = Path(path)
    if not path.exists():
        return []
    with path.open() as fh:
        return list(csv.DictReader(fh))


def _mean_se(values):
    n = len(values)
    if n == 0:
        return 0.0, 0.0
    mean = sum(values) / n
    if n < 2:
        return mean, 0.0
    var = sum((v - mean) ** 2 for v in values) / (n - 1)
    return mean, math.sqrt(var / n)


def ai_audit(pick_rows, weights=(0.0, 0.1, 0.2, 0.35, 0.5, 1.0), live_weight=0.2):
    """Brier score of the base chance blended with the AI chance at several weights, on settled
    picks that carry an AI chance. The base is the sharp chance when recorded, else the market's.
    Returns None when there are too few picks."""
    rows = []
    for r in pick_rows:
        if r.get("result") not in ("won", "lost"):
            continue
        ai = _f(r.get("ai_chance"))
        base = _f(r.get("sharp_chance")) or _f(r.get("market_chance"))
        if ai is None or base is None or not 0 < ai < 1 or not 0 < base < 1:
            continue
        rows.append((base, ai, 1.0 if r["result"] == "won" else 0.0, r.get("verdict", "")))
    if len(rows) < MIN_PICKS:
        return None
    briers = {w: sum(((1 - w) * b + w * a - y) ** 2 for b, a, y, _ in rows) / len(rows)
              for w in weights}
    gains = [(b - y) ** 2 - ((1 - live_weight) * b + live_weight * a - y) ** 2
             for b, a, y, _ in rows]
    gain, gain_se = _mean_se(gains)
    xs = [a - b for b, a, y, _ in rows]
    ys = [y - b for b, a, y, _ in rows]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    corr = (sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(sxx * syy)
            if sxx > 0 and syy > 0 else 0.0)
    verdicts = {}
    for b, a, y, v in rows:
        verdicts.setdefault(v or "?", []).append(y - b)
    return {"n": len(rows), "brier": briers, "live_weight": live_weight,
            "gain": gain, "gain_se": gain_se, "corr": corr, "corr_se": 1 / math.sqrt(len(rows)),
            "verdicts": {v: (len(d), sum(d) / len(d)) for v, d in verdicts.items()}}


def book_lead_lag(odds_dir, closing_rows, power_devig):
    """Per bookmaker: error of its first-seen h2h chance against the closing power chance.
    Returns {"books": [(book, n, bias, rmse)], "n_matches", "pinnacle": rmse, "mean_all": rmse,
    "paired_gain", "paired_se"} or None when too little data."""
    close = {}
    for r in closing_rows:
        power = _f(r.get("close_power"))
        if r.get("market") == "h2h" and power is not None:
            close[(r["event_id"], r["sel"])] = power
    snaps = {}
    for path in sorted(glob.glob(str(Path(odds_dir) / "*.json.gz"))):
        try:
            with gzip.open(path, "rt") as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            continue
        for event in data.get("events", []):
            snaps.setdefault(event["id"], event)  # the earliest snapshot we hold
    per_book, matches = {}, []
    for (eid, sel), truth in close.items():
        event = snaps.get(eid)
        if not event:
            continue
        chances = {}
        for book, markets in event.get("books", {}).items():
            h2h = markets.get("h2h")
            if not h2h or len(h2h) < 2:
                continue
            try:
                probs = power_devig([x[2] for x in h2h])
            except (ValueError, ZeroDivisionError, TypeError):
                continue
            for x, p in zip(h2h, probs):
                if x[0] == sel:
                    chances[book] = p
                    per_book.setdefault(book, []).append(p - truth)
        if "pinnacle" in chances and len(chances) >= 3:
            matches.append((truth, chances))
    if len(matches) < MIN_MATCHES:
        return None
    books = []
    for book, errs in per_book.items():
        if len(errs) >= MIN_MATCHES:
            books.append((book, len(errs), sum(errs) / len(errs),
                          math.sqrt(sum(e * e for e in errs) / len(errs))))
    books.sort(key=lambda b: b[3])
    pin = [abs(c["pinnacle"] - t) for t, c in matches]
    avg = [abs(sum(c.values()) / len(c) - t) for t, c in matches]
    gain, gain_se = _mean_se([p - a for p, a in zip(pin, avg)])
    rms = lambda v: math.sqrt(sum(x * x for x in v) / len(v))  # noqa: E731
    return {"books": books, "n_matches": len(matches), "pinnacle": rms(pin),
            "mean_all": rms(avg), "paired_gain": gain, "paired_se": gain_se}


def _slope(rows):
    """OLS slope of y on x from (cluster, x, y) rows, with a cluster-robust standard error."""
    if len(rows) < MIN_MATCHES:
        return None
    mx = sum(r[1] for r in rows) / len(rows)
    my = sum(r[2] for r in rows) / len(rows)
    sxx = sum((r[1] - mx) ** 2 for r in rows)
    if sxx <= 0:
        return None
    b = sum((r[1] - mx) * (r[2] - my) for r in rows) / sxx
    scores = {}
    for c, x, y in rows:
        scores[c] = scores.get(c, 0.0) + (x - mx) * ((y - my) - b * (x - mx))
    return b, math.sqrt(sum(v * v for v in scores.values())) / sxx, len(rows)


def price_move_signals(odds_dir, pick_rows, closing_rows, shadow_rows, power_devig,
                       lead_books=("betonlineag", "betfair_ex_eu", "matchbook"),
                       max_gap=0.05, fresh_from="2026-11-27"):
    """What predicts the sharp price's move before kick-off? A match result is very noisy
    (sd about 45 points a bet); the move of Pinnacle's chance to the close is not (about 3),
    so a signal can be judged on a few hundred matches. Everything compares the same method
    at both ends.

    lead: per match (the side Pinnacle favours in the first archived price), slope of the
    move of Pinnacle's power chance on (mean power chance of lead_books - Pinnacle's);
    "fresh" uses only matches first priced on or after fresh_from, after the books were chosen.
    ai: slope of the pick's move on (AI chance - sharp chance), pick captures only.
    drift: per shadow strategy, h2h legs, closing power chance minus Pinnacle's power chance
    in that day's archived price (late_ strategies left out: they are taken near the close)."""
    close, best_min = {}, {}
    for r in closing_rows:
        power, mins = _f(r.get("close_power")), _f(r.get("minutes_before"))
        if r.get("market") != "h2h" or power is None or r.get("close_book") != "pinnacle":
            continue
        key = (r["event_id"], r["sel"])
        if key not in close or (mins is not None and mins < best_min[key]):
            close[key], best_min[key] = power, mins if mins is not None else 1e9
    first, by_day = {}, {}
    for path in sorted(glob.glob(str(Path(odds_dir) / "*.json.gz"))):
        day = Path(path).name[:10]
        try:
            with gzip.open(path, "rt") as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            continue
        for event in data.get("events", []):
            chances = {}
            for book, markets in event.get("books", {}).items():
                h2h = markets.get("h2h")
                if not h2h or len(h2h) < 2:
                    continue
                try:
                    probs = power_devig([x[2] for x in h2h])
                except (ValueError, ZeroDivisionError, TypeError):
                    continue
                for x, p in zip(h2h, probs):
                    chances.setdefault(x[0], {})[book] = p
            by_day[(day, event["id"])] = chances
            first.setdefault(event["id"], (day, chances))
    sides = {}
    for (eid, sel), truth in close.items():
        if eid not in first:
            continue
        day, chances = first[eid]
        c = chances.get(sel, {})
        others = [c[b] for b in lead_books if b in c]
        if "pinnacle" not in c or not others:
            continue
        gap = sum(others) / len(others) - c["pinnacle"]
        if abs(gap) > max_gap:
            continue
        # one side per match: the one Pinnacle rates highest among those with a close
        if eid not in sides or c["pinnacle"] > sides[eid][0]:
            sides[eid] = (c["pinnacle"], gap, truth - c["pinnacle"], day)
    lead_rows = [(e, v[1], v[2]) for e, v in sides.items()]
    groups = {}
    for label, keep in (("lead books at or above Pinnacle", lambda g: g >= 0),
                        ("lead books below Pinnacle", lambda g: g < 0)):
        moves = [v[2] for v in sides.values() if keep(v[1])]
        if len(moves) > 1:
            groups[label] = (len(moves),) + _mean_se(moves)
    picks = {}
    for r in pick_rows:
        picks[(r["event_id"], r["market"], r["sel"], r.get("point") or "")] = r
    ai_rows, done = [], {}
    for r in closing_rows:
        if (r.get("source") or "pick") != "pick":
            continue
        done[(r["event_id"], r["market"], r["sel"], r.get("point") or "")] = r
    for key, r in done.items():
        pick = picks.get(key)
        a, b = _f(r.get("close_sharp")), _f(r.get("open_sharp"))
        if not pick or a is None or b is None:
            continue
        ai, sharp = _f(pick.get("ai_chance")), _f(pick.get("sharp_chance"))
        if ai is not None and sharp is not None:
            ai_rows.append((key[0], ai - sharp, a - b))
    drift = {}
    for r in shadow_rows:
        if r.get("market") != "h2h" or r["strategy"].startswith("late_"):
            continue
        truth = close.get((r["event_id"], r["sel"]))
        pin = by_day.get((r["date"], r["event_id"]), {}).get(r["sel"], {}).get("pinnacle")
        if truth is not None and pin is not None:
            drift.setdefault(r["strategy"], []).append(truth - pin)
    table = sorted(((k, len(v)) + _mean_se(v) for k, v in drift.items() if len(v) >= 8),
                   key=lambda t: t[2])
    return {"lead": _slope(lead_rows),
            "fresh": _slope([(e, v[1], v[2]) for e, v in sides.items() if v[3] >= fresh_from]),
            "fresh_n": sum(1 for v in sides.values() if v[3] >= fresh_from),
            "fresh_from": fresh_from, "groups": groups, "ai": _slope(ai_rows), "drift": table}


def price_move_markdown(pm):
    def line(label, s):
        if not s:
            return f"| {label} | - | - | - |"
        return f"| {label} | {s[2]} | {s[0]:+.2f} | {s[1]:.2f} |"
    out = ["## What predicts the sharp price's move before kick-off?", "",
           "A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the "
           "signal says nothing. Match-winner prices; the move is far less noisy than results, so "
           "this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, "
           "Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the "
           "later row is a fair test.", "",
           "| Signal | Matches or picks | Slope | se |", "|---|---|---|---|",
           line("Lead books minus Pinnacle, all matches", pm["lead"]),
           line(f"Lead books minus Pinnacle, first priced from {pm['fresh_from']} (out of sample, "
                f"{pm['fresh_n']} so far)", pm["fresh"]),
           line("AI chance minus sharp chance (logged picks, all bet types)", pm["ai"]), ""]
    if pm["groups"]:
        out += ["Mean move of the favourite's chance (points): "
                + "; ".join(f"{k} {m * 100:+.2f} +- {se * 100:.2f} ({n})"
                            for k, (n, m, se) in pm["groups"].items()) + ".", ""]
    if pm["drift"]:
        out += ["Which strategies' match-winner legs lose sharp support after they are picked "
                "(closing minus that morning's Pinnacle power chance; negative = the chance used "
                "to choose them was too high):", "",
                "| Strategy | Legs | Move (points) | se |", "|---|---|---|---|"]
        out += [f"| {k} | {n} | {m * 100:+.2f} | {se * 100:.2f} |" for k, n, m, se in pm["drift"]]
        out.append("")
    return out


def _judge(ai):
    if ai["gain"] > 2 * ai["gain_se"]:
        return "The AI shift helps"
    if ai["gain"] < -2 * ai["gain_se"]:
        return "The AI shift hurts"
    return "No measurable benefit from the AI shift yet"


def go_no_go(stats, min_scored=20):
    """Real-money readout from scoreboard stats: NO-GO unless a strategy with enough scored
    bets has an always-valid 'beats the tax' verdict. Also gives, for the best strategy by
    mean, the bets still needed to detect its current edge (z=1.96) when that edge is positive."""
    rows = [(k, v) for k, v in (stats or {}).items()
            if v.get("scored", 0) >= min_scored and v.get("mean") is not None and v.get("se")]
    if not rows:
        return {"go": False, "best": None, "winners": [], "needed": None,
                "text": f"NO-GO: no strategy has {min_scored} scored bets yet."}
    winners = sorted(k for k, v in rows if v["verdict"] == "beats the tax")
    name, v = max(rows, key=lambda kv: kv[1]["mean"])
    needed = None
    if v["mean"] > 0:
        sd = v["se"] * math.sqrt(v["scored"])
        needed = int(math.ceil((1.96 * sd / v["mean"]) ** 2))
    text = (f"GO candidate: {', '.join(winners)} beats the tax at an always-valid test; "
            "still the owner's decision, paper mode stays on." if winners else
            f"NO-GO: none of {len(rows)} strategies with {min_scored}+ scored bets beats the tax; "
            f"best is {name} at {v['mean'] * 100:+.1f}% after tax on {v['scored']} bets"
            + (f" (about {needed} bets to confirm that edge)." if needed else " (negative)."))
    return {"go": bool(winners), "best": name, "winners": winners, "needed": needed, "text": text}


def bankroll_sim(ledger_rows, tax=0.15, start=400.0, stake_pct=25.0, min_stake=50.0,
                 horizon=30, runs=4000, seed=7, min_tickets=10):
    """Monte Carlo of the owner's money if he followed the ticket rule for real: tickets are
    resampled (with replacement) from the settled paper/real ledger as (won, total odds),
    stake = max(min_stake, stake_pct% of bankroll), win pays stake x (odds-1) after tax on
    the profit. Returns the median bankroll after `horizon` tickets, the chance of ending
    below the start and the chance of ever dropping below the minimum stake (cannot bet)."""
    import random
    pool = []
    for r in ledger_rows:
        res, odds = (r.get("result") or "").strip(), _f(r.get("total_odds"))
        if res in ("won", "lost") and odds and odds > 1:
            pool.append((res == "won", odds))
    if len(pool) < min_tickets:
        return None
    rng = random.Random(seed)
    finals, broke = [], 0
    for _ in range(runs):
        bank, hit = start, False
        for _ in range(horizon):
            if bank < min_stake:
                hit = True
                break
            stake = max(min_stake, bank * stake_pct / 100.0)
            won, odds = rng.choice(pool)
            bank += stake * (odds - 1) * (1 - tax) if won else -stake
        broke += hit or bank < min_stake
        finals.append(bank)
    finals.sort()
    return {"tickets": len(pool), "win_rate": sum(w for w, _ in pool) / len(pool),
            "median": finals[len(finals) // 2], "p_below_start": sum(f < start for f in finals) / runs,
            "p_broke": broke / runs, "horizon": horizon, "start": start}


def market_breakdown(pick_rows, tax=0.15, min_n=8):
    """Won rate vs market chance and flat return after tax, by bet type and handicap size.

    Returns a list of (label, n, won_rate, market_chance, return, se) with at least min_n picks.
    Return per unit staked: odds-1 times (1-tax) when won, -1 when lost; se is of the mean return.
    """
    groups = {}
    for r in pick_rows:
        if r.get("result") not in ("won", "lost"):
            continue
        odds, chance = _f(r.get("odds")), _f(r.get("market_chance"))
        if odds is None or chance is None:
            continue
        market = r.get("market") or "?"
        labels = [market]
        if market == "spreads":
            line = _f(r.get("point"))
            if line is not None:
                labels.append("spreads, |line| > 15" if abs(line) > 15 else "spreads, |line| <= 15")
        if market == "totals" and r.get("sel") in ("Over", "Under"):
            labels.append("totals " + r["sel"])
        if market == "h2h":
            labels.append("h2h, odds < 1.30" if odds < 1.30 else "h2h, odds >= 1.30")
        won = r["result"] == "won"
        ret = (odds - 1) * (1 - tax) if won else -1.0
        for lab in labels:
            groups.setdefault(lab, []).append((1.0 if won else 0.0, chance, ret))
    out = []
    for lab, vals in sorted(groups.items()):
        if len(vals) < min_n:
            continue
        n = len(vals)
        mean_ret, se = _mean_se([v[2] for v in vals])
        out.append((lab, n, sum(v[0] for v in vals) / n, sum(v[1] for v in vals) / n, mean_ret, se))
    return out


def calibration_bands(pick_rows, tax=0.15, edges=(0.0, 0.45, 0.55, 0.65, 0.75, 1.01), min_n=8):
    """Favourite-longshot check: won rate vs market chance and taxed flat return by chance band.

    Returns (bands, slope): bands is a list of (label, n, won, market_chance, return, se);
    slope is the least-squares slope of outcome on market chance (1.0 = calibrated, above 1 means
    favourites win more and longshots less than priced), or None with fewer than 20 picks.
    """
    rows = []
    for r in pick_rows:
        if r.get("result") not in ("won", "lost"):
            continue
        odds, chance = _f(r.get("odds")), _f(r.get("market_chance"))
        if odds is None or chance is None:
            continue
        won = r["result"] == "won"
        rows.append((chance, 1.0 if won else 0.0, (odds - 1) * (1 - tax) if won else -1.0))
    bands = []
    for lo, hi in zip(edges, edges[1:]):
        vals = [v for v in rows if lo <= v[0] < hi]
        if len(vals) < min_n:
            continue
        n = len(vals)
        mean_ret, se = _mean_se([v[2] for v in vals])
        bands.append((f"{lo*100:.0f}-{min(hi,1)*100:.0f}%", n, sum(v[1] for v in vals) / n,
                      sum(v[0] for v in vals) / n, mean_ret, se))
    slope = None
    if len(rows) >= 20:
        mx = sum(v[0] for v in rows) / len(rows)
        my = sum(v[1] for v in rows) / len(rows)
        var = sum((v[0] - mx) ** 2 for v in rows)
        if var > 0:
            slope = sum((v[0] - mx) * (v[1] - my) for v in rows) / var
    return bands, slope


def strategy_leaders(shadow_rows, tax=0.15, min_legs=10):
    """Which strategy leads on win rate and on return after tax (owner's standing goal).

    From the settled shadow legs: leg win rate with a Wilson 95% lower bound, flat-stake return per
    leg after the tax at the recorded odds, and the share of days on which every leg won (the ticket
    win rate). Returns rows (name, legs, won, lower, ret, se, days, day_win) with at least min_legs
    settled legs, sorted by win rate; a day counts only when none of its legs is still pending.
    """
    by, days = {}, {}
    for r in shadow_rows:
        name, res, odds = r.get("strategy"), r.get("result"), _f(r.get("odds"))
        if not name or odds is None:
            continue
        d = days.setdefault((name, r.get("date")), [0, 0])  # [pending, lost]
        if res not in ("won", "lost"):
            d[0] += 1
            continue
        if res == "lost":
            d[1] += 1
        by.setdefault(name, []).append((1.0 if res == "won" else 0.0,
                                        (odds - 1) * (1 - tax) if res == "won" else -1.0))
    out = []
    for name, v in by.items():
        n = len(v)
        if n < min_legs:
            continue
        p = sum(x[0] for x in v) / n
        z = 1.96
        lower = (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / (1 + z * z / n)
        ret, se = _mean_se([x[1] for x in v])
        settled = [d for (nm, _), d in days.items() if nm == name and d[0] == 0]
        out.append((name, n, int(sum(x[0] for x in v)), lower, ret, se, len(settled),
                    (sum(1 for d in settled if d[1] == 0) / len(settled)) if settled else 0.0))
    return sorted(out, key=lambda t: (-t[3], -t[1]))


TICKET_STRATEGIES = ("actual", "actual_best", "ai_own", "market", "tax_best", "tax_market", "likely_ticket",
                     "power_ticket", "h2h_ticket", "h2h_ticket_best", "lead_ticket", "lead_ticket_best",
                     "floor_ticket", "late_floor",
                     "old_shortlist", "banker_double", "late_ticket", "late_ticket_best", "veto_ticket", "veto_ticket_best",
                     "prev_rule", "tight_ticket", "tight_ticket_best", "max_chance", "league_tilt", "close_tilt",
                     "momentum_tilt", "safe_cal", "safe_power", "safe_120", "safe_110",
                     "safe_momentum", "safe_no_tennis", "safe_deep", "safe_sure", "safe_prop", "safe_nospread")


def ticket_joint_calibration(shadow_rows, edges=(0.0, 0.30, 0.45, 0.60, 0.75, 1.01), min_n=5):
    """Does the joint sharp chance of a whole ticket predict whether it wins? (no-bet gate test)

    Pools every settled shadow ticket (strategy, day) whose legs all have a fair chance; the joint
    chance is the product of the legs' chances. Returns rows (low, high, tickets, won_rate,
    mean_joint, mean_legs) per band with at least min_n tickets. If the win rate tracks the joint
    chance, a gate that skips days with a low joint chance trades fewer bets for a higher hit rate;
    if it falls below it, the legs are over-rated.
    """
    groups = {}
    for r in shadow_rows:
        if r.get("strategy") not in TICKET_STRATEGIES:
            continue
        groups.setdefault((r["strategy"], r.get("date")), []).append(r)
    tickets = []
    for legs in groups.values():
        if any(l.get("result") not in ("won", "lost") for l in legs):
            continue
        ch = [_f(l.get("fair_chance")) for l in legs]
        if any(c is None or c <= 0 for c in ch):
            continue
        joint = 1.0
        for c in ch:
            joint *= c
        tickets.append((joint, all(l["result"] == "won" for l in legs), len(legs)))
    out = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        b = [t for t in tickets if lo <= t[0] < hi]
        if len(b) >= min_n:
            out.append((lo, hi, len(b), sum(t[1] for t in b) / len(b),
                        sum(t[0] for t in b) / len(b), sum(t[2] for t in b) / len(b)))
    return out


def closing_calibration(shadow_rows, closing_rows, edges=(0.0, 0.45, 0.70, 1.01)):
    """Do closing chances predict results? The scoreboard ranks strategies by win chance at
    close, so this checks that yardstick against what happened. Late strategies are left out
    (their own price stands in for the close). Legs are counted once each; tickets once per
    day and set of legs, because strategies share them. Returns None without data, else
    {"legs": (n, won, expected), "tickets": (...), "bands": [(lo, hi, n, won, expected)]}."""
    import scoreboard
    fair = scoreboard.closing_fair(closing_rows)
    bets = {}
    for r in shadow_rows:
        if not r["strategy"].startswith("late_"):
            bets.setdefault(r["shadow_id"], []).append(r)
    legs, tickets = {}, {}
    for items in bets.values():
        live = [l for l in items if l["result"] != "void"]
        keys, chances = [], []
        for l in live:
            key = scoreboard._key(l["event_id"], l["market"], l["sel"], l["point"])
            hit = fair.get(key)
            if not hit or hit[1] > scoreboard.NEAR_MINUTES:
                break
            keys.append(key)
            chances.append(hit[0])
            if l["result"] in ("won", "lost"):
                legs[key] = (hit[0], l["result"] == "won")
        # A ticket counts only once every leg is settled: counting it as soon as one leg
        # has lost would over-count losses while other days are still open.
        if live and len(keys) == len(live) and all(l["result"] in ("won", "lost") for l in live):
            chance = 1.0
            for p in chances:
                chance *= p
            tickets[(live[0]["date"], frozenset(keys))] = (
                chance, all(l["result"] == "won" for l in live))
    if not legs:
        return None

    def total(values):
        values = list(values)
        return len(values), sum(w for _, w in values), sum(p for p, _ in values)

    bands = [(lo, hi) + total(v for v in legs.values() if lo <= v[0] < hi)
             for lo, hi in zip(edges, edges[1:])]
    return {"legs": total(legs.values()), "tickets": total(tickets.values()),
            "bands": [b for b in bands if b[2]]}


# Experiments and the ticket they are meant to beat, compared on the same days.
EXPERIMENT_PAIRS = (("safe_cal", "safe_nospread"), ("safe_cal", "safe_prop"), ("safe_cal", "safe_power"), ("safe_momentum", "safe_cal"), ("safe_cal", "safe_120"), ("safe_cal", "safe_110"), ("safe_cal", "safe_no_tennis"), ("safe_deep", "safe_cal"), ("safe_sure", "safe_cal"), ("safe_maximin", "safe_cal"), ("momentum_tilt", "max_chance"), ("close_tilt", "max_chance"), ("league_tilt", "max_chance"),
                    ("max_chance", "actual"), ("tight_ticket", "actual"),
                    ("old_shortlist", "actual"))


def experiment_pairs(shadow_rows, closing_rows, pairs=EXPERIMENT_PAIRS):
    """For each pair: days with both tickets, days where they differ and, on those days,
    the win chance at closing prices (when every leg of both was captured) and the wins
    (when both are settled). Identical days say nothing and are left out."""
    close = {}
    for r in closing_rows:
        chance, mins = _f(r.get("close_power")), _f(r.get("minutes_before"))
        if chance is None or mins is None or mins > 60:
            continue
        key = (r["event_id"], r["market"], r["sel"], r.get("point") or "")
        if key not in close or mins < close[key][0]:
            close[key] = (mins, chance)
    tickets = {}
    for r in shadow_rows:
        tickets.setdefault(r["strategy"], {}).setdefault(r["date"], []).append(r)

    def keys(legs):
        return sorted((r["event_id"], r["market"], r["sel"], r.get("point") or "") for r in legs)

    def won(legs):
        results = [r["result"] for r in legs]
        if "lost" in results:
            return 0
        return 1 if all(x == "won" for x in results) else None

    out = []
    for name, control in pairs:
        a, b = tickets.get(name, {}), tickets.get(control, {})
        days = sorted(set(a) & set(b))
        differ = [d for d in days if keys(a[d]) != keys(b[d])]
        gains, wins = [], []
        for d in differ:
            ka, kb = keys(a[d]), keys(b[d])
            if all(k in close for k in ka + kb):
                gains.append(math.prod(close[k][1] for k in ka)
                             - math.prod(close[k][1] for k in kb))
            pair = (won(a[d]), won(b[d]))
            if None not in pair:
                wins.append(pair)
        gain, se = _mean_se(gains)[:2] if gains else (None, None)
        out.append({"name": name, "control": control, "days": len(days), "differ": len(differ),
                    "scored": len(gains), "gain": gain, "se": se if len(gains) > 1 else None,
                    "settled": len(wins), "wins": sum(w for w, _ in wins),
                    "control_wins": sum(w for _, w in wins)})
    return out


def experiment_markdown(rows):
    out = ["", "## Experiments against their control (same days, only days where they differ)",
           "", "Win chance at close is the quick judge (plus is better); wins are slow and "
           "noisy. An experiment replaces its control only after about 15 scored differing "
           "days with a gain of 2 standard errors or more.", "",
           "| Experiment | Control | Days | Differ | Scored at close | Win chance gain "
           "(points) | se | Settled | Wins | Control wins |", "|" + "---|" * 10]
    for r in rows:
        gain = "-" if r["gain"] is None else f"{r['gain'] * 100:+.1f}"
        se = "-" if r["se"] is None else f"{r['se'] * 100:.1f}"
        out.append(f"| {r['name']} | {r['control']} | {r['days']} | {r['differ']} | "
                   f"{r['scored']} | {gain} | {se} | {r['settled']} | {r['wins']} | "
                   f"{r['control_wins']} |")
    out.append("")
    return out


def _events_from_snapshot(path, power_after=60):
    """The archived feed of one day (data/odds) back in the Odds API's shape, without
    matches already starting within power_after minutes of the fetch."""
    import datetime as dt
    with gzip.open(path, "rt") as fh:
        data = json.load(fh)

    def when(text):
        return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))

    try:
        earliest = when(data["fetched"]) + dt.timedelta(minutes=power_after)
    except (KeyError, ValueError):
        earliest = None
    events = {}
    for e in data.get("events", []):
        if earliest and e.get("start") and when(e["start"]) < earliest:
            continue
        events[e["id"]] = {
            "id": e["id"], "sport_key": e.get("sport_key", ""), "home_team": e.get("home"),
            "away_team": e.get("away"), "commence_time": e.get("start"),
            "bookmakers": [{"key": book, "markets": [
                {"key": market, "outcomes": [
                    dict({"name": n, "price": price},
                         **({} if point is None else {"point": point}))
                    for n, point, price in outcomes]}
                for market, outcomes in markets.items()]}
                for book, markets in e.get("books", {}).items()]}
    return list(events.values())


def odds_floor_menu(odds_dir, floors=(1.3, 1.6, 2.0, 2.5), span=1.4):
    """What each minimum total price costs in success rate (the owner's setting).

    Every archived day is replayed with the live ticket rule (match-winner bets only, best
    expected return after tax, no AI) for total odds from the floor to floor x span (2.5 to
    3.5 today), at the average price and at the best listed price. The chance is the
    morning sharp (power-method) chance, so it flatters a little: favourites picked in the
    morning have tended to lose up to about a point per leg by kick-off. Only days on which
    every floor finds a ticket are compared. Returns [(floor, ceiling, price, days, legs,
    odds, win chance, return after tax)]."""
    import bot
    events_by_day = []
    for path in sorted(Path(odds_dir).glob("*.json.gz")):
        cands = []
        for event in _events_from_snapshot(path):
            cands += [c for c in bot.candidates_from_event(event) if c["market"] == "h2h"]
        events_by_day.append(cands)
    saved = bot.CONFIG["min_total_odds"], bot.CONFIG["max_total_odds"]
    out = []
    try:
        for label, key in (("average", "odds"), ("best", "best_odds")):
            found = []
            for cands in events_by_day:
                day = {}
                for floor in floors:
                    bot.CONFIG["min_total_odds"] = floor
                    bot.CONFIG["max_total_odds"] = round(floor * span, 2)
                    day[floor] = bot.build_taxed_ticket(cands, odds_key=key)
                if all(day.values()):
                    found.append(day)
            if not found:
                continue
            for floor in floors:
                chances, odds, legs, returns = [], [], [], []
                for day in found:
                    t = day[floor]
                    chance, total = 1.0, 1.0
                    for leg in t["legs"]:
                        chance *= leg["power_prob"]
                        total *= leg["odds"]
                    chances.append(chance)
                    odds.append(total)
                    legs.append(len(t["legs"]))
                    returns.append(bot.taxed_return(chance, total))
                n = len(found)
                out.append((floor, round(floor * span, 2), label, n, sum(legs) / n,
                            sum(odds) / n, sum(chances) / n, sum(returns) / n))
    finally:
        bot.CONFIG["min_total_odds"], bot.CONFIG["max_total_odds"] = saved
    return out


# How much of a price's apparent value disappears by kick-off (27 Nov review: the sharp chance
# moved 0.32 points, se 0.16, against each point the average price paid above it).
CURSE_SLOPE = 0.32


def odds_ceiling_check(odds_dir, caps=(2.8, 2.65), since="2026-12-01"):
    """Does keeping the ticket's total odds near the minimum win more often? Each archived day:
    the ticket rule (match winners, no AI) with the full odds range against the same rule with
    a lower ceiling, falling back to the full range when nothing fits. Chances: the morning
    sharp (power) chance, and a corrected one (moved towards the lead books, minus CURSE_SLOPE
    x the amount the price pays above the sharp price). Days from `since` came after the rule
    was chosen, so they are the fair test. Returns [(period, price, cap, days, days differing,
    chance points, corrected chance points, its se, corrected return after tax points)]."""
    import bot
    days = []
    for path in sorted(Path(odds_dir).glob("*.json.gz")):
        cands = []
        for event in _events_from_snapshot(path):
            cands += [c for c in bot.candidates_from_event(event) if c["market"] == "h2h"]
        days.append((path.name[:10], cands))

    def measure(ticket):
        legs = ticket["legs"]
        total = math.prod(l["odds"] for l in legs)
        power = math.prod(l["power_prob"] for l in legs)
        corrected = math.prod(l["lead_prob"] - CURSE_SLOPE * (l["power_prob"] - 1 / l["odds"])
                              for l in legs)
        ids = frozenset((l["event_id"], l["sel"]) for l in legs)
        return power, corrected, bot.taxed_return(corrected, total), ids

    saved = bot.CONFIG["max_total_odds"]
    rows = []
    try:
        for price, key in (("average", "odds"), ("best", "best_odds")):
            for cap in caps:
                found = []
                for date, cands in days:
                    bot.CONFIG["max_total_odds"] = saved
                    full = bot.build_taxed_ticket(cands, odds_key=key)
                    if not full:
                        continue
                    bot.CONFIG["max_total_odds"] = cap
                    tight = bot.build_taxed_ticket(cands, odds_key=key) or full
                    a, b = measure(full), measure(tight)
                    found.append((date, a[3] != b[3], b[0] - a[0], b[1] - a[1], b[2] - a[2]))
                for period, part in (("all days", found),
                                     (f"from {since}", [f for f in found if f[0] >= since])):
                    if not part:
                        continue
                    corr, se = _mean_se([f[3] for f in part])
                    rows.append((period, price, cap, len(part), sum(f[1] for f in part),
                                 _mean_se([f[2] for f in part])[0] * 100, corr * 100,
                                 None if se is None else se * 100,
                                 _mean_se([f[4] for f in part])[0] * 100))
    finally:
        bot.CONFIG["max_total_odds"] = saved
    return rows


def ceiling_markdown(rows):
    if not rows:
        return []
    out = ["## Does a lower ceiling on total odds win more often?", "",
           "The ticket rule (match winners, no AI) with total odds from your minimum up to the "
           "ceiling, falling back to the full range when nothing fits, against the full range "
           "on the same days. Changes are in percentage points per ticket (plus is better). "
           "\"Corrected\" allows for price moves before kick-off. The side test "
           "\"tight_ticket\" applies the same cap after the AI's ratings.", "",
           "| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |",
           "|---|---|---|---|---|---|---|---|---|"]
    out += [f"| {period} | {price} | {cap:.2f} | {n} | {d} | {p:+.2f} | {c:+.2f} | "
            f"{'-' if se is None else f'{se:.2f}'} | {r:+.2f} |"
            for period, price, cap, n, d, p, c, se, r in rows]
    out.append("")
    return out


def success_rate_markdown(menu=None, check=None):
    out = []
    if menu:
        out += ["## Success rate against the minimum total price", "",
                "Each archived day replayed with the ticket rule on match-winner bets (no AI), "
                "for total odds in the range shown (your setting today is 2.50 to 3.50). Win "
                "chance is the morning sharp chance, so the real figure is likely a little "
                "lower. Return after tax is per ticket (below 0 loses money) and is "
                "flattered more than the win chance, most of all at the best price: prices "
                "that look good in the morning tend to look less good by kick-off (the "
                "scoreboard's figures at closing prices are the stricter ones).", "",
                "| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |",
                "|---|---|---|---|---|---|---|"]
        out += [f"| {lo:.2f}-{hi:.2f} | {price} | {n} | {legs:.1f} | {odds:.2f} | "
                f"{p * 100:.0f}% | {r * 100:+.1f}% |"
                for lo, hi, price, n, legs, odds, p, r in menu]
        out.append("")
    if check:
        (ln, lw, le), (tn, tw, te) = check["legs"], check["tickets"]
        out += ["## Do closing chances predict results? (the win-rate yardstick)", "",
                f"Bets with a price within an hour of kick-off, late strategies left out: "
                f"{ln} different legs won {lw} times against {le:.1f} expected; {tn} different "
                f"fully settled tickets won {tw} against {te:.1f} (tickets share legs, so they "
                "are not independent).", "",
                "| Leg chance at close | Legs | Won | Expected |", "|---|---|---|---|"]
        out += [f"| {lo * 100:.0f}-{min(hi, 1) * 100:.0f}% | {n} | {w} | {e:.1f} |"
                for lo, hi, n, w, e in check["bands"]]
        out.append("")
    return out


# A favourite's average price times the sharp chance is below 1 by the bookmakers' margin
# (about 0.95-0.97 in soccer, basketball and tennis). Above this the two prices are probably
# for different bets: handball read 1.03 until 1 Dec (Pinnacle voids a draw, the others
# price it).
def pool_check(odds_dir, since="2026-12-09", before_days=28, threshold=0.97):
    """Is the priced pool better since leagues are ranked by yield (8 Dec review)?

    Per archived day: leagues, matches, matches with a fairly priced favourite (chance x
    price of at least the threshold) and the no-AI ticket's morning win chance. Returns
    [(period, days, leagues, matches, good matches, win chance)] as daily means."""
    import bot
    periods = {"before": [], "since": []}
    for path in sorted(Path(odds_dir).glob("*.json.gz")):
        events = _events_from_snapshot(path)
        cands = [c for e in events for c in bot.candidates_from_event(e) if c["market"] == "h2h"]
        good = {c["event_id"] for c in cands if c["power_prob"] * c["odds"] >= threshold}
        ticket = bot.build_max_chance_ticket(cands)
        chance = math.prod(l["power_prob"] for l in ticket) if ticket else None
        periods["since" if path.name[:10] >= since else "before"].append(
            (len({e["sport_key"] for e in events}), len(events), len(good), chance))
    out = []
    for name, label in (("before", f"{before_days} days before {since}"),
                        ("since", f"from {since}")):
        days = periods[name][-before_days:] if name == "before" else periods[name]
        if not days:
            continue
        chances = [d[3] for d in days if d[3] is not None]
        out.append((label, len(days)) + tuple(sum(d[i] for d in days) / len(days) for i in range(3))
                   + (sum(chances) / len(chances) if chances else None,))
    return out


def pool_markdown(rows):
    if not rows:
        return []
    out = ["## Is the priced pool better with leagues ranked by yield?", "",
           "Daily means from the price archive. A \"good match\" has a favourite whose chance "
           "x price is at least 0.97. Days of the week differ a lot, so compare after about "
           "three weeks; undo the ranking if good matches per day are not higher by then.", "",
           "| Period | Days | Leagues | Matches | Good matches | Ticket win chance |",
           "|---|---|---|---|---|---|"]
    out += [f"| {p} | {n} | {lg:.1f} | {m:.0f} | {g:.1f} | "
            f"{'-' if w is None else format(w, '.1%')} |" for p, n, lg, m, g, w in rows]
    out.append("")
    return out


SANITY_LIMIT = 0.995


def price_sanity(odds_dir, min_matches=8):
    """Per sport over the archived prices (each match once, favourites at odds up to 2.00):
    the mean of average price x Pinnacle's chance. Returns [(sport, matches, mean, flag)]."""
    import bot
    seen, groups = set(), {}
    for path in sorted(Path(odds_dir).glob("*.json.gz")):
        for event in _events_from_snapshot(path):
            for c in bot.candidates_from_event(event):
                if (c["market"] != "h2h" or c["sharp_book"] != "pinnacle"
                        or c["power_prob"] < 0.5 or c["event_id"] in seen):
                    continue
                seen.add(c["event_id"])
                groups.setdefault(c["sport"], []).append(c["odds"] * c["power_prob"])
    return [(sport, len(v), sum(v) / len(v),
             len(v) >= min_matches and sum(v) / len(v) > SANITY_LIMIT)
            for sport, v in sorted(groups.items())]


def sanity_markdown(rows):
    if not rows:
        return []
    out = ["## Price sanity check by sport", "",
           "A favourite's average price times the sharp chance should be below 1 (the "
           f"bookmakers' margin). A sport above {SANITY_LIMIT} probably compares prices for "
           "different bets; look at the raw prices before trusting any \"value\" there.", "",
           "| Sport | Matches | Average price x sharp chance | Check |", "|---|---|---|---|"]
    out += [f"| {sport} | {n} | {mean:.3f} | {'SUSPECT' if flag else 'ok'} |"
            for sport, n, mean, flag in rows]
    out.append("")
    return out


def markdown(ai, lead, gng=None, sim=None, mb=None, cal=None, leaders=None, joint=None,
             moves=None, menu=None, check=None, ceiling=None):
    out = ["# Standing audits", "", "Built by audit.py from recorded data; nothing here changes "
           "a recorded result.", ""]
    if gng:
        out += ["## Real-money go / no-go", "", gng["text"], ""]
    if sim:
        out += ["## If the owner bet this ticket rule for real", "",
                f"Resampling the {sim['tickets']} settled tickets (win rate {sim['win_rate']*100:.0f}%) "
                f"at the live stake rule from a bankroll of {sim['start']:.0f}: after {sim['horizon']} "
                f"tickets the median bankroll is {sim['median']:.0f}, {sim['p_below_start']*100:.0f}% of "
                f"runs end below the start and {sim['p_broke']*100:.0f}% fall under the minimum stake "
                "(cannot place another ticket). Small sample, so read it as a rough guide to the "
                "size of the swings, not a forecast.", ""]
    out += success_rate_markdown(menu, check)
    out += ceiling_markdown(ceiling)
    if mb:
        out += ["## Which bet types pay after tax?", "",
                "Settled picks at the average price, flat stake, after the tax. Handicaps and "
                "totals are coin flips that only cost margin and tax; moneyline favourites are the "
                "one group near break-even (a return of 0 would be break-even).", "",
                "| Group | Picks | Won | Market chance | Return after tax | se |", "|---|---|---|---|---|---|"]
        out += [f"| {l} | {n} | {w*100:.1f}% | {c*100:.1f}% | {r*100:+.1f}% | {se*100:.1f} |"
                for l, n, w, c, r, se in mb]
        out.append("")
    if cal and cal[0]:
        bands, slope = cal
        out += ["## Favourite-longshot check: results by market-chance band", "",
                "Settled picks at the average price, flat stake, after the tax. A calibration slope "
                "above 1 means favourites win more often than priced and longshots less often"
                + (f" (now {slope:.2f})" if slope is not None else "") + ".", "",
                "| Market chance | Picks | Won | Priced | Return after tax | se |", "|---|---|---|---|---|---|"]
        out += [f"| {l} | {n} | {w*100:.1f}% | {c*100:.1f}% | {r*100:+.1f}% | {se*100:.1f} |"
                for l, n, w, c, r, se in bands]
        out.append("")
    if leaders:
        best_ret = max(leaders, key=lambda t: t[4])
        out += ["## Who leads? Win rate and return after tax by shadow strategy", "",
                "Settled shadow legs, flat stake at the recorded odds, after the tax. Sorted by the "
                "lower bound of the 95% win-rate interval, so a small lucky sample does not top the "
                f"table. Return leader: {best_ret[0]} ({best_ret[4]*100:+.1f}%, {best_ret[1]} legs); "
                "a return of 0 would be break-even.", "",
                "| Strategy | Legs | Won | Win rate | 95% lower | Return after tax | se | Days | Days all legs won |",
                "|---|---|---|---|---|---|---|---|---|"]
        out += [f"| {nm} | {n} | {w} | {w/n*100:.0f}% | {lo*100:.0f}% | {r*100:+.1f}% | {se*100:.1f} | {dd} | "
                f"{dw*100:.0f}% |" for nm, n, w, lo, r, se, dd, dw in leaders]
        out.append("")
    out.append("## Does the AI add anything to the sharp chance?")
    if ai is None:
        out += ["", f"Fewer than {MIN_PICKS} settled picks with an AI chance.", ""]
    else:
        out += ["", f"{ai['n']} settled picks. Brier score (lower is better) of the sharp chance "
                "shifted toward the AI's chance by weight w:", "",
                "| w | Brier |", "|---|---|"]
        out += [f"| {w:.2f} | {b:.5f} |" for w, b in sorted(ai["brier"].items())]
        out += ["", f"Live weight {ai['live_weight']:.2f} vs 0: Brier gain "
                f"{ai['gain'] * 1e4:+.1f} +- {ai['gain_se'] * 1e4:.1f} (x0.0001; positive means "
                f"the AI helps). Correlation of (AI chance - sharp chance) with (outcome - sharp "
                f"chance): {ai['corr']:+.3f} +- {ai['corr_se']:.3f}. {_judge(ai)}.", "",
                "Won minus sharp chance by verdict (picks, mean): "
                + ", ".join(f"{v} {m * 100:+.1f} points ({n})"
                            for v, (n, m) in sorted(ai["verdicts"].items())), ""]
    if joint:
        out += ["## Does a ticket's joint chance predict its win rate? (no-bet gate test)", "",
                "Settled shadow tickets of every ticket strategy pooled (one ticket = one strategy on "
                "one day); joint chance = product of the legs' sharp chances. A win rate that follows "
                "the joint chance means a gate on a high joint chance buys a higher hit rate for fewer bets.",
                "", "| Joint chance | Tickets | Won | Mean joint chance | Mean legs |", "|---|---|---|---|---|"]
        out += [f"| {lo*100:.0f}-{min(hi,1)*100:.0f}% | {n} | {w*100:.0f}% | {j*100:.0f}% | {k:.1f} |"
                for lo, hi, n, w, j, k in joint]
        out.append("")
    if moves:
        out += price_move_markdown(moves)
    out.append("## Which bookmaker's first price best predicts Pinnacle's closing chance?")
    if lead is None:
        out += ["", f"Fewer than {MIN_MATCHES} matches with both an archived price and a "
                "closing capture.", ""]
    else:
        out += ["", f"{lead['n_matches']} match sides. RMSE of the first-seen chance against the "
                f"closing power chance: Pinnacle {lead['pinnacle']:.4f}, average of all books "
                f"{lead['mean_all']:.4f}; paired absolute-error gain of the average over "
                f"Pinnacle {lead['paired_gain']:+.4f} +- {lead['paired_se']:.4f}.", "",
                "| Bookmaker | Matches | Bias | RMSE |", "|---|---|---|---|"]
        out += [f"| {b} | {n} | {bias:+.4f} | {rmse:.4f} |" for b, n, bias, rmse in lead["books"]]
        out.append("")
    return "\n".join(out)


def write(data_dir=None, ai_weight=0.2):
    data_dir = Path(data_dir or ROOT / "data")
    import draw_void
    import regrade

    def rows(name):
        """A log as the reports must read it: old handball chances corrected (draw_void.py)."""
        return regrade.correct(
            draw_void.correct(_read(data_dir / f"{name}.csv"), name, data_dir / "odds"), data_dir)

    def two_way(name):
        """Price-move audits compare Pinnacle with itself and with other books as quoted;
        handball is left out because Pinnacle and the others price different bets there."""
        return [r for r in _read(data_dir / f"{name}.csv")
                if not (draw_void.is_handball(r) and r.get("market", "h2h") == "h2h")]
    try:
        from bot import power_devig
    except Exception:  # noqa: BLE001 - bot needs its environment; the AI part works without it
        power_devig = None
    ai = ai_audit(rows("picks"), live_weight=ai_weight)
    lead = (book_lead_lag(data_dir / "odds", two_way("closing"), power_devig)
            if power_devig else None)
    gng = None
    try:
        import scoreboard
        tax = json.loads((ROOT / "config.json").read_text())["tax_rate"]
        stats = scoreboard.build(rows("shadow"), rows("closing"),
                                 tax, None, rows("picks"))[0]
        gng = go_no_go(stats)
    except Exception:  # noqa: BLE001 - the readout is optional
        gng = None
    sim = None
    try:
        cfg = json.loads((ROOT / "config.json").read_text())
        sim = bankroll_sim(_read(data_dir / "ledger.csv"), cfg["tax_rate"], cfg["starting_bankroll"],
                           cfg["stake_percent"], cfg["min_stake"])
    except Exception:  # noqa: BLE001 - optional
        sim = None
    mb = None
    try:
        mb = market_breakdown(rows("picks"),
                              json.loads((ROOT / "config.json").read_text())["tax_rate"])
    except Exception:  # noqa: BLE001 - optional
        mb = None
    cal = None
    try:
        cal = calibration_bands(rows("picks"),
                                json.loads((ROOT / "config.json").read_text())["tax_rate"])
    except Exception:  # noqa: BLE001 - optional
        cal = None
    leaders = None
    try:
        leaders = strategy_leaders(rows("shadow"),
                                   json.loads((ROOT / "config.json").read_text())["tax_rate"])
    except Exception:  # noqa: BLE001 - optional
        leaders = None
    joint = None
    try:
        joint = ticket_joint_calibration(rows("shadow"))
    except Exception:  # noqa: BLE001 - optional
        joint = None
    moves = None
    try:
        if power_devig:
            moves = price_move_signals(data_dir / "odds", two_way("picks"), two_way("closing"),
                                       two_way("shadow"), power_devig)
    except Exception:  # noqa: BLE001 - optional
        moves = None
    menu = None
    try:
        menu = odds_floor_menu(data_dir / "odds")
    except Exception:  # noqa: BLE001 - optional
        menu = None
    ceiling = None
    try:
        ceiling = odds_ceiling_check(data_dir / "odds")
    except Exception:  # noqa: BLE001 - optional
        ceiling = None
    check = None
    try:
        check = closing_calibration(rows("shadow"),
                                    rows("closing"))
    except Exception:  # noqa: BLE001 - optional
        check = None
    text = markdown(ai, lead, gng, sim, mb, cal, leaders, joint, moves, menu, check, ceiling)
    try:
        text += "\n".join([""] + sanity_markdown(price_sanity(data_dir / "odds")))
    except Exception:  # noqa: BLE001 - optional
        pass
    try:
        text += "\n".join(experiment_markdown(experiment_pairs(rows("shadow"), rows("closing"))))
    except Exception:  # noqa: BLE001 - optional
        pass
    try:
        text += "\n".join([""] + pool_markdown(pool_check(data_dir / "odds")))
    except Exception:  # noqa: BLE001 - optional
        pass
    (data_dir / "audit.md").write_text(text)
    return ai, lead, text


def email_line(ai):
    """One sentence for the email; empty when there is no audit."""
    if not ai:
        return ""
    return (f"<p><small>AI check: on {ai['n']} settled picks the AI's shift of the market "
            f"chance: {_judge(ai).lower()} (accuracy gain {ai['gain'] * 1e4:+.1f} +- "
            f"{ai['gain_se'] * 1e4:.1f}, in units of 0.0001).</small></p>")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(ROOT))
    print(write()[2])
