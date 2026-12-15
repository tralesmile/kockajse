"""Free second results source: ESPN's public scoreboard (no key, no quota).

The Odds API scores feed has no tennis and has missed whole competitions; the Gemini fallback
needs web search, which the free tier lost on 1 Dec 2026. This module finds a match on ESPN's
scoreboard by both names and the start time, and returns a score only when it is safe to
settle a match-winner bet with it:

- tennis: sets won. A retirement counts for the player who went through if at least one set
  had been completed (Pinnacle's rule, the price source); a walkover is never settled.
- football: the score after 90 minutes plus stoppage time, which is what bookmakers settle on.
  For matches that went to extra time or penalties it is counted from the goal minutes, and
  only when those goals add up to ESPN's final score; otherwise nothing is returned.
- basketball: the final score, overtime included.

Anything unclear returns nothing, so the bet stays pending as before.

    python espn.py --check     compare ESPN with results already recorded; writes data/espn_check.md
"""
import csv
import json
import re
import sys
import unicodedata
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "https://site.api.espn.com/apis/site/v2/sports"
# Words that say nothing about which team it is.
GENERIC = {"fc", "cf", "sc", "afc", "club", "the", "de", "cd", "ac", "sk", "fk", "bk", "ca",
           "ss", "as", "if", "calcio", "bc", "and", "1"}
CACHE = {}
ERRORS = []


def paths(sport_key):
    """ESPN scoreboard paths (with fixed query) that can hold a league of The Odds API."""
    if sport_key.startswith("tennis_atp"):
        return [("tennis/atp", "")]
    if sport_key.startswith("tennis_wta"):
        return [("tennis/wta", "")]
    if sport_key.startswith("soccer_"):
        return [("soccer/all", "limit=1000")]
    return {"basketball_nba": [("basketball/nba", "")],
            "basketball_ncaab": [("basketball/mens-college-basketball", "groups=50&limit=500")],
            "basketball_nbl": [("basketball/nbl", "")]}.get(sport_key, [])


def fetch(path, query, day):
    """One day's scoreboard as parsed JSON; {} on any failure (kept in ERRORS)."""
    url = f"{BASE}/{path}/scoreboard?dates={day:%Y%m%d}" + (f"&{query}" if query else "")
    if url not in CACHE:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as resp:
                CACHE[url] = json.load(resp)
        except Exception as exc:  # an optional source must never stop the run
            ERRORS.append(f"{url}: {exc}")
            CACHE[url] = {}
    return CACHE[url]


def tokens(name):
    text = unicodedata.normalize("NFKD", str(name or "")).encode("ascii", "ignore").decode()
    words = re.findall(r"[a-z0-9]+", text.lower())
    return frozenset(w for w in words if w not in GENERIC) or frozenset(words)


def similarity(ours, theirs):
    """1 for the same words, else the shared share of all words."""
    a, b = tokens(ours), tokens(theirs)
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def competitions(data):
    """Every match in a scoreboard answer (tennis nests them under tournament groupings)."""
    for event in data.get("events") or []:
        groups = [event] + list(event.get("groupings") or [])
        for group in groups:
            for comp in group.get("competitions") or []:
                yield comp, comp.get("date") or event.get("date")


def names_of(competitor):
    who = competitor.get("athlete") or competitor.get("team") or competitor.get("roster") or {}
    found = [who.get(k) for k in ("displayName", "fullName", "shortDisplayName", "location")]
    return [n for n in found if n]


def side_score(ours, competitor):
    return max((similarity(ours, n) for n in names_of(competitor)), default=0.0)


def parse_time(text):
    try:
        return datetime.fromisoformat(str(text).replace("Z", "+00:00"))
    except ValueError:
        return None


def match(sport_key, home, away, start, comps):
    """The one competition that is this match, as (home competitor, away competitor, comp)."""
    tennis = sport_key.startswith("tennis_")
    window = timedelta(hours=48 if tennis else 8)
    found = {}
    for comp, date in comps:
        sides = comp.get("competitors") or []
        when = parse_time(date)
        if len(sides) != 2 or when is None or abs(when - start) > window:
            continue
        for first, second in ((sides[0], sides[1]), (sides[1], sides[0])):
            a, b = side_score(home, first), side_score(away, second)
            # Both names must agree: clearly on both sides, or exactly on one and in part
            # on the other ("Tenn-Martin Skyhawks" is "UT Martin Skyhawks" to ESPN).
            good = min(a, b) >= 0.5 or (max(a, b) == 1.0 and min(a, b) >= 0.3)
            if tennis:
                good = min(a, b) >= 0.6
            if good:
                key = comp.get("id") or id(comp)
                found[key] = (a + b, first, second, comp)
    if not found:
        return None
    ranked = sorted(found.values(), key=lambda v: v[0], reverse=True)
    if len(ranked) > 1 and ranked[0][0] - ranked[1][0] < 0.25:
        return None  # two matches fit about as well: do not guess
    return ranked[0][1], ranked[0][2], ranked[0][3]


