"""When the AI is unavailable the real ticket is the no-AI max_chance ticket (moneylines only).
Run: python tests/test_ai_fallback.py"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bot  # noqa: E402


def cand(eid, odds, prob, market="h2h"):
    return {"event_id": eid, "market": market, "sel": eid, "point": None, "pick": eid,
            "odds": odds, "best_odds": odds, "best_book": "x", "power_prob": prob,
            "prob": prob, "sharp_power": prob, "sport_key": "soccer_epl",
            "start": "2026-12-02T18:00:00Z"}


bot.CONFIG.update(min_total_odds=2.5, max_total_odds=3.5, tight_max_total_odds=2.65,
                  min_leg_odds=1.2, max_leg_odds=2.0, max_legs=3)
# Two coin-flip handicap/total legs look better to the old taxed rule than the moneylines.
cands = [cand("a", 1.60, 0.61), cand("b", 1.60, 0.61),
         cand("s", 1.86, 0.5413, "spreads"), cand("t", 1.85, 0.5429, "totals")]
t = bot.build_fallback_ticket(cands)
assert sorted(l["event_id"] for l in t["legs"]) == ["a", "b"], t
assert all(l["market"] == "h2h" for l in t["legs"])
assert 2.5 <= t["total_odds"] <= 2.65
assert abs(t["win_prob"] - round(0.61 * 0.61, 4)) < 1e-9
assert abs(t["total_odds"] - round(math.prod(l["odds"] for l in t["legs"]), 2)) < 1e-9
# No moneyline ticket fits: None, so the caller falls back to the old rules.
assert bot.build_fallback_ticket([cand("s", 1.86, 0.54, "spreads")]) is None
assert "gemini-3.5-flash-lite" in bot.CONFIG["gemini_search_models"]
print("test_ai_fallback ok")
