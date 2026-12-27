"""safe_sure shadow (27 Dec 2026): the safe single only when its own chance is 85%+.
Run: python tests/test_safe_sure.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bot  # noqa: E402


def cand(eid, odds, prob):
    return {"event_id": eid, "market": "h2h", "sel": eid, "point": None, "pick": eid,
            "odds": odds, "best_odds": odds, "best_book": "x", "power_prob": prob,
            "prob": prob, "sport_key": "soccer_epl", "start": "2026-12-25T18:00:00Z"}


strong = [cand("a", 1.10, 0.90), cand("b", 1.5, 0.60)]
weak = [cand("a", 1.18, 0.82), cand("b", 1.5, 0.60)]
assert dict(bot.shadow_tickets(strong))["safe_sure"][0]["event_id"] == "a"
w = dict(bot.shadow_tickets(weak))
assert "safe_sure" not in w and "safe_cal" in w  # real rule still bets, gate abstains
assert "safe_sure" in bot.SHADOW_NAMES and "safe_sure" in bot.SHADOW_LEGS_CLV
print("test_safe_sure OK")
