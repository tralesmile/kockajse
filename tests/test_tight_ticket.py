"""The "tight_ticket" shadows apply the live rule with total odds capped near the minimum, and
the audit replays the same cap on the odds archive. Run: python tests/test_tight_ticket.py"""
import datetime
import gzip
import json
import math
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import audit  # noqa: E402
import bot  # noqa: E402

BOOKS = ["unibet_se", "williamhill", "sport888", "betsson", "coolbet", "nordicbet"]
PRICES = {"a": ((1.70, 2.25), (1.64, 2.40)), "b": ((1.70, 2.25), (1.64, 2.40)),
          "c": ((1.60, 2.30), (1.58, 2.45)), "d": ((1.60, 2.30), (1.58, 2.45))}


def event(eid):
    soft, pin = PRICES[eid]

    def book(key, prices):
        return {"key": key, "markets": [{"key": "h2h", "outcomes": [
            {"name": f"H{eid}", "price": prices[0]}, {"name": f"A{eid}", "price": prices[1]}]}]}
    return {"id": eid, "sport_key": "basketball_nba", "sport_title": "NBA",
            "home_team": f"H{eid}", "away_team": f"A{eid}",
            "commence_time": "2026-12-01T20:00:00Z",
            "bookmakers": [book("pinnacle", pin)] + [book(k, soft) for k in BOOKS]}


cands = [c for e in PRICES for c in bot.candidates_from_event(event(e))]
bot.gemini_keys = lambda: ["k"]
bot.time.sleep = lambda s: None
bot.SCOUTED[:] = list(PRICES)
bot.CONFIG.update(ai_shortlist_math_tickets=0, ai_options=2, tight_max_total_odds=2.65)
short = bot.shortlist(cands)
ids = {c["pick"]: i for i, c in short.items()}


def run(verdicts=None, choose=()):
    verdicts = verdicts or {}
    picks = [{"id": i, "verdict": verdicts.get(c["pick"], "AGREE"),
              "adjusted_chance": c["prob"] * 100, "summary": "s"} for i, c in short.items()]
    answer = {"picks": picks, "ticket": [ids[p] for p in choose], "ticket_reason": "r"}
    bot.gemini = lambda prompt, search=False, schema=None: "notes" if search else json.dumps(answer)
    bot.RESEARCH.clear()
    ticket, _, _ = bot.ai_pick(cands, datetime.datetime.now(bot.TZ))
    return ticket, bot.RESEARCH["ai_ticket"]


def names(wanted):
    return {short[i]["pick"] for i in wanted}


# The live rule takes the two fairly priced legs at 2.89; the tight shadow stays at 2.65 or less.
ticket, info = run()
assert {l["pick"] for l in ticket["legs"]} == {"Ha to win", "Hb to win"}, ticket
assert names(info["tight_ids"]) == {"Hc to win", "Hd to win"}, names(info["tight_ids"])
best_total = math.prod(short[i]["best_odds"] for i in info["tight_best_ids"])
assert bot.CONFIG["min_total_odds"] <= round(best_total, 2) <= 2.65
assert round(math.prod(short[i]["best_odds"] for i in info["tax_best_ids"]), 2) > 2.65
total = math.prod(short[i]["odds"] for i in info["tight_ids"])
assert bot.CONFIG["min_total_odds"] <= round(total, 2) <= 2.65
chance = lambda ls: math.prod(short[i]["power_prob"] for i in ls)
assert ticket["total_odds"] > 2.65, ("the real ticket keeps its full range", ticket["total_odds"])

tickets = dict(bot.shadow_tickets(cands, short, ticket))
assert {l["pick"] for l in tickets["tight_ticket"]} == {"Hc to win", "Hd to win"}
assert all(l["book"] == "average" for l in tickets["tight_ticket"])
assert all(l["book"] != "average" and l["odds"] == l["best_odds"]
           for l in tickets["tight_ticket_best"])

# The AI's AVOID counts in the shadow too: with nothing allowed under the cap it equals the
# usual ticket, so both are scored on the same days.
ticket, info = run({"Hc to win": "AVOID", "Hd to win": "AVOID"})
assert names(info["tight_ids"]) == {l["pick"] for l in ticket["legs"]}, info
assert names(info["tight_best_ids"]) == names(info["tax_best_ids"])

# At most one RISKY pick, as in the live rule.
ticket, info = run({"Hc to win": "RISKY", "Hd to win": "RISKY"})
assert sum(short[i]["verdict"] == "RISKY" for i in info["tight_ids"]) <= 1

# Switched off: no shadow.
bot.CONFIG["tight_max_total_odds"] = 0
_, info = run()
assert "tight_ids" not in info
assert "tight_ticket" not in dict(bot.shadow_tickets(cands, short))
bot.CONFIG["tight_max_total_odds"] = 2.65

for name in ("tight_ticket", "tight_ticket_best"):
    assert name in bot.SHADOW_NAMES and name in bot.SHADOW_LEGS_CLV
    assert name in audit.TICKET_STRATEGIES

# The audit replay: same cap on an archived day, split into before and after the start date,
# and the configured ceiling is restored.
with tempfile.TemporaryDirectory() as tmp:
    books = {}
    for e in PRICES:
        books[e] = {b["key"]: {"h2h": [[o["name"], None, o["price"]]
                                       for o in b["markets"][0]["outcomes"]]}
                    for b in event(e)["bookmakers"]}
    snapshot = {"fetched": "2026-12-01T07:00:00Z", "events": [
        {"id": e, "sport_key": "basketball_nba", "home": f"H{e}", "away": f"A{e}",
         "start": "2026-12-01T20:00:00Z", "books": books[e]} for e in PRICES]}
    for day in ("2026-11-30", "2026-12-01"):
        with gzip.open(Path(tmp) / f"{day}.json.gz", "wt") as fh:
            json.dump(snapshot, fh)
    before = bot.CONFIG["max_total_odds"]
    rows = audit.odds_ceiling_check(tmp, caps=(2.65,))
    assert bot.CONFIG["max_total_odds"] == before
    got = {(r[0], r[1]): r for r in rows}
    assert got[("all days", "average")][3:5] == (2, 2), rows
    assert got[("from 2026-12-01", "average")][3:5] == (1, 1), rows
    text = "\n".join(audit.ceiling_markdown(rows))
    assert "lower ceiling" in text and "2.65" in text
    assert audit.ceiling_markdown([]) == []

print("tight ticket tests passed")
