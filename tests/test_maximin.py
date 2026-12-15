"""safe_maximin: the safe single ranked on the lowest chance any source gives (15 Dec 2026)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import bot

START = "2027-01-19T12:00:00Z"
base = {"market": "h2h", "point": None, "odds": 1.10, "best_odds": 1.11, "best_book": "x",
        "start": START, "match": "a v b", "pick": "a", "home": "a", "away": "b",
        "sport_key": "soccer_epl", "sel": "a"}
# A: power chance high (0.93) but consensus only 0.80; B: every source about 0.88.
A = dict(base, event_id="A", power_prob=0.93, prob=0.93, sharp=0.90, consensus=0.80)
B = dict(base, event_id="B", power_prob=0.88, prob=0.88, sharp=0.88, consensus=0.87)
assert bot.build_safe_single([A, B], chance="power")[0]["event_id"] == "A"
pool = bot.maximin_pool([A, B])
assert [round(c["power_prob"], 2) for c in pool] == [0.80, 0.87]
assert bot.build_safe_single(pool, chance="power")[0]["event_id"] == "B"
# Originals untouched; non-h2h dropped.
assert A["power_prob"] == 0.93
assert bot.maximin_pool([dict(A, market="totals")]) == []
names = dict(bot.shadow_tickets([A, B]))
assert names["safe_maximin"][0]["event_id"] == "B"
assert "safe_maximin" in bot.SHADOW_LEGS_CLV
print("test_maximin: all passed")
