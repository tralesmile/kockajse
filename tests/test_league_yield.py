"""Leagues ranked by the fairly priced favourites to expect (bot.default_keys), and the
audit's check of the priced pool."""
import gzip
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import audit
import bot


def event(i, league, price):
    """A two-way match at the same price from eight bookmakers (Pinnacle included)."""
    quote = {"h2h": [["Home", None, price], ["Away", None, 2.9 if price < 1.6 else 2.0]]}
    return {"id": f"e{i}", "sport_key": league, "home": "Home", "away": "Away",
            "start": "2027-01-01T20:00:00Z",
            "books": {b: quote for b in ["pinnacle"] + [f"b{k}" for k in range(7)]}}


with tempfile.TemporaryDirectory() as tmp:
    # fair: 1/1.45 + 1/2.9 = 1.034 (chance x price about 0.98); dear: 1/1.7 + 1/2.0 = 1.088
    events = [event(i, "soccer_fair", 1.45) for i in range(30)]
    events += [event(100 + i, "soccer_dear", 1.7) for i in range(30)]
    for day in ("2026-12-01", "2026-12-02", "2026-12-10"):  # same matches listed again
        with gzip.open(Path(tmp) / f"{day}.json.gz", "wt") as fh:
            json.dump({"fetched": f"{day}T07:00:00Z", "events": events}, fh)
    share, overall = bot.league_yield(tmp, {"threshold": 0.97, "shrink": 20, "days": 60})
    assert abs(overall - 0.5) < 1e-9, overall
    assert abs(share["soccer_fair"] - (30 + 10) / 50) < 1e-9
    assert abs(share["soccer_dear"] - 10 / 50) < 1e-9

    rows = audit.pool_check(tmp, since="2026-12-09")
    assert [r[1] for r in rows] == [2, 1] and rows[0][2] == 2 and rows[0][4] == 30
    assert "ranked by yield" in "\n".join(audit.pool_markdown(rows))

with tempfile.TemporaryDirectory() as empty:
    assert bot.league_yield(empty) == ({}, 0.0)


def fx(league, n):
    return [{"sport_key": league, "id": f"{league}{i}"} for i in range(n)]


fixtures = (fx("soccer_epl", 1) + fx("soccer_dear", 3) + fx("soccer_fair", 10)
            + fx("soccer_new", 4) + fx("basketball_nbl", 1) + fx("basketball_ncaab", 40)
            + fx("handball_germany_bundesliga", 1))
yields = ({"soccer_epl": 0.2, "soccer_dear": 0.05, "soccer_fair": 0.5,
           "basketball_nbl": 0.2, "basketball_ncaab": 0.1}, 0.15)
keys = bot.default_keys(fixtures, yields)
# every sport's best league first, then by expected good matches (new league: average share)
assert keys[:3] == ["soccer_fair", "basketball_ncaab", "handball_germany_bundesliga"], keys
assert keys[3:] == ["soccer_new", "soccer_epl", "basketball_nbl", "soccer_dear"], keys

limit = bot.CONFIG["max_odds_requests_per_day"]
bot.CONFIG["max_odds_requests_per_day"] = 2
assert bot.default_keys(fixtures, yields) == ["soccer_fair", "basketball_ncaab"]
bot.CONFIG["max_odds_requests_per_day"] = limit

# without an archive the old order is kept (one league of each sport in turn)
old = bot.default_keys(fixtures, ({}, 0.0))
assert old[:4] == ["soccer_epl", "basketball_nbl", "handball_germany_bundesliga", "soccer_dear"]

# a broken archive never stops the daily run
real = bot.league_yield
bot.league_yield = lambda: (_ for _ in ()).throw(ValueError("bad file"))
assert bot.default_keys(fixtures)[:2] == ["soccer_epl", "basketball_nbl"]
bot.league_yield = real

print("All league yield tests passed.")
