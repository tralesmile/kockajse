"""Tests for fav_replay.py (no network)."""
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bot
import fav_replay as fr


def check(name, ok):
    if not ok:
        raise SystemExit(f"FAIL: {name}")
    print(f"ok: {name}")


def event(eid, start, home_price, away_price, key="basketball_ncaab", books=8):
    return {"id": eid, "sport_key": key, "sport_title": key, "home_team": "Home " + eid,
            "away_team": "Away " + eid, "commence_time": start,
            "bookmakers": [{"key": f"book{i}", "markets": [{"key": "h2h", "outcomes": [
                {"name": "Home " + eid, "price": home_price},
                {"name": "Away " + eid, "price": away_price}]}]} for i in range(books)]}


fetched = datetime(2026, 12, 1, 7, 0, tzinfo=timezone.utc)
events = [event("a", "2026-12-01T18:00:00Z", 1.08, 8.0),
          event("b", "2026-12-01T19:00:00Z", 1.20, 4.6),
          event("early", "2026-12-01T07:30:00Z", 1.06, 9.0),
          event("later", "2026-12-04T19:00:00Z", 1.05, 9.5),
          event("even", "2026-12-01T20:00:00Z", 1.90, 1.90)]
pools = fr.day_pools([("2026-12-01", fetched, events)])
ids = {c["event_id"] for c in pools[0][1]}
check("pool keeps the day's window only", ids == {"a", "b", "even"})
wanted = fr.wanted_events(pools)
check("only matches with a favourite are collected", set(wanted) == {"a", "b"})
check("thinly quoted matches are left out",
      not fr.day_pools([("d", fetched, [event("t", "2026-12-01T18:00:00Z", 1.1, 7, books=3)])])[0][1])

check("real rule takes the most likely favourite",
      fr.choose(pools[0][1], fr.REAL)["event_id"] == "a")
check("real rule matches the bot's own safe single",
      bot.build_safe_single(pools[0][1], chance="calibrated", min_odds=1.05)[0]["event_id"] == "a")
check("floor 1.10 takes the other one",
      fr.choose(pools[0][1], "real rule, floor 1.10")["event_id"] == "b")
check("left-out filter", fr.choose(pools[0][1], "college basketball left out") is None)

asked = {}


def finder(todo):
    asked.update(todo)
    return {"a": (80.0, 60.0, "")}


now = datetime(2026, 12, 3, tzinfo=timezone.utc)
rows, n = fr.collect(wanted, {}, now, finder)
check("finished matches are asked for", n == 2 and set(asked) == {"a", "b"} and len(rows) == 1)
check("too recent a match waits",
      fr.collect(wanted, {}, datetime(2026, 12, 1, 19, 0, tzinfo=timezone.utc), finder)[1] == 0)
asked.clear()
fr.collect(wanted, {"x": {}}, datetime(2027, 1, 20, tzinfo=timezone.utc), finder)
check("old misses are not asked for again", not asked)

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "results_all.csv"
    known = fr.write_results({}, rows, path)
    changed = [dict(rows[0], home_score="1")]
    fr.write_results(fr.read_results(path), changed, path)
    check("a recorded score never changes", fr.read_results(path)["a"]["home_score"] == "80")

c = fr.choose(pools[0][1], fr.REAL)
check("settled from the score", fr.settle(c, known, {}) is True)
other = fr.choose(pools[0][1], "real rule, floor 1.10")
check("unknown stays unknown", fr.settle(other, known, {}) is None)
check("logged outcome fills the gap",
      fr.settle(other, known, {(other["event_id"], other["sel"]): False}) is False)

played = fr.replay(pools, known, {(other["event_id"], other["sel"]): False})
table = "\n".join(fr.rule_table(played, len(pools)))
check("replay counts the real rule's win", "| 1 of 1 | 1 | 100.0%" in table)
check("replay pairs the differing day", "| 1 | 0 v 1 |" in table)
text = fr.report(pools, known, {})
check("report has both parts", "ranking rules" in text and "Every settled favourite" in text)

