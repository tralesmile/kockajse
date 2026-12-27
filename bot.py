#!/usr/bin/env python3
"""Daily betting ticket bot.

Every morning (Skopje time) it:
  1. settles open tickets from the scores feed and updates the bankroll,
  2. builds one new combined ticket from that day's odds,
  3. emails the result of yesterday and the ticket for today,
  4. saves everything to data/state.json and data/ledger.csv.

Only the Python standard library is used.
"""
import csv
import random
import re
import html as html_lib
import itertools
import math
import json
import os
import smtplib
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from pathlib import Path
from statistics import NormalDist
from zoneinfo import ZoneInfo

import espn
import momentum

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / "config.json").read_text())
STATE_PATH = ROOT / "data" / "state.json"
LEDGER_PATH = ROOT / "data" / "ledger.csv"
PICKS_PATH = ROOT / "data" / "picks.csv"
CLOSING_PATH = ROOT / "data" / "closing.csv"
CLOSING_BUDGET_PATH = ROOT / "data" / "closing_budget.json"
ACTIONS_USAGE_PATH = ROOT / "data" / "actions_usage.json"
ODDS_USAGE_PATH = ROOT / "data" / "odds_credits.json"
SWEEP_PLAN_PATH = ROOT / "data" / "sweep_plan.json"
CLOSING_FIELDS = ["date", "event_id", "sport_key", "match", "market", "sel", "point", "pick",
                  "start", "on_ticket", "captured", "minutes_before", "open_odds",
                  "open_consensus", "open_sharp", "close_odds", "close_consensus",
                  "close_sharp", "close_book", "clv", "move", "source", "close_power",
                  "close_prop"]
LESSONS_PATH = ROOT / "prompts" / "lessons.md"
LEDGER_FIELDS = ["ticket_no", "date", "picks", "total_odds", "stake", "result", "payout", "tax",
                 "net_profit", "bankroll_after", "mode"]
PICK_FIELDS = ["date", "ticket_no", "mode", "event_id", "sport_key", "sport", "league", "match",
               "start", "market", "sel", "point", "pick", "odds", "market_chance", "verdict",
               "ai_chance", "on_ticket", "result", "score", "consensus_chance", "sharp_chance",
               "sharp_book", "edge", "best_odds", "best_book", "best_edge"]
# Bookmakers whose prices are the most accurate (low margin, sharp customers allowed), best
# first. Their margin-free price is used as the fair chance when they carry the bet.
SHARP_BOOKS = ["pinnacle", "betfair_ex_eu", "matchbook"]
# Exchanges charge commission on winnings, so their prices are not counted as "best price".
EXCHANGES = {"betfair_ex_eu", "matchbook"}
# "Lead" books (26 Nov review): on 160 matches in our own odds archive, Pinnacle's power chance
# moved by the close about 0.84 (se 0.30) of the way from its morning value to the average of these
# three. The books were picked after looking at 22 of them, so the shadows "lead_ticket" and the
# audit's out-of-sample row test it on later matches. lead_prob = Pinnacle + LEAD_WEIGHT x gap;
# a gap above LEAD_MAX_GAP is treated as a stale price and ignored.
LEAD_BOOKS = ("betonlineag", "betfair_ex_eu", "matchbook")
LEAD_WEIGHT = 0.7
LEAD_MAX_GAP = 0.05
API = "https://api.the-odds-api.com/v4"
TZ = ZoneInfo(CONFIG["timezone"])
SPORT_NAMES = {"soccer": "Football", "basketball": "Basketball",
               "tennis": "Tennis", "handball": "Handball"}

credits_left = None  # filled from the API response headers
key_index = 0  # which Odds API key is in use
AI_LOG = []  # what happened in each Gemini call, kept for previews
SCOUTED = []  # event ids the AI scout chose today, safest first
FIXTURES = []  # every fixture listed this run (free /events lists), for the kick-off sweep
SCOUT_NOTE = ""
SCOUT_EXTRA = ""  # matches the scout found outside the feed, as HTML
RESEARCH = {}  # today's research notes and raw AI decision, saved for the review task
LAST_SHORT = None  # (shortlist, chosen ids) from the latest AI decision
SCORES = {}  # final scores fetched during this run, by event id
SHADOW_TODAY = []  # today's shadow tickets, (strategy, legs)
RAW_EVENTS = []  # every event with odds fetched this run (wide value scan, odds archive)
MOMENTUM = {}  # (event id, team) -> momentum signal, filled once a run
MOMENTUM_REPORT = {}  # how many fixtures got a signal and which names did not match
MODELS_OUT = set()  # (key number, model) pairs that stopped working during this run


# ---------------------------------------------------------------- API ----
def odds_keys():
    """All configured Odds API keys, in the order they should be tried."""
    names = ["ODDS_API_KEY"] + [f"ODDS_API_KEY_{n}" for n in range(2, 10)]
    keys = [os.environ.get(name, "").strip() for name in names]
    return [k for k in dict.fromkeys(keys) if k]


