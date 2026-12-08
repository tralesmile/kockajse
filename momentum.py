#!/usr/bin/env python3
"""Price momentum from a team's previous league match (8 Dec 2026 evening review).

When money moved Pinnacle's or Bet365's price towards a team before its LAST match, that team
has tended to be underrated in the NEXT one. The signal is the move of the chance (logit,
close minus early price) of the team's previous match, minus the same for its opponent.
On 2019-2026 European league matches the third of favourites with the best signal won 2.5
points more than priced and the worst third 1.1 points less (Bet365 prices, z 4.1); older
seasons, other price sources and a decay check agree (data/backtest/signals.md).

Data: football-data.co.uk's free current-season files (Bet365 early and closing prices). Any
failure leaves the chances untouched: this must never stop the daily ticket.

python momentum.py --check [--dir <mirror>/data]   re-tests the signal season by season and
writes data/backtest/momentum.md (without --dir it downloads the files).
"""
import argparse
import csv
import io
import math
import re
import sys
import unicodedata
import urllib.request
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
URL = "https://www.football-data.co.uk/mmz4281/{season}/{code}.csv"
# The Odds API league -> football-data file
CODES = {
    "soccer_epl": "E0", "soccer_efl_champ": "E1", "soccer_england_league1": "E2",
    "soccer_england_league2": "E3", "soccer_spl": "SC0", "soccer_germany_bundesliga": "D1",
    "soccer_germany_bundesliga2": "D2", "soccer_spain_la_liga": "SP1",
    "soccer_spain_segunda_division": "SP2", "soccer_italy_serie_a": "I1",
    "soccer_italy_serie_b": "I2", "soccer_france_ligue_one": "F1",
    "soccer_france_ligue_two": "F2", "soccer_netherlands_eredivisie": "N1",
    "soccer_belgium_first_div": "B1", "soccer_portugal_primeira_liga": "P1",
    "soccer_turkey_super_league": "T1", "soccer_greece_super_league": "G1",
}
# The Odds API name (after normalise) -> football-data name, where they really differ
ALIASES = {
    "manchester city": "Man City", "manchester united": "Man United",
    "nottingham forest": "Nott'm Forest", "wolverhampton wanderers": "Wolves",
    "sheffield wednesday": "Sheffield Weds", "west bromwich albion": "West Brom",
    "queens park rangers": "QPR", "peterborough united": "Peterboro",
    "bristol rovers": "Bristol Rvs", "wimbledon": "AFC Wimbledon",
    "brighton and hove albion": "Brighton", "preston north end": "Preston",
    "milton keynes dons": "Milton Keynes Dons", "plymouth argyle": "Plymouth",
    "bayer leverkusen": "Leverkusen", "borussia dortmund": "Dortmund",
    "borussia monchengladbach": "M'gladbach", "eintracht frankfurt": "Ein Frankfurt",
    "koln": "FC Koln", "hamburger sv": "Hamburg", "fsv mainz": "Mainz",
    "athletic bilbao": "Ath Bilbao", "atletico madrid": "Ath Madrid", "real betis": "Betis",
    "real sociedad": "Sociedad", "real sociedad b": "Sociedad B", "espanyol": "Espanol",
    "rayo vallecano": "Vallecano", "celta vigo": "Celta", "deportivo la coruna": "La Coruna",
    "real racing club de santander": "Santander", "sporting gijon": "Sp Gijon",
    "inter milan": "Inter", "atalanta": "Atalanta", "hellas verona": "Verona",
    "paris saint germain": "Paris SG", "saint etienne": "St Etienne",
    "stade de reims": "Reims", "twente enschede": "Twente", "nec nijmegen": "Nijmegen",
    "fortuna sittard": "For Sittard", "sporting lisbon": "Sp Lisbon", "sporting": "Sp Lisbon",
    "sporting cp": "Sp Lisbon", "braga": "Sp Braga", "vitoria": "Guimaraes",
    "cs maritimo": "Maritimo", "union saint gilloise": "St. Gilloise",
    "sint truiden": "St Truiden", "leuven": "Oud-Heverlee Leuven",
    "zulte waregem": "Waregem", "basaksehir": "Buyuksehyr", "goztepe": "Goztep",
    "torku konyaspor": "Konyaspor", "caykur rizespor": "Rizespor",
    "gazisehir gaziantep": "Gaziantep", "ca osasuna": "Osasuna", "burton albion": "Burton",
    "royal antwerp": "Antwerp", "standard liege": "Standard", "ado den haag": "Den Haag",
    "amed": "Amedspor", "erzurum bb": "Erzurumspor", "celta fortuna": "Celta B",
    "academico de viseu": "Academico Viseu", "ae kifisia": "Kifisia",
    "aris thessaloniki": "Aris", "atromitos athens": "Atromitos", "levadiakos": "Levadeiakos",
    "olympiakos piraeus": "Olympiakos", "paok thessaloniki": "PAOK",
    "panetolikos agrinio": "Panetolikos", "volos": "Volos NFC",
}
STOP = {"fc", "cf", "afc", "sc", "cd", "ad", "sd", "ac", "as", "us", "ss", "sk", "kv", "jk",
        "af", "fk", "rc", "usl", "tsg", "vfb", "f", "c", "bc", "04", "05", "1", "1929"}
