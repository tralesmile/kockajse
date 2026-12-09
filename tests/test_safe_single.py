"""Real ticket rule "safe_single": the most likely moneyline single. Run: python tests/test_safe_single.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bot  # noqa: E402


def cand(eid, odds, prob, market="h2h"):
    return {"event_id": eid, "market": market, "sel": eid, "point": None, "pick": eid,
            "odds": odds, "best_odds": odds, "best_book": "x", "power_prob": prob,
            "prob": prob, "sport_key": "soccer_epl", "start": "2026-12-09T18:00:00Z"}


assert bot.CONFIG["real_ticket"]["rule"] == "safe_single"
cands = [cand("a", 1.15, 0.83), cand("b", 1.04, 0.93),      # b pays too little
         cand("c", 1.12, 0.86), cand("d", 1.30, 0.90, "dc"),  # dc ignored
         cand("e", 1.5, 0.60)]                                # chance below floor
legs = bot.build_safe_single(cands)
assert [l["event_id"] for l in legs] == ["c"], legs
t = bot.build_fallback_ticket(cands)
assert len(t["legs"]) == 1 and t["total_odds"] == 1.12 and t["win_prob"] == 0.86, t
# Nothing qualifies: fall back to the old max_chance rule (or None).
assert bot.build_safe_single([cand("e", 1.5, 0.60)]) is None
# Switch off restores the old rule.
saved = bot.CONFIG["real_ticket"]
bot.CONFIG["real_ticket"] = {"rule": "max_chance"}
assert bot.build_safe_single(cands) is None
bot.CONFIG["real_ticket"] = saved
print("safe single tests passed")
