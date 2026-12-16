"""Do heavy basketball favourites win as often as their price says? (16 Dec 2026 review)

The daily safe single takes the day's highest margin-free chance, very often a college
basketball favourite. A chance that is too high for one sport would win that sport the pick
for nothing. The bot's own record hinted at it (NCAA favourites of 80%+: 82.9% won against
86.4% priced on 117 bets), far too few to act on, and no free NCAA moneyline history was
found to download. ESPN's public API keeps the odds of past games, so this collects several
seasons of them and measures the win rate by priced chance.

It runs in GitHub Actions (ESPN is not reachable from the review's sandbox): the workflow
"Favourite study". No Odds API or Gemini requests.

    python fav_study.py                     collect and write data/study/
    python fav_study.py --report-only       rebuild the report from the collected rows

The odds are a US bookmaker's, not Pinnacle's, so read the gap between won and priced as a
property of the market and the de-margining method, not as the bot's exact error.
"""
import argparse
import csv
import gzip
import json
import math
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data" / "study"
SITE = "https://site.api.espn.com/apis/site/v2/sports/basketball"
CORE = "https://sports.core.api.espn.com/v2/sports/basketball/leagues"
LEAGUES = {"mens-college-basketball": "groups=50&limit=500", "nba": "limit=100"}
FIELDS = ["league", "season", "date", "event_id", "home", "away", "home_score", "away_score",
          "neutral", "provider", "home_ml", "away_ml", "spread", "total"]
BANDS = [(0.70, 0.80), (0.80, 0.85), (0.85, 0.90), (0.90, 0.93), (0.93, 0.95), (0.95, 1.01)]
FAILED = []


def get(url, tries=3):
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as resp:
                return json.load(resp)
        except Exception as exc:  # a missing day or game only shrinks the sample
            if attempt == tries - 1:
                FAILED.append(f"{url}: {exc}")
    return {}


def american(value):
    """American moneyline (-450, +320, "EVEN") as decimal odds; None when unreadable."""
    if isinstance(value, str):
        value = value.strip().upper().replace("EVEN", "100").replace("+", "")
    try:
        ml = float(value)
    except (TypeError, ValueError):
        return None
    if ml >= 100:
        return 1 + ml / 100
    if ml <= -100:
        return 1 + 100 / -ml
    return None


def side_line(side):
    """One team's closing moneyline from an ESPN odds entry: "close" first, else the last."""
    side = side or {}
    close = (side.get("close") or {}).get("moneyLine") or {}
    for value in (close.get("american") if isinstance(close, dict) else close,
                  side.get("moneyLine")):
        if american(value):
            return value
    return None


def moneylines(odds):
    """(provider, home moneyline, away moneyline) of the first pre-game provider, else None."""
    for item in odds.get("items") or []:
        name = str((item.get("provider") or {}).get("name", ""))
        if "live" in name.lower():
            continue  # in-play prices already know the result
        home, away = side_line(item.get("homeTeamOdds")), side_line(item.get("awayTeamOdds"))
        if home is not None and away is not None:
            return name, home, away
    return None


def point_lines(odds, provider):
    """(point spread, total points) of the provider the moneylines came from; "" when absent.
    ESPN's "spread" is the home team's handicap (negative when the home team is favoured)."""
    for item in odds.get("items") or []:
        if str((item.get("provider") or {}).get("name", "")) == provider:
            spread, total = item.get("spread"), item.get("overUnder")
            return ("" if spread is None else spread), ("" if total is None else total)
    return "", ""


def games(league, day):
    """Finished games of one day from the scoreboard."""
    data = get(f"{SITE}/{league}/scoreboard?dates={day:%Y%m%d}&{LEAGUES[league]}")
    out = []
    for event in data.get("events") or []:
        comp = (event.get("competitions") or [{}])[0]
        if not ((comp.get("status") or event.get("status") or {}).get("type") or {}).get("completed"):
            continue
        sides = {c.get("homeAway"): c for c in comp.get("competitors") or []}
        if set(sides) != {"home", "away"}:
            continue
        row = {"league": league, "date": day.isoformat(), "event_id": event.get("id"),
               "neutral": int(bool(comp.get("neutralSite")))}
        for key, c in sides.items():
            row[key] = (c.get("team") or {}).get("displayName", "")
            row[f"{key}_score"] = c.get("score", "")
        out.append(row)
    return out