def api_get(path, **params):
    """GET a JSON document from The Odds API.

    Tries each configured key in turn: when one is refused or out of requests, the bot
    moves to the next and stays on it for the rest of the run.
    """
    global credits_left, key_index
    keys = odds_keys()
    if not keys:
        raise SystemExit("No Odds API key is set.")
    attempt = 0
    while key_index < len(keys):
        params["apiKey"] = keys[key_index]
        url = f"{API}{path}?{urllib.parse.urlencode(params)}"
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                remaining = resp.headers.get("x-requests-remaining")
                if remaining is not None:
                    credits_left = int(float(remaining))
                return json.loads(resp.read().decode())
        except urllib.error.HTTPError as err:
            detail = err.read().decode()[:300]
            out_of_credits = "OUT_OF_USAGE_CREDITS" in detail or "quota" in detail.lower()
            if err.code == 429 and not out_of_credits and attempt < 3:
                attempt += 1
                time.sleep(2 + 2 * attempt)  # short-term rate limit: wait and retry
                continue
            if err.code in (401, 403, 429):
                print(f"Odds API key {key_index + 1} of {len(keys)} is unavailable "
                      f"({err.code}); trying the next one.")
                key_index += 1
                attempt = 0
                continue
            if err.code in (404, 422):
                return []
            raise
        except urllib.error.URLError:
            attempt += 1
            if attempt > 3:
                raise
            time.sleep(3)
    raise SystemExit("Every Odds API key was refused or is out of requests.")


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_time(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def sport_of(key):
    return key.split("_", 1)[0]


# ------------------------------------------------------------- picking ----
def all_fixtures(start, end):
    """Every match in the window across all covered leagues (free endpoints only)."""
    sports = api_get("/sports")
    active = [s["key"] for s in sports
              if s.get("active") and not s.get("has_outrights")
              and s["key"].startswith(tuple(CONFIG["sport_prefixes"]))
              and not any(word in s["key"] for word in CONFIG["skip_keys_containing"])]
    priority = [k for k in CONFIG["priority_keys"] if k in active]
    fixtures = []
    for key in priority + sorted(k for k in active if k not in priority):
        fixtures.extend(api_get(f"/sports/{key}/events",
                                commenceTimeFrom=iso(start), commenceTimeTo=iso(end)))
        time.sleep(0.15)
    return fixtures


def league_yield(folder=None, cfg=None):
    """How often a match of each league offers a fairly priced favourite, from the price
    archive (data/odds). Returns ({sport_key: share}, overall share).

    A ticket at a fixed total price wins most often when each leg's chance x price is near 1,
    so a "good leg" is a match winner the ticket may use with chance x price of at least the
    threshold (0.97). On 8 Dec 2026 leagues differed a lot (women's football 0%, Champions
    League 63% of favourites) and the difference persisted: shares from the first half of
    the archive correlated 0.70 with the second half. Rarely seen leagues are pulled towards
    the overall share, so a new league still gets priced."""
    import gzip
    cfg = CONFIG.get("league_yield", {}) if cfg is None else cfg
    folder = folder or STATE_PATH.parent / "odds"
    seen = {}
    for path in sorted(Path(folder).glob("*.json.gz"))[-cfg.get("days", 60):]:
        with gzip.open(path, "rt") as fh:
            events = json.load(fh)["events"]
        for e in events:
            seen[e["id"]] = e  # a match listed on two days counts once
    counts = {}
    for e in seen.values():
        event = {"id": e["id"], "sport_key": e["sport_key"], "home_team": e["home"],
                 "away_team": e["away"], "commence_time": e["start"],
                 "bookmakers": [{"key": book, "markets": [
                     {"key": "h2h", "outcomes": [{"name": n, "point": pt, "price": price}
                                                 for n, pt, price in markets["h2h"]]}]}
                     for book, markets in e["books"].items() if "h2h" in markets]}
        good = any(c["market"] == "h2h"
                   and c["power_prob"] * c["odds"] >= cfg.get("threshold", 0.97)
                   for c in candidates_from_event(event))
        n = counts.setdefault(e["sport_key"], [0, 0])
        n[0] += 1
        n[1] += good
    total = sum(n for n, _ in counts.values())
    if not total:
        return {}, 0.0
    overall = sum(g for _, g in counts.values()) / total
    shrink = cfg.get("shrink", 20)
    return ({k: (g + shrink * overall) / (n + shrink) for k, (n, g) in counts.items()},
            overall)


def default_keys(fixtures, yields=None):
    """Leagues to price when the AI scout names none (every day since 2 Dec 2026).

    The odds budget buys a fixed number of leagues, so they are ranked by the number of
    fairly priced favourites to expect today: matches listed x the league's share from
    league_yield(). The best league of every sport comes first, so each sport gets a turn.
    Until 8 Dec the order was the priority list and then the alphabet, which priced two
    Australian matches before a full programme elsewhere. Without a price archive (or
    without "league_yield" in the config) the old order is used."""
    by_sport = {}
    count = {}
    for event in fixtures:
        keys = by_sport.setdefault(sport_of(event["sport_key"]), [])
        count[event["sport_key"]] = count.get(event["sport_key"], 0) + 1
        if event["sport_key"] not in keys:
            keys.append(event["sport_key"])
    limit = CONFIG["max_odds_requests_per_day"]
    if yields is None and CONFIG.get("league_yield"):
        try:
            yields = league_yield()
        except Exception as exc:  # noqa: BLE001 - ranking must never stop the daily run
            print(f"League ranking unavailable: {exc}")
    sports = [s for s in ("soccer", "basketball", "tennis", "handball") if s in by_sport]
    if yields and yields[0]:
        share, overall = yields
        order = [k for s in sports for k in by_sport[s]]  # priority list first (ties)
        ranked = sorted(order, key=lambda k: -count[k] * share.get(k, overall))
        firsts = [next(k for k in ranked if sport_of(k) == s) for s in sports]
        return list(dict.fromkeys(firsts + ranked))[:limit]
    result = []
    queues = [by_sport[s] for s in sports]
    while any(queues):
        for queue in queues:
            if queue:
                result.append(queue.pop(0))
    return result[:limit]


def ai_scout(fixtures, today):
    """Ask Gemini to go through the whole day's fixtures and name the safest matches.

    Returns the chosen event ids, safest first. The AI can only point at fixtures from the
    feed; anything else in its answer is ignored.
    """
    global SCOUT_NOTE, SCOUT_EXTRA
    fixtures = sorted(fixtures, key=lambda e: (e["sport_key"], e["commence_time"]))[:400]
    if not fixtures or not gemini_keys():
        return []
    listing = "\n".join(
        f"F{i}: {SPORT_NAMES.get(sport_of(e['sport_key']), '')}, "
        f"{e.get('sport_title', e['sport_key'])}: {e['home_team']} (home) v {e['away_team']} "
        f"(away), {local_time(e['commence_time'])}"
        for i, e in enumerate(fixtures, 1))
    text = gemini((ROOT / "prompts" / "scout.txt").read_text().format(
        today=f"{today:%A %d %B %Y, %H:%M}", fixtures=listing, lessons=lessons(),
        max_leagues=CONFIG["max_odds_requests_per_day"]), search=True)
    tail = text.rsplit("PICKS:", 1)[-1] if "PICKS:" in text else ""
    extras = [html_lib.escape(line.strip()[1:].strip(" |"))
              for line in text.splitlines() if re.match(r"\s*X\s*\|", line)][:5]
    SCOUT_EXTRA = ("<h3>Other matches the AI found</h3><p style='font-size:14px'>"
                   + "<br>".join(extras) + "</p><p><small>These are not in the odds feed, so "
                   "they are not on the ticket and not tracked. Nothing here was verified: "
                   "check the match and the odds at your bookmaker yourself.</small></p>"
                   ) if extras else ""
    ids, keys = [], []
    for number in re.findall(r"F\s*(\d+)", tail):
        index = int(number)
        if not 1 <= index <= len(fixtures):
            continue
        event = fixtures[index - 1]
        if event["sport_key"] not in keys:
            if len(keys) >= CONFIG["max_odds_requests_per_day"]:
                continue
            keys.append(event["sport_key"])
        if event["id"] not in ids:
            ids.append(event["id"])
    SCOUT_NOTE = (f"The AI went through {len(fixtures)} matches on offer today and chose "
                  f"{len(ids)} as the safest candidates." if ids else
                  f"The AI scout named no matches out of {len(fixtures)}; "
                  "the most likely favourites were researched instead.")
    return ids


def power_devig(prices):
    """Margin-free chances by the power method: p_i = (1/o_i)^k with k chosen so they sum to 1.

    Proportional normalisation (dividing by the overround) spreads the margin evenly, but
    bookmakers put more of it on longshots (the favourite-longshot bias), so it understates
    favourites. On 80,832 Pinnacle closing 1X2 prices (football-data.co.uk, 2012-2026) the
    power method is calibrated (logistic refit slope 1.01 vs 1.05 for proportional) and has
    lower log loss; Goto, Takeishi and Yairi (arXiv 2604.17194, 90,014 matches) also find
    power at or near the best of five methods and proportional the worst for every book.
    """
    q = [1 / o for o in prices]
    if sum(q) <= 1:
        total = sum(q)
        return [x / total for x in q]  # no margin (or a negative one): nothing to tilt
    lo, hi = 1.0, 4.0
    for _ in range(60):
        k = (lo + hi) / 2
        if sum(x ** k for x in q) > 1:
            lo = k
        else:
            hi = k
    k = (lo + hi) / 2
    out = [x ** k for x in q]
    total = sum(out)
    return [x / total for x in out]


def h2h_standard(event):
    """What the match-winner market of this event normally offers, and its draw chance.

    Returns (outcome names quoted by most bookmakers, (proportional, power) draw chance
    among them or None). On 1 Dec every handball match had Pinnacle quoting two outcomes
    and all other books three. Pinnacle voids a two-way bet on a draw (General Rule 8), so
    its 76% for a handball favourite meant about 70% to win, and the soft books' 1X2 prices
    looked like value. A tie in the count goes to the set with more outcomes."""
    quotes = []
    for book in event.get("bookmakers", []):
        for market in book.get("markets", []):
            outs = [o for o in market.get("outcomes", []) if o.get("price", 0) > 1]
            if market.get("key") == "h2h" and len(outs) >= 2:
                quotes.append(outs)
    if not quotes:
        return None, None
    counts = {}
    for outs in quotes:
        names = frozenset(o["name"] for o in outs)
        counts[names] = counts.get(names, 0) + 1
    standard = max(counts, key=lambda names: (counts[names], len(names)))
    if "Draw" not in standard:
        return set(standard), None
    props, pows = [], []
    for outs in quotes:
        if frozenset(o["name"] for o in outs) != standard:
            continue
        i = next(i for i, o in enumerate(outs) if o["name"] == "Draw")
        props.append((1 / outs[i]["price"]) / sum(1 / o["price"] for o in outs))
        pows.append(power_devig([o["price"] for o in outs])[i])
    return set(standard), (sum(props) / len(props), sum(pows) / len(pows))


def candidates_from_event(event, strict=True, max_odds=None, min_odds=None):
    """Turn one event into candidate bets with a fair chance for each.

    Covers match winner, double chance (derived from the win/draw/win prices), totals and,
    for basketball, handicaps. For each bookmaker the margin is removed by normalising the
    implied probabilities; the result is averaged across bookmakers ("consensus").
    When a sharp bookmaker (see SHARP_BOOKS) prices the bet, its margin-free chance is used
    as "prob" instead, because sharp prices predict results better than the soft average.
    "edge" is how much the average price pays above that fair chance (prob x odds - 1).
    With strict=False the bookmaker-count and odds-range filters are skipped (used to read
    closing prices, where only matching an earlier bet matters). max_odds replaces the
    max_leg_odds cap (the wide value scan looks at longer prices than the ticket uses);
    min_odds replaces min_leg_odds (the tax-proof scan also looks at heavy favourites).
    "power_prob"/"sharp_power" are the same chances de-margined by the power method.
    "top_odds" is the best price allowing outliers up to 25% above the average, as the
    Kaunitz rule bets exactly on such outliers.
    """
    sport = sport_of(event["sport_key"])
    home, away = event["home_team"], event["away_team"]
    unit = "goals" if sport in ("soccer", "handball") else "points"
    groups = {}

    def add(market, sel, point, prob, price, ppow):
        g = groups.setdefault((market, sel, point),
                              {"probs": [], "pows": [], "prices": [], "sharp": {},
                               "sharp_pow": {}, "lead": [], "offers": []})
        if bkey in LEAD_BOOKS:
            g["lead"].append(ppow)
        if bkey in SHARP_BOOKS:
            g["sharp"][bkey] = prob
            g["sharp_pow"][bkey] = ppow
        g["probs"].append(prob)
        g["pows"].append(ppow)
        g["prices"].append(price)
        if bkey not in EXCHANGES:
            g["offers"].append((price, bkey))

    def add_draw_void(market_sel, prob, ppow):
        """A two-way price of a three-way match: only its sharp and lead-book chances are
        used (never its price, which is for a different bet)."""
        g = groups.setdefault(market_sel, {"probs": [], "pows": [], "prices": [], "sharp": {},
                                           "sharp_pow": {}, "lead": [], "offers": []})
        if bkey in LEAD_BOOKS:
            g["lead"].append(ppow)
        if bkey in SHARP_BOOKS:
            g["sharp"][bkey] = prob
            g["sharp_pow"][bkey] = ppow

    standard, draw = h2h_standard(event)

    for book in event.get("bookmakers", []):
        bkey = book.get("key", "")
        for market in book.get("markets", []):
            outs = [o for o in market.get("outcomes", []) if o.get("price", 0) > 1]
            if len(outs) < 2:
                continue
            total = sum(1 / o["price"] for o in outs)
            fair = {o["name"]: (1 / o["price"]) / total for o in outs}
            price = {o["name"]: o["price"] for o in outs}
            pw = dict(zip([o["name"] for o in outs], power_devig([o["price"] for o in outs])))
            if market["key"] == "h2h":
                if standard and set(fair) != standard:
                    # No draw price where the draw is normally priced: the stake comes back
                    # on a draw, so its chances are "win if there is no draw". Times the
                    # chance of no draw they are the chance to win. Any other set of
                    # outcomes is a different bet and is left out.
                    if draw and set(fair) == standard - {"Draw"}:
                        for name in fair:
                            add_draw_void(("h2h", name, None), fair[name] * (1 - draw[0]),
                                          pw[name] * (1 - draw[1]))
                    continue
                for name in fair:
                    add("h2h", name, None, fair[name], price[name], pw[name])
                if len(outs) == 3 and {home, away, "Draw"} <= set(fair):
                    # Double chance is not in the feed, so its price is worked out from the
                    # three match prices and cut by 3% to stay on the cautious side.
                    for sel, (x, y) in {"1X": (home, "Draw"), "X2": (away, "Draw"),
                                        "12": (home, away)}.items():
                        add("dc", sel, None, fair[x] + fair[y],
                            0.97 / (1 / price[x] + 1 / price[y]), pw[x] + pw[y])
            elif market["key"] == "totals" and len(outs) == 2 and sport != "tennis":
                point = outs[0].get("point")
                if point is None or point != outs[1].get("point"):
                    continue
                if sport == "soccer" and point % 1 != 0.5:
                    continue  # quarter and whole lines are not offered by local bookmakers
                for o in outs:
                    add("totals", o["name"], point, fair[o["name"]], o["price"], pw[o["name"]])
            elif market["key"] == "spreads" and len(outs) == 2 and sport == "basketball":
                for o in outs:
                    if o.get("point") is not None:
                        add("spreads", o["name"], o["point"], fair[o["name"]], o["price"],
                            pw[o["name"]])

    labels = {"1X": f"{home} or draw (double chance)", "X2": f"{away} or draw (double chance)",
              "12": "No draw: either team wins (double chance)"}
    out = []
    for (market, sel, point), g in groups.items():
        needed = CONFIG["min_bookmakers"] if market in ("h2h", "dc") else CONFIG["min_bookmakers_lines"]
        if strict and len(g["probs"]) < needed:
            continue
        odds = round(sum(g["prices"]) / len(g["prices"]), 2)
        cap = max_odds if max_odds is not None else CONFIG["max_leg_odds"]
        floor = min_odds if min_odds is not None else CONFIG["min_leg_odds"]
        if strict and not floor <= odds <= cap:
            continue
        consensus = sum(g["probs"]) / len(g["probs"])
        sharp_book = next((b for b in SHARP_BOOKS if b in g["sharp"]), "")
        sharp = g["sharp"][sharp_book] if sharp_book else None
        if sharp is not None and abs(sharp - consensus) > 0.10:
            sharp, sharp_book = None, ""  # far from every other book: likely a stale price
        prob = sharp if sharp is not None else consensus
        sharp_power = g["sharp_pow"][sharp_book] if sharp_book else None
        power_prob = (sharp_power if sharp_power is not None
                      else sum(g["pows"]) / len(g["pows"]))
        # Match winner only: the evidence is on h2h, and line markets differ in points.
        lead_gap = None
        if market == "h2h" and sharp_book == "pinnacle" and g["lead"]:
            gap = sum(g["lead"]) / len(g["lead"]) - sharp_power
            if abs(gap) <= LEAD_MAX_GAP:
                lead_gap = gap
        lead_prob = power_prob if lead_gap is None else power_prob + LEAD_WEIGHT * lead_gap
        best_odds, best_book = best_offer(g["offers"], odds) if market != "dc" else (None, "")
        top_odds, top_book = (best_offer(g["offers"], odds, 1.25) if market != "dc"
                              else (None, ""))
        if market == "h2h":
            pick = "Draw" if sel == "Draw" else f"{sel} to win"
        elif market == "dc":
            pick = labels[sel]
        elif market == "totals":
            pick = f"{sel} {point:g} {unit}"
        else:
            pick = f"{sel} {point:+g} (handicap)"
        out.append({
            "event_id": event["id"],
            "sport_key": event["sport_key"],
            "sport": SPORT_NAMES.get(sport, event["sport_key"]),
            "league": event.get("sport_title", event["sport_key"]),
            "home": home,
            "away": away,
            "start": event["commence_time"],
            "market": market,
            "sel": sel,
            "point": point,
            "pick": pick,
            "odds": odds,
            "prob": prob,
            "consensus": consensus,
            "sharp": sharp,
            "sharp_book": sharp_book,
            "edge": round(prob * odds - 1, 4),
            "best_odds": best_odds,
            "best_book": best_book,
            # Value at the best bookmaker price, only when a sharp price says what is fair.
            "best_edge": (round(sharp * best_odds - 1, 4)
                          if sharp is not None and best_odds else None),
            "top_odds": top_odds,
            "top_book": top_book,
            "power_prob": power_prob,
            "sharp_power": sharp_power,
            "lead_gap": lead_gap,
            "lead_prob": lead_prob,
            "mean_odds": sum(g["prices"]) / len(g["prices"]),
            "books": len(g["probs"]),
            "result": "pending",
        })
    add_spread_chances(out, groups, event["sport_key"])
    return out


def add_spread_chances(cands, groups, sport_key):
    """Give each match-winner bet of a config calibration.spread_leagues game "spread_prob": the
    win chance its point spread implies.

    The spread is basketball's deepest market; a short favourite's win price is a thin,
    high-margin one. From the line and its margin-free cover chance the expected winning
    margin is mu = -point + sd x z(cover chance), and the win chance Phi(mu / sd) (sd 11
    points, the spread of college margins around the line). The sharp bookmaker's line is
    used when it has one, else a line with min_bookmakers_lines quotes; of several lines the
    one nearest a 50:50 cover chance is the main one. See calibrated_prob for the evidence."""
    cfg = CONFIG.get("calibration") or {}
    if sport_key not in cfg.get("spread_leagues", []):
        return
    sd = cfg.get("spread_sd", 11.0)
    normal = NormalDist()
    lines = {}
    for (market, sel, point), g in groups.items():
        if market != "spreads" or point is None:
            continue
        book = next((b for b in SHARP_BOOKS if b in g["sharp"]), None)
        if book:
            cover = g["sharp"][book]
        elif len(g["probs"]) >= CONFIG["min_bookmakers_lines"]:
            cover = sum(g["probs"]) / len(g["probs"])
        else:
            continue
        rank = (book is None, abs(cover - 0.5))
        if 0 < cover < 1 and (sel not in lines or rank < lines[sel][0]):
            lines[sel] = (rank, normal.cdf((-point + sd * normal.inv_cdf(cover)) / sd))
    for c in cands:
        if c["market"] == "h2h" and c["sel"] in lines:
            c["spread_prob"] = lines[c["sel"]][1]


def best_offer(offers, average, cap=1.10):
    """Highest price any (non-exchange) bookmaker offers, ignoring outliers.

    A price more than 10% above the average is usually a stale line or a palpable error that
    the bookmaker would void, so the best price is taken from the rest (as value-betting
    practitioners advise). Returns (odds, bookmaker key) or (None, "").
    """
    usable = [(p, b) for p, b in offers if p <= average * cap]
    if not usable:
        return None, ""
    price, book = max(usable)
    return round(price, 2), book


def build_ticket(cands):
    """Most likely combination whose total odds are inside the allowed range."""
    ranked = sorted(cands, key=lambda c: c["prob"], reverse=True)
    # Very short prices alone cannot reach the target, so keep some longer ones in the pool.
    longer = [c for c in ranked if c["odds"] >= 1.45]
    pool = ranked[:25] + [c for c in longer[:25] if c not in ranked[:25]]
    best, best_prob = None, 0
    for size in range(1, CONFIG["max_legs"] + 1):
        for combo in itertools.combinations(pool, size):
            if len({c["event_id"] for c in combo}) < size:
                continue
            odds = 1.0
            prob = 1.0
            for c in combo:
                odds *= c["odds"]
                prob *= c["prob"]
            if CONFIG["min_total_odds"] <= odds <= CONFIG["max_total_odds"] and prob > best_prob:
                best, best_prob = combo, prob
    if not best:
        return None
    legs = sorted((dict(c) for c in best), key=lambda c: c["start"])
    total = 1.0
    for leg in legs:
        total *= leg["odds"]
    return {"legs": legs, "total_odds": round(total, 2), "win_prob": round(best_prob, 4)}


def taxed_return(prob, total_odds, tax=None):
    """Expected profit per unit of a ticket after the tax on net winnings:
    chance x (1 + (1 - tax) x (total odds - 1)) - 1."""
    tax = CONFIG["tax_rate"] if tax is None else tax
    return prob * (1 + (1 - tax) * (total_odds - 1)) - 1


def breakeven_prices(legs, win_prob, tax=None):
    """Limit prices for a ticket ("limit orders" from trading). Returns the total odds at
    which the ticket breaks even after the tax on net winnings, and for each leg the lowest
    price that alone would make the ticket break even with the other legs unchanged
    (None when no price can, i.e. win_prob <= 0). The chance is held fixed, so this is the
    price check for another bookmaker: a leg priced below it makes the ticket worse."""
    tax = CONFIG["tax_rate"] if tax is None else tax
    if not legs or not win_prob or win_prob <= 0:
        return None
    need_total = 1 + (1 / win_prob - 1) / (1 - tax)
    total = 1.0
    for leg in legs:
        total *= leg["odds"]
    per_leg = [round(need_total * leg["odds"] / total, 2) for leg in legs]
    return {"total": round(need_total, 2), "per_leg": per_leg}


def build_taxed_ticket(cands, prob_key="power_prob", odds_key="odds"):
    """Allowed ticket with the best expected return after the 15% tax.

    The most likely ticket is not the one that loses least: the tax grows with the total
    odds and every leg carries its own margin, so the rule should maximise
    chance x payout after tax, not chance alone. Chances are power-method fair chances
    (calibrated on 80,000 Pinnacle closing prices). Backtest 2019-2026 (1,534 match days):
    expected return -12.3% vs -14.5% for the most likely ticket at closing prices and
    -13.3% vs -15.3% at opening prices (realised -11.1% vs -14.2% and -12.9% vs -19.7%).
    odds_key="best_odds" prices every leg at the best listed bookmaker.
    """
    pool = []
    for c in cands:
        prob = c.get(prob_key) or c.get("prob")
        odds = c.get(odds_key) or (c["odds"] if odds_key != "odds" else None)
        if prob and odds and CONFIG["min_leg_odds"] <= odds <= CONFIG["max_leg_odds"]:
            pool.append(dict(c, odds=odds, _p=prob))
    pool = sorted(pool, key=lambda c: c["_p"] * c["odds"], reverse=True)[:30]
    best, best_value = None, None
    for size in range(1, CONFIG["max_legs"] + 1):
        for combo in itertools.combinations(pool, size):
            if len({c["event_id"] for c in combo}) < size:
                continue
            odds = math.prod(c["odds"] for c in combo)
            if not CONFIG["min_total_odds"] <= round(odds, 2) <= CONFIG["max_total_odds"]:
                continue
            value = taxed_return(math.prod(c["_p"] for c in combo), odds)
            if best_value is None or value > best_value:
                best, best_value = combo, value
    if not best:
        return None
    legs = sorted(({k: v for k, v in c.items() if k != "_p"} for c in best),
                  key=lambda c: c["start"])
    total = math.prod(l["odds"] for l in legs)
    return {"legs": legs, "total_odds": round(total, 2),
            "win_prob": round(math.prod(l["prob"] for l in legs), 4),
            "expected_return": round(best_value, 4)}


def pick_ticket(now):
    start = now + timedelta(minutes=CONFIG["min_minutes_before_start"])
    local = now.astimezone(TZ)
    hours = CONFIG["last_start_hour_local"]
    end = (local.replace(hour=0, minute=0, second=0, microsecond=0)
           + timedelta(days=1, hours=hours))
    fixtures = all_fixtures(start, end)
    FIXTURES[:] = fixtures
    SCOUTED[:] = ai_scout(fixtures, local)
    wanted = [e["sport_key"] for e in fixtures if e["id"] in SCOUTED]
    # Leagues the scout chose first, then others until the daily request budget is used.
    keys = list(dict.fromkeys(wanted + default_keys(fixtures)))
    keys = keys[:CONFIG["max_odds_requests_per_day"]]
    cands = []
    for key in keys:
        markets = CONFIG["markets"].get(sport_of(key), "h2h")
        events = api_get(f"/sports/{key}/odds", regions=CONFIG["region"], markets=markets,
                         oddsFormat="decimal", commenceTimeFrom=iso(start),
                         commenceTimeTo=iso(end))
        for event in events:
            RAW_EVENTS.append(event)
            cands.extend(candidates_from_event(event))
    return cands


# ------------------------------------------------------------ settling ----
def stake_for(bankroll):
    """Stake for the next ticket: a share of the available bankroll.

    Rounded to the nearest 10 MKD, never below the minimum stake and never more than
    what is available. Returns 0 when the bankroll is below the minimum.
    """
    if bankroll < CONFIG["min_stake"]:
        return 0
    stake = round(bankroll * CONFIG["stake_percent"] / 100 / 10) * 10
    return min(max(stake, CONFIG["min_stake"]), int(bankroll))


def tax_and_payout(stake, odds):
    """Macedonian rule: 15% of (payout - stake), withheld by the bookmaker."""
    gross = round(stake * odds, 2)
    tax = round(max(gross - stake, 0) * CONFIG["tax_rate"], 2)
    return gross, tax, round(gross - tax, 2)


def leg_result(leg, score):
    if not score or not score.get("completed") or not score.get("scores"):
        return "pending"
    try:
        points = {s["name"]: float(s["score"]) for s in score["scores"]}
        home, away = points[score["home_team"]], points[score["away_team"]]
    except (KeyError, TypeError, ValueError):
        return "pending"
    leg["score"] = f"{home:g}:{away:g}"
    market = leg.get("market", "h2h")
    sel = leg.get("sel") or leg["pick"]
    outcome = "1" if home > away else "2" if away > home else "X"
    if market == "dc":
        return "won" if outcome in sel else "lost"
    if market == "totals":
        diff = home + away - leg["point"]
        if diff == 0:
            return "void"
        return "won" if (diff > 0) == (sel == "Over") else "lost"
    if market == "spreads":
        margin = (home - away if sel == score["home_team"] else away - home) + leg["point"]
        return "void" if margin == 0 else "won" if margin > 0 else "lost"
    winner = {"1": score["home_team"], "2": score["away_team"], "X": "Draw"}[outcome]
    return "won" if sel == winner else "lost"


SCORES_DAYS = 3  # the scores feed's daysFrom limit


def score_keys(items, now=None):
    """Leagues worth a scores call: those with a pending bet that has started and is still
    inside the feed's 3-day window. Each call costs 2 credits; a bet older than the window
    can never be in the answer (the Gemini fallback handles it), and one that has not
    started cannot have a final score yet."""
    now = now or datetime.now(timezone.utc)
    oldest = now - timedelta(days=SCORES_DAYS)
    keys = set()
    for item in items:
        if item.get("result") != "pending":
            continue
        try:
            start = parse_time(item["start"])
        except (KeyError, TypeError, ValueError):
            keys.add(item.get("sport_key"))  # unknown start: keep the old behaviour
            continue
        if oldest <= start <= now:
            keys.add(item["sport_key"])
    keys.discard(None)
    return keys


def fetch_scores(keys):
    """Final scores of the last 3 days for these leagues, each league fetched once a run."""
    for key in sorted(set(keys) - FETCHED_KEYS):
        FETCHED_KEYS.add(key)
        for item in api_get(f"/sports/{key}/scores", daysFrom=3):
            item = regulation_time(key, item)
            if item:
                SCORES[item["id"]] = item
    return SCORES


def regulation_time(key, item, now=None):
    """The scores feed's entry as a bookmaker settles it: after 90 minutes for football.

    The Odds API reports the score after extra time (Tarancón v Levante on 12 Nov: 1:2 in the
    feed, 1:1 after 90 minutes), so a favourite winning in extra time counted as a won bet.
    For football ESPN's 90-minute score replaces the feed's. In a cup or knockout that ESPN
    cannot confirm, the bet waits (None) for cup_wait_hours after kick-off, then the feed's
    score is used so that nothing is voided for want of a second source."""
    if not (CONFIG.get("espn_scores") and key.startswith("soccer_") and item.get("completed")
            and item.get("scores")):
        return item
    home, away, start = item.get("home_team"), item.get("away_team"), item.get("commence_time")
    if not (home and away and start):
        return item
    try:
        found = espn.find_scores({item["id"]: (key, home, away, start)}).get(item["id"])
    except Exception as exc:  # noqa: BLE001 - an optional source must never stop the run
        print(f"ESPN 90-minute check failed: {exc}")
        found = None
    if found:
        hs, as_ = found[0], found[1]
        try:
            fed = {s["name"]: float(s["score"]) for s in item["scores"]}
            same = (fed[home], fed[away]) == (hs, as_)
        except (KeyError, TypeError, ValueError):
            same = False
        if same:
            return item
        print(f"90-minute score used for {home} v {away}: {hs:g}:{as_:g}.")
        return final_entry(item["id"], home, away, hs, as_, "espn")
    age = (now or datetime.now(timezone.utc)) - parse_time(start)
    if espn.extra_time_possible(key) and age < timedelta(hours=CONFIG.get("cup_wait_hours", 30)):
        return None
    return item


FETCHED_KEYS = set()
FALLBACK_PATH = ROOT / "data" / "fallback_scores.csv"
FALLBACK_FIELDS = ["checked", "event_id", "sport_key", "match", "start", "home_score",
                   "away_score", "extra_time", "source_1", "source_2", "used"]


def overdue_events(state, now, hours=None):
    """Pending bets whose match started long ago but which the scores feed did not settle.

    The Odds API scores feed has missed whole competitions (Copa del Rey on 3 Nov, ATP Paris
    Masters on 2 and 4 Nov); after void_after_days such legs count as void, which turns a
    lost ticket into a smaller win. Returns {event_id: (sport_key, home, away, start)}.
    """
    hours = CONFIG.get("fallback_after_hours", 6) if hours is None else hours
    found = {}

    def consider(eid, key, home, away, start, market, max_days=7):
        done = SCORES.get(eid) or {}
        if not eid or not start or (done.get("completed") and done.get("scores")):
            return
        age = now - parse_time(start)
        # Still-pending rows are about to be voided, so even old ones are worth a check.
        if age < timedelta(hours=hours) or age.days > max_days:
            return
        # Tennis is settled from sets won, which only answers match-winner bets.
        if key.startswith("tennis_") and market != "h2h":
            return
        found.setdefault(eid, (key, home, away, start))

    for ticket in state.get("open_tickets", []):
        for leg in ticket["legs"]:
            if leg["result"] == "pending":
                # Ticket legs at any age up to 40 days: after a stop of the runs (GitHub
                # minutes ran out on 6 Nov) the feed, which keeps 3 days, cannot settle
                # them, and voiding would flatter the record.
                consider(leg["event_id"], leg["sport_key"], leg["home"], leg["away"],
                         leg["start"], leg.get("market", "h2h"), max_days=40)
    for row in read_picks() + read_shadow():
        if row["result"] == "pending" and " v " in row["match"]:
            home, away = row["match"].split(" v ", 1)
            consider(row["event_id"], row["sport_key"], home, away, row["start"], row["market"])
    return found


def _parse_fallback(text):
    """The JSON list from a fallback answer, keyed by id; {} when unreadable."""
    start, end = text.find("["), text.rfind("]")
    if start < 0 or end <= start:
        return {}
    try:
        items = json.loads(text[start:end + 1])
    except ValueError:
        return {}
    out = {}
    for item in items if isinstance(items, list) else []:
        try:
            if item.get("status") != "final":
                continue
            hs, as_ = float(item["home_score"]), float(item["away_score"])
        except (AttributeError, KeyError, TypeError, ValueError):
            continue
        if hs < 0 or as_ < 0:
            continue
        out[str(item.get("id"))] = (hs, as_, bool(item.get("extra_time")),
                                    str(item.get("source", ""))[:80])
    return out


def _plausible(key, hs, as_):
    if key.startswith("tennis_"):
        # Sets won: best of 3 (or 5), exactly one winner.
        return hs != as_ and max(hs, as_) in (2, 3) and min(hs, as_) < max(hs, as_)
    if key.startswith("soccer_"):
        return hs <= 15 and as_ <= 15
    if key.startswith("basketball_"):
        return 20 <= hs <= 200 and 20 <= as_ <= 200 and hs != as_
    return hs <= 80 and as_ <= 80


def final_entry(eid, home, away, hs, as_, source):
    """A result from a second source, shaped like the scores feed's."""
    return {"id": eid, "completed": True, "home_team": home, "away_team": away,
            "source": source,
            "scores": [{"name": home, "score": f"{hs:g}"}, {"name": away, "score": f"{as_:g}"}]}


def append_fallback_rows(rows):
    if not rows:
        return
    new = not FALLBACK_PATH.exists()
    with FALLBACK_PATH.open("a", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FALLBACK_FIELDS)
        if new:
            writer.writeheader()
        writer.writerows(rows)


def espn_fill(state, now):
    """Results for overdue bets from ESPN's free scoreboard (espn.py; checked on 14 Dec 2026
    against 237 recorded results without one disagreement). It only returns finished matches,
    so anything started a couple of hours ago is worth asking."""
    todo = overdue_events(state, now, hours=CONFIG.get("espn_after_hours", 2))
    if not todo:
        return {}
    try:
        found = espn.find_scores(todo)
    except Exception as exc:  # noqa: BLE001 - an optional source must never stop the run
        print(f"ESPN results failed: {exc}")
        return {}
    used, rows = {}, []
    for eid, (hs, as_, note) in found.items():
        key, home, away, start = todo[eid]
        if not _plausible(key, hs, as_):
            continue
        used[eid] = SCORES[eid] = final_entry(eid, home, away, hs, as_, "espn")
        rows.append({"checked": iso(now), "event_id": eid, "sport_key": key,
                     "match": f"{home} v {away}", "start": start, "home_score": f"{hs:g}",
                     "away_score": f"{as_:g}", "extra_time": "", "source_1": "espn",
                     "source_2": note, "used": "yes"})
    append_fallback_rows(rows)
    print(f"ESPN results: {len(todo)} waiting, {len(used)} settled.")
    return used


def fill_missing_scores(state, now):
    """Further results sources for matches the Odds API feed does not cover: first ESPN
    (espn_fill), then, for what is left, Gemini.

    Gemini: two separate Gemini calls with Google Search must report the same final score before a
    result is used (self-consistency against made-up answers); anything else stays pending.
    Every answer is kept in data/fallback_scores.csv for the review. Costs at most two
    search calls a day, and none on days the feed covers everything.
    """
    if not CONFIG.get("fallback_scores", True):
        return {}
    use_espn = CONFIG.get("espn_scores", False)
    if not use_espn and not gemini_keys():
        return {}
    pending_keys = score_keys([leg for t in state.get("open_tickets", []) for leg in t["legs"]]
                              + read_picks() + read_shadow(), now)
    if pending_keys:
        fetch_scores(pending_keys)
    used = espn_fill(state, now) if use_espn else {}
    todo = overdue_events(state, now)
    if not todo or not gemini_keys():
        return used
    ids = list(todo)[:CONFIG.get("fallback_max_events", 12)]
    template = (ROOT / "prompts" / "settle.txt").read_text()

    def ask(order):
        lines = "\n".join(f"{eid} | {SPORT_NAMES.get(sport_of(todo[eid][0]), todo[eid][0])} | "
                          f"{todo[eid][1]} v {todo[eid][2]} | {todo[eid][3]}" for eid in order)
        return _parse_fallback(gemini(template.format(today=f"{now:%A %d %B %Y, %H:%M}",
                                                      matches=lines), search=True))

    first = ask(ids)
    second = ask(list(reversed([i for i in ids if i in first]))) if first else {}
    answered = 0
    rows = []
    for eid in ids:
        key, home, away, start = todo[eid]
        a, b = first.get(eid), second.get(eid)
        ok = bool(a and b and a[:2] == b[:2] and _plausible(key, *a[:2]))
        if a or b:
            hs, as_ = (a or b)[:2]
            rows.append({"checked": iso(now), "event_id": eid, "sport_key": key,
                         "match": f"{home} v {away}", "start": start, "home_score": f"{hs:g}",
                         "away_score": f"{as_:g}", "extra_time": (a or b)[2],
                         "source_1": a[3] if a else "", "source_2": b[3] if b else "",
                         "used": "yes" if ok else "no"})
        if ok:
            answered += 1
            used[eid] = SCORES[eid] = final_entry(eid, home, away, a[0], a[1], "fallback")
    append_fallback_rows(rows)
    print(f"Fallback scores: {len(todo)} overdue, {len(first)} answered, {answered} used.")
    return used


def settle(state, now):
    """Check every open ticket. Returns the tickets that reached a final result."""
    finished = []
    scores = fetch_scores(score_keys([leg for t in state["open_tickets"] for leg in t["legs"]],
                                     now))

    still_open = []
    for ticket in state["open_tickets"]:
        age_days = (now - parse_time(ticket["created"])).days
        for leg in ticket["legs"]:
            if leg["result"] == "pending":
                leg["result"] = leg_result(leg, scores.get(leg["event_id"]))
            if leg["result"] == "pending" and age_days >= CONFIG["void_after_days"]:
                leg["result"] = "void"  # postponed or no result: counts as odds 1.00
        results = [leg["result"] for leg in ticket["legs"]]
        if "lost" in results:
            ticket.update(result="lost", payout=0.0, tax=0.0, net_profit=-ticket["stake"])
        elif "pending" in results:
            still_open.append(ticket)
            continue
        else:
            odds = 1.0
            for leg in ticket["legs"]:
                odds *= leg["odds"] if leg["result"] == "won" else 1.0
            ticket["settled_odds"] = round(odds, 2)
            gross, tax, net = tax_and_payout(ticket["stake"], round(odds, 2))
            ticket.update(result="void" if odds == 1.0 else "won", payout=gross, tax=tax,
                          net_profit=round(net - ticket["stake"], 2))
            if not ticket.get("paper"):
                state["bankroll"] = round(state["bankroll"] + net, 2)
        if ticket.get("paper"):
            # Paper tickets never touch the real bankroll; only their running result is kept.
            state["paper_profit"] = round(state.get("paper_profit", 0) + ticket["net_profit"], 2)
            ticket["bankroll_after"] = state["paper_profit"]
        else:
            ticket["bankroll_after"] = state["bankroll"]
        finished.append(ticket)
        append_ledger(ticket)
    state["open_tickets"] = still_open
    return finished


def ledger_rows():
    """All settled tickets. Rows written before paper mode existed count as real."""
    if not LEDGER_PATH.exists():
        return []
    with LEDGER_PATH.open() as fh:
        rows = list(csv.DictReader(fh))
    for row in rows:
        row["mode"] = row.get("mode") or "real"
    return rows


def append_ledger(ticket):
    picks = " | ".join(f"{l['home']} v {l['away']}: {l['pick']} @{l['odds']} ({l['result']})"
                       for l in ticket["legs"])
    rows = ledger_rows()
    rows.append(dict(zip(LEDGER_FIELDS, [
        ticket["no"], ticket["date"], picks, ticket["total_odds"], ticket["stake"],
        ticket["result"], ticket["payout"], ticket["tax"], ticket["net_profit"],
        ticket["bankroll_after"], "paper" if ticket.get("paper") else "real"])))
    with LEDGER_PATH.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, LEDGER_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def ledger_summary(mode="real"):
    rows = [r for r in ledger_rows() if r["mode"] == mode]
    won = sum(1 for r in rows if r["result"] == "won")
    lost = sum(1 for r in rows if r["result"] == "lost")
    return {
        "tickets": len(rows), "won": won, "lost": lost,
        "staked": sum(float(r["stake"]) for r in rows),
        "tax": sum(float(r["tax"]) for r in rows),
        "profit": sum(float(r["net_profit"]) for r in rows),
    }


# ------------------------------------------------------------- pick log ----
def read_picks():
    if not PICKS_PATH.exists():
        return []
    with PICKS_PATH.open() as fh:
        return list(csv.DictReader(fh))


def write_picks(rows):
    with PICKS_PATH.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, PICK_FIELDS, restval="")
        writer.writeheader()
        writer.writerows(rows)


