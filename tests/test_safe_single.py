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
cands = [cand("a", 1.15, 0.83), cand("b", 1.04, 0.93),      # b pays too little (below 1.05)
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
# 10 Dec review: the ticket list stops at 1.20, the wide list holds the 1.10-1.20 favourites.
ticket_list = [cand("bour", 1.25, 0.79), cand("juve", 1.26, 0.78)]
wide_list = [cand("rsoc", 1.13, 0.876), cand("bour", 1.25, 0.79), cand("low", 1.06, 0.95)]
pool = bot.safe_pool(ticket_list, wide_list)
assert sorted(c["event_id"] for c in pool) == ["bour", "juve", "low", "rsoc"], pool
t = bot.build_fallback_ticket(ticket_list, wide_list)
assert t["legs"][0]["event_id"] == "low" and t["total_odds"] == 1.06, t
assert bot.build_fallback_ticket(ticket_list)["legs"][0]["event_id"] == "bour"
sc = dict(bot.shadow_tickets(ticket_list, wide=wide_list))
# 14 Dec review: floor 1.05; the old 1.10 floor runs beside it.
assert sc["safe_cal"][0]["event_id"] == "low", sc["safe_cal"]
assert sc["safe_110"][0]["event_id"] == "rsoc", sc["safe_110"]
assert "safe_110" in bot.CLOSING_TIERS[1] and "safe_110" in bot.SHADOW_LEGS_CLV
# Weak-day warning: only for a single below the config threshold.
assert "Weaker day" in bot.weak_day_line({"legs": [{}], "win_prob": 0.79})
assert bot.weak_day_line({"legs": [{}], "win_prob": 0.90}) == ""
assert "most days reach 90%" in bot.weak_day_line({"legs": [{}], "win_prob": 0.89})
assert bot.weak_day_line({"legs": [{}, {}], "win_prob": 0.38}) == ""
print("safe single tests passed")
