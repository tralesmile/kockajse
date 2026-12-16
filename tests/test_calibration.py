"""Basketball match winners use the proportional chance (9 Dec 2026 evening review).
Run: python tests/test_calibration.py"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bot  # noqa: E402
import scoreboard  # noqa: E402


def cand(eid, sport, odds, power, sharp, market="h2h"):
    return {"event_id": eid, "market": market, "sel": eid, "point": None, "pick": eid,
            "home": "H", "away": "A", "odds": odds, "best_odds": odds, "best_book": "x",
            "power_prob": power, "sharp_power": power, "sharp": sharp, "consensus": sharp,
            "prob": sharp, "sport_key": sport, "start": "2026-12-09T18:00:00Z"}


# calibrated_prob: basketball h2h -> proportional sharp; football and other markets -> power.
b = cand("b", "basketball_nba", 1.11, 0.905, 0.880)
f = cand("f", "soccer_epl", 1.12, 0.890, 0.870)
assert bot.calibrated_prob(b) == 0.880
assert bot.calibrated_prob(f) == 0.890
assert bot.calibrated_prob(dict(b, market="spreads")) == 0.905
assert bot.calibrated_prob(dict(b, sharp=None, consensus=0.87)) == 0.87

# Same day: the power rule takes the basketball favourite, the calibrated rule the football one.
assert bot.build_safe_single([b, f], chance="power")[0]["event_id"] == "b"
legs = bot.build_safe_single([b, f], chance="calibrated")
assert legs[0]["event_id"] == "f" and legs[0]["prob"] == 0.890, legs
# 16 Dec: college basketball uses the average of the two chances; the old rule is the control.
n = dict(b, sport_key="basketball_ncaab", event_id="n")
assert math.isclose(bot.calibrated_prob(n), 0.8925) and bot.proportional_prob(n) == 0.880
assert bot.calibrated_prob(dict(n, market="spreads")) == 0.905
assert bot.build_safe_single([n, f], chance="calibrated")[0]["event_id"] == "n"
assert bot.build_safe_single([n, f], chance="proportional")[0]["event_id"] == "f"
sh = dict(bot.shadow_tickets([n, f]))
assert sh["safe_cal"][0]["event_id"] == "n" and sh["safe_prop"][0]["event_id"] == "f"
assert "safe_prop" in bot.CLOSING_TIERS[1] and "safe_prop" in bot.SHADOW_LEGS_CLV
college = {"market": "h2h", "sport_key": "basketball_ncaab", "close_power": "0.9",
           "close_prop": "0.87"}
assert math.isclose(scoreboard.basketball_chance(college, 0.9), 0.885)
no_prop = dict(college, close_prop="")
assert scoreboard.power_to_proportional(0.9) < scoreboard.basketball_chance(no_prop, 0.9) < 0.9
for p in (0.75, 0.9, 0.95):
    assert math.isclose(scoreboard.power_to_proportional(scoreboard.power_from_proportional(p)),
                        p, abs_tol=1e-6)
# The configured real ticket uses calibrated chances.
assert bot.CONFIG["real_ticket"].get("chance") == "calibrated"
assert bot.build_fallback_ticket([b, f])["legs"][0]["event_id"] == "f"
# Floor applies to the calibrated chance.
assert bot.build_safe_single([dict(b, sharp=0.69, consensus=0.69, power_prob=0.72)],
                             chance="calibrated") is None

# Both shadows are logged every day.
names = [n for n, _ in bot.shadow_tickets([b, f])]
assert "safe_cal" in names and "safe_power" in names, names
sc = dict(bot.shadow_tickets([b, f]))
assert sc["safe_cal"][0]["event_id"] == "f" and sc["safe_power"][0]["event_id"] == "b"

# Closing rows keep the proportional chance.
row = bot.closing_row({"date": "2026-12-09", "event_id": "b", "sport_key": "basketball_ncaab",
                       "match": "H v A", "market": "h2h", "sel": "b", "point": "", "pick": "b",
                       "start": "2026-12-09T18:00:00Z", "odds": 1.11, "fair_chance": 0.905},
                      dict(b, sharp_book="pinnacle"), bot.parse_time("2026-12-09T17:30:00Z"), "banker")
assert row["close_prop"] == 0.88 and row["close_power"] == 0.905, row

# Scoreboard: power -> proportional conversion is exact for a two-way price.
for o in ((1.10, 7.0), (1.25, 4.0), (1.5, 2.6)):
    inv = [1 / x for x in o]
    m = sum(inv) - 1
    pw = bot.power_devig(list(o))[0]
    assert math.isclose(scoreboard.power_to_proportional(pw, m), inv[0] / sum(inv), abs_tol=1e-6)
base = {"market": "h2h", "sport_key": "basketball_nba", "close_power": "0.9"}
assert scoreboard.basketball_chance(dict(base, close_prop="0.87"), 0.9) == 0.87
assert scoreboard.basketball_chance(base, 0.9) < 0.9
assert scoreboard.basketball_chance(dict(base, sport_key="soccer_epl"), 0.9) == 0.9
assert scoreboard.basketball_chance(dict(base, market="spreads"), 0.9) == 0.9
assert scoreboard.basketball_chance({"market": "h2h", "sport_key": "basketball_nba",
                                     "close_sharp": "0.88", "source": "pick"}, 0.88) == 0.88
print("calibration tests passed")

# Late power shadows: basketball legs scored at the proportional chance, football unchanged.
rows = [{"shadow_id": "x", "strategy": "late_wide", "date": "d", "event_id": "e", "market": "h2h",
         "sel": "s", "point": "", "odds": "1.2", "fair_chance": "0.85", "result": "won",
         "sport_key": sk} for sk in ("basketball_ncaab",)]
rows += [dict(rows[0], shadow_id="y", sport_key="soccer_epl")]
bets = {b["shadow_id"]: b for b in scoreboard.score_bets(rows, [], 0.15)}
assert bets["x"]["chance"] < 0.85 and bets["y"]["chance"] == 0.85, bets
print("late calibration tests passed")
