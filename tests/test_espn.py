"""ESPN as a second results source. Run: python tests/test_espn.py (no network)."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bot  # noqa: E402
import espn  # noqa: E402

NOW = datetime(2027, 1, 20, 7, 0, tzinfo=timezone.utc)
START = "2027-01-19T10:00:00Z"


def done(name="STATUS_FINAL", description="Final"):
    return {"type": {"name": name, "completed": True, "description": description}}


def player(name, sets, winner):
    return {"athlete": {"displayName": name}, "winner": winner,
            "linescores": [{"value": v} for v in sets]}


def team(name, score):
    return {"team": {"displayName": name}, "score": str(score)}


def board(*comps, tennis=False):
    items = [dict(c, date=c.get("date", START)) for c in comps]
    if tennis:
        return {"events": [{"date": START, "groupings": [{"competitions": items}]}]}
    return {"events": [{"date": items[0]["date"], "competitions": [c]} for c in items]}


def tennis_comp(a, b, status=None, cid="1"):
    return {"id": cid, "status": status or done(), "competitors": [a, b]}


def one(key, home, away, data, start=START):
    espn.CACHE.clear()
    espn.fetch = lambda path, query, day: data
    return espn.find_scores({"e": (key, home, away, start)}).get("e")


# Tennis: sets from the games, mapped to our home/away whatever ESPN's order is.
data = board(tennis_comp(player("Jannik Sinner", [6, 6, 7], True),
                         player("Aleksandar Zverev", [4, 3, 6], False)), tennis=True)
assert one("tennis_atp_aus_open_singles", "Jannik Sinner", "Aleksandar Zverev", data) == (3, 0, "")
assert one("tennis_atp_aus_open_singles", "Aleksandar Zverev", "Jannik Sinner", data) == (0, 3, "")
# Another player with the same surname is not him.
assert one("tennis_atp_aus_open_singles", "Mischa Zverev", "Jannik Sinner", data) is None
# Retired after one full set: the player who went through wins.
ret = board(tennis_comp(player("A One", [6, 2], False), player("B Two", [3, 1], True),
                        done("STATUS_RETIRED", "Retired")), tennis=True)
assert one("tennis_atp_x", "A One", "B Two", ret) == (1, 2, "retired")
# Retired in the first set, or a walkover: not settled.
early = board(tennis_comp(player("A One", [2], False), player("B Two", [1], True),
                          done("STATUS_RETIRED", "Retired")), tennis=True)
assert one("tennis_atp_x", "A One", "B Two", early) is None
walk = board(tennis_comp(player("A One", [], False), player("B Two", [], True),
                         done("STATUS_FINAL", "Walkover")), tennis=True)
assert one("tennis_atp_x", "A One", "B Two", walk) is None
# Winner flag and sets disagree, or not finished: nothing.
odd = board(tennis_comp(player("A One", [6, 6], False), player("B Two", [1, 1], True)), tennis=True)
assert one("tennis_atp_x", "A One", "B Two", odd) is None
live = board(tennis_comp(player("A One", [6], False), player("B Two", [1], False),
                         {"type": {"name": "STATUS_IN_PROGRESS", "completed": False}}), tennis=True)
assert one("tennis_atp_x", "A One", "B Two", live) is None

# Basketball: ESPN's school names differ a little; "State" schools must not be mixed up.
data = board({"id": "1", "status": done(), "competitors": [
    team("UT Martin Skyhawks", 80), team("Northwestern State Demons", 70)]})
assert one("basketball_ncaab", "Tenn-Martin Skyhawks", "Northwestern St Demons",
           data) == (80, 70, "")
data = board({"id": "1", "status": done(), "competitors": [
    team("Tennessee State Tigers", 60), team("Kansas Jayhawks", 90)]})
assert one("basketball_ncaab", "Tennessee Volunteers", "Kansas Jayhawks", data) is None
# A different day is a different match.
assert one("basketball_ncaab", "Tennessee State Tigers", "Kansas Jayhawks", data,
           "2027-01-22T10:00:00Z") is None

# Football: the result after 90 minutes.
full = board({"id": "1", "status": done("STATUS_FULL_TIME"), "competitors": [
    team("Real Madrid", 5), team("Osasuna", 0)]})
assert one("soccer_spain_la_liga", "Real Madrid", "CA Osasuna", full) == (5, 0, "")
extra = board({"id": "1", "status": done("STATUS_FINAL_AET"), "competitors": [
    team("Real Madrid", 2), team("Osasuna", 1)]})
assert one("soccer_spain_copa_del_rey", "Real Madrid", "CA Osasuna", extra) is None
assert espn.paths("basketball_euroleague") == [] and espn.paths("handball_x") == []


def goal(team_id, minute, shootout=False):
    return {"scoringPlay": True, "shootout": shootout, "clock": {"displayValue": minute},
            "team": {"id": team_id}}


def tie(home, away, hs, as_, goals, name="STATUS_FINAL_AET"):
    return board({"id": "9", "status": done(name), "details": goals, "competitors": [
        dict(team(home, hs), id="h"), dict(team(away, as_), id="a")]})


# Extra time: counted back to 90 minutes; stoppage time counts, extra time and shootouts do not.
et = tie("Tarancon", "Levante", 1, 2, [goal("h", "53'"), goal("a", "80'"), goal("a", "120'+4'")])
assert one("soccer_spain_copa_del_rey", "Tarancón", "Levante", et) == (1, 1, "90 minutes")
late = tie("Navalcarnero", "Real Betis", 2, 3, [goal("a", "5'"), goal("h", "49'"), goal("h", "79'"),
           goal("a", "90'+2'"), goal("a", "96'")])
assert one("soccer_spain_copa_del_rey", "Navalcarnero", "Real Betis", late) == (2, 2, "90 minutes")
pens = tie("Home Town", "Away City", 1, 1, [goal("h", "10'"), goal("a", "20'"),
           goal("a", "120'", True)], "STATUS_FINAL_PEN")
assert one("soccer_fa_cup", "Home Town", "Away City", pens) == (1, 1, "90 minutes")
# Goals that do not add up to the final score are not guessed from.
gap = tie("Home Town", "Away City", 2, 1, [goal("h", "10'")])
assert one("soccer_fa_cup", "Home Town", "Away City", gap) is None

# The odds feed reports the score after extra time; the bot settles on 90 minutes.
assert espn.extra_time_possible("soccer_spain_copa_del_rey")
assert not espn.extra_time_possible("soccer_spain_la_liga")
assert not espn.extra_time_possible("basketball_euroleague")
feed = {"id": "f1", "completed": True, "home_team": "Tarancon", "away_team": "Levante",
        "commence_time": START, "scores": [{"name": "Tarancon", "score": "1"},
                                           {"name": "Levante", "score": "2"}]}
bot.CONFIG.update(espn_scores=True, cup_wait_hours=30)
bet = {"market": "h2h", "sel": "Levante", "pick": "Levante to win", "point": None}
assert bot.leg_result(bet, feed) == "won"  # what the feed alone would say
espn.CACHE.clear()
espn.fetch = lambda path, query, day: et
fixed = bot.regulation_time("soccer_spain_copa_del_rey", feed, NOW)
assert fixed["source"] == "espn" and bot.leg_result(bet, fixed) == "lost"
# ESPN silent: a cup bet waits, then takes the feed; a league bet takes the feed at once.
espn.CACHE.clear()
espn.fetch = lambda path, query, day: {}
assert bot.regulation_time("soccer_spain_copa_del_rey", feed,
                           datetime(2027, 1, 19, 20, 0, tzinfo=timezone.utc)) is None
assert bot.regulation_time("soccer_spain_copa_del_rey", feed,
                           datetime(2027, 1, 21, 7, 0, tzinfo=timezone.utc)) is feed
assert bot.regulation_time("soccer_spain_la_liga", feed, NOW) is feed
assert bot.regulation_time("basketball_nba", feed, NOW) is feed

# In the bot: an overdue tennis ticket leg is settled from ESPN and recorded.
bot.FALLBACK_PATH = Path("/tmp/test_espn_fallback.csv")
bot.FALLBACK_PATH.unlink(missing_ok=True)
bot.CONFIG.update(espn_scores=True, fallback_scores=True)
bot.SCORES.clear()
bot.SCORES["t1"] = {"id": "t1", "completed": True, "scores": None}  # feed: no score
bot.read_picks, bot.read_shadow = lambda: [], lambda: []
bot.fetch_scores = lambda keys: bot.SCORES
bot.gemini_keys = lambda: []
data = board(tennis_comp(player("Jannik Sinner", [6, 6], True),
                         player("Some Qualifier", [0, 1], False)), tennis=True)
espn.fetch = lambda path, query, day: data
leg = {"event_id": "t1", "sport_key": "tennis_atp_aus_open_singles", "home": "Jannik Sinner",
       "away": "Some Qualifier", "start": START, "result": "pending", "market": "h2h",
       "sel": "Jannik Sinner", "point": None}
state = {"open_tickets": [{"legs": [leg]}]}
used = bot.fill_missing_scores(state, NOW)
assert used["t1"]["source"] == "espn"
assert bot.leg_result(leg, bot.SCORES["t1"]) == "won"
assert "espn" in bot.FALLBACK_PATH.read_text()
# Switched off: nothing is asked.
bot.SCORES.clear()
bot.CONFIG["espn_scores"] = False
assert bot.fill_missing_scores(state, NOW) == {}
# A match that started under espn_after_hours ago waits.
bot.CONFIG["espn_scores"] = True
assert bot.fill_missing_scores(state, datetime(2027, 1, 19, 11, 0, tzinfo=timezone.utc)) == {}

# The safe single without tennis is kept beside the one with it.
base = {"market": "h2h", "point": None, "odds": 1.08, "best_odds": 1.09, "best_book": "x",
        "consensus": 0.9, "sharp": 0.9, "start": START, "match": "a v b", "pick": "a",
        "home": "a", "away": "b"}
cands = [dict(base, event_id="t", sport_key="tennis_atp_aus_open_singles", sel="a",
              power_prob=0.93, prob=0.93),
         dict(base, event_id="f", sport_key="soccer_epl", sel="a", power_prob=0.88, prob=0.88)]
legs = bot.build_safe_single(bot.settleable(cands))
assert legs[0]["event_id"] == "t"
shadows = dict(bot.shadow_tickets(cands))
assert shadows["safe_cal"][0]["event_id"] == "t"
assert shadows["safe_no_tennis"][0]["event_id"] == "f"

bot.FALLBACK_PATH.unlink(missing_ok=True)
print("test_espn: all passed")
