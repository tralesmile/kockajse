"""The "league_tilt" shadow: max_chance with a small chance bonus for leagues whose favourites
beat the sharp price in the 7-season backtest. Run: python tests/test_league_tilt.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import audit  # noqa: E402
import bot  # noqa: E402


def cand(eid, odds, prob, sport):
    return {"event_id": eid, "market": "h2h", "sel": eid, "point": None, "pick": eid,
            "odds": odds, "best_odds": odds, "best_book": "x", "power_prob": prob,
            "prob": prob, "sharp": prob, "sharp_power": prob, "sport_key": sport,
            "start": "2026-12-08T18:00:00Z"}


bot.CONFIG.update(min_total_odds=2.5, max_total_odds=3.5, tight_max_total_odds=2.65,
                  min_leg_odds=1.2, max_leg_odds=2.0, max_legs=3,
                  league_tilt={"soccer_turkey_super_league": 0.03})
assert "league_tilt" in bot.SHADOW_NAMES and "league_tilt" in bot.SHADOW_LEGS_CLV
assert "league_tilt" in audit.TICKET_STRATEGIES
assert "league_tilt" not in bot.CONFIG["retired_shadows"]
assert bot.CONFIG["league_tilt"], "config.json must carry the tilt"

c = [cand("a", 1.60, 0.600, "soccer_epl"), cand("b", 1.60, 0.600, "soccer_epl"),
     cand("t1", 1.60, 0.590, "soccer_turkey_super_league"),
     cand("t2", 1.60, 0.590, "soccer_turkey_super_league")]
# Plain: the EPL pair; tilted: the Turkish pair (0.59+0.03 beats 0.60).
assert sorted(l["event_id"] for l in bot.build_max_chance_ticket(c)) == ["a", "b"]
tilted = bot.tilt_candidates(c)
assert abs(tilted[2]["power_prob"] - 0.62) < 1e-9 and tilted[0]["power_prob"] == 0.6
assert c[2]["power_prob"] == 0.59, "input must not be modified"
assert sorted(l["event_id"] for l in bot.build_max_chance_ticket(tilted)) == ["t1", "t2"]
# Non-moneyline candidates and unknown leagues are untouched; the probability is capped.
tot = dict(cand("o", 1.9, 0.5, "soccer_turkey_super_league"), market="totals")
assert bot.tilt_candidates([tot])[0]["power_prob"] == 0.5
assert bot.tilt_candidates([cand("z", 1.2, 0.96, "soccer_turkey_super_league")])[0]["power_prob"] == 0.97
# The shadow is produced next to max_chance.
short = {1: dict(c[0], verdict="AGREE", blend=0.6, blend_power=0.6)}
sh = dict(bot.shadow_tickets(c, short))
assert sorted(l["event_id"] for l in sh["league_tilt"]) == ["t1", "t2"]
assert sorted(l["event_id"] for l in sh["max_chance"]) == ["a", "b"]
print("league tilt tests passed")
