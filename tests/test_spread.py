"""Tests for the point-spread half of the college basketball chance (no network)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bot


def event(line=-14.5, sport="basketball_ncaab", sharp_line=True):
    def book(key, point):
        return {"key": key, "markets": [
            {"key": "h2h", "outcomes": [{"name": "A", "price": 1.08}, {"name": "B", "price": 8.0}]},
            {"key": "spreads", "outcomes": [{"name": "A", "point": point, "price": 1.91},
                                            {"name": "B", "point": -point, "price": 1.91}]}]}
    books = [book(f"soft{i}", line) for i in range(6)]
    if sharp_line:
        books.append(book("pinnacle", line))
    return {"id": "e", "sport_key": sport, "home_team": "A", "away_team": "B",
            "commence_time": "2026-12-20T20:00:00Z", "bookmakers": books}


def h2h(ev, side="A"):
    cands = bot.candidates_from_event(ev, max_odds=20, min_odds=1.01)
    return next(c for c in cands if c["market"] == "h2h" and c["sel"] == side)


fav = h2h(event())
phi = 0.5 * (1 + math.erf(14.5 / 11 / math.sqrt(2)))
assert math.isclose(fav["spread_prob"], phi, abs_tol=1e-9), fav["spread_prob"]
assert math.isclose(h2h(event(), "B")["spread_prob"], 1 - phi, abs_tol=1e-9)
assert math.isclose(bot.calibrated_prob(fav), (bot.blended_prob(fav) + phi) / 2)
# Without a sharp line the books' average is used; another sport is left alone.
assert math.isclose(h2h(event(sharp_line=False))["spread_prob"], phi, abs_tol=1e-9)
assert "spread_prob" not in h2h(event(sport="basketball_nba"))
# A line far from the win price is stale: ignored.
odd = h2h(event(line=-2.5))
assert bot.calibrated_prob(odd) == bot.blended_prob(odd)
# The bigger spread wins the pick at equal win prices; the control ignores it.
small = dict(h2h(event(line=-13.5)), event_id="small")
big = dict(h2h(event(line=-18.5)), event_id="big")
assert bot.build_safe_single([small, big], chance="calibrated")[0]["event_id"] == "big"
assert bot.blended_prob(small) == bot.blended_prob(big)
shadows = dict(bot.shadow_tickets([small, big]))
assert shadows["safe_cal"][0]["event_id"] == "big" and "safe_nospread" in shadows
assert "safe_nospread" in bot.CLOSING_TIERS[1] and "safe_nospread" in bot.SHADOW_LEGS_CLV
assert "safe_nospread" in bot.SHADOW_NAMES
print("all spread tests passed")