def log_picks(ticket_no, mode, today, short, chosen, rules_legs=None):
    """Record every bet the AI judged today (or the rule-picked legs), for the scorecard."""
    rows = read_picks()
    items = [(c, c.get("verdict", ""), c.get("adj"), i in chosen) for i, c in short.items()]
    if rules_legs:
        items = [(leg, "RULES", None, True) for leg in rules_legs]
    for c, verdict, adj, on_ticket in items:
        rows.append({
            "date": today, "ticket_no": ticket_no if on_ticket else "", "mode": mode,
            "event_id": c["event_id"], "sport_key": c["sport_key"], "sport": c["sport"],
            "league": c["league"], "match": f"{c['home']} v {c['away']}", "start": c["start"],
            "market": c.get("market", "h2h"), "sel": c.get("sel") or c["pick"],
            "point": "" if c.get("point") is None else c["point"], "pick": c["pick"],
            "odds": c["odds"], "market_chance": round(c["prob"], 4), "verdict": verdict,
            "ai_chance": "" if adj is None else round(adj, 4),
            "on_ticket": "yes" if on_ticket else "no", "result": "pending", "score": "",
            "consensus_chance": round(c.get("consensus", c["prob"]), 4),
            "sharp_chance": "" if c.get("sharp") is None else round(c["sharp"], 4),
            "sharp_book": c.get("sharp_book", ""),
            "edge": "" if c.get("edge") is None else round(c["edge"], 4),
            "best_odds": c.get("best_odds") or "", "best_book": c.get("best_book", ""),
            "best_edge": "" if c.get("best_edge") is None else c["best_edge"]})
    write_picks(rows)


def settle_picks(now):
    """Settle logged picks from final scores, the same way ticket legs are settled."""
    rows = read_picks()
    pending = [r for r in rows if r["result"] == "pending"]
    if not pending:
        return
    scores = fetch_scores(score_keys(pending, now))
    for row in pending:
        score = scores.get(row["event_id"])
        if score:
            # home and away come from the score itself, as for ticket legs.
            leg = {"market": row["market"], "sel": row["sel"], "pick": row["pick"],
                   "point": float(row["point"]) if row["point"] else None}
            row["result"] = leg_result(leg, score)
            row["score"] = leg.get("score", "")
        if row["result"] == "pending" and (now - parse_time(row["start"])).days >= CONFIG["void_after_days"]:
            row["result"] = "void"
    write_picks(rows)


def for_report(rows, kind):
    """Logged rows as reports must read them (old handball chances corrected, see
    draw_void.py). Only for reading: never write these back to the logs."""
    import draw_void
    return draw_void.correct(rows, kind, STATE_PATH.parent / "odds")


def scorecard_html():
    """How the AI's judgements compare with what actually happened."""
    rows = [r for r in for_report(read_picks(), "picks") if r["result"] in ("won", "lost")]
    if len(rows) < 10:
        return (f"<h3>AI scorecard</h3><p>{len(rows)} judged picks settled so far; the "
                "scorecard starts at 10.</p>")

    def line(label, group):
        if not group:
            return ""
        n = len(group)
        won = sum(r["result"] == "won" for r in group) / n
        market = sum(float(r["market_chance"]) for r in group) / n
        diff = (won - market) * 100
        colour = "#1a7f37" if diff > 0 else "#b42318"
        return (f"<tr><td>{label}</td><td>{n}</td><td>{won:.0%}</td><td>{market:.0%}</td>"
                f"<td style='color:{colour}'>{diff:+.0f}</td></tr>")

    table = ""
    for verdict in ("AGREE", "RISKY", "AVOID", "RULES"):
        table += line(f"Verdict {verdict}", [r for r in rows if r["verdict"] == verdict])
    table += line("On the ticket", [r for r in rows if r["on_ticket"] == "yes"])
    names = {"h2h": "To win", "dc": "Double chance", "totals": "Over/under", "spreads": "Handicap"}
    for market, name in names.items():
        table += line(name, [r for r in rows if r["market"] == market])
    table += line("All judged picks", rows)
    return ("<h3>AI scorecard</h3><table border='1' cellpadding='5' cellspacing='0' "
            "style='border-collapse:collapse;font-size:13px'><tr><th>Group</th><th>Picks</th>"
            "<th>Won</th><th>Odds said</th><th>Difference (points)</th></tr>" + table +
            "</table><p><small>The AI adds value only if its AGREE picks win clearly more "
            "often than the odds said, over 100 or more picks. Small groups are mostly "
            "luck.</small></p>")


# -------------------------------------------------------- closing line ----
def bet_key(event_id, market, sel, point):
    point = "" if point in (None, "") else f"{float(point):g}"
    return (event_id, market, sel, point)


def read_closing():
    if not CLOSING_PATH.exists():
        return []
    with CLOSING_PATH.open() as fh:
        return list(csv.DictReader(fh))


def closing_row(pick, cand, now, source="pick"):
    """One closing-line record: the logged bet next to the prices shortly before the start.

    clv: what the price we logged pays against the closing fair chance (sharp if priced,
    else consensus), as a share; above 0 means we got a better price than the close.
    move: how much the fair chance of our side rose between the pick and the close,
    sharp to sharp when both exist, otherwise consensus to consensus (blank when the
    opening chance is unknown, as for shadow bets without a sharp price).
    source: "pick" for the pick log, otherwise the shadow strategy (value_single ...), whose
    open_odds is the best bookmaker price that strategy took.
    """
    minutes = round((parse_time(pick["start"]) - now).total_seconds() / 60)
    if source == "pick":
        open_cons = pick.get("consensus_chance") or pick["market_chance"]
        open_sharp = pick.get("sharp_chance", "")
    else:
        open_cons = ""
        open_sharp = pick.get("fair_chance", "") if source in SHARP_SHADOWS else ""
    row = {"date": pick["date"], "event_id": pick["event_id"], "sport_key": pick["sport_key"],
           "match": pick["match"], "market": pick["market"], "sel": pick["sel"],
           "point": pick["point"], "pick": pick["pick"], "start": pick["start"],
           "on_ticket": pick.get("on_ticket", "no"), "captured": iso(now),
           "minutes_before": minutes, "open_odds": pick["odds"],
           "open_consensus": open_cons, "open_sharp": open_sharp, "source": source}
    if cand is None:
        return row  # the line moved away (or the bet left the feed): nothing to compare
    sharp = cand["sharp"]
    if source in ("power_value", "fav_flat", "fav_wide", "fav_agree", "banker", "banker_double"):  # its opening fair chance is power-de-margined: compare alike
        sharp = cand.get("sharp_power")
    close = sharp if sharp is not None else cand["consensus"]
    row.update(close_odds=cand["odds"], close_consensus=round(cand["consensus"], 4),
               close_sharp="" if sharp is None else round(sharp, 4),
               close_book=cand["sharp_book"],
               close_power="" if cand.get("sharp_power") is None else round(cand["sharp_power"], 4),
               # Proportional sharp chance, whatever the source: the right one for basketball
               # match winners (9 Dec evening review), see calibrated_prob.
               close_prop="" if cand.get("sharp") is None else round(cand["sharp"], 4),
               clv=round(float(pick["odds"]) * close - 1, 4))
    if row["open_sharp"] and sharp is not None:
        row["move"] = round(sharp - float(row["open_sharp"]), 4)
    elif row["open_consensus"]:
        row["move"] = round(cand["consensus"] - float(row["open_consensus"]), 4)
    return row


# Shadow strategies whose closing price is recorded too, so their value can be checked
# against the close; value singles need a sharp price, so their fair chance is sharp.
SHADOW_CLV = ("value_single", "kaunitz_single", "value_ticket", "taxed_value", "power_value",
              "fav_flat", "fav_wide", "fav_agree", "banker", "banker_double")
# Ticket shadows whose legs are not always in the pick log (the market and power tickets
# choose from every candidate): their legs are captured too, so the closing-price
# scoreboard (scoreboard.py) can score every strategy. A leg already logged as a pick is
# not captured twice; its pick capture is used.
SHADOW_LEGS_CLV = ("market", "power_ticket", "edge_first", "single", "actual_best", "ai_own",
                   "actual", "likely_ticket", "tax_best", "tax_market", "veto_ticket",
                   "veto_ticket_best", "prev_rule", "floor_ticket", "h2h_ticket",
                   "h2h_ticket_best", "lead_ticket", "lead_ticket_best", "old_shortlist",
                   "tight_ticket", "tight_ticket_best", "max_chance", "league_tilt",
                   "close_tilt", "momentum_tilt", "safe_cal", "safe_power", "safe_120", "safe_110",
                   "safe_momentum", "safe_no_tennis", "safe_maximin", "safe_deep", "safe_sure",
                   "safe_prop",
                   "safe_nospread")
SHARP_SHADOWS = ("value_single", "value_ticket", "taxed_value", "power_value", "fav_flat", "fav_wide", "fav_agree", "banker", "banker_double")


NEAR_MINUTES = 60  # a capture this close to the start counts as the closing price


def closing_captures():
    """Captured bets: key -> smallest minutes_before recorded (one bet may be captured twice,
    once early as a fallback and once near the start)."""
    out = {}
    for r in read_closing():
        key = bet_key(r["event_id"], r["market"], r["sel"], r["point"]) + (r.get("source") or "pick",)
        mins = int(float(r["minutes_before"] or 0))
        out[key] = min(mins, out.get(key, mins))
    return out


def closing_todo(now, captures=None):
    """Logged bets not started yet and without a near-start capture: (source, row, early)
    where early says whether a fallback capture already exists. Picks first."""
    captures = closing_captures() if captures is None else captures
    out, seen = [], set()
    rows = [("pick", r) for r in read_picks()]
    shadow = read_shadow()
    rows += [(r["strategy"], r) for r in shadow if r["strategy"] in SHADOW_CLV]
    picked = {bet_key(r["event_id"], r["market"], r["sel"], r["point"]) for _, r in rows}
    for r in shadow:
        k = bet_key(r["event_id"], r["market"], r["sel"], r["point"])
        if r["strategy"] in SHADOW_LEGS_CLV and k not in picked:
            picked.add(k)
            rows.append((r["strategy"], r))
    for source, r in rows:
        key = bet_key(r["event_id"], r["market"], r["sel"], r["point"]) + (source,)
        if r["result"] != "pending" or parse_time(r["start"]) <= now or key in seen:
            continue
        seen.add(key)
        if key in captures and captures[key] <= NEAR_MINUTES:
            continue
        out.append((source, r, key in captures))
    return out


# Bets that must get a closing price: the real ticket (tier 0), then the no-AI ticket tests
# that decide the next change to it (tier 1). Until 7 Dec the daily closing credits went to
# whatever started first, so evening legs of the real ticket were mostly never captured.
CLOSING_TIERS = (("actual",), ("safe_cal", "safe_nospread", "safe_prop", "safe_power", "safe_110", "safe_momentum", "safe_no_tennis", "safe_maximin", "safe_deep", "safe_sure", "max_chance", "league_tilt", "close_tilt",
                               "momentum_tilt"))


def closing_priority():
    """{bet key: tier} for the pending bets that have first claim on closing credits."""
    out = {}
    shadow = read_shadow()
    for tier in reversed(range(len(CLOSING_TIERS))):  # the lower tier wins
        for r in shadow:
            if r["strategy"] in CLOSING_TIERS[tier] and r["result"] == "pending":
                out[bet_key(r["event_id"], r["market"], r["sel"], r["point"])] = tier
    for r in read_picks():
        if r.get("on_ticket") == "yes" and r["result"] == "pending":
            out[bet_key(r["event_id"], r["market"], r["sel"], r["point"])] = 0
    return out


def row_key(r):
    return bet_key(r["event_id"], r["market"], r["sel"], r["point"])


def closing_reserve(rows, priority, now):
    """Credits held back for priority bets starting later today: one per league and hour."""
    return len({(r["sport_key"], r["start"][:13]) for r in rows
                if row_key(r) in priority and parse_time(r["start"]).date() == now.date()})


def closing_limit(now):
    return min(CONFIG.get("max_closing_credits_per_day", 16), odds_extras_allowance(now)[0])


def closing_next_wait(now=None):
    """Seconds until the next bet should be captured (its start minus closing_lead_minutes),
    0 when one is due now, None when nothing is left to capture."""
    now = now or datetime.now(timezone.utc)
    lead = timedelta(minutes=CONFIG.get("closing_lead_minutes", 15))
    todo = [r for _, r, _ in closing_todo(now)]
    # Only bets today's credits can still pay for: a bet that can never be captured would
    # look "due" for ever and end the watcher before the ticket's later legs.
    priority = closing_priority()
    used = _budget().get(now.date().isoformat(), 0)
    limit = closing_limit(now)
    free = limit - used - closing_reserve(todo, priority, now)
    starts = [parse_time(r["start"]) for r in todo
              if (parse_time(r["start"]) - lead).date() > now.date()  # tomorrow's credits
              or (row_key(r) in priority and used < limit) or free > 0]
    starts += [max(parse_time(s["first"]), now + lead) for s in sweep_todo(now)]
    if not starts:
        return None
    return max(0, int((min(starts) - lead - now).total_seconds()))


def closing_chain_ok(now=None, chain=0, measure=False):
    """Whether a closing run should start the next run of the watcher chain before it ends.

    GitHub runs scheduled jobs hours late or not at all: from 31 Oct to 4 Nov only 15 of
    about 160 planned closing runs happened, and on 4 Nov the 06:17-09:53 UTC daily crons
    ran at 14:52-17:36. A workflow_dispatch made with the job's own token starts within
    seconds, so each closing run that still has bets to capture starts its successor
    (closing.yml), keeping one watcher alive from the morning ticket until the last logged
    bet has started. The chain stops when nothing is left to capture, when the next capture
    is more than closing_chain_idle_hours away, when today's closing credits are used up,
    or after closing_chain_max_runs links (a guard against a runaway loop)."""
    if not CONFIG.get("closing_chain", False):
        return False
    if chain >= CONFIG.get("closing_chain_max_runs", 60):
        return False
    now = now or datetime.now(timezone.utc)
    wait = closing_next_wait(now)
    if wait is None or wait > CONFIG.get("closing_chain_idle_hours", 14) * 3600:
        return False
    today = now.date().isoformat()
    used = 0
    if CLOSING_BUDGET_PATH.exists():
        used = json.loads(CLOSING_BUDGET_PATH.read_text()).get(today, 0)
    if used >= min(CONFIG.get("max_closing_credits_per_day", 16),
                   odds_extras_allowance(now)[0]):
        return False
    # GitHub Actions minutes (6 Nov): in a private repository each link costs up to
    # closing_run_minutes of the ~2,000 free minutes a month; only chain while today's
    # share of the spare minutes allows a full link.
    allowance = actions_allowance(now, measure=measure)
    return allowance is None or allowance >= CONFIG.get("closing_run_minutes", 36)


def actions_allowance(now=None, measure=False):
    """Closing-watcher minutes left today (None = no limit, public repository)."""
    import actions_budget
    usage = (actions_budget.measure(CONFIG, ACTIONS_USAGE_PATH, now) if measure
             else actions_budget.load(ACTIONS_USAGE_PATH))
    return actions_budget.closing_allowance(CONFIG, usage, now)


def closing_plan(now=None, measure=True):
    """How long one closing run may nap and run, in seconds, from the minutes guard:
    a public repository keeps the watcher's old limits; a private one gets today's
    allowance; with no allowance a run makes one capture pass and ends (about 1 minute)."""
    run_s = CONFIG.get("closing_run_minutes", 36) * 60
    chain = CONFIG.get("closing_chain", False)
    nap_s = 100000 if chain else CONFIG.get("closing_max_wait_minutes", 15) * 60
    allowance = actions_allowance(now, measure=measure)
    if allowance is None:
        return nap_s, run_s
    if allowance <= 2:
        return 0, 0
    run_s = min(run_s, (allowance - 1) * 60)
    return min(nap_s, run_s), run_s


def late_value_bets(events, now):
    """Value at the best price minutes before kick-off, when the sharp price is at its most
    accurate (Pinnacle's closing line is the best known estimate of the true chance), so a
    soft price above it there is as close to certain value as the feed can show. Logged as
    shadow "late_value" singles, one per match, never twice for the same match."""
    return [c for s, c in late_shadow_bets(events, now) if s == "late_value"]


def late_shadow_bets(events, now):
    """Both near-kick-off shadows from one feed, as (strategy, bet):

    - "late_value": best price at least value_min_edge above the proportional sharp chance.
    - "late_power": tax-proof singles (taxed_ev > 0) at the best price with the power-method
      sharp chance, odds value_min_odds to value_max_odds, no double chance. Backtest
      2019-2026 (football-data closing vs opening prices): this rule found 802 bets at
      closing prices (+0.2% +- 2.5 after tax; odds 1.05-1.30: 238 bets, +5.1% +- 2.2) but
      only 168 at opening prices (-3.4% +- 4.9), so the moment of the bet matters more
      than the rule. The morning "power_value" shadow is the opening-time twin.
    Each strategy takes a match at most once."""
    shadow = read_shadow()
    taken = {s: {r["event_id"] for r in shadow if r["strategy"] == s}
             for s in ("late_value", "late_power", "late_wide")}
    cands = []
    for event in events or []:
        if parse_time(event["commence_time"]) <= now:
            continue
        cands.extend(candidates_from_event(event, max_odds=CONFIG.get("value_max_odds", 4.0),
                                           min_odds=CONFIG.get("value_min_odds", 1.05)))
    lo = CONFIG["min_leg_odds"]
    out = [("late_value", dict(c, odds=c["best_odds"], prob=c["sharp"], book=c["best_book"]))
           for c in value_bets([c for c in cands if c["odds"] >= lo])
           if c["event_id"] not in taken["late_value"]]
    out += [("late_power", dict(c, odds=c["best_odds"], prob=c["sharp_power"],
                                sharp=c["sharp_power"], sharp_prop=c["sharp"],
                                book=c["best_book"]))
            for c in taxed_value_bets(cands, "sharp_power")
            if c["event_id"] not in taken["late_power"]]
    # "late_wide" (18 Nov review, win-rate goal): the fav_wide rule (moneyline favourites to
    # 2.00, power chance 60%+, taxed EV above FAV_FLAT_MIN_EV) at kick-off prices, where
    # lineups are known and the backtest shows far better prices than in the morning.
    out += [("late_wide", dict(c, odds=c["best_odds"], prob=c["sharp_power"],
                               sharp=c["sharp_power"], sharp_prop=c["sharp"],
                               book=c["best_book"]))
            for c in taxed_value_bets(cands, "sharp_power", min_ev=FAV_FLAT_MIN_EV,
                                      max_odds=FAV_WIDE_MAX_ODDS, markets=("h2h",))
            if c["sharp_power"] >= FAV_WIDE_MIN_CHANCE and c["event_id"] not in taken["late_wide"]]
    return out


# ---------------------------------------------------------------- late ticket ----
# 9 Nov evening review: the backtest says the ticket rule loses 2-6 points less per ticket
# at closing prices than at the morning prices the real ticket uses, but no live test
# existed. Every closing pass and sweep already fetches whole leagues minutes before their
# matches start, so the same tax-aware ticket rule can be run there for free (no AI, no
# extra credits): "late_ticket" at the average price (twin of the morning "tax_market"),
# "late_ticket_best" at the best capped price (twin of "tax_best"). The first valid ticket
# of the day is logged, as a bettor would place it, and never replaced.

LATE_TICKETS = ("late_ticket", "late_ticket_best", "late_floor")
PASS_EVENTS = []  # every event fetched in the current closing pass (captures and sweep)


