"""Read-time correction of the handball chances recorded up to 1 Dec 2026.

Until then the bot took Pinnacle's two-way handball price as the chance to win. That price
is voided on a draw (no draw is offered), so it is the chance to win IF there is no draw;
the other bookmakers' three-way prices put the draw at about 7%. bot.candidates_from_event
now multiplies by the chance of no draw. Recorded rows are never edited: the reports call
correct() on the rows they read, with each match's own draw chance from the odds archive.
"""
import functools
import gzip
import json
from pathlib import Path

# Rows dated up to this day were written by the old code. No handball match was priced on
# 1 Dec, the day of the fix, so nothing the new code writes can be corrected a second time.
LAST_OLD_DATE = "2026-11-30"
FALLBACK = (0.092, 0.073)  # mean (proportional, power) draw chance of the 23 archived matches

# Which de-margining a recorded chance used decides which draw chance corrects it. These
# shadow strategies logged power-method chances; all others logged proportional ones.
POWER_SHADOWS = {"tax_market", "veto_ticket", "veto_ticket_best", "h2h_ticket",
                 "h2h_ticket_best", "old_shortlist", "lead_ticket", "lead_ticket_best",
                 "power_ticket", "power_value", "fav_flat", "fav_wide", "fav_agree", "banker",
                 "banker_double", "floor_ticket", "late_power", "late_wide", "late_sweep",
                 "late_floor", "late_ticket", "late_ticket_best"}
# Closing captures of these shadows hold power chances in close_sharp and open_sharp too.
POWER_SOURCES = {"power_value", "fav_flat", "fav_wide", "fav_agree", "banker", "banker_double"}


def is_handball(row):
    return str(row.get("sport_key", "")).startswith("handball") or row.get("sport") == "Handball"


@functools.lru_cache(maxsize=4)
def draw_chances(odds_dir):
    """event id -> (proportional, power) draw chance from its first archived prices, for
    events where some bookmaker quoted two outcomes and most quoted three."""
    import bot
    out = {}
    for path in sorted(Path(odds_dir).glob("*.json.gz")):
        try:
            with gzip.open(path, "rt") as fh:
                events = json.load(fh).get("events", [])
        except (OSError, ValueError):
            continue
        for e in events:
            if e["id"] in out or not str(e.get("sport_key", "")).startswith("handball"):
                continue
            books = [{"markets": [{"key": "h2h", "outcomes": [
                {"name": n, "price": price} for n, _, price in m["h2h"]]}]}
                for m in e.get("books", {}).values() if "h2h" in m]
            draw = bot.h2h_standard({"bookmakers": books})[1]
            if draw:
                out[e["id"]] = draw
    return out


def _num(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def _put(row, field, value):
    row[field] = str(round(value, 4))


def _scale(row, field, factor):
    value = _num(row.get(field))
    if value is not None:
        _put(row, field, value * factor)


def correct(rows, kind, odds_dir):
    """Copies of the rows with old handball match-winner chances turned into chances to win.

    kind: "picks", "shadow" or "closing". Only chances that came from Pinnacle are changed
    (a pick's AI chance moves by the same amount as its base, keeping its disagreement).
    Draw rows and double chance were never taken from the two-way price."""
    old = [r for r in rows if is_handball(r) and r.get("market") == "h2h"
           and r.get("sel") != "Draw" and str(r.get("date", "")) <= LAST_OLD_DATE]
    if not old:
        return rows
    draws = draw_chances(str(odds_dir))
    wanted = {id(r) for r in old}
    out = []
    for r in rows:
        if id(r) not in wanted:
            out.append(r)
            continue
        r = dict(r)
        prop, power = draws.get(r.get("event_id"), FALLBACK)
        if kind == "picks":
            if r.get("sharp_book") == "pinnacle":
                base = _num(r.get("sharp_chance"))
                if base is not None:
                    ai = _num(r.get("ai_chance"))
                    if ai is not None:
                        _put(r, "ai_chance", max(0.01, ai - base * prop))
                    for field in ("market_chance", "sharp_chance"):
                        _scale(r, field, 1 - prop)
                    odds, chance = _num(r.get("odds")), _num(r.get("sharp_chance"))
                    if odds and r.get("edge") not in (None, ""):
                        _put(r, "edge", chance * odds - 1)
                    best = _num(r.get("best_odds"))
                    if best and r.get("best_edge") not in (None, ""):
                        _put(r, "best_edge", chance * best - 1)
        elif kind == "shadow":
            _scale(r, "fair_chance", 1 - (power if r.get("strategy") in POWER_SHADOWS else prop))
            chance, odds = _num(r.get("fair_chance")), _num(r.get("odds"))
            if chance is not None and odds and r.get("edge") not in (None, ""):
                _put(r, "edge", chance * odds - 1)
        elif kind == "closing":
            if r.get("close_book") == "pinnacle":
                _scale(r, "close_power", 1 - power)
                sharp_draw = power if r.get("source") in POWER_SOURCES else prop
                _scale(r, "close_sharp", 1 - sharp_draw)
                _scale(r, "open_sharp", 1 - sharp_draw)
                if r.get("move") not in (None, "") and _num(r.get("open_sharp")) is not None \
                        and _num(r.get("close_sharp")) is not None:
                    _put(r, "move", _num(r["close_sharp"]) - _num(r["open_sharp"]))
                close, odds = _num(r.get("close_sharp")), _num(r.get("open_odds"))
                if close is not None and odds:
                    _put(r, "clv", odds * close - 1)
        out.append(r)
    return out
