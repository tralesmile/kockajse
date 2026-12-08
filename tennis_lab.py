#!/usr/bin/env python3
"""Are tennis favourites under-priced by the sharp bookmaker, and where?

The bot's chance for a match is Pinnacle's price with the margin removed by the power
method. That has been checked on football only. This replays it on tennis-data.co.uk
(ATP and WTA, Pinnacle prices PSW/PSL) before the Australian Open in January 2027.

Rules fixed before the first run, so the result cannot be fitted afterwards:
  * favourite = the player with the shorter Pinnacle price, chance 55-85% (the range the
    bot's ticket uses); completed matches only (retirements are counted apart);
  * groups: tour, level, best of 5, round, surface;
  * a group "passes" only if favourites won more than priced by at least 2 standard errors
    in 2013-2019 AND by at least 1 standard error in 2020-2026.

Usage:
  python tennis_lab.py --fetch              (downloads; needs openpyxl)
  python tennis_lab.py --dir <folder>       (files named atp-YYYY.xlsx / wta-YYYY.xlsx or .csv)
Writes data/backtest/tennis.md and tennis.json.
"""
import argparse
import csv
import io
import json
import math
import sys
import urllib.request
import zipfile
from pathlib import Path

import bot

ROOT = Path(__file__).resolve().parent
YEARS = range(2013, 2027)
# The first address that answers is used; the site has changed its layout before.
FOLDERS = {"atp": "{year}", "wta": "{year}w"}
BASES = ("http://www.tennis-data.co.uk/{folder}/{year}.xlsx",
         "https://www.tennis-data.co.uk/{folder}/{year}.xlsx",
         "http://www.tennis-data.co.uk/{folder}/{year}.zip")
SPLIT = 2020          # first year of the confirmation half
LOW, HIGH = 0.55, 0.85
MIN_EARLY_Z, MIN_LATE_Z, MIN_N = 2.0, 1.0, 200


def xlsx_rows(data):
    import openpyxl
    sheet = openpyxl.load_workbook(io.BytesIO(data), read_only=True).worksheets[0]
    rows = sheet.iter_rows(values_only=True)
    head = [str(h or "").strip() for h in next(rows)]
    return [dict(zip(head, r)) for r in rows]


def download(tour, year, opener=urllib.request.urlopen):
    """Bytes of one season's workbook; raises with the HTTP code of every address tried."""
    tried = []
    for base in BASES:
        url = base.format(folder=FOLDERS[tour].format(year=year), year=year)
        try:
            with opener(url, timeout=60) as resp:
                data = resp.read()
            if url.endswith(".zip"):
                with zipfile.ZipFile(io.BytesIO(data)) as box:
                    data = box.read(next(n for n in box.namelist() if n.lower().endswith(".xlsx")))
            return data
        except Exception as exc:  # noqa: BLE001
            tried.append(str(getattr(exc, "code", "") or type(exc).__name__))
    raise OSError("/".join(tried))


def num(value):
    try:
        v = float(value)
    except (TypeError, ValueError):
        return None
    return v if v > 1 else None


def match(row, tour, year):
    """One match as {p, won, retired, groups}, or None without a usable Pinnacle price.
    The files list winner (W) and loser (L), so the favourite is chosen from the prices
    alone and "won" says whether that player is the winner."""
    w, l = num(row.get("PSW")), num(row.get("PSL"))
    # equal prices have no favourite; an overround outside 0-15% is a typing error
    if not w or not l or w == l or not 1.0 <= 1 / w + 1 / l <= 1.15:
        return None
    comment = str(row.get("Comment") or "").strip().lower()
    if comment not in ("completed", "retired"):
        return None  # walkovers and disqualifications are voided by bookmakers
    probs = bot.power_devig([w, l])
    fav = 0 if w < l else 1
    level = str(row.get("Series") or row.get("Tier") or "").strip()
    slam = "grand slam" in level.lower()
    rnd = str(row.get("Round") or "").strip()
    groups = ["all", tour, "Grand Slam" if slam else "not Grand Slam",
              f"{tour} Grand Slam" if slam else f"{tour} other events",
              f"surface {str(row.get('Surface') or '').strip()}",
              f"round {rnd}" if rnd in ("1st Round", "2nd Round") else "later rounds"]
    if str(row.get("Best of") or "").strip().startswith("5"):
        groups.append("best of 5")
    if slam and "australian" in str(row.get("Tournament") or "").lower():
        groups.append("Australian Open")
    return {"year": year, "p": probs[fav], "won": fav == 0,
            "retired": comment == "retired", "groups": groups}