def active_shadows(items, strategy=lambda item: item[0]):
    """Drop strategies the data has rejected ("retired_shadows" in config.json): nothing
    new is logged for them, so their closing captures stop too; recorded rows stay."""
    retired = set(CONFIG.get("retired_shadows") or ())
    return [item for item in items if strategy(item) not in retired]


def late_ticket_bets(events, now, shadow=None):
    """The tax-aware ticket built from near-kick-off prices, as (strategy, legs).

    Only matches starting within late_ticket_window_minutes (and not started) are used, so
    every leg is priced close to its own kick-off; a pass with fewer than
    late_ticket_min_events such matches is skipped (too little choice). Each strategy logs
    one ticket per local day."""
    window = CONFIG.get("late_ticket_window_minutes", 0)
    if not window:
        return []
    shadow = read_shadow() if shadow is None else shadow
    day = now.astimezone(TZ).date().isoformat()
    done = {r["strategy"] for r in shadow if r["date"] == day and r["strategy"] in LATE_TICKETS}
    if len(done) == len(LATE_TICKETS):
        return []
    end = now + timedelta(minutes=window)
    seen, cands = set(), []
    for event in events or []:
        if event["id"] in seen or not now < parse_time(event["commence_time"]) <= end:
            continue
        seen.add(event["id"])
        cands.extend(candidates_from_event(event))
    if len(seen) < CONFIG.get("late_ticket_min_events", 3):
        return []
    out = []
    for strategy, odds_key in (("late_ticket", "odds"), ("late_ticket_best", "best_odds")):
        if strategy in done:
            continue
        ticket = build_taxed_ticket(cands, odds_key=odds_key)
        if not ticket:
            continue
        book = (lambda l: "average") if odds_key == "odds" else (
            lambda l: l.get("best_book") or "average")
        out.append((strategy, [dict(l, book=book(l), sharp=l.get("power_prob"))
                               for l in ticket["legs"]]))
    # "late_floor" (23 Nov evening review): the floor_ticket rule (1-2 moneyline favourites, total
    # odds 1.60-2.50, highest joint sharp chance, best price) at kick-off prices, the late twin
    # of the morning shadow, the same way late_wide twins fav_wide.
    if "late_floor" not in done:
        floor = build_floor_ticket(cands)
        if floor:
            out.append(("late_floor", floor))
    return out


def log_late_tickets(events, now):
    """Log today's late tickets from this pass's feed; returns how many were logged."""
    try:
        shadow = read_shadow()
        tickets = active_shadows(late_ticket_bets(events, now, shadow))
        if not tickets:
            return 0
        day = now.astimezone(TZ).date().isoformat()
        write_shadow(shadow + shadow_rows(day, tickets))
        for strategy, legs in tickets:
            print(f"Late ticket {strategy}: " + " | ".join(
                f"{l['pick']} @{l['odds']}" for l in legs))
        return len(tickets)
    except Exception as exc:  # the experiment must never stop the closing watcher
        print(f"Late ticket failed: {exc}")
        return 0


# ------------------------------------------------------------- kick-off sweep ----
# 7 Nov review: the only rule near break-even after the 15% tax is the tax-proof single at
# the best price minutes before kick-off ("late_power": backtest +0.2% realised, +1.5%
# expected at closing prices over 802 bets; odds 1.05-1.30 +5.1% +- 2.2). Live it found 2
# bets in 3 days, because the watcher only fetches leagues that already hold a logged pick.
# The sweep spends a few Odds API credits a day (match winner only, 1 credit a league) on
# the busiest kick-off slots of other leagues, minutes before the start, and logs the same
# rule there as "late_sweep", so the decision on this strategy comes weeks sooner.

def sweep_plan_path():
    return STATE_PATH.parent / "sweep_plan.json"


def plan_sweep(fixtures, today, watched=None):
    """Choose today's kick-off slots: per league, matches starting within
    late_sweep_slot_minutes of the earliest one form a slot; the slots with the most
    matches win, one per league, at most late_sweep_credits_per_day. Slots of leagues the
    watcher already fetches around that time (a logged bet starting nearby) are skipped.
    watched: {sport_key: [start datetimes]}."""
    credits = int(CONFIG.get("late_sweep_credits_per_day", 0) or 0)
    plan = {"date": today, "slots": []}
    if credits <= 0:
        return plan
    span = timedelta(minutes=CONFIG.get("late_sweep_slot_minutes", 60))
    least = CONFIG.get("late_sweep_min_events", 2)
    watched = watched or {}
    priority = CONFIG.get("priority_keys", [])
    by_key = {}
    for e in fixtures or []:
        by_key.setdefault(e["sport_key"], set()).add((e["commence_time"], e["id"]))
    best = []
    for key, items in by_key.items():
        starts = sorted(items)
        i, top = 0, None
        while i < len(starts):
            first = parse_time(starts[i][0])
            group = [s for s in starts[i:] if parse_time(s[0]) < first + span]
            near = any(first - timedelta(minutes=30) <= w <= first + span
                       for w in watched.get(key, []))
            if not near and len(group) >= least and (top is None or len(group) > top[0]):
                top = (len(group), first, parse_time(group[-1][0]))
            i += len(group)
        if top:
            best.append((top[0], key in priority, key, top[1], top[2]))
    best.sort(key=lambda x: (-x[0], not x[1], x[3], x[2]))
    for n, _, key, first, last in best[:credits]:
        plan["slots"].append({"id": f"{key}@{iso(first)}", "sport_key": key,
                              "first": iso(first), "last": iso(last), "events": n})
    plan["slots"].sort(key=lambda x: x["first"])
    return plan


def write_sweep_plan(today, now=None):
    """Daily run: save today's sweep plan from the fixture lists and the logged bets."""
    watched = {}
    for _source, r, _early in closing_todo(now or datetime.now(timezone.utc)):
        watched.setdefault(r["sport_key"], []).append(parse_time(r["start"]))
    plan = plan_sweep(FIXTURES, today, watched)
    sweep_plan_path().write_text(json.dumps(plan, indent=2) + "\n")
    return plan


def _budget():
    if CLOSING_BUDGET_PATH.exists():
        try:
            return json.loads(CLOSING_BUDGET_PATH.read_text())
        except ValueError:
            return {}
    return {}


def odds_extras_allowance(now=None):
    """(closing, sweep) credits the optional extras may use today (odds_budget.py): the
    configured caps, cut when the credits of all keys would not last to the reset."""
    now = now or datetime.now(timezone.utc)
    try:
        import odds_budget
        return odds_budget.allowance(CONFIG, odds_budget.load(ODDS_USAGE_PATH), now)
    except Exception as exc:  # noqa: BLE001  the pacer must never stop a run
        print(f"Odds credit pacer failed: {exc}")
        return (int(CONFIG.get("max_closing_credits_per_day", 16)),
                int(CONFIG.get("late_sweep_credits_per_day", 0)))


def extras_spent():
    """Credits the closing captures and the sweep have spent since the last morning run."""
    budget = _budget()
    spent = sum(v for v in budget.values() if isinstance(v, (int, float)))
    sweep = budget.get("sweep")
    if isinstance(sweep, dict):
        spent += int(sweep.get("credits", 0) or 0)
    return int(spent)


def measure_odds_credits(now):
    """Read every Odds API key's balance (free /sports call) for the pacer and the email."""
    try:
        import odds_budget
        usage = odds_budget.measure(CONFIG, ODDS_USAGE_PATH, now, odds_keys(), extras_spent())
        print(f"Odds API credits on all keys: {usage.get('total')} {usage.get('keys')}, "
              f"core {usage.get('core', 0):.0f}/day, extras today "
              f"{usage.get('closing_allowance')}+{usage.get('sweep_allowance')}.")
        return usage
    except Exception as exc:  # noqa: BLE001
        print(f"Odds credit measurement failed: {exc}")
        return {}


def sweep_todo(now):
    """Planned slots not swept yet whose last match has not started."""
    path = sweep_plan_path()
    if not path.exists() or not CONFIG.get("late_sweep_credits_per_day", 0):
        return []
    try:
        plan = json.loads(path.read_text())
    except ValueError:
        return []
    done = set(_budget().get("sweep", {}).get("done", []))
    return [s for s in plan.get("slots", [])
            if s["id"] not in done and parse_time(s["last"]) > now]


def run_sweep(now):
    """Sweep every planned slot that is due (its first match starts within
    closing_lead_minutes): fetch the league's match-winner prices for the slot and log the
    late_power rule there as "late_sweep". Each slot is marked done before its fetch, so a
    failure never makes the watcher loop on it. Returns the number of bets logged."""
    lead = timedelta(minutes=CONFIG.get("closing_lead_minutes", 15))
    due = [s for s in sweep_todo(now) if parse_time(s["first"]) - lead <= now]
    if not due:
        return 0
    budget = _budget()
    day = now.astimezone(TZ).date().isoformat()
    state = budget.get("sweep", {})
    if state.get("date") != day:  # credits are per day; done ids are kept (slots after midnight)
        state = {"date": day, "credits": 0, "done": state.get("done", [])[-40:]}
    limit = min(int(CONFIG.get("late_sweep_credits_per_day", 0)), odds_extras_allowance(now)[1])
    logged = 0
    for slot in due:
        state["done"].append(slot["id"])
        budget["sweep"] = state
        CLOSING_BUDGET_PATH.write_text(json.dumps(budget) + "\n")
        if state["credits"] >= limit:
            print(f"Sweep budget used ({state['credits']}/{limit}); skipping {slot['id']}.")
            continue
        last_key = key_index >= len(odds_keys()) - 1
        if (last_key and credits_left is not None
                and credits_left < CONFIG.get("late_sweep_min_credits_left", 60)):
            print(f"Odds API credits low ({credits_left}); sweep skipped.")
            continue
        try:
            events = api_get(f"/sports/{slot['sport_key']}/odds", regions=CONFIG["region"],
                             markets="h2h", oddsFormat="decimal", commenceTimeFrom=iso(now),
                             commenceTimeTo=iso(parse_time(slot["last"]) + timedelta(minutes=1)))
        except Exception as exc:  # the experiment must never stop the closing watcher
            print(f"Sweep of {slot['id']} failed: {exc}")
            continue
        state["credits"] += 1
        budget["sweep"] = state
        CLOSING_BUDGET_PATH.write_text(json.dumps(budget) + "\n")
        PASS_EVENTS.extend(events or [])
        shadow = read_shadow()
        taken = {r["event_id"] for r in shadow if r["strategy"] in ("late_power", "late_sweep")}
        bets, seen = [], set()
        for s, c in late_shadow_bets(events, now):
            if s == "late_power" and c["event_id"] not in taken | seen:
                seen.add(c["event_id"])
                bets.append(c)
        count = sum(1 for r in shadow if r["strategy"] == "late_sweep" and r["date"] == day)
        rows = shadow_rows(day, [("late_sweep", [c]) for c in bets])
        for i, r in enumerate(rows):
            r["shadow_id"] = f"{day}-late_sweep-{count + i + 1}"
        if rows:
            write_shadow(shadow + rows)
        logged += len(rows)
        print(f"Swept {slot['id']}: {len(events or [])} matches priced, {len(rows)} "
              f"tax-proof singles logged.")
    return logged


def capture_closing(now=None, window_minutes=None):
    """Record the prices of logged bets shortly before they start (closing line value).

    Run by .github/workflows/closing.yml, whose scheduled runs GitHub often delays by hours.
    So each run captures every bet starting within closing_early_minutes once as a fallback,
    and again once it is within NEAR_MINUTES of the start (the true closing price); the run
    waits a few minutes when a start is close (see closing_next_wait). Each league is
    fetched once for all its matches in the window (same cost as one match), the real
    ticket's legs first, then the ticket tests, then other picks and shadow bets, within a
    daily credit budget that keeps credits back for the ticket's later legs. The same
    prices are scanned for late value bets. Makes no request when nothing is due.
    """
    now = now or datetime.now(timezone.utc)
    PASS_EVENTS.clear()
    try:
        run_sweep(now)
    except Exception as exc:  # the sweep experiment must never stop the captures
        print(f"Kick-off sweep failed: {exc}")
    window = timedelta(minutes=window_minutes or CONFIG.get("closing_early_minutes", 180))
    near = now + timedelta(minutes=NEAR_MINUTES)
    todo = closing_todo(now)
    due = [(s, r) for s, r, early in todo
           if parse_time(r["start"]) <= (near if early else now + window)]
    if not due:
        log_late_tickets(PASS_EVENTS, now)
        print("No logged bet starts soon; nothing to capture.")
        return 0
    window = max(window, timedelta(minutes=NEAR_MINUTES))
    today = now.date().isoformat()
    budget = {}
    if CLOSING_BUDGET_PATH.exists():
        budget = json.loads(CLOSING_BUDGET_PATH.read_text())
    used = budget.get(today, 0)
    limit = closing_limit(now)
    leagues = {}
    for s, r in due:
        leagues.setdefault(r["sport_key"], []).append((s, r))
    priority = closing_priority()
    due_keys = {row_key(r) for _, r in due}
    later = [r for _, r, _ in todo if row_key(r) not in due_keys]

    def tier(key):
        return min((priority.get(row_key(r), len(CLOSING_TIERS)) for _, r in leagues[key]),
                   default=len(CLOSING_TIERS))

    def rank(key):
        items = leagues[key]
        return (tier(key), not any(s == "pick" for s, _ in items),
                min(r["start"] for _, r in items))

    rows = read_closing()
    added, late = 0, []
    for key in sorted(leagues, key=rank):
        items = leagues[key]
        markets = sorted({"h2h" if r["market"] == "dc" else r["market"] for _, r in items})
        hold = 0 if tier(key) < len(CLOSING_TIERS) else closing_reserve(later, priority, now)
        room = limit - used - hold
        if room <= 0:
            print(f"Closing budget reached ({used}/{limit}); skipping {key}.")
            continue
        if len(markets) > room:  # buy what fits, match winners first (the ticket's market)
            markets = sorted(markets, key=lambda m: m != "h2h")[:room]
            items = [(s, r) for s, r in items
                     if ("h2h" if r["market"] == "dc" else r["market"]) in markets]
        events = api_get(f"/sports/{key}/odds", regions=CONFIG["region"],
                         markets=",".join(markets), oddsFormat="decimal",
                         commenceTimeFrom=iso(now), commenceTimeTo=iso(now + window))
        used += len(markets)
        PASS_EVENTS.extend(events or [])
        cands = {}
        for event in events or []:
            for c in candidates_from_event(event, strict=False):
                cands[bet_key(c["event_id"], c["market"], c["sel"], c["point"])] = c
        for s, r in items:
            rows.append(closing_row(r, cands.get(bet_key(r["event_id"], r["market"], r["sel"],
                                                         r["point"])), now, s))
            added += 1
        late.extend(late_shadow_bets(events, now))
    sweep = _budget().get("sweep")
    budget = {today: used}  # only today's count is needed (and the sweep's state)
    if sweep:
        budget["sweep"] = sweep
    CLOSING_BUDGET_PATH.write_text(json.dumps(budget) + "\n")
    with CLOSING_PATH.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, CLOSING_FIELDS, restval="")
        writer.writeheader()
        writer.writerows(rows)
    if late:
        shadow = read_shadow()
        day = now.astimezone(TZ).date().isoformat()
        new = []
        for strategy in active_shadows(("late_value", "late_power", "late_wide"), str):
            bets = [c for s, c in late if s == strategy]
            count = sum(1 for r in shadow if r["strategy"] == strategy and r["date"] == day)
            rows_ = shadow_rows(day, [(strategy, [c]) for c in bets])
            for i, r in enumerate(rows_):  # ids continue after earlier late bets of the day
                r["shadow_id"] = f"{day}-{strategy}-{count + i + 1}"
            new += rows_
        write_shadow(shadow + new)
    log_late_tickets(PASS_EVENTS, now)
    print(f"Captured closing prices for {added} bets, {len(late)} late value bets "
          f"({used}/{limit} credits today).")
    return added


def clv_html():
    """Closing line value summary for the email: the earliest sign of a real edge."""
    latest = {}
    for r in for_report(read_closing(), "closing"):
        if r.get("clv"):
            key = bet_key(r["event_id"], r["market"], r["sel"], r["point"]) + (r.get("source") or "pick",)
            if key not in latest or float(r["minutes_before"]) < float(latest[key]["minutes_before"]):
                latest[key] = r
    rows = list(latest.values())
    if not rows:
        return ""

    def line(label, group):
        if not group:
            return ""
        n = len(group)
        clv = sum(float(r["clv"]) for r in group) / n
        moved = [float(r["move"]) for r in group if r.get("move")]
        move = f"{sum(moved) / len(moved) * 100:+.1f}" if moved else "-"
        beat = f"{sum(m > 0 for m in moved) / len(moved):.0%}" if moved else "-"
        return (f"<tr><td>{label}</td><td>{n}</td><td>{clv:+.1%}</td><td>{move}</td>"
                f"<td>{beat}</td></tr>")

    picks = [r for r in rows if (r.get("source") or "pick") == "pick"]
    table = line("On the ticket", [r for r in picks if r["on_ticket"] == "yes"])
    table += line("All logged picks", picks)
    table += line("Value singles (best price)", [r for r in rows if r.get("source") == "value_single"])
    table += line("Kaunitz singles (best price)", [r for r in rows if r.get("source") == "kaunitz_single"])
    table += line("Tax-proof value singles", [r for r in rows if r.get("source") == "taxed_value"])
    table += line("Favourite singles to 1.30 (fav_flat)",
                  [r for r in rows if r.get("source") == "fav_flat"])
    table += line("Favourite singles to 2.00 (fav_wide)",
                  [r for r in rows if r.get("source") == "fav_wide"])
    table += line("Tax-proof value, power chance",
                  [r for r in rows if r.get("source") == "power_value"])
    return ("<h3>Closing line</h3><table border='1' cellpadding='5' cellspacing='0' "
            "style='border-collapse:collapse;font-size:13px'><tr><th>Group</th><th>Bets</th>"
            "<th>Price vs close</th><th>Chance moved (points)</th><th>Moved our way</th></tr>"
            + table + "</table><p><small>Prices are checked again shortly before each start. "
            "Bets whose price beats the closing fair price show a real edge long before "
            "win rates can.</small></p>")


# ------------------------------------------------------------- shadow tickets ----
# Other strategies are run on the same matches every day and settled like paper tickets, so
# reviews can compare them with the real choice. Nothing here changes the emailed ticket.
SHADOW_FIELDS = ["date", "strategy", "shadow_id", "event_id", "sport_key", "match", "start",
                 "market", "sel", "point", "pick", "odds", "book", "fair_chance", "edge",
                 "result", "score"]
SHADOW_NAMES = {
    "actual": "The real paper ticket",
    "max_chance": "Highest win chance ticket: any fetched match, total odds near the minimum (no AI)",
    "league_tilt": "League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI)",
    "momentum_tilt": "Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI)",
    "safe_nospread": "Safe single without the point spread (the 16 Dec morning rule): the control of the college basketball spread change. Its chance at close leaves the spread out, so judge the pair by results (no AI)",
    "safe_prop": "Safe single, college basketball chances as before 16 Dec (proportional): the control of the college basketball change (no AI)",
    "safe_cal": "Safe single, calibrated: the most likely match winner (70%+, price floor 1.05 since 14 Dec, 1.10 before; average price), basketball chances de-margined proportionally (college basketball: average of proportional and power since 16 Dec, then averaged with the point spread's chance) (no AI)",
    "safe_power": "Safe single, power chances: the 9 Dec morning rule, every sport de-margined by the power method (no AI)",
    "safe_momentum": "Momentum safe single: the safe single after a bonus for football favourites whose price shortened before their previous match, more than the opponent's (no AI)",
    "safe_maximin": "Maximin safe single: the safe single ranked on the LOWEST chance any source gives (sharp, consensus, power, calibrated), so only favourites every source agrees on qualify (15 Dec, no AI)",
    "safe_110": "Safe single with the old 1.10 price floor: does the 1.05 floor really win more often? (no AI)",
    "safe_deep": "Deep-day safe single: the safe single, bet only when 3+ different matches reach a calibrated 85% (24 Dec; replay 45 of 46 v 47 of 50 for the real rule; no bet on thin days; no AI)",
    "safe_sure": "Sure-only safe single: the safe single, bet only when its own calibrated chance is 85%+ (27 Dec; all 4 live losses since 10 Dec were below 85%, 12 of 12 at 85%+; replay 47 of 49 at 85%, 45 of 46 at 88%; no bet otherwise; no AI)",
    "safe_no_tennis": "Safe single without tennis: does letting tennis favourites in (14 Dec, evening) win more often? (no AI)",
    "safe_120": "RETIRED 14 Dec. Safe single from the 1.20+ pool only (what the real ticket saw on 9-10 Dec by mistake): is the 1.10-1.20 band better? (no AI)",
    "close_tilt": "Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI)",
    "market": "Market only (most likely ticket, no AI)",
    "ai_own": "The AI's own ticket",
    "edge_first": "Best expected return within the AI's verdicts",
    "value_ticket": "Value ticket at the best bookmaker price",
    "value_single": "RETIRED 7 Dec. Value singles at the best bookmaker price",
    "kaunitz_single": "Kaunitz singles (best price far above the average)",
    "late_value": "RETIRED 30 Nov. Late value singles (best price minutes before kick-off)",
    "late_power": "Late tax-proof singles, power chance (best price minutes before kick-off)",
    "late_wide": "Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price)",
    "actual_best": "The real ticket at the best bookmaker price (price shopping)",
    "single": "One single a day (best value pick the AI allows)",
    "taxed_value": "Value singles that still pay after the 15% tax",
    "power_value": "Tax-proof value singles, power-method fair chance (favourites from 1.05)",
    "fav_flat": "Favourite singles to 1.30, break-even after tax (power chance, best price)",
    "fav_wide": "Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price)",
    "fav_agree": "RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price)",
    "prev_rule": "The previous real-ticket rule (all bet types, best return after tax)",
    "floor_ticket": "Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price)",
    "banker": "Banker: the single most likely bet of the day (power chance, best price)",
    "banker_double": "Banker double: the two most likely bets on different matches (best price)",
    "power_ticket": "Most likely ticket using power-method chances",
    "likely_ticket": "The old ticket rule: most likely ticket within the AI's verdicts",
    "tax_best": "The real ticket rule at the best bookmaker prices",
    "tax_market": "Market only, best return after tax (no AI)",
    "veto_ticket": "AI as veto only: market ticket (best return after tax) without the AVOID picks",
    "veto_ticket_best": "AI as veto only, at the best bookmaker prices",
    "h2h_ticket": "Moneyline-only ticket, best return after tax (no handicaps or totals, no AI)",
    "h2h_ticket_best": "Moneyline-only ticket at the best bookmaker prices (no AI)",
    "tight_ticket": "Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it",
    "tight_ticket_best": "Tight ticket at the best bookmaker prices (compare with the real rule at the best prices)",
    "old_shortlist": "Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI)",
    "lead_ticket": "Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI)",
    "lead_ticket_best": "Lead-book ticket at the best bookmaker prices (no AI)",
    "late_sweep": "Kick-off sweep: late tax-proof singles in other leagues' busiest slots",
    "late_ticket": "RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price)",
    "late_ticket_best": "RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI)",
    "late_floor": "Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price)",
}


