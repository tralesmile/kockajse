"""Checks for the success-rate yardstick: win chance at close (scoreboard.py), its check
against results and the minimum-total-price table (audit.py), retired shadows and the one
retry of an empty research reply (bot.py). Run: python tests/test_win_rate.py"""
import gzip
import json
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import audit  # noqa: E402
import bot  # noqa: E402
import scoreboard as sb  # noqa: E402


def shadow(sid, strategy, eid, result="pending", date="2026-11-05", odds="1.9"):
    return {"date": date, "strategy": strategy, "shadow_id": sid, "event_id": eid,
            "market": "h2h", "sel": "A", "point": "", "odds": odds, "fair_chance": "0.9",
            "result": result}


def close(eid, power, minutes=30):
    return {"event_id": eid, "market": "h2h", "sel": "A", "point": "", "close_odds": "1.9",
            "minutes_before": str(minutes), "close_power": str(power), "close_sharp": "",
            "close_consensus": "", "source": "pick"}


# Win chance at close: product of the legs' closing chances, paired by day with the real one.
caps = [close("e1", 0.5), close("e2", 0.8), close("e3", 0.9), close("e4", 0.7, minutes=150)]
rows = [shadow("a1", "actual", "e1"), shadow("a1", "actual", "e2"),
        shadow("f1", "floor_ticket", "e3"),
        shadow("a2", "actual", "e2", date="2026-11-06"),
        shadow("f2", "floor_ticket", "e3", date="2026-11-06"),
        shadow("x", "market", "e4")]
bets = {b["shadow_id"]: b for b in sb.score_bets(rows, caps, 0.15)}
assert abs(bets["a1"]["chance"] - 0.4) < 1e-9 and bets["x"]["chance"] is None
stats = sb.strategy_stats(list(bets.values()))
assert abs(stats["actual"]["chance"] - 0.6) < 1e-9 and stats["market"]["chance"] is None
md_, se, days = stats["floor_ticket"]["chance_paired"]
assert days == 2 and abs(md_ - 0.3) < 1e-9 and abs(se - 0.2) < 1e-9
assert stats["actual"]["chance_paired"] is None
table = sb.markdown(stats, {})
assert "Win chance at close" in table and "+30.0 ± 20.0 (2 d)" in table
page = sb.html(stats, {})
assert "<th>Win chance at close</th>" in page and "<td>90%</td>" in page
row = sb.table_rows(stats, {})[0]
assert len(row) == len(sb.HEADER)

# The yardstick check: legs once each, tickets once per day and leg set, only when every leg
# is settled; late strategies and far captures are left out.
rows = [shadow("a", "actual", "e1", "won"), shadow("a", "actual", "e2", "won"),
        shadow("b", "market", "e1", "won"), shadow("b", "market", "e2", "won"),
        shadow("c", "ai_own", "e1", "won"), shadow("c", "ai_own", "e3", "pending"),
        shadow("d", "single", "e3", "lost"), shadow("l", "late_power", "e5", "won"),
        shadow("far", "single", "e4", "won")]
check = audit.closing_calibration(rows, caps + [close("e5", 0.9)])
assert check["legs"][:2] == (3, 2) and abs(check["legs"][2] - 2.2) < 1e-9
assert check["tickets"][:2] == (2, 1) and abs(check["tickets"][2] - 1.3) < 1e-9
assert sum(b[2] for b in check["bands"]) == 3
assert audit.closing_calibration([], caps) is None

# The minimum-total-price table: a lower floor means a higher win chance; config restored.


def book(key, prices):
    return key, {"h2h": [[name, None, p] for name, p in prices]}


def event(i, fav, dog, start="2026-11-05T20:00:00Z"):
    books = dict(book(k, (("H", fav), ("A", dog))) for k in
                 ["pinnacle"] + [f"s{n}" for n in range(7)])
    return {"id": f"m{i}", "sport_key": "basketball_nba", "home": f"H{i}", "away": f"A{i}",
            "start": start, "books": {k: {"h2h": [[f"H{i}", None, fav], [f"A{i}", None, dog]]}
                                      for k in books}}


events = [event(1, 1.25, 4.0), event(2, 1.35, 3.2), event(3, 1.5, 2.6), event(4, 1.65, 2.25),
          event(5, 1.8, 2.02), event(6, 1.95, 1.9)]
