"""tennis_lab.py: favourite chosen from prices only, filters, pass rule and report."""
import csv
import random
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import tennis_lab as t

row = {"PSW": "1.50", "PSL": "2.70", "Comment": "Completed", "Series": "Grand Slam",
       "Round": "1st Round", "Surface": "Hard", "Best of": "5", "Tournament": "Australian Open"}
m = t.match(row, "ATP", 2015)
assert m["won"] and 0.62 < m["p"] < 0.68
assert {"all", "ATP", "Grand Slam", "ATP Grand Slam", "best of 5", "Australian Open",
        "round 1st Round", "surface Hard"} <= set(m["groups"])
upset = t.match(dict(row, PSW="2.70", PSL="1.50"), "ATP", 2015)
assert not upset["won"] and abs(upset["p"] - m["p"]) < 1e-9  # same favourite, other winner
assert t.match(dict(row, Comment="Walkover"), "ATP", 2015) is None
assert t.match(dict(row, Comment="Retired"), "ATP", 2015)["retired"]
assert t.match(dict(row, PSW=""), "ATP", 2015) is None
assert t.match(dict(row, PSW="1.9", PSL="1.9"), "ATP", 2015) is None
assert t.match(dict(row, PSW="15.0", PSL="2.7"), "ATP", 2015) is None  # not a real market
wta = t.match({"PSW": "1.4", "PSL": "3.2", "Comment": "Completed", "Tier": "WTA500",
               "Round": "Quarterfinals", "Best of": ""}, "WTA", 2021)
assert "WTA other events" in wta["groups"] and "later rounds" in wta["groups"]


def made(rate, year, group, n):
    wins = round(rate * n)
    return [{"year": year, "p": 0.70, "won": i < wins, "retired": False, "groups": [group]}
            for i in range(n)]


res = t.analyse(made(0.76, 2015, "good", 800) + made(0.73, 2022, "good", 800)
                + made(0.76, 2015, "fades", 800) + made(0.70, 2022, "fades", 800)
                + made(0.80, 2015, "small", 100) + made(0.80, 2022, "small", 100))
assert res["good"]["passes"] and not res["fades"]["passes"] and not res["small"]["passes"]

# end to end from CSV files
random.seed(1)
with tempfile.TemporaryDirectory() as tmp:
    folder, out = Path(tmp) / "in", Path(tmp) / "out"
    folder.mkdir()
    for year in (2015, 2022):
        with (folder / f"atp-{year}.csv").open("w", newline="") as fh:
            w = csv.DictWriter(fh, list(row))
            w.writeheader()
            for _ in range(700):
                win = random.random() < 0.65
                w.writerow(row if win else dict(row, PSW="2.70", PSL="1.50"))
    t.main(["--dir", str(folder), "--out", str(out)])
    text = (out / "tennis.md").read_text()
    assert "| Australian Open |" in text and "Files not read" in text
    assert (out / "tennis.json").exists()



class Reply:
    def __init__(self, data):
        self.data = data

    def read(self):
        return self.data

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def only_https(url, timeout):
    if url.startswith("https"):
        return Reply(b"book")
    raise OSError("refused")


assert t.download("wta", 2025, only_https) == b"book"
try:
    t.download("atp", 2025, lambda url, timeout: (_ for _ in ()).throw(OSError()))
    raise AssertionError("should fail")
except OSError as exc:
    assert str(exc) == "OSError/OSError/OSError"

print("All tennis lab tests passed.")
