"""The "close_tilt" shadow, the closing-credit priority for the real ticket and the
experiment-pair audit (7 Dec 2026 evening review). Run: python tests/test_close_tilt.py"""
import json
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import audit  # noqa: E402
import bot  # noqa: E402

tmp = Path(tempfile.mkdtemp())
bot.STATE_PATH = tmp / "state.json"
bot.PICKS_PATH = tmp / "picks.csv"
bot.CLOSING_PATH = tmp / "closing.csv"
bot.SHADOW_PATH = tmp / "shadow.csv"
bot.CLOSING_BUDGET_PATH = tmp / "closing_budget.json"
bot.ODDS_USAGE_PATH = tmp / "odds_credits.json"  # never the real balance file
bot.CONFIG.update(min_total_odds=2.5, max_total_odds=3.5, tight_max_total_odds=2.65,
                  min_leg_odds=1.2, max_leg_odds=2.0, max_legs=3,
                  close_tilt={"shrink": 40, "min_bets": 30}, late_sweep_credits_per_day=0,
                  max_closing_credits_per_day=2, retired_shadows=[])


# ---- learned moves
def row(i, sport, move, mins="30", market="h2h", opened=0.7):
    return {"event_id": f"{sport}{i}", "sel": "x", "sport_key": sport, "market": market,
            "open_sharp": str(opened), "close_sharp": str(opened + move), "minutes_before": mins}


rows = [row(i, "basketball_nba", -0.02) for i in range(40)]
rows += [row(i, "soccer_epl", 0.0) for i in range(35)]
rows += [row(i, "tennis_atp", 0.05) for i in range(5)]            # too few: ignored
rows += [row(99, "basketball_nba", -0.5, mins="120"),              # too early
         row(98, "basketball_nba", -0.5, market="totals"),         # not a moneyline
         row(97, "basketball_nba", -0.1, opened=0.4),              # not a favourite
         dict(row(96, "basketball_nba", 0), open_sharp="")]        # no morning chance
rows += [row(0, "basketball_nba", -0.02, mins="50")]               # same bet again: once
moves = bot.closing_moves(rows)
assert set(moves) == {"basketball", "soccer"}, moves
assert abs(moves["basketball"] + 0.01) < 1e-9, moves               # 40 x -0.02 / (40 + 40)
assert moves["soccer"] == 0 or abs(moves["soccer"]) < 1e-9


def cand(eid, odds, prob, sport):
    return {"event_id": eid, "market": "h2h", "sel": eid, "point": None, "pick": eid,
            "odds": odds, "best_odds": odds, "best_book": "x", "power_prob": prob,
            "prob": prob, "sharp": prob, "sharp_power": prob, "sport_key": sport,
            "start": "2026-12-08T18:00:00Z"}


c = [cand("b1", 1.60, 0.605, "basketball_nba"), cand("b2", 1.60, 0.605, "basketball_nba"),
     cand("s1", 1.60, 0.600, "soccer_epl"), cand("s2", 1.60, 0.600, "soccer_epl")]
adj = bot.close_adjusted(c, moves)
assert abs(adj[0]["power_prob"] - 0.595) < 1e-9 and adj[2]["power_prob"] == 0.600
assert c[0]["power_prob"] == 0.605, "input must not be modified"
assert sorted(l["event_id"] for l in bot.build_max_chance_ticket(c)) == ["b1", "b2"]
assert sorted(l["event_id"] for l in bot.build_max_chance_ticket(adj)) == ["s1", "s2"]
assert "close_tilt" in bot.SHADOW_NAMES and "close_tilt" in bot.SHADOW_LEGS_CLV
assert "close_tilt" in audit.TICKET_STRATEGIES

fields = bot.CLOSING_FIELDS
with bot.CLOSING_PATH.open("w") as fh:
    w = bot.csv.DictWriter(fh, fields, restval="", extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
bot.write_picks([])
short = {1: dict(c[0], verdict="AGREE", blend=0.6, blend_power=0.6)}
shadows = dict(bot.shadow_tickets(c, short))
assert sorted(l["event_id"] for l in shadows["close_tilt"]) == ["s1", "s2"]
assert shadows["close_tilt"][0]["sharp"] == 0.600  # the recorded fair chance stays Pinnacle's

# ---- closing credits: the real ticket's evening leg keeps its credit
bot.CLOSING_PATH.unlink()
NOW = datetime(2026, 12, 8, 12, 0, tzinfo=timezone.utc)


def iso_in(hours):
    return (NOW + timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")


def shadow(strategy, eid, sport, hours):
    r = {k: "" for k in bot.SHADOW_FIELDS}
    r.update(date="2026-12-08", strategy=strategy, shadow_id=f"{strategy}-{eid}", event_id=eid,
             sport_key=sport, match=eid, start=iso_in(hours), market="h2h", sel="Home",
             pick="Home to win", odds="1.5", fair_chance="0.65", result="pending")
    return r


bot.write_shadow([shadow("actual", "real", "soccer_epl", 8),
                  shadow("fav_wide", "early1", "soccer_a", 0.5),
                  shadow("fav_wide", "early2", "soccer_b", 0.5),
                  shadow("fav_wide", "early3", "soccer_c", 0.5)])
priority = bot.closing_priority()
assert list(priority.values()) == [0]
asked = []
bot.api_get = lambda path, **kw: asked.append(path.split("/")[2]) or []
bot.capture_closing(now=NOW, window_minutes=60)
assert asked == ["soccer_a"], asked      # one of two credits stays for the ticket
# The skipped bets must not look "due" (that ended the watcher); the ticket leg is next.
wait = bot.closing_next_wait(NOW)
assert wait == 8 * 3600 - 15 * 60, wait
asked.clear()
bot.capture_closing(now=NOW + timedelta(hours=7.5), window_minutes=60)
assert asked == ["soccer_epl"], asked
assert json.loads(bot.CLOSING_BUDGET_PATH.read_text())["2026-12-08"] == 2


# ---- experiment pairs: identical days are left out, differing days are scored at close
def s(strategy, date, eid, result):
    return {"strategy": strategy, "date": date, "event_id": eid, "market": "h2h", "sel": "H",
            "point": "", "result": result}


def cl(eid, chance):
    return {"event_id": eid, "market": "h2h", "sel": "H", "point": "", "close_power": str(chance),
            "minutes_before": "20"}


sh = [s("close_tilt", "d1", "a", "won"), s("max_chance", "d1", "a", "won"),
      s("close_tilt", "d2", "b", "won"), s("max_chance", "d2", "c", "lost")]
out = audit.experiment_pairs(sh, [cl("b", 0.6), cl("c", 0.55)],
                             pairs=(("close_tilt", "max_chance"),))[0]
assert (out["days"], out["differ"], out["scored"], out["settled"]) == (2, 1, 1, 1)
assert abs(out["gain"] - 0.05) < 1e-9 and (out["wins"], out["control_wins"]) == (1, 0)
assert "close_tilt | max_chance" in "\n".join(audit.experiment_markdown([out]))
print("close tilt tests passed")
