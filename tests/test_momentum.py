"""Price momentum from the previous match, the "momentum_tilt" shadow and the filter for bets
nothing can settle (8 Dec 2026 evening review). Run: python tests/test_momentum.py"""
import math
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import audit  # noqa: E402
import bot  # noqa: E402
import momentum as M  # noqa: E402

tmp = Path(tempfile.mkdtemp())
bot.STATE_PATH = tmp / "state.json"
bot.PICKS_PATH = tmp / "picks.csv"
bot.CLOSING_PATH = tmp / "closing.csv"
bot.SHADOW_PATH = tmp / "shadow.csv"
bot.CONFIG.update(min_total_odds=2.5, max_total_odds=3.5, tight_max_total_odds=2.65,
                  min_leg_odds=1.2, max_leg_odds=2.0, max_legs=3, retired_shadows=[])

# ---- names: aliases and common suffixes, never a guess by similarity
teams = ["Man City", "Man United", "Nott'm Forest", "Dundee", "Dundee United", "Paris SG",
         "Paris FC", "Ath Madrid", "Leeds", "Sheffield United", "Sheffield Weds", "FC Koln"]
for api, fd in (("Manchester United", "Man United"), ("Nottingham Forest", "Nott'm Forest"),
                ("Dundee FC", "Dundee"), ("Dundee United", "Dundee United"),
                ("Paris Saint Germain", "Paris SG"), ("Paris FC", "Paris FC"),
                ("Atlético Madrid", "Ath Madrid"), ("Leeds United", "Leeds"),
                ("Sheffield Wednesday", "Sheffield Weds"), ("1. FC Köln", "FC Koln")):
    assert M.match_team(api, teams) == fd, (api, M.match_team(api, teams))
assert M.match_team("Erzurum BB", ["Erzurumspor"]) == "Erzurumspor"
assert M.match_team("Olympiakos Piraeus", ["Olympiakos", "PAOK"]) == "Olympiakos"
assert M.match_team("Manchester", teams) is None
assert M.match_team("Real Madrid", teams) is None

# ---- parsing and the previous match
CSV = ("﻿Div,Date,HomeTeam,AwayTeam,FTR,B365H,B365D,B365A,B365CH,B365CD,B365CA\n"
       "E0,20/11/2026,Alpha,Beta,H,2.00,3.50,3.80,1.70,3.80,5.00\n"      # money came for Alpha
       "E0,21/11/2026,Gamma,Delta,D,2.00,3.50,3.80,2.30,3.40,3.10\n"     # money left Gamma
       "E0,27/11/2026,Epsilon,Zeta,A,2.00,3.50,3.80,,,\n"                # no closing price
       "E0,28/11/2026,Beta,Gamma,,2.00,3.50,3.80,1.70,3.80,5.00\n")      # not played yet
matches = M.parse(CSV)
assert len(matches) == 3 and matches[0]["day"] == date(2026, 11, 20)
moves = M.team_moves(matches)
assert moves["Alpha"][1] > 0 > moves["Beta"][1] and moves["Gamma"][1] < 0 < moves["Delta"][1]
assert moves["Epsilon"] == (date(2026, 11, 27), None)  # known to have played: no older move
assert M.team_moves(matches, before=date(2026, 11, 21)).keys() == {"Alpha", "Beta"}
assert M.season_code(date(2026, 12, 8)) == "2627" and M.season_code(date(2027, 5, 1)) == "2627"


def cand(eid, home, away, sel, prob, odds, sport="soccer_epl", start="2026-12-05T15:00:00Z"):
    return {"event_id": eid, "market": "h2h", "sel": sel, "point": None, "pick": sel,
            "home": home, "away": away, "odds": odds, "best_odds": odds, "best_book": "x",
            "power_prob": prob, "prob": prob, "sharp": prob, "sharp_power": prob,
            "sport_key": sport, "start": start}


c = [cand("e1", "Alpha", "Gamma", "Alpha", 0.600, 1.60),
     cand("e2", "Beta", "Delta", "Delta", 0.600, 1.60),
     cand("e3", "Gamma", "Delta", "Gamma", 0.605, 1.60),   # weakest signal, best price chance
     cand("e4", "Alpha", "Epsilon", "Alpha", 0.600, 1.60),  # Epsilon: no usable last match
     cand("t1", "P", "Q", "P", 0.7, 1.4, sport="tennis_atp_aus_open")]
