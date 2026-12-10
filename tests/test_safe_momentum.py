"""Shadow "safe_momentum": the safe single on momentum-tilted chances. Run: python tests/test_safe_momentum.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bot  # noqa: E402


def cand(eid, sel, odds, prob, sport="soccer_epl"):
    return {"event_id": eid, "market": "h2h", "sel": sel, "point": None, "pick": sel,
            "odds": odds, "best_odds": odds, "best_book": "x", "power_prob": prob,
            "prob": prob, "sport_key": sport, "start": "2026-12-11T18:00:00Z"}


pool = [cand("e1", "Alpha", 1.18, 0.84), cand("e2", "Beta", 1.22, 0.82),
        cand("e3", "Gamma", 1.12, 0.86, "basketball_ncaab")]
pool[2]["sharp"] = 0.83  # proportional chance used for basketball
saved = dict(bot.MOMENTUM)
try:
    bot.MOMENTUM.clear()
    assert bot.safe_momentum(pool) is None  # no signals: no shadow
    # Beta's price shortened before its last match: +0.6 x b 0.5 lifts 82% to about 86.1%.
    bot.MOMENTUM.update({("e2", "Beta"): 0.6, ("e1", "Alpha"): -0.6})
    legs = bot.safe_momentum(pool)
    assert [l["event_id"] for l in legs] == ["e2"], legs
    assert legs[0]["prob"] == 0.82 and legs[0]["odds"] == 1.22, legs  # untilted chance kept
    assert legs[0]["momentum"] == 0.6
    # Without the tilt Alpha (84%) is the most likely; Gamma counts at 83% (proportional).
    assert bot.build_safe_single(pool, chance="calibrated")[0]["event_id"] == "e1"
    sc = dict(bot.shadow_tickets(pool, wide=[]))
    assert sc["safe_momentum"][0]["event_id"] == "e2", sc.get("safe_momentum")
    assert sc["safe_cal"][0]["event_id"] == "e1", sc["safe_cal"]
    assert "safe_momentum" in bot.SHADOW_LEGS_CLV and "safe_momentum" in bot.CLOSING_TIERS[1]
finally:
    bot.MOMENTUM.clear()
    bot.MOMENTUM.update(saved)
print("safe momentum tests passed")