started = event(7, 1.99, 1.85, start="2026-11-05T07:30:00Z")  # starts within the hour
saved = bot.CONFIG["min_total_odds"], bot.CONFIG["max_total_odds"]
with tempfile.TemporaryDirectory() as tmp:
    with gzip.open(Path(tmp) / "2026-11-05.json.gz", "wt") as fh:
        json.dump({"fetched": "2026-11-05T07:00:00Z", "events": events + [started]}, fh)
    assert [e["id"] for e in audit._events_from_snapshot(Path(tmp) / "2026-11-05.json.gz")] \
        == [f"m{i}" for i in range(1, 7)]
    menu = audit.odds_floor_menu(tmp)
    assert (bot.CONFIG["min_total_odds"], bot.CONFIG["max_total_odds"]) == saved
    average = [r for r in menu if r[2] == "average"]
    assert [r[0] for r in average] == [1.3, 1.6, 2.0, 2.5]
    chances = [r[6] for r in average]
    assert chances == sorted(chances, reverse=True) and chances[0] > chances[-1] + 0.2
    for lo, hi, _, days, legs, odds, chance, ret in average:
        assert days == 1 and lo - 0.005 <= odds <= hi + 0.005 and ret < 0
    text = "\n".join(audit.success_rate_markdown(menu, check))
    assert "Success rate against the minimum total price" in text and "| 2.50-3.50 |" in text
    assert "Do closing chances predict results?" in text
    assert audit.odds_floor_menu(Path(tmp) / "none") == []
assert audit.success_rate_markdown(None, None) == []

# Retired shadows are not logged; every other strategy is untouched.
assert set(bot.CONFIG["retired_shadows"]) == {"late_value", "late_ticket", "late_ticket_best", "value_single", "safe_120", "safe_power"}
pairs = [("late_value", []), ("late_floor", []), ("late_ticket", []), ("actual", [])]
assert [s for s, _ in bot.active_shadows(pairs)] == ["late_floor", "actual"]
assert bot.active_shadows(("late_value", "late_power", "late_wide"), str) \
    == ["late_power", "late_wide"]
assert not {"actual", "floor_ticket", "late_floor", "old_shortlist", "fav_wide"} \
    & set(bot.CONFIG["retired_shadows"])

# An empty research reply is searched once more, within the daily limit.
assert bot.research_empty("7. DATA QUALITY: NONE")
assert bot.research_empty("**DATA QUALITY:** NONE.")
assert not bot.research_empty("DATA QUALITY: THIN. NONE of the sources agree.")
assert not bot.research_empty("DATA QUALITY: GOOD") and not bot.research_empty("")
cand = {"event_id": "g1", "sport_key": "basketball_nba", "sport": "Basketball",
        "league": "NBA", "home": "H", "away": "A", "start": "2026-11-05T20:00:00Z",
        "market": "h2h", "sel": "H", "point": None, "pick": "H to win", "odds": 1.5,
        "prob": 0.64, "consensus": 0.64, "sharp": None, "sharp_book": "", "edge": -0.04}
two = [cand, dict(cand, event_id="g2", home="B")]
bot.time.sleep = lambda s: None
bot.gemini_keys = lambda: ["k"]
bot.SCOUTED[:] = []


def run(replies, limit):
    calls = []

    def fake(prompt, search=False, schema=None):
        if not search:
            return ""  # the decision itself is not under test
        calls.append(prompt)
        return replies[len(calls) - 1]

    bot.gemini = fake
    bot.CONFIG["research_retry_none"] = limit
    bot.RESEARCH.clear()
    bot.ai_pick([dict(c) for c in two], datetime(2026, 11, 5, 8, tzinfo=timezone.utc))
    return calls, bot.RESEARCH["notes"], bot.RESEARCH["research_retries"]


calls, notes, retries = run(["DATA QUALITY: NONE", "found: DATA QUALITY: GOOD",
                             "second match DATA QUALITY: GOOD"], 3)
assert len(calls) == 3 and calls[1] == calls[0] + bot.RETRY_HINT
assert "found" in notes and "NONE" not in notes and [r["recovered"] for r in retries] == [True]
# A retry that finds nothing either keeps the first reply; the limit caps the extra calls.
calls, notes, retries = run(["first DATA QUALITY: NONE", "", "b DATA QUALITY: NONE"], 1)
assert len(calls) == 3 and "first" in notes and retries == [{"event_id": retries[0]["event_id"],
                                                             "recovered": False}]
calls, notes, retries = run(["DATA QUALITY: NONE", "DATA QUALITY: NONE"], 0)
assert len(calls) == 2 and retries == []
print("win rate tests passed")