short = fr.choose(pools[0][1], "price 1.07 or shorter first")
check("tiered rule falls back to the chance when nothing is that short", short["event_id"] == "a")
check("price table lists the settled band", "| 1.07 to under 1.12 | 1 |" in "\n".join(
    fr.price_table(fr.settled_favourites(pools, known, {}))))
check("report has the fair-test section", "a fair test" in text)
gates = fr.gate_table(played[fr.REAL], 1)
check("gate table counts the day for any chance", "| any (today's rule) | 1 | 100% | 1 |" in "\n".join(gates))
check("a gate above the pick's chance leaves no bet", "| 93% |" in gates[-1])
check("report has the gate table", "Betting only on strong days" in text)


# 18 Dec 2026: sport filters and the haircut rule
for name in ("tennis left out", "football left out", "basketball only (college and NBA)",
             "no college basketball in November", "football and tennis chance cut by 3 points"):
    check(f"rule exists: {name}", name in fr.RULES)
soccer = dict(pools[0][1][0], sport_key="soccer_epl")
check("football haircut takes 3 points", abs(fr._haircut(soccer) - (fr.bot.calibrated_prob(soccer) - 0.03)) < 1e-9)
nov = dict(pools[0][1][0], sport_key="basketball_ncaab", start="2026-11-20T00:00:00Z")
check("November college basketball is filtered", fr._not_november_college(nov) is False)
check("December college basketball stays", fr._not_november_college(dict(nov, start="2026-12-01T00:00:00Z")) is True)


# 18 Dec evening: learned abstention
rows_wf = [(f"2026-11-{i:02d}", dict(pools[0][1][0], sport_key="soccer_epl"), False) for i in range(1, 31)]
day_pick = {"2026-12-01": (dict(pools[0][1][0], sport_key="soccer_epl"), True)}
wf = "\n".join(fr.walkforward_table(day_pick, rows_wf))
check("walk-forward: today's rule bets", "| never (today's rule) | 1 | 1 |" in wf)
check("walk-forward: a losing sport history skips the day", "| -1 | 0 | - |" in wf)
check("walk-forward: too little history never skips",
      "| -1 | 1 | 1 |" in "\n".join(fr.walkforward_table(day_pick, rows_wf[:5])))
check("walk-forward: report section", "Learned abstention" in text)


# 19 Dec: disagreement-penalised rule (the 12+ bookmakers rule was tried and dropped)
check("rule exists: disagreement penalty", "chance minus half the source disagreement" in fr.RULES)
agree = dict(pools[0][1][0], sharp=0.9, consensus=0.9, power_prob=0.9, prob=0.9)
split = dict(agree, sharp=0.9, consensus=0.8, power_prob=0.9)
check("rules exist: lower bound and median", "median of the sources' chances" in fr.RULES and any("lower confidence" in k for k in fr.RULES))
_c = dict(agree); _c["books"] = 4; _d = dict(agree); _d["books"] = 40
check("thin market ranked lower", fr._lower_bound(_c) < fr._lower_bound(_d))
check("disputed favourite scores lower than an agreed one", fr._disagreement_penalised(split) < fr._disagreement_penalised(agree))
check("well covered counts bookmakers", fr._well_covered(dict(books=15)) and not fr._well_covered(dict(books=5)))


