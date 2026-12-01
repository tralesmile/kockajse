"""A two-way price of a three-way match (Pinnacle in handball) is voided on a draw, so it is
the chance to win if there is no draw. It must be turned into a chance to win, its price must
never count as a 1X2 price, and old logged chances are corrected only when read.
Run: python tests/test_draw_void.py"""
import gzip
import json
import math
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import audit  # noqa: E402
import bot  # noqa: E402
import draw_void  # noqa: E402

SOFT = ["unibet_se", "williamhill", "sport888", "betsson", "coolbet", "nordicbet"]
THREE = [("Home", 1.62), ("Away", 2.80), ("Draw", 8.5)]
TWO = [("Home", 1.46), ("Away", 2.69)]


def book(key, prices):
    return {"key": key, "markets": [{"key": "h2h", "outcomes": [
        {"name": n, "price": p} for n, p in prices]}]}


def event(books, sport="handball_germany_bundesliga", eid="h1"):
    return {"id": eid, "sport_key": sport, "home_team": "Home", "away_team": "Away",
            "commence_time": "2026-12-02T18:00:00Z", "bookmakers": books}


def by_sel(cands, market="h2h"):
    return {c["sel"]: c for c in cands if c["market"] == market}


soft = [book(k, THREE) for k in SOFT]
with_pin = event(soft + [book("pinnacle", TWO)])
standard, draw = bot.h2h_standard(with_pin)
assert standard == {"Home", "Away", "Draw"}
total = sum(1 / p for _, p in THREE)
assert math.isclose(draw[0], (1 / 8.5) / total)

got = by_sel(bot.candidates_from_event(with_pin, strict=False))
alone = by_sel(bot.candidates_from_event(event(soft), strict=False))
raw = (1 / 1.46) / (1 / 1.46 + 1 / 2.69)
home = got["Home"]
assert home["sharp_book"] == "pinnacle"
assert math.isclose(home["prob"], raw * (1 - draw[0])), home["prob"]
two_power = bot.power_devig([1.46, 2.69])[0]
assert math.isclose(home["sharp_power"], two_power * (1 - draw[1]))
assert abs(home["sharp_power"] - alone["Home"]["power_prob"]) < 0.05  # agrees with the 1X2 books
assert home["prob"] < raw - 0.04
# Pinnacle's two-way price is not a 1X2 price: not in the average, best price or book count.
assert home["odds"] == 1.62 and home["books"] == len(SOFT) and math.isclose(home["mean_odds"], 1.62)
assert math.isclose(home["consensus"], alone["Home"]["consensus"])
assert home["best_odds"] == 1.62 and home["best_book"] != "pinnacle"
assert home["edge"] < 0 and home["best_edge"] < 0  # no phantom value
assert got["Draw"]["sharp"] is None and got["Draw"]["books"] == len(SOFT)
assert set(by_sel(bot.candidates_from_event(with_pin, strict=False), "dc")) == {"1X", "X2", "12"}

# Where two outcomes are the norm (basketball), a three-way regulation price is left out.
two_books = [book(k, TWO) for k in SOFT + ["pinnacle"]]
plain = by_sel(bot.candidates_from_event(event(two_books, "basketball_nba"), strict=False))
mixed = by_sel(bot.candidates_from_event(
    event(two_books + [book("tipico_de", [("Home", 1.9), ("Away", 2.9), ("Draw", 15)])],
          "basketball_nba"), strict=False))
assert set(mixed) == {"Home", "Away"}
for sel in mixed:
    assert mixed[sel] == plain[sel]
# All three-way (soccer): unchanged, Pinnacle used as it is.
three = by_sel(bot.candidates_from_event(event(soft + [book("pinnacle", THREE)], "soccer_epl"),
                                         strict=False))
assert math.isclose(three["Home"]["prob"], (1 / 1.62) / total)
assert three["Home"]["books"] == len(SOFT) + 1
assert bot.h2h_standard(event([])) == (None, None)

