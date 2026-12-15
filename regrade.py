"""Read-time correction of football results settled on the score after extra time.

Bookmakers settle match winner, double chance and totals on 90 minutes. Until 15 Dec 2026 the
bot used The Odds API's score, which includes extra time (bot.regulation_time fixes new
results). Recorded rows are never edited: the reports call correct() on the rows they read,
using data/regulation_scores.csv (written by espn.py --check).
"""
import csv
from pathlib import Path


def scores(data_dir):
    """event id -> (home goals, away goals) after 90 minutes."""
    path = Path(data_dir) / "regulation_scores.csv"
    if not path.exists():
        return {}
    out = {}
    with path.open() as fh:
        for r in csv.DictReader(fh):
            try:
                home, away = r["score_90"].split(":")
                out[r["event_id"]] = (float(home), float(away))
            except (KeyError, ValueError):
                continue  # 90-minute score unknown: the row stays as recorded
    return out


def correct(rows, data_dir):
    """Copies of the rows, settled football bets re-graded on the 90-minute score."""
    known = scores(data_dir)
    if not known:
        return rows
    import bot
    out = []
    for row in rows:
        score = known.get(row.get("event_id"))
        if score and row.get("result") in ("won", "lost") and " v " in row.get("match", ""):
            home, away = row["match"].split(" v ", 1)
            leg = {"market": row.get("market") or "h2h", "sel": row.get("sel"),
                   "pick": row.get("pick"),
                   "point": float(row["point"]) if row.get("point") else None}
            result = bot.leg_result(leg, {"completed": True, "home_team": home,
                                          "away_team": away, "scores": [
                                              {"name": home, "score": score[0]},
                                              {"name": away, "score": score[1]}]})
            row = dict(row, result=result, score=leg.get("score", row.get("score")))
        out.append(row)
    return out