def with_odds(row):
    league, eid = row["league"], row["event_id"]
    odds = get(f"{CORE}/{league}/events/{eid}/competitions/{eid}/odds")
    found = moneylines(odds)
    if not found:
        return None
    spread, total = point_lines(odds, found[0])
    row.update(provider=found[0], home_ml=found[1], away_ml=found[2], spread=spread, total=total)
    return row


def season_days(season):
    """1 Nov of the year before to 15 April of the season's year, not beyond yesterday."""
    day, last = date(season - 1, 11, 1), min(date(season, 4, 15), date.today() - timedelta(1))
    while day <= last:
        yield day
        day += timedelta(1)


def collect(seasons, workers=8, limit=None):
    rows = []
    with ThreadPoolExecutor(workers) as pool:
        for league in LEAGUES:
            for season in seasons:
                found = [g for day in pool.map(lambda d: games(league, d), season_days(season))
                         for g in day]
                found = found[:limit]
                priced = [r for r in pool.map(with_odds, found) if r]
                for r in priced:
                    r["season"] = season
                print(f"{league} {season}: {len(found)} games, {len(priced)} with moneylines")
                rows.extend(priced)
    return rows


def power(o1, o2):
    lo, hi = 0.5, 3.0
    for _ in range(60):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if (1 / o1) ** k + (1 / o2) ** k > 1 else (lo, k)
    return (1 / o1) ** k


def favourite(row):
    """The favourite of a collected row as a dict, or None (pick'em, tie, unreadable)."""
    home, away = american(row["home_ml"]), american(row["away_ml"])
    try:
        hs, as_ = float(row["home_score"]), float(row["away_score"])
    except (TypeError, ValueError):
        return None
    if not home or not away or home == away or hs == as_:
        return None
    if not 1.0 < 1 / home + 1 / away < 1.15:
        return None  # not two sides of one pre-game market
    odds, other = min(home, away), max(home, away)
    return {"league": row["league"], "season": str(row["season"]), "date": row["date"],
            "odds": odds, "prop": (1 / odds) / (1 / odds + 1 / other),
            "power": power(odds, other), "home": int(home < away), "neutral": int(row["neutral"]),
            "won": int((hs > as_) == (home < away))}


def line(label, favs, key):
    n = len(favs)
    if not n:
        return f"| {label} | 0 | - | - | - |"
    won = sum(f["won"] for f in favs) / n
    priced = sum(f[key] for f in favs) / n
    se = math.sqrt(priced * (1 - priced) / n)
    return (f"| {label} | {n} | {won:.1%} | {priced:.1%} | "
            f"{100 * (won - priced):+.1f} ± {100 * se:.1f} |")


