"""The "max_chance" shadow: the most likely moneyline ticket from every fetched match, with
total odds near the minimum. Run: python tests/test_max_chance.py"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import audit  # noqa: E402
import bot  # noqa: E402


def cand(eid, odds, prob, best=None, market="h2h", sport="soccer_epl"):
    return {"event_id": eid, "market": market, "sel": eid, "point": None, "pick": eid,
            "odds": odds, "best_odds": best or odds, "best_book": "unibet_se",
            "power_prob": prob, "prob": prob, "sharp": prob, "sharp_power": prob,
            "sport_key": sport, "start": "2026-12-02T18:00:00Z"}


bot.CONFIG.update(min_total_odds=2.5, max_total_odds=3.5, tight_max_total_odds=2.65,
                  min_leg_odds=1.2, max_leg_odds=2.0, max_legs=3)
cands = [cand("a", 1.60, 0.60), cand("b", 1.60, 0.60),   # 2.56, chance .360
         cand("c", 1.80, 0.545), cand("d", 1.80, 0.545),  # 3.24 (over the cap)
         cand("e", 1.62, 0.57),
         cand("t", 1.60, 0.70, market="totals"),          # not a moneyline: ignored
         cand("x", 2.40, 0.50)]                           # over max_leg_odds: ignored
legs = bot.build_max_chance_ticket(cands)
assert sorted(l["event_id"] for l in legs) == ["a", "b"], legs
assert all("_p" not in l for l in legs)
total = math.prod(l["odds"] for l in legs)
assert 2.5 <= total <= 2.65
# Nothing inside the cap: the full range is used.
legs = bot.build_max_chance_ticket([cand("c", 1.80, 0.545), cand("d", 1.80, 0.545)])
assert sorted(l["event_id"] for l in legs) == ["c", "d"]
assert bot.build_max_chance_ticket([cand("a", 1.60, 0.60)]) is None
# Best prices: legs are priced at the best bookmaker.
legs = bot.build_max_chance_ticket([cand("a", 1.55, 0.60, 1.62), cand("b", 1.55, 0.60, 1.62)],
                                   "best_odds")
assert [l["odds"] for l in legs] == [1.62, 1.62]
# A match is used once.
legs = bot.build_max_chance_ticket([cand("a", 1.60, 0.60), dict(cand("a", 1.60, 0.39), sel="z"),
                                    cand("b", 1.60, 0.60)])
assert len({l["event_id"] for l in legs}) == len(legs)
# It is a shadow that looks beyond the AI's leagues, with closing prices captured.
wide = cands + [cand("far", 1.60, 0.64, sport="soccer_other")]
short = {1: dict(cands[0], verdict="AGREE", blend=0.6, blend_power=0.6)}
shadows = dict(bot.shadow_tickets(wide, short))
assert "far" in {l["event_id"] for l in shadows["max_chance"]}
assert "far" not in {l["event_id"] for l in shadows.get("tax_market", [])}
assert "max_chance" in bot.SHADOW_NAMES and "max_chance" in bot.SHADOW_LEGS_CLV
assert "max_chance" not in bot.CONFIG["retired_shadows"]
assert "max_chance" in audit.TICKET_STRATEGIES

print("max chance tests passed")