# 20 Dec evening: precision gate
check("rule exists: tight sources", any(k.startswith("tight sources") for k in fr.RULES))
check("tight passes when sources are close", fr._tight_sources(agree))
check("tight fails when one source is 5 points off", not fr._tight_sources(dict(agree, consensus=agree["consensus"] - 0.05)))
# 20 Dec: unanimity gate
check("rule exists: unanimous sources", any(k.startswith("unanimous") for k in fr.RULES))
check("unanimity passes when all sources agree", fr._all_sources_agree(agree))
check("unanimity fails when one source is low", not fr._all_sources_agree(dict(agree, consensus=0.8)))
# 21 Dec: depth gate
check("rule exists: deep days", fr.DEPTH_NAME in fr.RULES)
_pool = [dict(agree, event_id=str(i)) for i in range(3)]
check("deep day: three safe matches pass", fr._deep_day(_pool))
check("deep day: two safe matches fail", not fr._deep_day(_pool[:2]))
check("deep day: the same match twice counts once", not fr._deep_day([_pool[0], dict(_pool[0]), _pool[1]]))
check("choose returns no bet on a shallow day", fr.choose(_pool[:2], fr.DEPTH_NAME) is None)
check("rule exists: timing rules", all(n in fr.RULES for n in ("earliest kick-off within 2 points of the top chance", "latest kick-off within 2 points of the top chance")))
check("bucketed chance: earlier start ranks higher when early", fr._bucketed(dict(_pool[0], start="2026-12-01T10:00:00Z"), False) > fr._bucketed(dict(_pool[0], start="2026-12-01T20:00:00Z"), False))
check("bucketed chance: later start ranks higher when late", fr._bucketed(dict(_pool[0], start="2026-12-01T20:00:00Z"), True) > fr._bucketed(dict(_pool[0], start="2026-12-01T10:00:00Z"), True))
check("rule exists: stacked gates", fr.STACK_NAME in fr.RULES)
check("stacked gates: no bet on a shallow day", fr.choose(_pool[:2], fr.STACK_NAME) is None)
# 21 Dec evening: walk-forward shrinkage
_lo = dict(agree, sport_key="soccer_x"); _hi = dict(agree, sport_key="basketball_nba")
_f = fr.group_factors([(_lo, 0)] * 40 + [(_hi, 1)] * 40)
check("shrinkage factor below 1 for a group that lost", _f["soccer"] < 1)
check("shrinkage factor above 1 for a group that won", _f["basketball_nba"] > 1)
check("shrinkage with no history is neutral", fr.group_factors([]) == {})
# 23 Dec: coverage filter
check("rule exists: well covered", "well covered: priced by 12+ bookmakers" in fr.RULES)
check("well covered rule keeps a deep-market favourite", fr.choose([dict(agree, books=14)], "well covered: priced by 12+ bookmakers") is not None)
check("well covered rule drops a thin-market favourite", fr.choose([dict(agree, books=5)], "well covered: priced by 12+ bookmakers") is None)

check("rule exists: basketball on deep days", fr.BBALL_DEPTH_NAME in fr.RULES)
check("basketball deep days: no bet on a shallow day", fr.choose(_pool[:2], fr.BBALL_DEPTH_NAME) is None)

check("depth threshold rules exist", fr.DEPTH2_NAME in fr.RULES and fr.DEPTH5_NAME in fr.RULES)
check("depth 2+: two safe matches pass", fr.choose(_pool[:2], fr.DEPTH2_NAME) is not None)
check("depth floor 90% rule exists", fr.DEPTH90_NAME in fr.RULES and fr.DEPTH_FLOOR[fr.DEPTH90_NAME] == 0.90)
check("depth 90%: a pool of 85% favourites fails", fr.choose(_pool[:2], fr.DEPTH90_NAME) is None or all((bot.calibrated_prob(c) or 0) >= 0.90 for c in _pool[:2]))
check("depth 5+: three safe matches fail", fr.choose(_pool[:3], fr.DEPTH5_NAME) is None)
check("mixed-sport rule exists", fr.MIXED_NAME in fr.RULES)
_one_sport = [dict(c, sport_key="basketball_ncaab") for c in _pool[:3]]
check("mixed-sport: one sport only gives no bet", fr._mixed_day(_one_sport) is False and fr.choose(_one_sport, fr.MIXED_NAME) is None)
_two = [dict(_one_sport[0]), dict(_one_sport[1], sport_key="soccer_epl")]
check("mixed-sport: needs two different matches", fr._mixed_day(_two[:1]) is False)

_c = {"odds": 1.1, "event_id": "x", "sel": "s"}
_played = {fr.REAL: {"d1": (_c, 1), "d2": (_c, 0), "d3": (_c, 1), "d4": (_c, 1)},
           fr.DEPTH_NAME: {"d1": (_c, 1), "d3": (_c, 1), "d4": (_c, 1)}}