def sets_won(first, second):
    """(sets first, sets second, completed sets) from the games in each set."""
    a_sets = b_sets = done = 0
    for x, y in zip(first.get("linescores") or [], second.get("linescores") or []):
        try:
            g, h = float(x.get("value")), float(y.get("value"))
        except (TypeError, ValueError):
            continue
        if not (max(g, h) >= 6 and (abs(g - h) >= 2 or max(g, h) >= 7)):
            continue  # set not finished
        done += 1
        a_sets, b_sets = a_sets + (g > h), b_sets + (h > g)
    return a_sets, b_sets, done


# Competitions where a match can go past 90 minutes (cups, knockouts, play-offs).
EXTRA_TIME_WORDS = ("cup", "copa", "coupe", "pokal", "champs", "europa", "conference",
                    "trophy", "libertadores", "sudamericana", "playoff", "shield")
PAST_90 = ("STATUS_FINAL_AET", "STATUS_FINAL_PEN")


def extra_time_possible(sport_key):
    return sport_key.startswith("soccer_") and any(w in sport_key for w in EXTRA_TIME_WORDS)


def regulation_goals(first, second, comp):
    """(goals first, goals second) after 90 minutes plus stoppage, from the goal events; None
    when they do not add up to the final score (missing events: no guess)."""
    total, early = {}, {}
    for d in comp.get("details") or []:
        if not d.get("scoringPlay") or d.get("shootout"):
            continue
        minute = re.match(r"\s*(\d+)", str((d.get("clock") or {}).get("displayValue") or ""))
        team = str((d.get("team") or {}).get("id"))
        if not minute:
            return None
        total[team] = total.get(team, 0) + 1
        if int(minute.group(1)) <= 90:  # "90'+2'" is stoppage time, "96'" is extra time
            early[team] = early.get(team, 0) + 1
    ids = [str(first.get("id")), str(second.get("id"))]
    try:
        finals = [float(first.get("score")), float(second.get("score"))]
    except (TypeError, ValueError):
        return None
    if [total.get(i, 0) for i in ids] != finals:
        return None
    return float(early.get(ids[0], 0)), float(early.get(ids[1], 0))


def final_score(sport_key, first, second, comp):
    """(home score, away score, note) when the result may settle a bet, else None."""
    status = (comp.get("status") or {}).get("type") or {}
    name = str(status.get("name") or "").upper()
    detail = f"{name} {status.get('description') or ''} {status.get('detail') or ''}".upper()
    if not status.get("completed"):
        return None
    if sport_key.startswith("tennis_"):
        if "WALKOVER" in detail or "CANCEL" in detail or "W/O" in detail:
            return None
        if bool(first.get("winner")) == bool(second.get("winner")):
            return None
        a, b, done = sets_won(first, second)
        if "RETIRE" in detail or "DEFAULT" in detail:
            if done < 1:
                return None
            return (2, min(b, 1), "retired") if first.get("winner") else (min(a, 1), 2, "retired")
        if max(a, b) < 2 or a == b or (a > b) != bool(first.get("winner")):
            return None
        return a, b, ""
    if any(word in detail for word in ("POSTPONE", "CANCEL", "ABANDON", "FORFEIT", "SUSPEND")):
        return None
    if sport_key.startswith("soccer_"):
        if name in PAST_90:
            goals = regulation_goals(first, second, comp)
            return (goals[0], goals[1], "90 minutes") if goals else None
        if name != "STATUS_FULL_TIME":
            return None
    try:
        return float(first.get("score")), float(second.get("score")), ""
    except (TypeError, ValueError):
        return None


def find_scores(events):
    """{event_id: (home score, away score, note)} for those of events
    {event_id: (sport_key, home, away, start)} that ESPN shows as finished."""
    out = {}
    for eid, (key, home, away, start) in events.items():
        when = parse_time(start)
        if when is None:
            continue
        comps = []
        for path, query in paths(key):
            # ESPN files a match under its US date, which can be the day before the UTC one.
            for day in (when - timedelta(days=1), when):
                comps.extend(competitions(fetch(path, query, day)))
        found = match(key, home, away, when, comps)
        if found:
            score = final_score(key, *found)
            if score:
                out[eid] = score
    return out