found, report = M.signals(c, {"soccer_epl": matches})
assert report["fixtures"] == 4 and report["with_signal"] == 3 and report["unmatched"] == []
assert found[("e1", "Alpha")] == -found[("e1", "Gamma")] > 0
assert found[("e3", "Gamma")] < 0 and ("e4", "Alpha") not in found
# an old match says nothing; an unmatched name is reported
late = [cand("e9", "Alpha", "Gamma", "Alpha", 0.6, 1.6, start="2027-02-01T15:00:00Z"),
        cand("e8", "Nobody", "Gamma", "Nobody", 0.6, 1.6)]
f2, r2 = M.signals(late, {"soccer_epl": matches})
assert f2 == {} and r2["unmatched"] == ["soccer_epl: Nobody"]

tilted = M.tilt(c, found, {"b": 0.2})
x = found[("e1", "Alpha")]
want = 1 / (1 + math.exp(-(math.log(0.6 / 0.4) + 0.2 * x)))
assert abs(tilted[0]["power_prob"] - want) < 1e-9 and tilted[0]["power_prob"] > 0.6
assert tilted[2]["power_prob"] < 0.605 and tilted[3] is c[3] and c[0]["power_prob"] == 0.6

# ---- the ticket: chosen on corrected chances, recorded with Pinnacle's
bot.MOMENTUM.clear()
bot.MOMENTUM.update(found)
bot.CONFIG["momentum"] = {"b": 0.2, "real_ticket": False}
football = c[:4]
plain = {l["event_id"] for l in bot.build_max_chance_ticket(football)}
assert "e3" in plain
legs = bot.momentum_ticket(football)
assert {l["event_id"] for l in legs} != plain and "e3" not in {l["event_id"] for l in legs}
assert all(l["power_prob"] == l["sharp_power"] for l in legs)
assert {l["event_id"] for l in bot.build_fallback_ticket(football)["legs"]} == plain
bot.CONFIG["momentum"]["real_ticket"] = True
assert {l["event_id"] for l in bot.build_fallback_ticket(football)["legs"]} == {
    l["event_id"] for l in legs}
bot.write_picks([])
shadows = dict(bot.shadow_tickets(football))
assert {l["event_id"] for l in shadows["momentum_tilt"]} == {l["event_id"] for l in legs}
assert "momentum_tilt" in bot.SHADOW_NAMES and "momentum_tilt" in bot.SHADOW_LEGS_CLV
assert "momentum_tilt" in audit.TICKET_STRATEGIES
assert ("momentum_tilt", "max_chance") in audit.EXPERIMENT_PAIRS
bot.MOMENTUM.clear()
assert "momentum_tilt" not in dict(bot.shadow_tickets(football))
assert {l["event_id"] for l in bot.build_fallback_ticket(football)["legs"]} == plain


# ---- fetching: a missing file or a broken one changes nothing
def broken(url):
    raise OSError("403")


M.download = broken
assert M.load(["soccer_epl", "basketball_nba"], date(2026, 12, 8)) == {}
bot.refresh_momentum(c, date(2026, 12, 8))
assert bot.MOMENTUM == {}
asked = []
M.download = lambda url: asked.append(url) or CSV
bot.refresh_momentum(c, date(2026, 12, 8))
assert asked == ["https://www.football-data.co.uk/mmz4281/2627/E0.csv"] and bot.MOMENTUM

# ---- no tennis without a way to settle it
bot.CONFIG["no_score_without_ai"] = ["tennis_"]
assert [x["event_id"] for x in bot.settleable(c)] == ["e1", "e2", "e3", "e4"]
bot.CONFIG["no_score_without_ai"] = []
assert len(bot.settleable(c)) == 5

# ---- the re-test: the signal uses only earlier days
second = CSV.replace("11/2026", "12/2026").replace("2.00,3.50,3.80", "1.60,4.00,5.50")
rows = M.season_rows(matches + M.parse(second))
assert rows and all(set(r) == {"x", "p", "close", "won"} for r in rows)
assert M.thirds(rows) is None
(top, bottom, gap, z) = M.thirds([{"x": i % 3 - 1, "p": 0.5, "close": 0.5,
                                   "won": int(i % 3 == 2)} for i in range(90)])
assert top[1] == 0.5 and bottom[1] == -0.5 and gap == 1.0 and z > 5
print("momentum tests passed")