# Old rows: corrected copies when read, with the match's own draw chance; originals untouched.
with tempfile.TemporaryDirectory() as tmp:
    books = {b["key"]: {"h2h": [[o["name"], None, o["price"]]
                                for o in b["markets"][0]["outcomes"]]}
             for b in with_pin["bookmakers"]}
    with gzip.open(Path(tmp) / "2026-11-29.json.gz", "wt") as fh:
        json.dump({"fetched": "2026-11-29T06:00:00Z", "events": [
            {"id": "h1", "sport_key": "handball_germany_bundesliga", "home": "Home",
             "away": "Away", "start": "2026-11-29T18:00:00Z", "books": books}]}, fh)
    base = {"date": "2026-11-29", "event_id": "h1", "sport_key": "handball_germany_bundesliga",
            "market": "h2h", "sel": "Home"}
    pick = dict(base, sharp_book="pinnacle", sharp_chance="0.8", market_chance="0.8",
                ai_chance="0.82", odds="1.3", edge="0.04", best_odds="", best_edge="")
    out = draw_void.correct([pick], "picks", tmp)[0]
    assert pick["sharp_chance"] == "0.8"  # the recorded row is untouched
    assert math.isclose(float(out["sharp_chance"]), 0.8 * (1 - draw[0]), abs_tol=1e-4)
    assert math.isclose(float(out["ai_chance"]) - float(out["sharp_chance"]), 0.02, abs_tol=2e-4)
    assert float(out["edge"]) < 0
    # Shadows and closing captures: the draw chance of the method each row was recorded with.
    shadow = dict(base, strategy="fav_wide", fair_chance="0.8", odds="1.3", edge="0.04")
    out = draw_void.correct([shadow], "shadow", tmp)[0]
    assert math.isclose(float(out["fair_chance"]), 0.8 * (1 - draw[1]), abs_tol=1e-4)
    out = draw_void.correct([dict(shadow, strategy="actual")], "shadow", tmp)[0]
    assert math.isclose(float(out["fair_chance"]), 0.8 * (1 - draw[0]), abs_tol=1e-4)
    power_close = dict(base, source="banker", close_book="pinnacle", close_power="0.82",
                       close_sharp="0.82", open_sharp="0.8", open_odds="1.3", move="0.02")
    out = draw_void.correct([power_close], "closing", tmp)[0]
    assert out["close_sharp"] == out["close_power"], out
    assert math.isclose(float(out["move"]), 0.02 * (1 - draw[1]), abs_tol=2e-4)
    close = dict(base, close_book="pinnacle", close_power="0.82", close_sharp="0.8",
                 open_sharp="0.79", open_odds="1.3", clv="0.04")
    out = draw_void.correct([close], "closing", tmp)[0]
    assert math.isclose(float(out["close_power"]), 0.82 * (1 - draw[1]), abs_tol=1e-4)
    assert float(out["clv"]) < 0
    # Not corrected: other sports, other markets, rows written after the fix, other books.
    later = dict(shadow, date="2026-12-01")
    football = dict(shadow, sport_key="soccer_epl")
    totals = dict(shadow, market="totals", sel="Over")
    for row in (later, football, totals):
        assert draw_void.correct([row], "shadow", tmp)[0] == row
    other = dict(close, close_book="matchbook")
    assert draw_void.correct([other], "closing", tmp)[0] == other
    # A match missing from the archive uses the mean draw chance.
    unknown = draw_void.correct([dict(shadow, event_id="zz")], "shadow", tmp)[0]
    assert math.isclose(float(unknown["fair_chance"]), 0.8 * (1 - draw_void.FALLBACK[1]),
                        abs_tol=1e-4)
    # The sanity check stays quiet on fixed prices.
    rows = audit.price_sanity(tmp, min_matches=1)
    assert rows and rows[0][0] == "Handball" and rows[0][2] < 1 and not rows[0][3], rows

# The fallback is the (proportional, power) mean of the archived matches, in that order.
means = list(draw_void.draw_chances(str(Path(__file__).resolve().parent.parent / "data" / "odds")).values())[:23]
for i in (0, 1):
    assert abs(sum(m[i] for m in means) / len(means) - draw_void.FALLBACK[i]) < 0.002

flagged = "\n".join(audit.sanity_markdown([("Handball", 23, 1.033, True)]))
assert "SUSPECT" in flagged and audit.sanity_markdown([]) == []

print("draw-void tests passed")