def recorded_results():
    """{event_id: (sport_key, home, away, start, side bet on, result)} for settled
    match-winner rows of the pick log and the shadow log."""
    out = {}
    for name in ("picks.csv", "shadow.csv"):
        path = ROOT / "data" / name
        if not path.exists():
            continue
        with path.open() as fh:
            for r in csv.DictReader(fh):
                if (r.get("market") == "h2h" and r.get("result") in ("won", "lost")
                        and " v " in r.get("match", "") and paths(r.get("sport_key", ""))):
                    home, away = r["match"].split(" v ", 1)
                    out[r["event_id"]] = (r["sport_key"], home, away, r["start"],
                                          r["sel"], r["result"])
    return out


def outcome(score, home, away, sel):
    hs, as_ = score[0], score[1]
    winner = home if hs > as_ else away if as_ > hs else "Draw"
    return "won" if sel == winner else "lost"


def soccer_rows():
    """{event_id: (sport_key, home, away, start)} of every logged football match."""
    out = {}
    for name in ("picks.csv", "shadow.csv"):
        path = ROOT / "data" / name
        if not path.exists():
            continue
        with path.open() as fh:
            for r in csv.DictReader(fh):
                key = r.get("sport_key", "")
                if key.startswith("soccer_") and " v " in r.get("match", ""):
                    home, away = r["match"].split(" v ", 1)
                    out[r["event_id"]] = (key, home, away, r["start"])
    return out


REGULATION_FIELDS = ["event_id", "sport_key", "match", "start", "status", "final_score",
                     "score_90"]


def past_90_rows():
    """Logged football matches that went past 90 minutes, with both scores. The bot took the
    odds feed's score (after extra time) until 15 Dec 2026; regrade.py corrects the reports
    with these rows."""
    out = []
    for eid, (key, home, away, start) in sorted(soccer_rows().items(), key=lambda kv: kv[1][3]):
        when = parse_time(start)
        if when is None:
            continue
        comps = []
        for path, query in paths(key):
            for day in (when - timedelta(days=1), when):
                comps.extend(competitions(fetch(path, query, day)))
        found = match(key, home, away, when, comps)
        if not found:
            continue
        first, second, comp = found
        status = (comp.get("status") or {}).get("type") or {}
        if status.get("name") not in PAST_90 or not status.get("completed"):
            continue
        goals = regulation_goals(first, second, comp)
        out.append({"event_id": eid, "sport_key": key, "match": f"{home} v {away}",
                    "start": start, "status": status["name"],
                    "final_score": f"{first.get('score')}:{second.get('score')}",
                    "score_90": f"{goals[0]:g}:{goals[1]:g}" if goals else ""})
    return out


def check(limit_per_sport=120, today=None):
    """Compare ESPN with the newest recorded results; return the report text."""
    today = today or datetime.now(timezone.utc)
    rows = sorted(recorded_results().items(), key=lambda kv: kv[1][3], reverse=True)
    groups = {}
    for eid, row in rows:
        sport = row[0].split("_")[0]
        if len(groups.setdefault(sport, {})) < limit_per_sport:
            groups[sport][eid] = row
    lines = ["# ESPN results check", "",
             f"Run {today:%Y-%m-%d %H:%M} UTC: ESPN against results already recorded "
             "(match-winner rows). A disagreement means ESPN must not settle that sport yet.",
             "", "| Sport | Recorded | Found on ESPN | Agree | Disagree |", "|---|---|---|---|---|"]
    wrong = []
    for sport, items in sorted(groups.items()):
        found = find_scores({eid: row[:4] for eid, row in items.items()})
        agree = 0
        for eid, score in found.items():
            key, home, away, start, sel, result = items[eid]
            if outcome(score, home, away, sel) == result:
                agree += 1
            else:
                wrong.append(f"- {key} {start[:10]} {home} v {away}: {sel} recorded {result}, "
                             f"ESPN {score[0]:g}:{score[1]:g} {score[2]}".rstrip())
        lines.append(f"| {sport} | {len(items)} | {len(found)} | {agree} | {len(found) - agree} |")
    if wrong:
        lines += ["", "## Disagreements", ""] + wrong
    past = past_90_rows()
    lines += ["", "## Football matches that went past 90 minutes", "",
              "Bets settle on 90 minutes, so a disagreement above on one of these is the "
              "recorded result being wrong.", ""]
    lines += [f"- {r['start'][:10]} {r['match']}: final {r['final_score']}, after 90 minutes "
              f"{r['score_90'] or 'unknown'}" for r in past]
    with (ROOT / "data" / "regulation_scores.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=REGULATION_FIELDS)
        writer.writeheader()
        writer.writerows(past)
    if ERRORS:
        lines += ["", f"## Failed requests: {len(ERRORS)}", ""] + [f"- {e}" for e in ERRORS[:5]]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    if "--check" in sys.argv:
        report = check()
        (ROOT / "data" / "espn_check.md").write_text(report)
        print(report)