def stat(matches):
    """(n, favourite win rate minus priced chance, standard error)."""
    n = len(matches)
    if not n:
        return 0, 0.0, 0.0
    gap = sum(m["won"] - m["p"] for m in matches) / n
    se = math.sqrt(sum(m["p"] * (1 - m["p"]) for m in matches)) / n
    return n, gap, se


def analyse(matches):
    used = [m for m in matches if not m["retired"] and LOW <= m["p"] <= HIGH]
    out = {}
    for name in sorted({g for m in used for g in m["groups"]}):
        mine = [m for m in used if name in m["groups"]]
        early = stat([m for m in mine if m["year"] < SPLIT])
        late = stat([m for m in mine if m["year"] >= SPLIT])
        passes = (early[0] >= MIN_N and late[0] >= MIN_N
                  and early[1] >= MIN_EARLY_Z * early[2] and late[1] >= MIN_LATE_Z * late[2])
        out[name] = {"early": early, "late": late, "passes": passes}
    return out


def report(matches, result, missing):
    retired = sum(m["retired"] for m in matches)
    lines = ["# Tennis favourites against Pinnacle's price (tennis_lab.py)", "",
             f"{len(matches)} matches with a Pinnacle price, {retired} ended by retirement "
             f"({100 * retired / max(1, len(matches)):.1f}%, left out below). Favourites with a "
             f"margin-free chance of {LOW:.0%}-{HIGH:.0%} (power method). 'Gap' is won minus "
             "priced, in percentage points; plus means the favourite is under-priced. A group "
             f"passes with a gap of {MIN_EARLY_Z:g}+ standard errors before {SPLIT} and "
             f"{MIN_LATE_Z:g}+ from {SPLIT}.", "",
             f"| Group | n 2013-{SPLIT - 1} | Gap | se | n {SPLIT}-2026 | Gap | se | Passes |",
             "|---|---|---|---|---|---|---|---|"]
    for name, r in result.items():
        (n1, g1, s1), (n2, g2, s2) = r["early"], r["late"]
        lines.append(f"| {name} | {n1} | {100 * g1:+.1f} | {100 * s1:.1f} | {n2} | {100 * g2:+.1f} "
                     f"| {100 * s2:.1f} | {'YES' if r['passes'] else 'no'} |")
    if missing:
        lines += ["", "Files not read: " + ", ".join(missing)]
    return "\n".join(lines) + "\n"


def load(folder=None):
    matches, missing = [], []
    for tour in FOLDERS:
        for year in YEARS:
            try:
                if folder:
                    path = Path(folder) / f"{tour}-{year}.csv"
                    if path.exists():
                        rows = list(csv.DictReader(path.open(encoding="utf-8")))
                    else:
                        rows = xlsx_rows((Path(folder) / f"{tour}-{year}.xlsx").read_bytes())
                else:
                    rows = xlsx_rows(download(tour, year))
            except Exception as exc:  # one bad year must not lose the rest
                missing.append(f"{tour} {year} ({type(exc).__name__}: {exc})"[:80])
                continue
            matches += [m for m in (match(r, tour.upper(), year) for r in rows) if m]
    return matches, missing


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--dir")
    ap.add_argument("--out", default=str(ROOT / "data" / "backtest"))
    args = ap.parse_args(argv)
    if not args.fetch and not args.dir:
        ap.error("give --fetch or --dir")
    matches, missing = load(args.dir)
    if len(matches) < 1000:
        sys.exit(f"Only {len(matches)} matches read; not writing a report. {missing[:5]}")
    result = analyse(matches)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    text = report(matches, result, missing)
    (out / "tennis.md").write_text(text)
    (out / "tennis.json").write_text(json.dumps(
        {"matches": len(matches), "missing": missing, "groups": result}, indent=1) + "\n")
    print(text)


if __name__ == "__main__":
    main()