def shadow_path():
    return STATE_PATH.parent / "shadow.csv"


def read_shadow():
    path = shadow_path()
    if not path.exists():
        return []
    with path.open() as fh:
        return list(csv.DictReader(fh))


def write_shadow(rows):
    with shadow_path().open("w", newline="") as fh:
        writer = csv.DictWriter(fh, SHADOW_FIELDS, restval="")
        writer.writeheader()
        writer.writerows(rows)


def value_bets(cands):
    """Bets where some bookmaker pays more than the sharp fair chance is worth.

    The idea of Kaunitz, Zhong and Kreiner (2017, "Beating the bookies with their own
    numbers"): the sharp, margin-free price is the true chance, and a soft bookmaker whose
    price is above it is a positive expected value bet. Needs a sharp price, at least
    value_min_edge of value, and keeps one bet (the biggest value) per match.
    """
    low = CONFIG.get("value_min_edge", 0.02)
    hi = CONFIG.get("value_max_odds", 4.0)
    best = {}
    for c in cands:
        e = c.get("best_edge")
        if e is None or e < low or not c.get("best_odds") or c["best_odds"] > hi:
            continue
        if c["event_id"] not in best or e > best[c["event_id"]]["best_edge"]:
            best[c["event_id"]] = c
    return sorted(best.values(), key=lambda c: c["best_edge"], reverse=True)


def wide_candidates(events=None):
    """Candidates from every fetched event with prices up to value_max_odds.

    The ticket only looks at odds up to max_leg_odds (2.00), but the value bets Kaunitz and
    others found averaged odds of about 2.30, so the value strategies get a wider list.
    """
    hi = CONFIG.get("value_max_odds", 4.0)
    lo = min(CONFIG.get("value_min_odds", 1.05), CONFIG["min_leg_odds"])
    out = []
    for event in RAW_EVENTS if events is None else events:
        out.extend(candidates_from_event(event, max_odds=hi, min_odds=lo))
    return out


def kaunitz_bets(cands):
    """Kaunitz, Zhong and Kreiner (2017), rule as published: bet when the best price beats
    1 / (consensus chance - alpha), where consensus = 1 / average price and alpha = 0.05.

    Needs no sharp book, so it also covers totals that Pinnacle does not price. Prices more
    than 25% above the average are ignored as likely errors. One bet per match, best ratio
    of best price to the threshold first.
    """
    alpha = CONFIG.get("kaunitz_alpha", 0.05)
    hi = CONFIG.get("value_max_odds", 4.0)
    best = {}
    for c in cands:
        top, mean = c.get("top_odds"), c.get("mean_odds")
        if c.get("market") == "dc" or not top or not mean or top > hi:
            continue
        cons = 1 / mean
        if cons - alpha <= 0:
            continue
        ratio = top * (cons - alpha)
        if ratio <= 1:
            continue
        if c["event_id"] not in best or ratio > best[c["event_id"]][0]:
            best[c["event_id"]] = (ratio, c)
    return [c for _, c in sorted(best.values(), key=lambda x: x[0], reverse=True)]


def taxed_ev(prob, odds):
    """Expected profit per unit staked on a single after the tax on winnings."""
    return prob * (odds - 1) * (1 - CONFIG["tax_rate"]) - (1 - prob)


FAV_FLAT_MIN_EV = -0.02
FAV_FLAT_MAX_ODDS = 1.30
BANKER_MIN_CHANCE = 0.70
FAV_WIDE_MAX_ODDS = 2.0
# "floor_ticket" (23 Nov review): the real ticket's 2.5 minimum total price forces 2-3 legs and caps
# its hit rate near 35% (14 of 45 won). This shadow takes at most two moneyline favourites at the
# best price with total odds from 1.60, picked for the highest joint sharp chance.
FLOOR_MIN_TOTAL = 1.60
FLOOR_MAX_TOTAL = 2.50
FLOOR_MIN_LEG_CHANCE = 0.62
FAV_WIDE_MIN_CHANCE = 0.60


def taxed_value_bets(cands, key="sharp", min_ev=0.0, max_odds=None, markets=None):
    """Singles whose best (outlier-capped) price beats the sharp chance by enough to pay the
    tax too. The 15% tax on winnings needs about +4% value at odds 1.40 and +10% at 2.70,
    so ordinary 2% value bets lose money here. In the 2019-2026 backtest (backtest.py) this
    rule found about 35 bets a season in 17 leagues, expected +2% after tax (unproven).
    key="sharp_power" uses the power-de-margined sharp chance instead (power_value shadow).
    The wide list starts at odds 1.05 (value_min_odds): the tax costs least on favourites."""
    hi = max_odds or CONFIG.get("value_max_odds", 4.0)
    best = {}
    for c in cands:
        if c.get(key) is None or not c.get("best_odds") or c["market"] == "dc":
            continue
        if markets and c["market"] not in markets:
            continue
        if c["best_odds"] > hi:
            continue
        ev = taxed_ev(c[key], c["best_odds"])
        if ev <= min_ev:
            continue
        if c["event_id"] not in best or ev > best[c["event_id"]][0]:
            best[c["event_id"]] = (ev, c)
    return [c for _, c in sorted(best.values(), key=lambda x: x[0], reverse=True)]


def build_floor_ticket(cands, min_total=None, max_total=None, min_chance=None, max_legs=2):
    """One or two moneyline legs on different matches with total odds inside the lower band,
    chosen for the highest joint sharp (power) chance; ties go to the better taxed return."""
    min_total = FLOOR_MIN_TOTAL if min_total is None else min_total
    max_total = FLOOR_MAX_TOTAL if max_total is None else max_total
    min_chance = FLOOR_MIN_LEG_CHANCE if min_chance is None else min_chance
    pool = [c for c in cands if c.get("market") == "h2h" and c.get("best_odds")
            and (c.get("sharp_power") or 0) >= min_chance and c["best_odds"] >= 1.05]
    pool = sorted(pool, key=lambda c: c["sharp_power"], reverse=True)[:25]
    best, best_key = None, None
    for size in range(1, max_legs + 1):
        for combo in itertools.combinations(pool, size):
            if len({c["event_id"] for c in combo}) < size:
                continue
            odds = math.prod(c["best_odds"] for c in combo)
            if not min_total <= round(odds, 2) <= max_total:
                continue
            prob = math.prod(c["sharp_power"] for c in combo)
            key = (round(prob, 4), taxed_return(prob, odds))
            if best_key is None or key > best_key:
                best, best_key = combo, key
    if not best:
        return None
    return sorted((dict(c, odds=c["best_odds"], prob=c["sharp_power"], sharp=c["sharp_power"],
                        book=c["best_book"]) for c in best), key=lambda c: c["start"])


def build_max_chance_ticket(cands, odds_key="odds"):
    """The most likely allowed ticket from every fetched match: moneyline legs, total odds
    from the minimum up to the "tight" cap (the full range only when nothing fits), highest
    joint power chance, ties to the better taxed return. No AI and no shortlist, so it
    shows how high the success rate can go under the owner's odds limits."""
    pool = []
    for c in cands:
        prob, odds = c.get("power_prob"), c.get(odds_key)
        if (c.get("market") == "h2h" and prob and odds
                and CONFIG["min_leg_odds"] <= odds <= CONFIG["max_leg_odds"]):
            pool.append(dict(c, odds=odds, _p=prob))
    # With the total price fixed near the minimum, the legs that win most often for what
    # they pay (chance x price) give the most likely ticket.
    pool = sorted(pool, key=lambda c: c["_p"] * c["odds"], reverse=True)[:40]
    cap = CONFIG.get("tight_max_total_odds") or CONFIG["max_total_odds"]
    for ceiling in (cap, CONFIG["max_total_odds"]):
        best, best_key = None, None
        for size in range(1, CONFIG["max_legs"] + 1):
            for combo in itertools.combinations(pool, size):
                if len({c["event_id"] for c in combo}) < size:
                    continue
                odds = math.prod(c["odds"] for c in combo)
                if not CONFIG["min_total_odds"] <= round(odds, 2) <= ceiling:
                    continue
                prob = math.prod(c["_p"] for c in combo)
                key = (round(prob, 4), taxed_return(prob, odds))
                if best_key is None or key > best_key:
                    best, best_key = combo, key
        if best:
            return sorted(({k: v for k, v in c.items() if k != "_p"} for c in best),
                          key=lambda c: c["start"])
    return None


def tilt_candidates(cands, tilt=None):
    """Candidates with power_prob moved by a per-league bonus (7-season backtest, 8 Dec 2026
    review: Turkish and Portuguese favourites beat the power-devigged Pinnacle close by 4.8 and
    3.0 points, z 3.2 and 2.2 of 20 leagues; shrunk by half here). Only used by the
    "league_tilt" shadow so the effect can be judged on the same days as max_chance."""
    tilt = CONFIG.get("league_tilt", {}) if tilt is None else tilt
    out = []
    for c in cands:
        bonus = tilt.get(c.get("sport_key"), 0.0)
        if bonus and c.get("power_prob") and c.get("market") == "h2h":
            c = dict(c, power_prob=min(0.97, c["power_prob"] + bonus))
        out.append(c)
    return out


def closing_moves(rows=None):
    """Average move of a favourite's sharp chance from the morning pick to kick-off, per
    sport, from our own closing captures: {sport: move}, shrunk towards 0 and only for
    sports with enough bets. 7 Dec review: basketball favourites lose about 1.2 points
    (+- 0.4, 75 bets), football favourites do not move."""
    cfg = CONFIG.get("close_tilt") or {}
    latest = {}
    for r in (read_closing() if rows is None else rows):
        try:
            opened, closed = float(r["open_sharp"]), float(r["close_sharp"])
            mins = float(r["minutes_before"])
        except (KeyError, TypeError, ValueError):
            continue
        if r.get("market") != "h2h" or opened < 0.5 or mins > NEAR_MINUTES:
            continue
        key = (r["event_id"], r["sel"])
        if key not in latest or mins < latest[key][0]:
            latest[key] = (mins, sport_of(r["sport_key"]), closed - opened)
    groups = {}
    for _, sport, move in latest.values():
        groups.setdefault(sport, []).append(move)
    shrink = cfg.get("shrink", 40)
    return {s: sum(v) / (len(v) + shrink) for s, v in groups.items()
            if len(v) >= cfg.get("min_bets", 30)}


def close_adjusted(cands, moves):
    """Candidates whose moneyline-favourite chance is the one expected at kick-off. Only
    used by the "close_tilt" shadow."""
    out = []
    for c in cands:
        move = moves.get(sport_of(c.get("sport_key", "")), 0.0)
        if move and c.get("market") == "h2h" and (c.get("power_prob") or 0) >= 0.5:
            c = dict(c, power_prob=min(0.97, c["power_prob"] + move))
        out.append(c)
    return out


def refresh_momentum(cands, day):
    """Read this season's football-data files and note each fixture's momentum signal
    (see momentum.py). Failures leave it empty, which changes nothing."""
    MOMENTUM.clear()
    MOMENTUM_REPORT.clear()
    cfg = CONFIG.get("momentum")
    if not cfg:
        return
    try:
        leagues = momentum.load({c["sport_key"] for c in cands}, day)
        found, report = momentum.signals(cands, leagues, cfg)
        MOMENTUM.update(found)
        MOMENTUM_REPORT.update(report)
        print(f"Momentum: {report['with_signal']} of {report['fixtures']} fixtures; "
              f"unmatched: {report['unmatched']}")
    except Exception as exc:  # an optional signal must never stop the run
        print(f"Momentum failed: {exc}")


def momentum_ticket(cands):
    """The max_chance rule on chances corrected by the momentum signal; the legs keep their
    unchanged sharp chances, so every record and report stays on Pinnacle's figures."""
    legs = build_max_chance_ticket(momentum.tilt(cands, MOMENTUM, CONFIG.get("momentum")))
    if not legs:
        return None
    original = {(c["event_id"], c.get("market"), c.get("sel")): c for c in cands}
    return [dict(original[(l["event_id"], l.get("market"), l.get("sel"))], odds=l["odds"])
            for l in legs]


def settleable(cands):
    """Without the AI there is no second results source, and the scores feed has none for
    tennis: such a leg would end up void, which flatters the record."""
    skip = tuple(CONFIG.get("no_score_without_ai") or ())
    return [c for c in cands if not (skip and c.get("sport_key", "").startswith(skip))]


def proportional_sports():
    """Sports whose match-winner chance is de-margined proportionally rather than by the power
    method (config calibration.proportional_sports, default basketball)."""
    return tuple((CONFIG.get("calibration") or {}).get("proportional_sports", ["basketball"]))


def blend_leagues():
    """Leagues whose match winners use the average of the proportional and power chances
    (config calibration.blend_leagues; college basketball since 16 Dec 2026)."""
    return tuple((CONFIG.get("calibration") or {}).get("blend_leagues", []))


def proportional_prob(c):
    """The 9-15 Dec chance: proportional for match winners in proportional_sports(), power for
    everything else. Kept as the control of the college basketball change (shadow safe_prop)."""
    if (c.get("market") == "h2h" and sport_of(c.get("sport_key", "")) in proportional_sports()):
        p = c.get("sharp") if c.get("sharp") is not None else c.get("consensus")
        if p:
            return p
    return c.get("power_prob")


def calibrated_prob(c):
    """blended_prob, averaged with the point spread's win chance for college basketball.

    16 Dec 2026 (evening): on 15,397 NCAA games of 2023-26 with a line (fav_study.py), among
    favourites of 85%+ the average of the blended chance and the spread-implied one had a
    log loss better by 13.3 +- 4.5 x0.0001, and favourites whose spread was large for their
    price won more than priced at every price band. The daily safe single replayed on 437
    days won 404 instead of 397 (every season, any sd 9.5-13 and weight 0.25-0.75; the 7
    days whose result differed all went to the spread version). The study's lines are US
    bookmakers'; the bot uses Pinnacle's, so expect less. config calibration.spread_weight
    (default 0.5); a gap above 0.10 is treated as a stale line and ignored."""
    cfg = CONFIG.get("calibration") or {}
    p, spread = blended_prob(c), c.get("spread_prob")
    if (p and spread and c.get("market") == "h2h"
            and c.get("sport_key") in cfg.get("spread_leagues", []) and abs(spread - p) <= 0.10):
        w = cfg.get("spread_weight", 0.5)
        return (1 - w) * p + w * spread
    return p


def blended_prob(c):
    """The best-calibrated chance from the win prices alone (9 Dec 2026 evening review); the
    control of the point-spread change (shadow safe_nospread).

    The power method suits football (80,832 Pinnacle closes, slope 1.013) but overstates
    basketball favourites: NBA 2011-2021 (sportsbookreview closing moneylines, 13,881 games)
    favourites of 70%+ won 79.5%, proportional chance 79.9%, power chance 81.7%; log loss
    proportional better by 10.5 +- 3.6 x0.0001. NHL and NFL showed no such gap. Our own 143
    basketball favourites of 70%+ (Pinnacle, Nov-Dec 2026) won 79.0% v 80.4% proportional
    and 82.2% power. So match winners in proportional_sports() use the proportional sharp
    chance ("sharp", or the consensus without a sharp price); everything else power_prob.

    16 Dec 2026: college basketball is different from the NBA of 2011-21. On 15,506 NCAA games
    of 2023-26 (fav_study.py, data/study/) favourites of 70%+ beat the proportional chance by
    about 2 points (85%+: won 93.4%, priced 91.2%, every season), while the power chance was
    about 0.6 high; the average of the two fitted best with Shin (log loss better than
    proportional by 21.4 +- 4.2 x0.0001, all three seasons). So blend_leagues() use it."""
    p = proportional_prob(c)
    power = c.get("power_prob")
    if c.get("market") == "h2h" and c.get("sport_key") in blend_leagues() and p and power:
        return (p + power) / 2
    return p


def build_safe_single(cands, odds_key="odds", chance=None, min_odds=None):
    """Real ticket rule from 9 Dec 2026 (owner's win-rate goal): the single most likely
    moneyline bet of the day, at the average price, as a one-leg ticket.

    The 2.5+ total-odds ticket wins about 35% of the time (13 of 37 on closing chances 35%);
    the same days' banker single wins 86-91% and loses far less after tax (scoreboard:
    banker -1.9% against -15.7% for the real ticket at closing prices). A moneyline only,
    from config real_ticket min_odds and min_chance; highest chance wins, ties go to the better
    taxed return. min_odds was 1.10 until 14 Dec 2026 and is 1.05 since: on 42 archived days the
    day's safest favourite rose from 86% to 90% with about the same expected return after tax
    (-4.8% v -5.0% at the average price), and on NBA 2011-21 closing moneylines favourites
    priced 85-95%+ won as often as the proportional chance says. config real_ticket
    {"rule": "max_chance"} (or no real_ticket entry) restores the old rule.
    chance: "calibrated" (calibrated_prob), "blend" (blended_prob, without the point spread),
    "proportional" (proportional_prob) or "power" (power_prob); default from config
    real_ticket "chance" (power when absent).
    Returns the legs list or None."""
    cfg = CONFIG.get("real_ticket") or {}
    if cfg.get("rule") != "safe_single":
        return None
    method = chance or cfg.get("chance", "power")
    get = {"calibrated": calibrated_prob, "blend": blended_prob,
           "proportional": proportional_prob}.get(
        method, lambda c: c.get("power_prob"))
    lo = cfg.get("min_odds", 1.10) if min_odds is None else min_odds
    hi = cfg.get("max_odds", CONFIG["max_leg_odds"])
    floor = cfg.get("min_chance", 0.70)
    best, best_key, best_prob = None, None, None
    for c in cands:
        prob, odds = get(c), c.get(odds_key)
        if c.get("market") != "h2h" or not prob or not odds:
            continue
        if not lo <= odds <= hi or prob < floor:
            continue
        key = (round(prob, 4), taxed_return(prob, odds))
        if best_key is None or key > best_key:
            best, best_key, best_prob = c, key, prob
    if best is None:
        return None
    return [dict(best, odds=best[odds_key], prob=best_prob)]


SURE_FLOOR = 0.85  # safe_sure: minimum calibrated chance of the pick itself


def deep_day(pool, need=3, floor=0.85):
    """24 Dec 2026 review: pool-level gate from the favourite replay (depth gate: 45 of 46,
    97.8%, v 94% for the real rule; stable at 2+, 3+ and 5+). A day whose best favourite
    stands alone more likely owes its rank to a mis-priced chance. True when at least `need`
    different matches reach `floor` on the calibrated chance."""
    return len({c.get("event_id") for c in pool if (calibrated_prob(c) or 0) >= floor}) >= need


def maximin_pool(pool):
    """Robust-optimisation twin of the safe single (15 Dec 2026 review; borrowed from
    robust decision theory and from model-averaging "worst case" ranking).

    Each candidate's chance becomes the LOWEST of the margin-free chances our sources give
    (calibrated, sharp, consensus, power). A favourite that only one de-margining method
    likes (the "winner's curse" of picking the maximum of noisy estimates) drops down the
    list; one all sources agree on keeps its rank. Returns copies with power_prob set to
    that minimum, for build_safe_single(chance="power")."""
    out = []
    for c in pool:
        vals = [v for v in (calibrated_prob(c), c.get("sharp"), c.get("consensus"),
                            c.get("power_prob")) if v]
        if c.get("market") != "h2h" or not vals:
            continue
        out.append(dict(c, power_prob=min(vals)))
    return out


def safe_momentum(pool):
    """The safe single chosen on chances tilted by price momentum (10 Dec 2026 evening review).

    Football favourites of 70%+ (Bet365 early chance, 18 European leagues) split into thirds by
    the momentum signal (momentum.py): the best third won more than priced by +1.0, +5.8 and
    +3.6 points in 2019-22, 2022-24 and 2024-26, the worst third -1.9, -0.5 and +0.6; after the
    15% tax at the best closing price the best third returned -0.5%, +4.2% and +1.3%, the whole
    band -3.4%, +0.6%, -0.7%. Replay of the daily safe single on 1,085 days: 80.6% won with no
    tilt, 81.4% with b 0.5 (they differ on 107 days). The fresh 2026/27 files disagree (all
    favourites, gap -1.0, z -0.3), so this is a side test against safe_cal, not the real rule.
    config momentum.safe_b (default 0.5). The leg keeps its untilted chance. None without
    signals or a qualifying favourite."""
    if not MOMENTUM:
        return None
    cfg = dict(CONFIG.get("momentum") or {})
    cfg["b"] = cfg.get("safe_b", 0.5)
    legs = build_safe_single(momentum.tilt(pool, MOMENTUM, cfg), chance="calibrated")
    if not legs:
        return None
    original = {(c["event_id"], c.get("market"), c.get("sel")): c for c in pool}
    out = []
    for l in legs:
        o = original[(l["event_id"], l.get("market"), l.get("sel"))]
        out.append(dict(o, odds=l["odds"], prob=calibrated_prob(o), momentum=l.get("momentum")))
    return out


def safe_pool(cands, wide=None):
    """Candidates for the safe single (10 Dec 2026 review): the ticket list plus the wide list.

    The ticket list is built with min_leg_odds (1.20 at the average price), so on 10 Dec the
    "1.10+" safe single never saw Real Sociedad or Benfica (both about 88%, average price
    about 1.13) and took Bournemouth at 79%. The wide list starts at value_min_odds (1.05);
    build_safe_single applies its own floor. Duplicates (same match, market, side) are
    dropped, the ticket list's copy kept."""
    out, seen = [], set()
    for c in list(cands or []) + list(wide or []):
        key = (c.get("event_id"), c.get("market"), c.get("sel"), c.get("point"))
        if key in seen:
            continue
        seen.add(key)
        out.append(c)
    return out


