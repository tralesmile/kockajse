"""Reports re-grade football bets on the 90-minute score. Run: python tests/test_regrade.py"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import regrade  # noqa: E402

folder = Path(tempfile.mkdtemp())
(folder / "regulation_scores.csv").write_text(
    "event_id,sport_key,match,start,status,final_score,score_90\n"
    "a,soccer_spain_copa_del_rey,T v Levante,x,STATUS_FINAL_AET,1:2,1:1\n"
    "b,soccer_fa_cup,H v A,x,STATUS_FINAL_PEN,3:3,\n")


def row(eid, market, sel, result, point="", match="T v Levante"):
    return {"event_id": eid, "market": market, "sel": sel, "pick": sel, "point": point,
            "result": result, "score": "1:2", "match": match}


rows = [row("a", "h2h", "Levante", "won"), row("a", "h2h", "Draw", "lost"),
        row("a", "dc", "X2", "won"), row("a", "totals", "Over", "won", "2.5"),
        row("a", "h2h", "Levante", "pending"), row("b", "h2h", "H", "lost", match="H v A"),
        row("c", "h2h", "H", "won", match="H v A")]
out = regrade.correct(rows, folder)
assert [r["result"] for r in out] == ["lost", "won", "won", "lost", "pending", "lost", "won"]
assert out[0]["score"] == "1:1" and rows[0]["result"] == "won"  # the recorded row is untouched
assert regrade.correct(rows, Path(tempfile.mkdtemp())) is rows
print("test_regrade: all passed")