SUFFIXES = {"city", "town", "united", "rovers", "wanderers", "county", "athletic",
            "alexandra", "stanley", "hotspur"}
DEFAULTS = {"b": 0.2, "max_age_days": 30, "clip": 0.6}


def normalise(name):
    text = unicodedata.normalize("NFKD", name or "").encode("ascii", "ignore").decode().lower()
    words = re.sub(r"[^a-z0-9 ]", "", text.replace("-", " ")).split()
    return " ".join(w for w in words if w not in STOP) or " ".join(words)


def match_team(name, teams):
    """The football-data team for an Odds API name, or None. No guessing by similarity: a
    wrong team is worse than no signal."""
    table = {normalise(t): t for t in teams}
    key = normalise(name)
    alias = ALIASES.get(key)
    if alias and normalise(alias) in table:
        return table[normalise(alias)]
    if key in table:
        return table[key]
    words = key.split()
    if len(words) > 1 and words[-1] in SUFFIXES:
        return table.get(" ".join(words[:-1]))
    return None


def power_devig(prices):
    import bot
    return bot.power_devig(prices)


def _logit(p):
    p = min(max(p, 1e-6), 1 - 1e-6)
    return math.log(p / (1 - p))


def _prices(row, keys):
    try:
        values = [float(row[k]) for k in keys]
    except (KeyError, TypeError, ValueError):
        return None
    return power_devig(values) if all(v > 1 for v in values) else None


