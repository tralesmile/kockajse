import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bpi_study as b


def stats(value):
    return {"statistics": [{"name": "matchupQuality", "value": 30},
                           {"name": "gameProjection", "value": value}]}


assert b.projection({"homeTeam": stats(88.4)}) == 0.884
assert abs(b.projection({"homeTeam": {}, "awayTeam": stats("10")}) - 0.9) < 1e-9
assert b.projection({}) is None and b.projection({"homeTeam": stats("x")}) is None


def game(i, season, home_ml, away_ml, won, spread="-15"):
    return {"league": "mens-college-basketball", "season": season, "event_id": str(i),
            "date": f"{season}-01-{i % 28 + 1:02d}", "home_score": "80" if won else "60",
            "away_score": "70", "neutral": "0", "home_ml": home_ml, "away_ml": away_ml,
            "spread": spread}


rows = [game(i, str(2024 + i % 3), "-900" if i % 2 else "-400",
             "+600" if i % 2 else "+320", i % 9 != 0) for i in range(300)]
projections = [{"league": r["league"], "event_id": r["event_id"],
                "bpi_home": "0.9500" if int(r["event_id"]) % 9 else "0.6000",
                "modified": r["date"]} for r in rows]
favs = b.joined(rows, projections)
assert len(favs) == 300 and all(0.7 < f["price"] < 1 and f["late"] == 0 for f in favs)
# the away favourite gets the away side of the projection
away = b.joined([game(1, "2024", "+600", "-900", False, "15")], [dict(projections[1])])
assert abs(away[0]["bpi"] - 0.05) < 1e-9

# the fit recovers the direction of an informative projection, and the report has each part
weights = b.fit([b.features(f, True) for f in favs], [f["won"] for f in favs])
assert weights[2] > 0
lines, model = b.walk_forward(favs)
assert len(model) == 200 and lines[-1].startswith("| all tested | 200 ")
picks = b.day_picks(favs, "veto: BPI below price", model)
assert picks and all(f["bpi"] >= f["price"] for f in picks.values())
text = b.report(rows, projections)
assert "walk-forward fit" in text and "Out of season" in text
print("test_bpi_study ok")