def report(rows):
    favs = [f for f in map(favourite, rows) if f]
    out = ["# Heavy basketball favourites: won against priced", "",
           "Built by fav_study.py from ESPN's closing moneylines (a US bookmaker). "
           "\"prop\" removes the margin proportionally (what the safe single uses for "
           "basketball), \"power\" by the power method. A negative gap means the chance "
           "is too high.", ""]
    for league in sorted({f["league"] for f in favs}):
        group = [f for f in favs if f["league"] == league]
        out += [f"## {league}: {len(group)} games"]
        for key in ("prop", "power"):
            out += ["", f"### {key} chance", "",
                    "| Chance | Games | Won | Priced | Gap (points) |", "|---|---|---|---|---|"]
            for lo, hi in BANDS:
                out.append(line(f"{lo:.0%}-{min(hi, 1):.0%}",
                                [f for f in group if lo <= f[key] < hi], key))
        top = [f for f in group if f["prop"] >= 0.85]
        out += ["", "### 85%+ (proportional) by season and venue", "",
                "| Group | Games | Won | Priced | Gap (points) |", "|---|---|---|---|---|"]
        for season in sorted({f["season"] for f in top}):
            out.append(line(season, [f for f in top if f["season"] == season], "prop"))
        out.append(line("favourite at home", [f for f in top if f["home"] and not f["neutral"]], "prop"))
        out.append(line("favourite away", [f for f in top if not f["home"] and not f["neutral"]], "prop"))
        out.append(line("neutral court", [f for f in top if f["neutral"]], "prop"))
        days = {}
        for f in group:
            if f["odds"] >= 1.05 and f["prop"] >= 0.70:
                best = days.get(f["date"])
                if best is None or f["prop"] > best["prop"]:
                    days[f["date"]] = f
        out += ["", "### The day's safe single (highest chance, odds 1.05 or more)", "",
                "| Rule | Days | Won | Priced | Gap (points) |", "|---|---|---|---|---|",
                line("safe single", list(days.values()), "prop"), ""]
    out += spread_report(rows)
    return "\n".join(out) + "\n"


def with_spread(rows, sd):
    """College favourites that have a point spread, with "blend" (average of proportional and
    power) and "mix" (that averaged with the spread-implied chance Phi(spread / sd))."""
    out = []
    for row in rows:
        f = favourite(row)
        if not f or row["league"] != "mens-college-basketball":
            continue
        try:
            spread = float(row.get("spread"))
        except (TypeError, ValueError):
            continue
        by = -spread if f["home"] or american(row["home_ml"]) < american(row["away_ml"]) else spread
        if not 0 < by <= 60:  # the line must favour the same team as the prices
            continue
        blend = (f["prop"] + f["power"]) / 2
        out.append(dict(f, blend=blend, mix=(blend + NormalDist().cdf(by / sd)) / 2))
    return out


def spread_report(rows, sd=11.0):
    """Does averaging in the point spread's chance pick the safe single better?"""
    favs = with_spread(rows, sd)
    if not favs:
        return []
    out = ["## Point spread: does it add to the win price? (college)", "",
           f"Spread-implied chance Phi(spread / {sd:g}), averaged with the blended price chance. "
           "The day's safe single (70%+, odds 1.05 or more) chosen on each.", "",
           "| Season | Days | Won, price only | Won, with spread | Only spread won | Only price won |",
           "|---|---|---|---|---|---|"]
    for season in sorted({f["season"] for f in favs}):
        days = {}
        for f in favs:
            if f["season"] == season and f["odds"] >= 1.05 and f["blend"] >= 0.70:
                days.setdefault(f["date"], []).append(f)
        pairs = [(max(v, key=lambda f: f["blend"]), max(v, key=lambda f: f["mix"]))
                 for v in days.values()]
        out.append(f"| {season} | {len(pairs)} | {sum(a['won'] for a, _ in pairs)} | "
                   f"{sum(b['won'] for _, b in pairs)} | "
                   f"{sum(b['won'] and not a['won'] for a, b in pairs)} | "
                   f"{sum(a['won'] and not b['won'] for a, b in pairs)} |")
    return out + [""]


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--seasons", default="2024,2025,2026")
    p.add_argument("--limit", type=int, default=None, help="games per league and season")
    p.add_argument("--report-only", action="store_true")
    args = p.parse_args(argv)
    path = OUT / "basketball_favourites.csv.gz"
    if args.report_only:
        with gzip.open(path, "rt") as fh:
            rows = list(csv.DictReader(fh))
    else:
        rows = collect([int(s) for s in args.seasons.split(",")], limit=args.limit)
        for message in FAILED[:5]:
            print("failed:", message)
        if len(rows) < 100:
            sys.exit(f"Only {len(rows)} priced games ({len(FAILED)} failed requests); "
                     "nothing written.")
        OUT.mkdir(parents=True, exist_ok=True)
        with gzip.open(path, "wt", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    text = report(rows)
    (OUT / "basketball_favourites.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