def build_fallback_ticket(cands, wide=None):
    """Real ticket when the AI cannot answer (2 Dec 2026 review): the no-AI "max_chance" rule
    (moneylines only, total odds 2.50-2.65, highest joint power chance) as a ticket dict.
    On 2 Dec every Gemini key failed (429 on keys 1-2, 404 "model gone" on 3-4) and the old
    fallback, best taxed return over ALL bet types, bought an NBA handicap and a total at 3.44
    total odds and a 29% chance. The AI adds no measurable accuracy (Brier gain -3.4 +- 1.8
    x0.0001), so the day's real ticket should be the success-rate benchmark, not the loosest
    rule. Returns None when no moneyline ticket fits (the caller then uses the old rules)."""
    legs = build_safe_single(safe_pool(cands, wide))
    if not legs and MOMENTUM and (CONFIG.get("momentum") or {}).get("real_ticket"):
        legs = momentum_ticket(cands)
    legs = legs or build_max_chance_ticket(cands)
    if not legs:
        return None
    total = math.prod(l["odds"] for l in legs)
    prob = math.prod(l["prob"] for l in legs)
    return {"legs": legs, "total_odds": round(total, 2), "win_prob": round(prob, 4),
            "expected_return": round(taxed_return(prob, total), 4)}


def shadow_tickets(cands, short=None, ticket=None, wide=None):
    """Today's shadow tickets as (strategy, legs); each leg has odds and the bookmaker.

    Only leagues on the AI's shortlist are used (when there is one), because their scores
    are fetched anyway to settle the pick log, so the shadows cost no extra API credits.
    """
    out = []
    if ticket:
        out.append(("actual", [dict(l, book="average") for l in ticket["legs"]]))
        # Same legs at the best price any listed bookmaker pays (backtest: about +6 points
        # of return per ticket). Shows what opening a second or third account would be worth.
        best_legs = [dict(l, odds=l["best_odds"], book=l["best_book"])
                     if l.get("best_odds") and l["best_odds"] > l["odds"]
                     else dict(l, book="average") for l in ticket["legs"]]
        if any(l["book"] != "average" for l in best_legs):
            out.append(("actual_best", best_legs))
    keys = {c["sport_key"] for c in (short or {}).values()}
    pool = [c for c in cands if not keys or c["sport_key"] in keys]
    market = build_ticket(pool)
    if market:
        out.append(("market", [dict(l, book="average") for l in market["legs"]]))
    info = RESEARCH.get("ai_ticket") or {}
    for strategy, ids in (("ai_own", info.get("ids")), ("edge_first", info.get("edge_first_ids")),
                          ("likely_ticket", info.get("likely_ids"))):
        if short and ids and all(i in short for i in ids):
            out.append((strategy, [dict(short[i], book="average") for i in ids]))
    # The live rule (best return after tax within the AI's verdicts) with every leg at the
    # best listed price. Backtest: -3.0% expected after tax at closing prices, vs -8.2% for
    # the most likely ticket at the best price; what a few bookmaker accounts would be worth.
    ids = info.get("tax_best_ids")
    if short and ids and all(i in short for i in ids):
        out.append(("tax_best", [dict(short[i], odds=short[i]["best_odds"],
                                      book=short[i]["best_book"])
                                 if short[i].get("best_odds") else dict(short[i], book="average")
                                 for i in ids]))
    # "tight_ticket(_best)": the live rule with total odds capped near the minimum (see ai_pick).
    for name, key, at_best in (("tight_ticket", "tight_ids", False),
                               ("tight_ticket_best", "tight_best_ids", True)):
        ids = info.get(key)
        if short and ids and all(i in short for i in ids):
            out.append((name, [dict(short[i], odds=short[i]["best_odds"], book=short[i]["best_book"])
                               if at_best and short[i].get("best_odds")
                               else dict(short[i], book="average") for i in ids]))
    # The previous real-ticket rule (best return after tax over all bet types), kept as a twin so
    # the market-tier rule of 17 Nov can be compared on the same days.
    ids = info.get("prev_tax_ids")
    if short and ids and all(i in short for i in ids) and ids != info.get("tax_ids"):
        out.append(("prev_rule", [dict(short[i], book="average") for i in ids]))
    # Best return after tax from the market alone (no AI), the twin of "market".
    taxed = build_taxed_ticket(pool)
    if taxed:
        out.append(("tax_market", [dict(l, book="average", sharp=l.get("sharp_power"))
                                   for l in taxed["legs"]]))
    # AI as a veto only (16 Nov review). On 664 settled picks the AI's chances were no better than
    # the sharp price (Brier 0.2341 vs 0.2326) and its verdicts barely separated winners from
    # losers, so it should not choose or rank picks. This ticket is chosen by the market alone
    # (best return after tax) from the shortlisted picks the AI did not mark AVOID, with no
    # AGREE preference and no cap on RISKY. Same days as tax_market (no veto) and actual (AI
    # rules), so the value of the veto itself is measurable.
    vetoed = [c for c in (short or {}).values() if c.get("verdict", "RISKY") != "AVOID"]
    for name, okey in (("veto_ticket", "odds"), ("veto_ticket_best", "best_odds")):
        t = build_taxed_ticket(vetoed, odds_key=okey) if vetoed else None
        if t:
            out.append((name, [dict(l, book="average", sharp=l.get("sharp_power")) if okey == "odds"
                               else dict(l, book=l.get("best_book") or "average",
                                         sharp=l.get("sharp_power")) for l in t["legs"]]))
    # Moneyline-only twin of tax_market (11 Nov evening review). On 426 settled picks, h2h favourites
    # won 73.2% vs 67.3% market (about break-even after tax), while handicaps and totals
    # were coin flips at ~1.88 (-11%); legs of that kind carried most real ticket losses.
    h2h_pool = [c for c in pool if c.get("market") == "h2h"]
    for name, okey in (("h2h_ticket", "odds"), ("h2h_ticket_best", "best_odds")):
        t = build_taxed_ticket(h2h_pool, odds_key=okey)
        if t:
            out.append((name, [dict(l, book="average", sharp=l.get("sharp_power")) if okey == "odds"
                               else dict(l, book=l.get("best_book") or "average",
                                         sharp=l.get("sharp_power")) for l in t["legs"]]))
    # "old_shortlist" (27 Nov review): what the shortlist without the maths matches would have
    # allowed, so the 27 Nov change can be judged on the same days against "actual". Moneyline
    # only, best taxed return, no AI (on the replayed days the verdicts barely moved the chance).
    if short and CONFIG.get("ai_shortlist_math_tickets", 0):
        before = {c["event_id"] for c in shortlist(cands, math_tickets=0).values()}
        t = build_taxed_ticket([c for c in cands
                                if c.get("market") == "h2h" and c["event_id"] in before])
        if t:
            out.append(("old_shortlist", [dict(l, book="average", sharp=l.get("sharp_power"))
                                          for l in t["legs"]]))
    # "max_chance" (1 Dec review): the success-rate benchmark. It looks at every fetched
    # match, not only the AI's leagues; a leg elsewhere costs score and closing-price
    # credits (about one more league a day on the replayed days), so there is no
    # best-price twin.
    legs = build_max_chance_ticket(cands)
    if legs:
        out.append(("max_chance", [dict(l, book="average", sharp=l.get("sharp_power"))
                                   for l in legs]))
    # "safe_cal" / "safe_power" (9 Dec evening review): the real-ticket single chosen on
    # calibrated chances (basketball proportional) and on power chances (the morning rule),
    # logged every day so the calibration can be judged on the same days.
    # Both look at the ticket list and the wide list (safe_pool), as the real ticket does.
    # "safe_110" (14 Dec) keeps the old 1.10 price floor, to compare with the 1.05 floor on
    # the same days. ("safe_120", the 9-10 Dec pool, stopped on 14 Dec.)
    # "safe_no_tennis" (14 Dec evening): tennis is back in the pool now that ESPN settles it;
    # this is the same rule without tennis, to see whether tennis really helps.
    old_floor = (CONFIG.get("real_ticket") or {}).get("control_min_odds", 1.10)
    # "safe_prop" (16 Dec): safe_cal without the college basketball blend (the 9-15 Dec rule).
    # "safe_nospread" (16 Dec, evening): safe_cal without the point-spread half.
    for name, method, floor in (("safe_cal", "calibrated", None), ("safe_power", "power", None),
                                ("safe_prop", "proportional", None),
                                ("safe_nospread", "blend", None),
                                ("safe_110", "calibrated", old_floor),
                                ("safe_no_tennis", "calibrated", None),
                                ("safe_deep", "calibrated", None),
                                ("safe_sure", "calibrated", None)):
        pool_ = settleable(safe_pool(cands, wide))
        if name == "safe_deep" and not deep_day(pool_):
            continue
        if name == "safe_no_tennis":
            pool_ = [c for c in pool_ if not c.get("sport_key", "").startswith("tennis_")]
        sl = build_safe_single(pool_, chance=method, min_odds=floor)
        if sl and name == "safe_sure" and sl[0]["prob"] < SURE_FLOOR:
            sl = None  # 27 Dec: the day's best pick is itself under 85%, so no bet
        if sl:
            out.append((name, [dict(l, book="average", sharp=l["prob"]) for l in sl]))
    # "safe_maximin" (15 Dec review): safe single ranked on the lowest chance of any source.
    mm = build_safe_single(maximin_pool(settleable(safe_pool(cands, wide))), chance="power")
    if mm:
        out.append(("safe_maximin", [dict(l, book="average", sharp=l["prob"]) for l in mm]))
    # "safe_momentum" (10 Dec evening review): safe_cal with the momentum bonus (b 0.5).
    if MOMENTUM:
        sm = safe_momentum(settleable(safe_pool(cands, wide)))
        if sm:
            out.append(("safe_momentum", [dict(l, book="average", sharp=l["prob"]) for l in sm]))
    # "league_tilt" (8 Dec review): max_chance with a small chance bonus for leagues whose
    # favourites beat the sharp price over seven seasons. Logged every day (identical days cancel in paired comparisons).
    if CONFIG.get("league_tilt"):
        tl = build_max_chance_ticket(tilt_candidates(cands))
        if tl:
            out.append(("league_tilt", [dict(l, book="average", sharp=l.get("sharp_power"))
                                        for l in tl]))
    # "momentum_tilt" (8 Dec evening review): max_chance with the previous match's price
    # movement of both sides taken into account (momentum.py). max_chance is its control.
    if MOMENTUM:
        mt = momentum_ticket(cands)
        if mt:
            out.append(("momentum_tilt", [dict(l, book="average", sharp=l.get("sharp_power"))
                                          for l in mt]))
    # "close_tilt" (7 Dec evening review): max_chance chosen on the chance expected at
    # kick-off (this morning's sharp chance plus the sport's usual move since the morning).
    if CONFIG.get("close_tilt"):
        ct = build_max_chance_ticket(close_adjusted(cands, closing_moves()))
        if ct:
            out.append(("close_tilt", [dict(l, book="average", sharp=l.get("sharp_power"))
                                       for l in ct]))
    # "lead_ticket" (26 Nov evening review): the twin of h2h_ticket with one difference, the chance
    # used to choose: Pinnacle's power chance moved towards the lead books (lead_prob). fair_chance
    # stays Pinnacle's, so the audit can see whether the chosen legs shorten by the close.
    for name, okey in (("lead_ticket", "odds"), ("lead_ticket_best", "best_odds")):
        t = build_taxed_ticket(h2h_pool, prob_key="lead_prob", odds_key=okey)
        if t:
            out.append((name, [dict(l, book="average", sharp=l.get("sharp_power")) if okey == "odds"
                               else dict(l, book=l.get("best_book") or "average",
                                         sharp=l.get("sharp_power")) for l in t["legs"]]))
    # One single a day: the allowed pick (not AVOID) with the best chance x odds. The
    # backtest found singles lose about half as much as 2.50-3.50 tickets once the tax is
    # paid (-8% vs -16% expected), because the tax grows with the total odds.
    allowed = [c for c in (short or {}).values() if c.get("verdict", "RISKY") != "AVOID"]
    if allowed:
        top = max(allowed, key=lambda c: (c["prob"] * c["odds"], c["prob"]))
        out.append(("single", [dict(top, book="average")]))
    # Value strategies use the wide list (longer prices too) when there is one. Only
    # power_value looks below min_leg_odds, so the older shadows stay comparable over time.
    wide_all = [c for c in (wide or []) if not keys or c["sport_key"] in keys] or pool
    wide_pool = [c for c in wide_all if c["odds"] >= CONFIG["min_leg_odds"]]
    values = value_bets(wide_pool)
    priced = [dict(c, odds=c["best_odds"], prob=c["sharp"], book=c["best_book"])
              for c in values[:15]]
    best, best_ev = None, 0
    for size in range(1, CONFIG["max_legs"] + 1):
        for combo in itertools.combinations(priced, size):
            total, ev = 1.0, 1.0
            for c in combo:
                total *= c["odds"]
                ev *= c["prob"] * c["odds"]
            if CONFIG["min_total_odds"] <= round(total, 2) <= CONFIG["max_total_odds"] and ev > best_ev:
                best, best_ev = list(combo), ev
    if best:
        out.append(("value_ticket", best))
    for c in priced[:CONFIG.get("value_max_singles", 10)]:
        out.append(("value_single", [c]))
    for c in kaunitz_bets(wide_pool)[:CONFIG.get("value_max_singles", 10)]:
        out.append(("kaunitz_single", [dict(c, odds=c["top_odds"], book=c["top_book"])]))
    for c in taxed_value_bets(wide_pool)[:CONFIG.get("value_max_singles", 10)]:
        out.append(("taxed_value", [dict(c, odds=c["best_odds"], prob=c["sharp"],
                                         book=c["best_book"])]))
    # Same rule with power-de-margined sharp chances (fair_chance is then the power chance).
    # Backtest 2012-2026, 80,832 matches: 1X2 tax-proof singles at the best price, power
    # chance: 600 bets, about +1.5% after tax realised; proportional: 145 bets, about -7%.
    for c in taxed_value_bets(wide_all, "sharp_power")[:CONFIG.get("value_max_singles", 10)]:
        out.append(("power_value", [dict(c, odds=c["best_odds"], prob=c["sharp_power"],
                                         sharp=c["sharp_power"], book=c["best_book"])]))
    # "fav_flat" (13 Nov review): moneyline favourites at the best price up to 1.30 whose taxed
    # expected return is above -2%, not just above 0. The tax on a win at 1.05-1.30 is
    # about 0.5-4% of the stake, so these bets nearly escape it. Backtest 2019-2026, 41,971
    # matches: 994 bets, +0.6% after tax (se 1.3) vs +4.3% (se 2.3) for the strict >0 rule on
    # 222 bets; the looser cut gives 4x more bets so the live test settles sooner.
    for c in taxed_value_bets(wide_all, "sharp_power", min_ev=FAV_FLAT_MIN_EV, max_odds=FAV_FLAT_MAX_ODDS,
                              markets=("h2h",))[:CONFIG.get("value_max_singles", 10)]:
        out.append(("fav_flat", [dict(c, odds=c["best_odds"], prob=c["sharp_power"],
                                      sharp=c["sharp_power"], book=c["best_book"])]))
    # "fav_wide" (18 Nov review, win-rate goal): the fav_flat rule stretched to odds 2.00 with a
    # sharp chance of at least 60%. Backtest 2019-2026 (41,971 matches): 1,951 bets, 80.5% won,
    # +1.8% after tax at the best price (se 1.2), vs 994 bets, 86.5%, +0.6% for fav_flat, so it
    # doubles the sample at a high hit rate. One bet per match, at most value_max_singles a day.
    for c in taxed_value_bets(wide_all, "sharp_power", min_ev=FAV_FLAT_MIN_EV, max_odds=FAV_WIDE_MAX_ODDS,
                              markets=("h2h",)):
        if c["sharp_power"] < FAV_WIDE_MIN_CHANCE:
            continue
        out.append(("fav_wide", [dict(c, odds=c["best_odds"], prob=c["sharp_power"],
                                      sharp=c["sharp_power"], book=c["best_book"])]))
    # "fav_agree" (25 Nov, fav_wide legs with sharp >= soft consensus) was retired on 26 Nov:
    # on 11,646 historical favourites the rule made no difference (data/backtest/signals.md). Its
    # name stays in the lists below so the rows already logged are still settled and scored.
    # "banker" / "banker_double" (16 Nov review, owner's win-rate goal): the single most likely bet
    # of the day by the sharp power chance (any market, best price), and the two most likely bets
    # on different matches as a double. They answer "how high can the hit rate go, and what does it
    # cost after tax?" side by side with fav_flat and the AI tickets.
    sure = sorted((c for c in wide_all if c.get("sharp_power") and c.get("best_odds")
                   and c["best_odds"] >= 1.03 and c["sharp_power"] >= BANKER_MIN_CHANCE),
                  key=lambda c: (c["sharp_power"], c["best_odds"]), reverse=True)
    seen, firsts = set(), []
    for c in sure:
        if c["event_id"] not in seen:
            seen.add(c["event_id"])
            firsts.append(dict(c, odds=c["best_odds"], prob=c["sharp_power"],
                               sharp=c["sharp_power"], book=c["best_book"]))
    if firsts:
        out.append(("banker", [firsts[0]]))
    if len(firsts) >= 2:
        out.append(("banker_double", firsts[:2]))
    floor = build_floor_ticket(wide_all)
    if floor:
        out.append(("floor_ticket", floor))
    # The live ticket rule (most likely ticket) with power chances instead of proportional.
    power_pool = [dict(c, prob=c["power_prob"]) for c in pool if c.get("power_prob")]
    power = build_ticket(power_pool)
    if power:
        out.append(("power_ticket", [dict(l, book="average", sharp=l.get("sharp_power"))
                                     for l in power["legs"]]))
    return out


def save_odds_snapshot(today, now, events=None):
    """Keep every price fetched today in data/odds/<date>.json.gz (compact).

    Lets later reviews replay any selection rule on real prices offline, without spending
    Odds API credits. Results come from the shadow, pick and score logs.
    """
    import gzip
    events = RAW_EVENTS if events is None else events
    if not events:
        return None
    compact = []
    for e in events:
        books = {}
        for b in e.get("bookmakers", []):
            books[b.get("key", "")] = {
                m["key"]: [[o.get("name"), o.get("point"), o.get("price")]
                           for o in m.get("outcomes", [])]
                for m in b.get("markets", [])}
        compact.append({"id": e["id"], "sport_key": e["sport_key"],
                        "home": e["home_team"], "away": e["away_team"],
                        "start": e["commence_time"], "books": books})
    folder = STATE_PATH.parent / "odds"
    folder.mkdir(exist_ok=True)
    path = folder / f"{today}.json.gz"
    with gzip.open(path, "wt") as fh:
        json.dump({"fetched": iso(now), "events": compact}, fh, separators=(",", ":"))
    return path


def shadow_rows(today, tickets):
    rows, count = [], {}
    for strategy, legs in tickets:
        count[strategy] = count.get(strategy, 0) + 1
        sid = f"{today}-{strategy}-{count[strategy]}"
        for c in legs:
            fair = c["sharp"] if c.get("sharp") is not None else c["prob"]
            rows.append({
                "date": today, "strategy": strategy, "shadow_id": sid,
                "event_id": c["event_id"], "sport_key": c["sport_key"],
                "match": f"{c['home']} v {c['away']}", "start": c["start"],
                "market": c.get("market", "h2h"), "sel": c.get("sel") or c["pick"],
                "point": "" if c.get("point") is None else c["point"], "pick": c["pick"],
                "odds": c["odds"], "book": c.get("book", ""), "fair_chance": round(fair, 4),
                "edge": round(fair * float(c["odds"]) - 1, 4), "result": "pending", "score": ""})
    return rows


def log_shadow(today, tickets):
    # A forced re-run replaces today's morning shadows; late bets logged by the closing job stay.
    rows = [r for r in read_shadow() if r["date"] != today or r["strategy"].startswith("late_")]
    write_shadow(rows + shadow_rows(today, tickets))


def settle_shadow(now):
    rows = read_shadow()
    pending = [r for r in rows if r["result"] == "pending"]
    if not pending:
        return
    scores = fetch_scores(score_keys(pending, now))
    for row in pending:
        score = scores.get(row["event_id"])
        if score:
            leg = {"market": row["market"], "sel": row["sel"], "pick": row["pick"],
                   "point": float(row["point"]) if row["point"] else None}
            row["result"] = leg_result(leg, score)
            row["score"] = leg.get("score", "")
        if row["result"] == "pending" and (now - parse_time(row["start"])).days >= CONFIG["void_after_days"]:
            row["result"] = "void"
    write_shadow(rows)


def shadow_summary(rows=None):
    """Settled shadow tickets per strategy: count, won, profit after tax at the paper stake."""
    rows = for_report(read_shadow(), "shadow") if rows is None else rows
    tickets = {}
    for r in rows:
        tickets.setdefault((r["strategy"], r["shadow_id"]), []).append(r)
    stake = CONFIG.get("paper_stake", 100)
    out = {}
    for (strategy, _), legs in tickets.items():
        results = [l["result"] for l in legs]
        s = out.setdefault(strategy, {"tickets": 0, "won": 0, "pending": 0, "profit": 0.0,
                                      "staked": 0, "edge": 0.0, "chance": 0.0})
        if "pending" in results and "lost" not in results:
            s["pending"] += 1
            continue
        odds, chance, edge = 1.0, 1.0, 1.0
        for l in legs:
            chance *= float(l["fair_chance"])
            edge *= 1 + float(l["edge"])
            if l["result"] == "won":
                odds *= float(l["odds"])
        if "lost" in results:
            profit = -stake
        elif odds == 1.0:
            continue  # all void: stake returned
        else:
            s["won"] += 1
            profit = tax_and_payout(stake, round(odds, 2))[2] - stake
        s["tickets"] += 1
        s["staked"] += stake
        s["profit"] = round(s["profit"] + profit, 2)
        s["chance"] += chance
        s["edge"] += edge - 1
    return out


