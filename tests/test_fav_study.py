"""Tests for fav_study.py (no network)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import fav_study as fs


def check(name, ok):
    if not ok:
        raise SystemExit(f"FAIL: {name}")
    print(f"ok: {name}")


check("american favourite", abs(fs.american(-400) - 1.25) < 1e-9)
check("american underdog", abs(fs.american("+300") - 4.0) < 1e-9)
check("american even", fs.american("EVEN") == 2.0)
check("american junk", fs.american("OFF") is None and fs.american(None) is None)

odds = {"items": [
    {"provider": {"name": "Book - Live Odds"}, "homeTeamOdds": {"moneyLine": -10000},
     "awayTeamOdds": {"moneyLine": 3000}},
    {"provider": {"name": "Book"},
     "homeTeamOdds": {"moneyLine": -900, "close": {"moneyLine": {"american": "-1000"}}},
     "awayTeamOdds": {"moneyLine": 600}}]}
check("live provider skipped, close preferred", fs.moneylines(odds) == ("Book", "-1000", 600))
check("no odds", fs.moneylines({}) is None)
lined = {"items": [dict(odds["items"][0], spread=-30.5, overUnder=160),
                   dict(odds["items"][1], spread=-12.5, overUnder=141.5)]}
check("spread and total from the moneyline provider", fs.point_lines(lined, "Book") == (-12.5, 141.5))
check("missing lines are blank", fs.point_lines(odds, "Book") == ("", ""))

row = {"league": "nba", "season": 2025, "date": "2025-01-01", "home_ml": "-1000",
       "away_ml": "650", "home_score": "90", "away_score": "80", "neutral": "0"}
f = fs.favourite(row)
check("favourite won", f["won"] == 1 and f["home"] == 1 and abs(f["odds"] - 1.1) < 1e-9)
check("power above proportional for a favourite", 0.87 < f["prop"] < f["power"] < 0.93)
check("upset", fs.favourite(dict(row, home_score="70"))["won"] == 0)
check("away favourite", fs.favourite(dict(row, home_ml="650", away_ml="-1000"))["won"] == 0)
check("one-sided prices rejected", fs.favourite(dict(row, away_ml="-1000")) is None)
rows = [row, dict(row, date="2025-01-02", home_score="10")]
text = fs.report(rows)
check("report has the safe single line", "| safe single | 2 | 50.0% |" in text)
print("all fav_study tests passed")