def _day(text):
    for fmt in ("%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(text or "", fmt).date()
        except ValueError:
            continue
    return None


def parse(text):
    """Played matches of one file in date order: teams, result, early and closing chances."""
    out = []
    for row in csv.DictReader(io.StringIO(text.lstrip("﻿"))):
        day, home, away = _day(row.get("Date")), row.get("HomeTeam"), row.get("AwayTeam")
        if not day or not home or not away or row.get("FTR") not in ("H", "D", "A"):
            continue
        early = _prices(row, ("B365H", "B365D", "B365A"))
        close = _prices(row, ("B365CH", "B365CD", "B365CA"))
        out.append({"day": day, "home": home, "away": away, "result": row["FTR"],
                    "early": early, "close": close})
    return sorted(out, key=lambda m: m["day"])


def team_moves(matches, before=None):
    """{team: (day, move)} of each team's latest match before the given day. A match without
    both prices clears the team's entry: an older move is a much weaker signal."""
    out = {}
    for m in matches:
        if before and m["day"] >= before:
            continue
        for team, i in ((m["home"], 0), (m["away"], 2)):
            if m["early"] and m["close"]:
                out[team] = (m["day"], _logit(m["close"][i]) - _logit(m["early"][i]))
            else:
                out[team] = (m["day"], None)
    return out


def season_code(day):
    start = day.year if day.month >= 7 else day.year - 1
    return f"{start % 100:02d}{(start + 1) % 100:02d}"


def download(url):
    request = urllib.request.Request(url, headers={"User-Agent": "kockajse-bot"})
    with urllib.request.urlopen(request, timeout=20) as response:
        raw = response.read()
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("latin-1")


def load(sport_keys, today):
    """{sport_key: parsed matches of this season} for the leagues that have a file."""
    out = {}
    for key in sorted(set(sport_keys) & set(CODES)):
        try:
            matches = parse(download(URL.format(season=season_code(today), code=CODES[key])))
        except Exception as exc:  # noqa: BLE001 - an optional signal must never stop the run
            print(f"Momentum: no file for {key}: {exc}")
            continue
        if matches:
            out[key] = matches
    return out


def signals(cands, leagues, config=None):
    """{(event_id, team): signal} from the two sides' previous matches, and a report of how
    many fixtures were covered and which names did not match."""
    cfg = dict(DEFAULTS, **(config or {}))
    out, events, unmatched = {}, {}, set()
    for c in cands:
        if c.get("market") == "h2h" and c.get("sport_key") in leagues:
            events[c["event_id"]] = c
    covered = 0
    for eid, c in events.items():
        day = date.fromisoformat(c["start"][:10])
        matches = leagues[c["sport_key"]]
        names = {m["home"] for m in matches} | {m["away"] for m in matches}
        moves = team_moves(matches, before=day)
        sides = []
        for name in (c.get("home"), c.get("away")):
            team = match_team(name, names)
            if team is None:
                unmatched.add(f"{c['sport_key']}: {name}")
            last = moves.get(team)
            if last and last[1] is not None and (day - last[0]).days <= cfg["max_age_days"]:
                sides.append((team, last[1]))
        if len(sides) == 2 and sides[0][0] != sides[1][0]:
            x = max(-cfg["clip"], min(cfg["clip"], sides[0][1] - sides[1][1]))
            out[(eid, c["home"])], out[(eid, c["away"])] = x, -x
            covered += 1
    return out, {"fixtures": len(events), "with_signal": covered,
                 "unmatched": sorted(unmatched)}


def tilt(cands, found, config=None):
    """Candidates whose moneyline chance carries the momentum correction. The input is not
    modified; anything without a signal is passed through."""
    b = dict(DEFAULTS, **(config or {}))["b"]
    out = []
    for c in cands:
        x = found.get((c.get("event_id"), c.get("sel")))
        p = c.get("power_prob")
        if x and p and c.get("market") == "h2h":
            new = 1 / (1 + math.exp(-(_logit(p) + b * x)))
            c = dict(c, power_prob=min(0.97, new), momentum=round(x, 3))
        out.append(c)
    return out


# ------------------------------------------------------------- re-test ----
def season_rows(matches):
    """Favourites (early chance 50%+) of one league season with their signal."""
    rows, last = [], {}
    i = 0
    while i < len(matches):
        j = i
        while j < len(matches) and matches[j]["day"] == matches[i]["day"]:
            j += 1
        for m in matches[i:j]:
            h, a = last.get(m["home"]), last.get(m["away"])
            if m["early"] and m["close"] and h is not None and a is not None:
                side = 0 if m["early"][0] >= m["early"][2] else 2
                if m["early"][side] >= 0.5:
                    rows.append({"x": (h - a) if side == 0 else (a - h),
                                 "p": m["early"][side], "close": m["close"][side],
                                 "won": int(m["result"] == ("H" if side == 0 else "A"))})
        for team, (_, move) in team_moves(matches[i:j]).items():
            last[team] = move
        i = j
    return rows


def thirds(rows):
    """((n, won-priced, move) of the best third, the same for the worst, gap, z)."""
    if len(rows) < 30:
        return None
    ordered = sorted(rows, key=lambda r: r["x"])
    size = len(rows) // 3
    out = []
    for group in (ordered[-size:], ordered[:size]):
        n = len(group)
        out.append((n, sum(r["won"] - r["p"] for r in group) / n,
                    sum(r["close"] - r["p"] for r in group) / n,
                    math.sqrt(sum(r["p"] * (1 - r["p"]) for r in group)) / n))
    gap = out[0][1] - out[1][1]
    return out[0][:3], out[1][:3], gap, gap / math.hypot(out[0][3], out[1][3])


def check(folder=None, seasons=("1920", "2021", "2122", "2223", "2324", "2425", "2526", "2627"),
          out=None):
    lines = ["# Price momentum from the previous match: season by season", "",
             "Favourites (Bet365 early chance 50%+). Signal: how far the price moved towards "
             "the team before its previous league match, minus the same for the opponent. "
             "Built by momentum.py --check.", "",
             "| Season | Favourites | Best third: won minus priced | Worst third | Gap "
             "(points) | z | Best third: later price move | Worst third |", "|" + "---|" * 8]
    everything, teams = [], {}
    for season in seasons:
        rows = []
        for key, code in CODES.items():
            text = None
            if folder:
                continue
            try:
                text = download(URL.format(season=season, code=code))
            except Exception as exc:  # noqa: BLE001
                print(f"skip {season} {code}: {exc}", file=sys.stderr)
                continue
            matches = parse(text)
            rows.extend(season_rows(matches))
            if season == seasons[-1]:
                teams[key] = sorted({m["home"] for m in matches} | {m["away"] for m in matches})
        if folder:
            for path in sorted(Path(folder).rglob(f"season-{season}.csv")):
                rows.extend(season_rows(parse(path.read_text(encoding="latin-1")
                                              .replace("ï»¿", ""))))
        everything.extend(rows)
        found = thirds(rows)
        if found:
            lines.append(_line(season, len(rows), found))
    found = thirds(everything)
    if found:
        lines.append(_line("all", len(everything), found))
    if teams:
        lines += ["", "Team names in the newest season's files (for the name matcher):", ""]
        lines += [f"- {key}: {', '.join(names)}" for key, names in teams.items()]
    path = Path(out or ROOT / "data" / "backtest" / "momentum.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def _line(label, n, found):
    (_, g1, m1), (_, g2, m2), gap, z = found
    return (f"| {label} | {n} | {100 * g1:+.1f} | {100 * g2:+.1f} | {100 * gap:+.1f} | "
            f"{z:+.1f} | {100 * m1:+.2f} | {100 * m2:+.2f} |")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", required=True)
    ap.add_argument("--dir")
    ap.add_argument("--out")
    args = ap.parse_args()
    check(args.dir, out=args.out)