def shadow_html():
    summary = shadow_summary()
    if not summary:
        return ""
    lines = []
    for strategy in SHADOW_NAMES:
        s = summary.get(strategy)
        if not s:
            continue
        n = s["tickets"]
        rate = f"{s['profit'] / s['staked']:+.0%}" if s["staked"] else "-"
        expected = f"{s['chance'] / n:.0%}" if n else "-"
        edge = f"{s['edge'] / n:+.1%}" if n else "-"
        lines.append(f"<tr><td>{SHADOW_NAMES[strategy]}</td><td>{n}</td><td>{s['won']}</td>"
                     f"<td>{expected}</td><td>{edge}</td><td>{money(s['profit'])}</td>"
                     f"<td>{rate}</td><td>{s['pending']}</td></tr>")
    return ("<h3>Strategy comparison (shadow tickets)</h3><table border='1' cellpadding='5' "
            "cellspacing='0' style='border-collapse:collapse;font-size:13px'><tr><th>Strategy"
            "</th><th>Settled</th><th>Won</th><th>Expected win rate</th><th>Value vs fair</th>"
            "<th>Profit after tax</th><th>Return</th><th>Waiting</th></tr>" + "".join(lines)
            + "</table><p><small>Each strategy is run on the same days and settled at a "
            f"virtual {CONFIG.get('paper_stake', 100)} MKD per ticket; none is placed. Value "
            "bets use the best price any listed bookmaker offers, which may not be "
            "available at Megawin.</small></p>")


def scoreboard_html():
    """Every strategy scored at closing prices (scoreboard.py); also writes
    data/scoreboard.md for the reviews. Never stops the email if it fails."""
    try:
        import scoreboard
        page = scoreboard.write(STATE_PATH.parent, CONFIG["tax_rate"], SHADOW_NAMES,
                                picks_path=PICKS_PATH, closing_path=CLOSING_PATH)[2]
    except Exception as exc:  # noqa: BLE001 - a report must not break the daily run
        print(f"Scoreboard failed: {exc}")
        page = ""
    try:  # standing audits (audit.py): does the AI's shift help, which book leads the close
        import audit
        ai = audit.write(STATE_PATH.parent, CONFIG.get("ai_weight", 0.2))[0]
        page += audit.email_line(ai)
    except Exception as exc:  # noqa: BLE001
        print(f"Audit failed: {exc}")
    return page


# --------------------------------------------------------------- email ----
def money(value):
    return f"{value:,.2f} {CONFIG['currency']}"


def local_time(text):
    return parse_time(text).astimezone(TZ).strftime("%a %d.%m %H:%M")


def legs_table(legs, with_result):
    head = "<tr><th>Start</th><th>Sport</th><th>Match</th><th>Pick</th><th>Odds</th>"
    head += "<th>Result</th></tr>" if with_result else "</tr>"
    rows = ""
    for leg in legs:
        rows += (f"<tr><td>{local_time(leg['start'])}</td><td>{leg['sport']}<br>"
                 f"<small>{leg['league']}</small></td><td>{leg['home']} v {leg['away']}</td>"
                 f"<td><b>{leg['pick']}</b></td><td>{leg['odds']:.2f}</td>")
        if with_result:
            rows += f"<td>{leg['result']} {leg.get('score', '')}</td>"
        rows += "</tr>"
    return ('<table border="1" cellpadding="6" cellspacing="0" '
            f'style="border-collapse:collapse;font-size:14px">{head}{rows}</table>')


def breakeven_line(ticket):
    """One email line: the break-even prices to compare with the bookmaker's own prices."""
    be = breakeven_prices(ticket.get("legs", []), ticket.get("win_prob"))
    if not be:
        return ""
    legs = "; ".join(f"{l.get('pick', l.get('sel', 'leg'))}: {p:.2f}"
                     for l, p in zip(ticket["legs"], be["per_leg"]))
    return (f"Break-even after tax: total odds {be['total']:.2f} (ticket has "
            f"{ticket['total_odds']:.2f}). Lowest price per leg that alone would reach it: "
            f"{legs}.<br>")


def weak_day_line(ticket):
    """Warn when the day's safest single is weaker than usual (14 Dec 2026 review; the line
    moved from 85% to 90% on 17 Dec): leaving such days out is the simplest way to win a
    larger share of the bets placed. Three seasons of college basketball replayed: picks of
    90%+ won 94.5% (309 days), weaker ones 88% (125 days)."""
    cfg = CONFIG.get("real_ticket") or {}
    floor = cfg.get("weak_day_below")
    chance = ticket.get("win_prob")
    if (not floor or cfg.get("rule") != "safe_single" or len(ticket.get("legs", [])) != 1
            or chance is None or chance >= floor):
        return ""
    return (f"<p><b>Weaker day than usual:</b> the safest bet found has a {chance:.0%} chance "
            f"(most days reach {floor:.0%}). On past college basketball games, picks under "
            "90% won about 88 times in 100 and stronger ones about 94. If you want to win as "
            "large a share of your bets as possible, skip days like this.</p>")


def build_email(state, finished, ticket, note, today):
    parts = [f"<h2>Betting report, {today.strftime('%d.%m.%Y')}</h2>"]

    for t in finished:
        colour = {"won": "#1a7f37", "lost": "#b42318"}.get(t["result"], "#555")
        parts.append(f"<h3>Ticket #{t['no']} ({t['date']}): "
                     f"<span style='color:{colour}'>{t['result'].upper()}</span></h3>")
        parts.append(legs_table(t["legs"], True))
        if t["result"] == "lost":
            parts.append(f"<p>Stake lost: {money(t['stake'])}.</p>")
        else:
            parts.append(
                f"<p>Payout {money(t['payout'])}, tax ({CONFIG['tax_rate']:.0%} of winnings) "
                f"{money(t['tax'])}, you receive {money(t['payout'] - t['tax'])}. "
                f"Net profit: <b>{money(t['net_profit'])}</b>.</p>")

    for t in state["open_tickets"]:
        if ticket and t["no"] == ticket["no"]:
            continue
        parts.append(f"<h3>Ticket #{t['no']} ({t['date']}): still waiting for results</h3>")
        parts.append(legs_table(t["legs"], True))

    if ticket:
        gross, tax, net = tax_and_payout(ticket["stake"], ticket["total_odds"])
        if ticket.get("paper"):
            parts.append(f"<h3>Today's PAPER ticket #{ticket['no']}: do not place</h3>"
                         "<p>Paper mode is on: this ticket is tracked with a virtual stake "
                         "to measure the picks. No real money is involved.</p>")
        else:
            parts.append(f"<h3>Today's ticket #{ticket['no']}</h3>")
        parts.append(legs_table(ticket["legs"], False))
        parts.append(
            f"<p>Total odds: <b>{ticket['total_odds']:.2f}</b><br>"
            f"Stake: <b>{money(ticket['stake'])}</b><br>"
            f"If it wins: payout {money(gross)}, tax {money(tax)}, you receive {money(net)} "
            f"(profit {money(net - ticket['stake'])}).<br>"
            f"Estimated chance from the odds: {ticket['win_prob']:.0%}.<br>"
            f"{breakeven_line(ticket)}"
            f"Picked by: {ticket.get('picked_by', 'rules')}.</p>"
            f"{weak_day_line(ticket)}"
            "<p><small>Odds are the average of European bookmakers and will differ slightly "
            "at Megawin. Double chance odds are estimated from the win/draw/win prices. "
            "Times are Skopje time.</small></p>")
        if ticket.get("analysis"):
            parts.append("<h3>AI analysis</h3>"
                         f"<div style='font-size:14px'>{ticket['analysis']}</div>"
                         "<p><small>Research and verdicts by Gemini from web search; it can "
                         "be wrong. Odds and limits are enforced by the bot.</small></p>")
    else:
        parts.append(f"<h3>No ticket today</h3><p>{note}</p>")

    s = ledger_summary("real")
    reserved = sum(t["stake"] for t in state["open_tickets"] if not t.get("paper"))
    parts.append(
        "<h3>Bankroll</h3>"
        f"<p>Available: <b>{money(state['bankroll'])}</b>"
        + (f" (plus {money(reserved)} on open tickets)" if reserved else "") + "<br>"
        f"Started with: {money(CONFIG['starting_bankroll'])}<br>"
        f"Settled tickets: {s['tickets']} ({s['won']} won, {s['lost']} lost)<br>"
        f"Total staked: {money(s['staked'])}, tax paid: {money(s['tax'])}<br>"
        f"Profit / loss after tax: <b>{money(s['profit'])}</b></p>")
    paper = ledger_summary("paper")
    if CONFIG.get("paper_mode") or paper["tickets"]:
        rate = paper["profit"] / paper["staked"] if paper["staked"] else 0
        parts.append(
            "<h3>Paper results</h3>"
            f"<p>Settled paper tickets: {paper['tickets']} ({paper['won']} won, "
            f"{paper['lost']} lost), each at a virtual {money(CONFIG['paper_stake'])}<br>"
            f"Paper profit / loss after tax: <b>{money(paper['profit'])}</b> "
            f"({rate:+.0%} of the amount staked)</p>")
    parts.append(scorecard_html())
    parts.append(clv_html())
    parts.append(shadow_html())
    parts.append(scoreboard_html())
    try:
        import actions_budget
        line = actions_budget.summary_line(CONFIG, actions_budget.load(ACTIONS_USAGE_PATH))
        if line:
            parts.append(f"<p><small>{html_lib.escape(line)}</small></p>")
    except Exception as e:  # noqa: BLE001
        print(f"Actions usage line failed: {e}")
    try:
        import odds_budget
        line = odds_budget.summary_line(CONFIG, odds_budget.load(ODDS_USAGE_PATH),
                                        datetime.now(timezone.utc))
    except Exception as e:  # noqa: BLE001
        line = ""
        print(f"Odds credit line failed: {e}")
    if line:
        parts.append(f"<p><small>{html_lib.escape(line)}</small></p>")
    elif credits_left is not None:
        total = len(odds_keys())
        which = f" on key {key_index + 1} of {total}" if total > 1 else ""
        parts.append(f"<p><small>Odds API requests left this month{which}: {credits_left}"
                     "</small></p>")

    if ticket:
        subject = ("PAPER " if ticket.get("paper") else "") + f"Ticket #{ticket['no']}: odds {ticket['total_odds']:.2f}, stake {ticket['stake']} MKD"
    else:
        subject = "No ticket today"
    if finished:
        subject = f"{finished[-1]['result'].upper()} #{finished[-1]['no']} | " + subject
    return subject, "\n".join(parts)


def send_email(subject, html):
    to = os.environ.get("EMAIL_TO", "")
    if os.environ.get("RESEND_API_KEY"):
        body = json.dumps({
            "from": os.environ.get("EMAIL_FROM") or "Betting Bot <onboarding@resend.dev>",
            "to": [to], "subject": subject, "html": html}).encode()
        req = urllib.request.Request(
            "https://api.resend.com/emails", data=body, method="POST",
            headers={"Authorization": f"Bearer {os.environ['RESEND_API_KEY']}",
                     "Content-Type": "application/json", "User-Agent": "kockajse-bot/1.0"})
        try:
            urllib.request.urlopen(req, timeout=30).read()
        except urllib.error.HTTPError as err:
            raise SystemExit(f"Email service refused the message: {err.code} {err.read().decode()}")
    elif os.environ.get("SMTP_USER"):
        msg = EmailMessage()
        msg["Subject"], msg["To"] = subject, to
        msg["From"] = os.environ.get("EMAIL_FROM") or os.environ["SMTP_USER"]
        msg.set_content("This email needs an HTML-capable mail app.")
        msg.add_alternative(html, subtype="html")
        host = os.environ.get("SMTP_HOST") or "smtp.gmail.com"
        with smtplib.SMTP_SSL(host, int(os.environ.get("SMTP_PORT") or 465),
                              context=ssl.create_default_context()) as smtp:
            smtp.login(os.environ["SMTP_USER"], os.environ["SMTP_PASSWORD"])
            smtp.send_message(msg)
    else:
        out = ROOT / "out"
        out.mkdir(exist_ok=True)
        (out / "email.html").write_text(f"<!-- {subject} -->\n{html}")
        print("No email settings found; wrote out/email.html instead.")


# ------------------------------------------------------------------ AI ----
def lessons():
    """Lessons from past results, written by the review task, for the AI prompts."""
    text = LESSONS_PATH.read_text().strip() if LESSONS_PATH.exists() else ""
    return text or "No lessons recorded yet."


def gemini_keys():
    """All configured Gemini keys, in the order they should be tried."""
    names = ["GEMINI_API_KEY"] + [f"GEMINI_API_KEY_{n}" for n in range(2, 10)]
    keys = [os.environ.get(name, "").strip() for name in names]
    return [k for k in dict.fromkeys(keys) if k]


def gemini(prompt, search=False, schema=None):
    """One Gemini call. Returns the reply text, or "" if it fails."""
    keys = gemini_keys()
    if not keys:
        return ""
    payload = {"contents": [{"parts": [{"text": prompt}]}],
               "generationConfig": {"temperature": 0.2}}
    if search:
        payload["tools"] = [{"google_search": {}}]
    if schema:
        payload["generationConfig"].update(responseMimeType="application/json",
                                           responseSchema=schema)
    kind = "research" if search else "decision"
    # Models in order of preference; on each model every key. A 503 "high demand" or a
    # timeout is a capacity problem of the model, not of the key (Google tracks capacity
    # per model), so after BUSY_LIMIT such failures in a round the rest of that model's
    # keys are skipped and the next model is tried; a second round comes back to the busy
    # ones. On 3 and 4 Nov the old loop (4 attempts on every key of a busy model) spent
    # 29 and 33 failed calls and 10+ minutes before another model answered.
    # Web search is only free on some models, so search calls and plain calls use
    # separate model lists and do not eat into each other's daily quota.
    models = CONFIG["gemini_search_models"] if search else CONFIG["gemini_plain_models"]
    rounds = GEMINI_ROUNDS if len(models) > 1 else GEMINI_ROUNDS + 1  # nowhere else to go
    for rnd in range(rounds):
        for model in models:
            busy = 0
            for number, key in enumerate(keys, 1):
                if (number, model) in MODELS_OUT or busy >= BUSY_LIMIT:
                    continue
                text, busy = _gemini_try(model, number, key, payload, kind, busy)
                if text:
                    return text
        if rnd + 1 < rounds:
            GEMINI_SLEEP(30)
    return ""


GEMINI_ROUNDS = 2      # passes over the model list
BUSY_LIMIT = 3         # 503s or timeouts on one model in a round before moving on
GEMINI_SLEEP = time.sleep


def _gemini_post(url, payload, key):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(), method="POST",
        headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode())


def _gemini_try(model, number, key, payload, kind, busy):
    """Up to two attempts of one model on one key. Returns (text or "", busy count)."""
    label = f"{model}, key {number}"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    for attempt in range(2):
        started = time.time()
        try:
            data = _gemini_post(url, payload, key)
            parts = data["candidates"][0]["content"]["parts"]
            text = "".join(p.get("text", "") for p in parts).strip()
            if text:
                AI_LOG.append(f"{kind} ({label}): ok on attempt {attempt + 1}, "
                              f"{time.time() - started:.0f}s, {len(text)} chars")
                return text, busy
            AI_LOG.append(f"{kind} ({label}) attempt {attempt + 1}: empty reply")
        except (urllib.error.URLError, KeyError, IndexError, TimeoutError, ValueError) as err:
            code = getattr(err, "code", None)
            detail = ""
            if code and hasattr(err, "read"):
                try:
                    detail = err.read().decode()[:1500]
                except Exception:  # noqa: BLE001 - the detail is only for the log
                    detail = ""
            AI_LOG.append(f"{kind} ({label}) attempt {attempt + 1} failed: {err} {detail}")
            print(AI_LOG[-1])
            quota_gone = code == 429 and ("PerDay" in detail or "per day" in detail.lower()
                                          or attempt >= 1)
            if code in (400, 401, 403, 404) or quota_gone:
                # Bad key, unknown model or used-up quota: waiting will not help.
                MODELS_OUT.add((number, model))
                return "", busy
            if code in (500, 503) or "timed out" in str(err).lower() or code is None and \
                    isinstance(err, (TimeoutError, urllib.error.URLError)):
                busy += 1
                if busy >= BUSY_LIMIT:
                    AI_LOG.append(f"{kind} ({model}): busy {busy} times, trying the next model")
                    return "", busy
        GEMINI_SLEEP(5 + 10 * attempt + random.random() * 3)
    return "", busy


DECISION_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "picks": {"type": "ARRAY", "items": {
            "type": "OBJECT",
            "properties": {
                "id": {"type": "INTEGER"},
                "verdict": {"type": "STRING", "enum": ["AGREE", "RISKY", "AVOID"]},
                "adjusted_chance": {"type": "NUMBER"},
                "summary": {"type": "STRING"}},
            "required": ["id", "verdict", "adjusted_chance", "summary"]}},
        "ticket": {"type": "ARRAY", "items": {"type": "INTEGER"}},
        "ticket_reason": {"type": "STRING"}},
    "required": ["picks", "ticket", "ticket_reason"],
}


def math_matches(cands, tickets=None):
    """Matches the market maths wants on the AI's shortlist: those of the best moneyline ticket
    by taxed return, then of the next best one built without them, and so on.

    The AI scout looks for the "safest" matches, mostly very short favourites that need three
    legs to reach the minimum total odds. Replaying 20 archived days (27 Nov review), a ticket
    limited to its shortlist had 3.3 points less chance by the sharp price than one chosen from
    every priced favourite (about 1.5 after allowing for the price moves before kick-off).
    Returns [(event_id, selection)], best ticket first.
    """
    tickets = CONFIG.get("ai_shortlist_math_tickets", 0) if tickets is None else tickets
    pool = [c for c in cands if c.get("market") == "h2h" and c.get("power_prob")]
    out = []
    for _ in range(tickets):
        found = build_taxed_ticket(pool)
        if not found:
            break
        out += [(l["event_id"], l["sel"]) for l in found["legs"]]
        used = {l["event_id"] for l in found["legs"]}
        pool = [c for c in pool if c["event_id"] not in used]
    return out


def shortlist(cands, math_tickets=None):
    """Candidate bets for the AI: the best matches, each with its possible bets, numbered.

    Order: the matches of the market maths (math_matches; math_tickets=0 leaves them out, which
    gives the shortlist as it was before 27 Nov), then the AI scout's, then the strongest
    favourites. The AI still rates every bet, so it can veto a maths choice.
    """
    wanted = dict(math_matches(cands, math_tickets))  # event id -> the bet the maths chose
    by_event = {}
    for c in cands:
        by_event.setdefault(c["event_id"], []).append(c)
    events = sorted(by_event.values(), key=lambda opts: max(o["prob"] for o in opts),
                    reverse=True)
    # Matches the AI scout chose come first; the rest fill any remaining places.
    first = [by_event[e] for e in wanted if e in by_event]
    events = [e for e in events if e[0]["event_id"] not in wanted]
    events = (first + [e for e in events if e[0]["event_id"] in SCOUTED]
              + [e for e in events if e[0]["event_id"] not in SCOUTED])[:CONFIG["ai_shortlist"]]
    short, number = {}, 1
    for options in events:
        ranked = sorted(options, key=lambda o: o["prob"], reverse=True)
        shown = ranked[:CONFIG["ai_options"]]
        chosen = wanted.get(options[0]["event_id"])
        if chosen and not any(o["market"] == "h2h" and o["sel"] == chosen for o in shown):
            # The bet the maths wants must be one the AI can rate.
            shown = shown[:-1] + [o for o in ranked
                                  if o["market"] == "h2h" and o["sel"] == chosen]
        for c in shown:
            short[number] = c
            number += 1
    return short


def describe(short):
    lines, last = [], None
    for i, c in short.items():
        if c["event_id"] != last:
            last = c["event_id"]
            lines.append(f"MATCH: {c['sport']}, {c['league']}: {c['home']} (home) v {c['away']} "
                         f"(away), starts {local_time(c['start'])} Skopje time.")
        if c.get("sharp") is not None:
            price = (f"Price vs sharp fair price: {c['edge']:+.0%} "
                     f"({'value' if c['edge'] >= 0 else 'below fair'}).")
        else:
            price = "No sharp price for this bet."
        lines.append(f"  ID {i}: {c['pick']}. Odds {c['odds']:.2f}. Market chance {c['prob']:.0%}. "
                     + price)
    return "\n".join(lines)


def valid_combo(legs):
    odds = 1.0
    for leg in legs:
        odds *= leg["odds"]
    return (1 <= len(legs) <= CONFIG["max_legs"]
            and len({l["event_id"] for l in legs}) == len(legs)
            and CONFIG["min_total_odds"] <= round(odds, 2) <= CONFIG["max_total_odds"])


RETRY_HINT = ("\n\nA first attempt came back with no information at all. Run web searches "
              "now before answering: search each team's name with \"injury report\", "
              "\"last game result\" and \"standings\", and search the match with "
              "\"preview\". A start time after midnight in Skopje can be the previous day "
              "where the match is played, so search both dates. Report only what the "
              "searches show.")


def research_empty(text):
    """True when a research reply says it found nothing (DATA QUALITY: NONE). Such matches
    tend to get a RISKY verdict for lack of news, not for a reason against the bet, and only
    one RISKY leg is allowed on the ticket (30 Nov: 3 of 12 matches, one of them on it)."""
    return bool(re.search(r"DATA QUALITY\W*NONE\b", text or "", re.IGNORECASE))