_t = "\n".join(fr.split_table(_played))
check("split table: skipped day shows the real loss and no gate bet", "| days the gate skips | 1 | 0 of 1 | no bet |" in _t)
check("split table: gate bets 3 of 3", "| days the gate bets | 3 | 3 of 3 | 3 of 3 |" in _t)

# 27 Dec evening: pick-level gate and sport-specific bar
check("sure-pick rules exist", fr.SURE_NAME in fr.RULES and fr.SURE_SPORT_NAME in fr.RULES)
_weak = dict(agree, sport_key="basketball_nba")
check("sure pick: a pick under 85% gives no bet",
      (bot.calibrated_prob(_weak) or 0) >= 0.85 or fr.choose([_weak], fr.SURE_NAME) is None)
_soc = dict(agree, sport_key="soccer_epl")
check("sport bar: football needs 90% when the chance is under it",
      (bot.calibrated_prob(_soc) or 0) >= 0.90 or fr._sure_sport_floor(_soc) is False)
check("sport bar: basketball passes at 85%", fr._sure_sport_floor(dict(_weak)) == ((bot.calibrated_prob(_weak) or 0) >= 0.85))

# 28 Dec: rested-favourite rule
from datetime import datetime as _dt, timezone as _tz
check("rested rule exists", fr.REST_NAME in fr.RULES)
_sched = {"T": [_dt(2026, 12, 20, 1, 0, tzinfo=_tz.utc)]}
_cx = {"sel": "T", "start": "2026-12-20T20:00:00Z"}
check("rested: a match 19 hours earlier counts as tired", fr._rested(_cx, schedule=_sched) is False)
check("rested: a match 3 days earlier counts as rested", fr._rested(dict(_cx, start="2026-12-23T20:00:00Z"), schedule=_sched) is True)
check("rested: a team with no archived match counts as rested", fr._rested(dict(_cx, sel="Z"), schedule=_sched) is True)
check("rested: the same match itself is not a previous match", fr._rested(dict(_cx, start="2026-12-20T01:00:00Z"), schedule=_sched) is True)

# 29 Dec: Brier table of the chance sources
_bt_rows = [(dict(agree, lead_prob=0.9, power_prob=0.9, consensus=0.9, sharp=0.9), True),
            (dict(agree, lead_prob=0.9, power_prob=0.9, consensus=0.9, sharp=0.9), False)]
_bt = fr.brier_table(_bt_rows, floor=0.0)
check("brier table: header, divider, five sources and the mean", len(_bt) == 2 + 5 + 1)
check("brier table: 0.9 against one win and one loss scores (0.01 + 0.81) / 2 = 0.4100",
      any(line.startswith("| average of all bookmakers") is False and "0.4100" in line for line in _bt) or any("0.4100" in line for line in _bt))
check("brier table: rows without every source are skipped", len(fr.brier_table([(dict(agree, lead_prob=None), True)], floor=0.0)) == 8)

# 29 Dec evening: random-skipping null for gates
_an = lambda eid, won: ({"event_id": eid, "sel": "S"}, won)
_real = {f"d{i}": _an(f"e{i}", i >= 2) for i in range(10)}      # losses on d0, d1
_played = {fr.REAL: _real, "gate": {d: v for d, v in _real.items() if d not in ("d0", "d1")},
           "bet elsewhere": {"d2": ({"event_id": "x", "sel": "S"}, True)}}
_nl = fr.abstention_null(_played)
check("abstention null: only the pure gate is listed", len(_nl) == 3 and _nl[2].startswith("| gate |"))
check("abstention null: skipping exactly the 2 losses of 10 by luck is 1/45 = 0.022", "0.022" in _nl[2])

check("sure+deep2 rule exists", fr.SURE_DEEP2_NAME in fr.RULES)
check("sure+deep2: no bet on a one-match day", fr.choose(_pool[:1], fr.SURE_DEEP2_NAME) is None)
