"""safe_deep shadow (24 Dec 2026): the safe single only on days with 3+ matches at 85%+.
Run: python tests/test_safe_deep.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bot  # noqa: E402


def cand(eid, odds, prob):
    return {"event_id": eid, "market": "h2h", "sel": eid, "point": None, "pick": eid,
            "odds": odds, "best_odds": odds, "best_book": "x", "power_prob": prob,
            "prob": prob, "sport_key": "soccer_epl", "start": "2026-12-25T18:00:00Z"}


deep = [cand("a", 1.10, 0.90), cand("b", 1.12, 0.88), cand("c", 1.15, 0.86), cand("d", 1.5, 0.60)]
thin = [cand("a", 1.10, 0.90), cand("b", 1.30, 0.80), cand("c", 1.5, 0.60)]
assert bot.deep_day(deep) and not bot.deep_day(thin)
assert bot.deep_day(thin, need=1) and not bot.deep_day(deep, need=4)
# The same match twice counts once.
assert not bot.deep_day([cand("a", 1.10, 0.90), cand("a", 1.11, 0.89), cand("b", 1.1, 0.9)])
names = dict(bot.shadow_tickets(deep))
assert names["safe_deep"][0]["event_id"] == "a", names.get("safe_deep")
assert names["safe_cal"][0]["event_id"] == "a"
assert "safe_deep" not in dict(bot.shadow_tickets(thin))
assert "safe_deep" in bot.SHADOW_NAMES
assert "safe_deep" in bot.SHADOW_LEGS_CLV
print("test_safe_deep OK")