def ai_pick(cands, today):
    """Let Gemini research the shortlist and choose the ticket.

    Returns (ticket, analysis_html, note). ticket is None when the AI says no bet.
    Returns None when the AI is unavailable, so the caller can fall back to the rules.
    Every answer is checked in code: the AI can only choose from the shortlist, the odds
    always come from the feed, and the ticket must meet the odds limits.
    """
    short = shortlist(cands)
    if not short or not gemini_keys():
        return None
    listing = describe(short)
    day = f"{today:%A %d %B %Y, %H:%M}"
    # One search-backed call per match: a single call for all of them only covers a few.
    template = (ROOT / "prompts" / "research.txt").read_text()
    notes, found, retries = [], 0, []
    for event_id in dict.fromkeys(c["event_id"] for c in short.values()):
        part = {i: c for i, c in short.items() if c["event_id"] == event_id}
        prompt = template.format(today=day, candidates=describe(part))
        text = gemini(prompt, search=True)
        if text and research_empty(text) and len(retries) < CONFIG.get("research_retry_none", 0):
            time.sleep(7)
            again = gemini(prompt + RETRY_HINT, search=True)
            better = bool(again) and not research_empty(again)
            retries.append({"event_id": event_id, "recovered": better})
            if better:
                text = again
        found += bool(text)
        notes.append(text or f"IDs {', '.join(map(str, part))}: NO RESEARCH AVAILABLE. "
                             "Data quality: NONE.")
        time.sleep(7)
    if not found:
        return None
    research = "\n\n".join(notes)
    RESEARCH["notes"] = research
    RESEARCH["research_retries"] = retries
    scouted_only = {c["event_id"] for c in shortlist(cands, math_tickets=0).values()}
    RESEARCH["math_added"] = [e for e in dict.fromkeys(c["event_id"] for c in short.values())
                              if e not in scouted_only]
    raw = gemini((ROOT / "prompts" / "decide.txt").read_text().format(
        today=day, candidates=listing, research=research, max_legs=CONFIG["max_legs"],
        lessons=lessons(),
        min_odds=CONFIG["min_total_odds"], max_odds=CONFIG["max_total_odds"]),
        schema=DECISION_SCHEMA)
    RESEARCH["decision"] = raw
    try:
        answer = json.loads(raw)
        verdicts = {int(p["id"]): p for p in answer["picks"] if int(p["id"]) in short}
        chosen = [int(i) for i in answer["ticket"]]
    except (ValueError, KeyError, TypeError):
        print("AI decision could not be read; using the rules instead.")
        return None

    # Missing verdicts count as RISKY; the AI may not raise a chance by more than 8 points.
    for i, c in short.items():
        v = verdicts.get(i, {})
        c["verdict"] = v.get("verdict", "RISKY")
        c["summary"] = str(v.get("summary", "No analysis returned."))[:600]
        try:
            adj = float(v.get("adjusted_chance", c["prob"] * 100)) / 100
        except (TypeError, ValueError):
            adj = c["prob"]
        c["adj"] = max(0.01, min(adj, c["prob"] + 0.08))

    def usable(ids):
        legs = [short[i] for i in ids]
        risky = sum(1 for l in legs if l["verdict"] == "RISKY")
        return (all(l["verdict"] != "AVOID" for l in legs) and risky <= 1
                and valid_combo(legs))

    # The ticket is built in code from the AI's verdicts. Each pick's chance is the market's
    # (sharp) chance blended with a small share of the AI's estimate ("blend"), because
    # forecasting studies find an LLM's own number is worse than the market's and only a
    # light blend helps. "blend_power" applies the same AI shift to the power-method chance.
    # Since 6 Nov the ticket maximises the expected return after the 15% tax
    # (ticket_objective "taxed_ev"); the earlier rule, the most likely ticket, is kept as
    # the "likely_ticket" shadow. The AI's own ticket is kept when it scores within 0.5
    # points of the best one, so its judgement wins ties. Reviews compare them in research/.
    weight = CONFIG.get("ai_weight", 0.2)
    for c in short.values():
        c["blend"] = (1 - weight) * c["prob"] + weight * c["adj"]
        base = c.get("power_prob") or c["prob"]
        c["blend_power"] = max(0.01, min(0.99, base + weight * (c["adj"] - c["prob"])))

    def chance(ids, key="blend"):
        value = 1.0
        for i in ids:
            value *= short[i][key]
        return value

    def taxed(ids, odds_key="odds"):
        total = math.prod(short[i].get(odds_key) or short[i]["odds"] for i in ids)
        return taxed_return(chance(ids, "blend_power"), total)

    def usable_best(ids):
        legs = [dict(short[i], odds=short[i].get("best_odds") or short[i]["odds"]) for i in ids]
        risky = sum(1 for l in legs if l["verdict"] == "RISKY")
        return (all(l["verdict"] != "AVOID" for l in legs) and risky <= 1
                and valid_combo(legs))

    allowed = [i for i, c in short.items() if c["verdict"] in ("AGREE", "RISKY")]
    best, best_score = [], 0
    pool = sorted(allowed, key=lambda i: short[i]["blend"], reverse=True)[:45]
    for size in range(1, CONFIG["max_legs"] + 1):
        for combo in itertools.combinations(pool, size):
            if usable(combo) and chance(combo) > best_score:
                best, best_score = list(combo), chance(combo)
    # Shadow strategy "edge_first": the allowed ticket with the best expected return
    # (chance x odds) instead of the best chance. Logged only, never placed.
    edge_best, edge_score = [], 0
    for size in range(1, CONFIG["max_legs"] + 1):
        for combo in itertools.combinations(pool, size):
            if usable(combo):
                value = chance(combo)
                for i in combo:
                    value *= short[i]["odds"]
                if value > edge_score:
                    edge_best, edge_score = list(combo), value
    # Expected return after tax (the live rule since 6 Nov), at the average price and,
    # for the "tax_best" shadow, at the best listed price.
    tax_pool = sorted(allowed, key=lambda i: short[i]["blend_power"] * short[i]["odds"],
                      reverse=True)[:45]
    def in_tier(ids, markets):
        return markets is None or all(short[i].get("market", "h2h") in markets for i in ids)

    def total_of(ids, odds_key="odds"):
        return round(math.prod(short[i].get(odds_key) or short[i]["odds"] for i in ids), 2)

    def search_tax(markets, cap=None):
        """Best allowed ticket by taxed return at the average and at the best prices;
        cap leaves out tickets with higher total odds (the "tight_ticket" shadows)."""
        t_ids, t_score, b_ids, b_value = [], None, [], None
        for size in range(1, CONFIG["max_legs"] + 1):
            for combo in itertools.combinations(tax_pool, size):
                if not in_tier(combo, markets):
                    continue
                if usable(combo) and not (cap and total_of(combo) > cap):
                    value = taxed(combo)
                    if t_score is None or value > t_score:
                        t_ids, t_score = list(combo), value
                if usable_best(combo) and not (cap and total_of(combo, "best_odds") > cap):
                    value = taxed(combo, "best_odds")
                    if b_value is None or value > b_value:
                        b_ids, b_value = list(combo), value
        return t_ids, t_score, b_ids, b_value

    # 17 Nov review (owner's win-rate goal): the real ticket is built from the highest-hit-rate
    # bet types first ("ticket_market_tiers", e.g. moneylines only, then moneylines + double
    # chance, then anything). Handicap and totals legs are coin flips (49-52% won) that drag a
    # ticket's win rate; the previous unrestricted rule is logged as the "prev_rule" shadow.
    prev_ids, prev_score, prev_best_ids, prev_best_value = search_tax(None)
    tier_used = None
    tax_ids, tax_score, best_ids, best_value = prev_ids, prev_score, prev_best_ids, prev_best_value
    for tier in CONFIG.get("ticket_market_tiers") or [None]:
        found = search_tax(tier)
        if found[0]:
            tax_ids, tax_score, best_ids, best_value = found
            tier_used = tier
            break
    RESEARCH["ticket_tier"] = tier_used
    ai_ok = bool(chosen and len(set(chosen)) == len(chosen)
                 and all(i in short for i in chosen) and usable(chosen))
    RESEARCH["ai_ticket"] = {"ids": chosen if ai_ok else [], "valid": ai_ok,
                             "chance": round(chance(chosen), 4) if ai_ok else None,
                             "best_ids": best, "best_chance": round(best_score, 4),
                             "edge_first_ids": edge_best,
                             "likely_ids": best,
                             "tax_ids": tax_ids,
                             "prev_tax_ids": prev_ids,
                             "tax_return": None if tax_score is None else round(tax_score, 4),
                             "ai_tax_return": round(taxed(chosen), 4) if ai_ok else None,
                             "tax_best_ids": best_ids,
                             "tax_best_return": (None if best_value is None
                                                 else round(best_value, 4))}
    answer_ids = list(chosen) if ai_ok else []
    if CONFIG.get("ticket_objective", "taxed_ev") == "taxed_ev" and tax_ids:
        if ai_ok and in_tier(chosen, tier_used) and taxed(chosen) >= tax_score - 0.005:
            source = "AI"
        else:
            chosen = tax_ids
            source = "AI verdicts, ticket built by the rules (best return after tax)"
    elif ai_ok and chance(chosen) >= best_score - 0.005:
        source = "AI"
    else:
        chosen = best
        source = "AI verdicts, ticket built by the rules"

    # "tight_ticket" (30 Nov evening review): the real rule, but total odds near the minimum
    # when the AI's verdicts allow it. Replays: about 0.5-1 point more win chance, because the
    # extra return the rule sees at longer totals mostly fades by kick-off. Where the real
    # ticket is already inside the cap, or nothing allowed fits it, the shadow equals the
    # usual ticket, so the two are compared on the same days.
    cap = CONFIG.get("tight_max_total_odds", 0)
    if cap and CONFIG.get("ticket_objective", "taxed_ev") == "taxed_ev" and chosen:
        capped_ids, _, capped_best, _ = search_tax(tier_used, cap)
        tight = list(chosen) if total_of(chosen) <= cap or not capped_ids else capped_ids
        tight_best = (best_ids if not capped_best
                      or (best_ids and total_of(best_ids, "best_odds") <= cap)
                      else capped_best)
        RESEARCH["ai_ticket"].update(tight_ids=tight, tight_best_ids=tight_best)

    lines, last = [], None
    for i, c in short.items():
        if c["event_id"] != last:
            last = c["event_id"]
            lines.append(f"<br><b>{html_lib.escape(c['home'])} v {html_lib.escape(c['away'])}</b> "
                         f"({html_lib.escape(c['league'])})")
        mark = "<b>ON TICKET</b> " if i in chosen else ""
        lines.append(f"{mark}{html_lib.escape(c['pick'])} @ {c['odds']:.2f}: <b>{c['verdict']}</b> "
                     f"(market {c['prob']:.0%}, AI {c['adj']:.0%}). "
                     f"{html_lib.escape(c['summary'])}")
    reason = html_lib.escape(str(answer.get("ticket_reason", ""))[:600])
    if source == "AI":
        why = f"<b>Why this ticket:</b> {reason}"
    else:
        # The rules replaced the AI's own combination; its reasoning is about other legs,
        # so it is labelled as such (9 Nov: the email explained a 2.60 ticket with Dallas
        # while the real ticket was 2.93 without it).
        gain = ("" if tax_score is None or not ai_ok else
                f" Expected return after tax: rules {tax_score:+.1%}, "
                f"AI's own {taxed(answer_ids):+.1%}.")
        rule = ("best expected return after the tax" if "after tax" in source
                else "highest chance")
        gain = gain if "after tax" in source else ""
        why = (f"<b>Why this ticket:</b> the rules picked the allowed combination with the "
               f"{rule} from the AI's verdicts." + gain
               + f"<br><small>The AI's own suggestion (not the ticket): {reason}</small>")
    analysis = (f"<p>{SCOUT_NOTE}</p><p>{why}</p><p>"
                + "<br>".join(lines) + "</p>" + SCOUT_EXTRA)

    global LAST_SHORT
    LAST_SHORT = (short, chosen)
    if not chosen:
        return None, analysis, "The AI found no ticket that passes its checks today."
    legs = sorted(({k: v for k, v in short[i].items()
                    if k not in ("adj", "blend", "blend_power")}
                   for i in chosen),
                  key=lambda c: c["start"])
    total, prob = 1.0, 1.0
    for leg in legs:
        total *= leg["odds"]
        prob *= leg["prob"]
    ticket = {"legs": legs, "total_odds": round(total, 2), "win_prob": round(prob, 4),
              "picked_by": source}
    return ticket, analysis, ""



# ---------------------------------------------------------------- main ----
def run(now=None, force=False, resend=False, preview=False):
    now = now or datetime.now(timezone.utc)
    local = now.astimezone(TZ)
    today = local.date().isoformat()
    state = json.loads(STATE_PATH.read_text())
    SCORES.clear()
    FETCHED_KEYS.clear()
    RAW_EVENTS.clear()

    if not force and not resend and not preview:
        if local.hour < CONFIG["send_hour_local"]:
            print(f"Too early ({local:%H:%M} local); nothing to do.")
            return False
        if state.get("last_run_date") == today:
            print("Already ran today; nothing to do.")
            return False

    if resend:
        # Send the report again for the newest open ticket without changing anything else.
        ticket = state["open_tickets"][-1] if state["open_tickets"] else None
        subject, html = build_email(state, [], ticket, "No open ticket.", local)
        send_email(subject, html)
        print(subject)
        STATE_PATH.write_text(json.dumps(state, indent=2) + "\n")
        return True

    if not preview:
        # GitHub Actions minutes used this month, for the email and the closing guard.
        import actions_budget
        actions_budget.measure(CONFIG, ACTIONS_USAGE_PATH, now)

    # A preview picks and emails a ticket but saves nothing and settles nothing.
    if not preview:
        try:
            fill_missing_scores(state, now)
        except Exception as exc:  # a second results source must never stop the run
            print(f"Fallback scores failed: {exc}")
    finished = [] if preview else settle(state, now)
    if not preview:
        settle_picks(now)
        settle_shadow(now)
    paper = bool(CONFIG.get("paper_mode"))
    stake = CONFIG["paper_stake"] if paper else stake_for(state["bankroll"])
    ticket, note = None, ""

    if stake:
        state["stopped"] = False
        cands = pick_ticket(now)
        result = ai_pick(cands, local)
        analysis = ""
        try:
            wide = wide_candidates()
        except Exception as exc:  # side tests must never stop the daily ticket
            print(f"Wide candidates failed: {exc}")
            wide = []
        if result is None:
            cands, wide = settleable(cands), settleable(wide)
        refresh_momentum(safe_pool(cands, wide), local.date())
        if result is None:
            picked = (build_fallback_ticket(cands, wide)
                      or (build_taxed_ticket(cands)
                          if CONFIG.get("ticket_objective", "taxed_ev") == "taxed_ev"
                          else None)
                      or build_ticket(cands))
            if picked:
                why = ""
                if not gemini_keys():
                    why = "no Gemini key"
                elif any(" 429" in line for line in AI_LOG):
                    why = "Gemini refused the web search (quota)"
                elif AI_LOG:
                    why = "Gemini did not answer"
                picked["picked_by"] = f"rules, AI unavailable ({why})" if why else "rules"
            note = "No combination of games fits the rules today."
        else:
            picked, analysis, note = result
        if picked:
            ticket = {"no": state["next_ticket_no"], "date": today, "created": iso(now),
                      "stake": stake, **picked}
            ticket["analysis"] = analysis or SCOUT_EXTRA
            if paper:
                ticket["paper"] = True
            state["next_ticket_no"] += 1
            if not paper:
                state["bankroll"] = round(state["bankroll"] - stake, 2)
            state["open_tickets"].append(ticket)
        elif analysis:
            note += analysis
        shadows = []
        try:
            shadows = shadow_tickets(cands, LAST_SHORT[0] if result is not None and LAST_SHORT
                                     else None, ticket, wide=wide)
        except Exception as exc:  # the experiment must never stop the daily ticket
            print(f"Shadow tickets failed: {exc}")
        shadows = active_shadows(shadows)
        SHADOW_TODAY[:] = shadows
        if not preview:
            try:
                save_odds_snapshot(today, now)
            except Exception as exc:
                print(f"Odds snapshot failed: {exc}")
            if shadows:
                log_shadow(today, shadows)
            mode = "paper" if paper else "real"
            number = ticket["no"] if ticket else ""
            if result is not None and LAST_SHORT:
                log_picks(number, mode, today, *LAST_SHORT)
            if RESEARCH or SCOUT_NOTE:
                folder = STATE_PATH.parent / "research"
                folder.mkdir(exist_ok=True)
                (folder / f"{today}.json").write_text(json.dumps(
                    {"ticket_no": number, "scout": SCOUT_NOTE, **RESEARCH}, indent=2) + "\n")
            elif ticket:
                log_picks(number, mode, today, {}, [], rules_legs=ticket["legs"])
            try:
                plan = write_sweep_plan(today, now)
                print(f"Kick-off sweep: {len(plan['slots'])} slots planned.")
            except Exception as exc:  # the experiment must never stop the daily ticket
                print(f"Sweep plan failed: {exc}")
    elif state["open_tickets"]:
        note = "The remaining money is on open tickets. Waiting for their results."
    else:
        note = ("The bankroll is below the minimum stake, so the run is over. "
                "Change the bankroll in data/state.json to start again.")

    # When the run is over, send one final email and then stay quiet.
    silent = state.get("stopped") and not finished and not ticket
    if not paper and not stake_for(state["bankroll"]) and not state["open_tickets"]:
        state["stopped"] = True

    state["last_run_date"] = today
    if not preview:
        measure_odds_credits(now)
    if not silent:
        subject, html = build_email(state, finished, ticket, note, local)
        if preview:
            subject = "PREVIEW, not counted | " + subject
            (ROOT / "data" / "preview.json").write_text(json.dumps(
                {"when": iso(now), "ticket": ticket, "note": note, "log": AI_LOG,
                 "shadow": shadow_rows(today, SHADOW_TODAY), "momentum": MOMENTUM_REPORT,
                 "credits_left": credits_left}, indent=2) + "\n")
        send_email(subject, html)
        print(subject)
    if not preview:
        STATE_PATH.write_text(json.dumps(state, indent=2) + "\n")
        # What the AI calls did on this run, for troubleshooting.
        (STATE_PATH.parent / "last_run.json").write_text(json.dumps(
            {"when": iso(now), "ai_log": [line[:700] for line in AI_LOG],
             "momentum": MOMENTUM_REPORT, "odds_requests_left": credits_left}, indent=2) + "\n")
    return True


def diagnose():
    """Check which Gemini models each key can use, with and without web search."""
    report = {}
    base = "https://generativelanguage.googleapis.com/v1beta/models"
    for number, key in enumerate(gemini_keys(), 1):
        entry = report.setdefault(f"key {number}", {})
        try:
            req = urllib.request.Request(f"{base}?pageSize=200", headers={"x-goog-api-key": key})
            with urllib.request.urlopen(req, timeout=60) as resp:
                names = [m["name"].split("/")[-1] for m in json.loads(resp.read())["models"]
                         if "generateContent" in m.get("supportedGenerationMethods", [])]
        except Exception as err:  # noqa: BLE001 - report whatever went wrong
            entry["list_error"] = str(err)
            continue
        flash = [n for n in names if "flash" in n and not any(
            w in n for w in ("image", "tts", "audio", "live", "preview", "exp"))]
        entry["models"] = flash
        for model in flash[:12]:
            for search in (False, True):
                payload = {"contents": [{"parts": [{"text": "Reply with the word OK."}]}]}
                if search:
                    payload["tools"] = [{"google_search": {}}]
                try:
                    req = urllib.request.Request(
                        f"{base}/{model}:generateContent", data=json.dumps(payload).encode(),
                        method="POST", headers={"x-goog-api-key": key,
                                                "Content-Type": "application/json"})
                    with urllib.request.urlopen(req, timeout=90) as resp:
                        resp.read()
                    outcome = "ok"
                except urllib.error.HTTPError as err:
                    detail = err.read().decode()
                    limit = re.search(r"limit: (\d+)", detail)
                    outcome = f"{err.code}" + (f" (limit {limit.group(1)})" if limit else "")
                except Exception as err:  # noqa: BLE001
                    outcome = str(err)[:80]
                entry[f"{model} {'with search' if search else 'plain'}"] = outcome
                time.sleep(2)
    (ROOT / "data" / "diagnose.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


def notify_changes():
    """Email the newest entry of CHANGES.md (sent when the review task changes the bot)."""
    path = ROOT / "CHANGES.md"
    text = path.read_text() if path.exists() else ""
    entries = re.split(r"(?m)^## ", text)[1:]
    if not entries:
        print("CHANGES.md has no entries.")
        return
    title, _, body = entries[0].partition("\n")
    html, in_list = [f"<h2>Bot update: {html_lib.escape(title.strip())}</h2>"], False
    for line in body.strip().splitlines():
        stripped = line.strip()
        if stripped.startswith(("- ", "* ")):
            if not in_list:
                html.append("<ul>")
                in_list = True
            html.append(f"<li>{html_lib.escape(stripped[2:])}</li>")
            continue
        if in_list:
            html.append("</ul>")
            in_list = False
        if stripped.startswith("### "):
            html.append(f"<h3>{html_lib.escape(stripped[4:])}</h3>")
        elif stripped:
            html.append(f"<p>{html_lib.escape(stripped)}</p>")
    if in_list:
        html.append("</ul>")
    html.append("<p><small>Full history: CHANGES.md and data/learning_log.md in the "
                "repository.</small></p>")
    send_email(f"Bot update: {title.strip()}", "\n".join(html))
    print(f"Sent: {title.strip()}")


if __name__ == "__main__":
    if "--diagnose" in sys.argv:
        diagnose()
        sys.exit()
    if "--closing-next" in sys.argv:
        wait = closing_next_wait()
        print("none" if wait is None else wait)
        sys.exit()
    if "--closing-chain" in sys.argv:
        link = 0
        if "--link" in sys.argv:
            link = int(sys.argv[sys.argv.index("--link") + 1] or 0)
        print("yes" if closing_chain_ok(chain=link, measure=True) else "no")
        sys.exit()
    if "--closing-plan" in sys.argv:
        print(*closing_plan())
        sys.exit()
    if "--closing" in sys.argv:
        window = None
        if "--window" in sys.argv:
            window = int(sys.argv[sys.argv.index("--window") + 1])
        capture_closing(window_minutes=window)
        sys.exit()
    if "--notify-changes" in sys.argv:
        notify_changes()
        sys.exit()
    made = run(force="--force" in sys.argv, resend="--resend" in sys.argv,
               preview="--preview" in sys.argv)
    if os.environ.get("GITHUB_OUTPUT"):
        # Lets the workflow start the closing watcher only after a real daily run, not
        # after the late backup runs that find the day already done (6 Nov: four of them
        # restarted the watcher and cancelled the running link).
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(f"made={'yes' if made else 'no'}\n")
