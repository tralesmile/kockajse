"""Does ESPN's own rating model (BPI) know something a heavy favourite's price does not?
(17 Dec 2026 evening review)

The daily safe single ranks on the price alone (with the point spread for college games). Home
made ratings built from past scores added nothing (16 Dec), but ESPN's BPI also uses preseason
strength, travel and rest, and a public college basketball project found its spread bets did
better when BPI agreed (github.com/chrismcguirk07/cbb-betting-model). ESPN's core API keeps the
pre-game projection of past games, so this fetches it for every favourite of fav_study's
collected games and tests it on top of the price, out of season.

Runs in GitHub Actions (ESPN is not reachable from the review's sandbox): the workflow
"BPI study". No Odds API or Gemini requests.

    python bpi_study.py                 fetch missing projections, then write the report
    python bpi_study.py --report-only   rebuild the report from the collected rows
"""
import argparse
import csv
import gzip
import json
import math
import sys
from concurrent.futures import ThreadPoolExecutor
from statistics import NormalDist

import fav_study as study

OUT = study.OUT
STUDY = OUT / "basketball_favourites.csv.gz"
PATH = OUT / "bpi.csv.gz"
FIELDS = ["league", "event_id", "bpi_home", "modified"]
MIN_PRICE_CHANCE = 0.70   # projections are fetched for favourites at least this likely
SPREAD_SD = 11.0


def projection(data):
    """The home side's pre-game win chance (0 to 1) in an ESPN predictor answer, else None."""
    for side, home in (("homeTeam", True), ("awayTeam", False)):
        for stat in (data.get(side) or {}).get("statistics") or []:
            if stat.get("name") == "gameProjection":
                try:
                    value = float(stat.get("value")) / 100
                except (TypeError, ValueError):
                    continue
                if 0 < value < 1:
                    return value if home else 1 - value
    return None


def predictor_url(league, eid):
    return f"{study.CORE}/{league}/events/{eid}/competitions/{eid}/predictor"


def fetch(row):
    data = study.get(predictor_url(row["league"], row["event_id"]))
    value = projection(data)
    if value is None:
        return None
    return {"league": row["league"], "event_id": row["event_id"], "bpi_home": f"{value:.4f}",
            "modified": str(data.get("lastModified", ""))[:10]}


def read_rows(path):
    if not path.exists():
        return []
    with gzip.open(path, "rt") as fh:
        return list(csv.DictReader(fh))


def collect(rows, known, workers=8):
    have = {(r["league"], r["event_id"]) for r in known}
    todo = [r for r in rows if (r["league"], r["event_id"]) not in have
            and (study.favourite(r) or {}).get("prop", 0) >= MIN_PRICE_CHANCE]
    if todo:  # one raw answer in the log, so a changed format can be seen
        first = todo[0]
        print("sample:", json.dumps(study.get(predictor_url(first["league"], first["event_id"])))[:900])
    with ThreadPoolExecutor(workers) as pool:
        found = [r for r in pool.map(fetch, todo) if r]
    print(f"asked {len(todo)} projections, got {len(found)}; {len(study.FAILED)} failed requests")
    return known + found


def joined(rows, projections):
    """Favourites with a projection: "price" is what the live rule ranks on (blend of the two
    de-margins, averaged with the spread's chance for college games) and "bpi" the
    projection for the same team."""
    bpi = {(r["league"], r["event_id"]): r for r in projections}
    out = []
    for row in rows:
        f = study.favourite(row)
        got = bpi.get((row["league"], row["event_id"]))
        if not f or not got:
            continue
        price = (f["prop"] + f["power"]) / 2 if row["league"] != "nba" else f["prop"]
        home_fav = study.american(row["home_ml"]) < study.american(row["away_ml"])
        if row["league"] == "mens-college-basketball":
            try:
                by = -float(row["spread"]) if home_fav else float(row["spread"])
            except (TypeError, ValueError):
                by = 0
            if 0 < by <= 60:
                price = (price + NormalDist().cdf(by / SPREAD_SD)) / 2
        home = float(got["bpi_home"])
        out.append(dict(f, price=price, bpi=home if home_fav else 1 - home,
                        month=row["date"][5:7],
                        late=int(bool(got["modified"]) and got["modified"] > row["date"])))
    return out


def logit(p):
    p = min(max(p, 0.005), 0.995)
    return math.log(p / (1 - p))


def solve(matrix, vector):
    """Gaussian elimination for the small symmetric systems of the fit."""
    n = len(vector)
    a = [list(matrix[i]) + [vector[i]] for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            factor = a[j][i] / a[i][i]
            a[j] = [x - factor * y for x, y in zip(a[j], a[i])]
    out = [0.0] * n
    for i in reversed(range(n)):
        out[i] = (a[i][n] - sum(a[i][j] * out[j] for j in range(i + 1, n))) / a[i][i]
    return out


def fit(xs, ys, steps=25):
    """Logistic regression weights by Newton's method (a tiny ridge keeps it stable)."""
    k = len(xs[0])
    w = [0.0] * k
    for _ in range(steps):
        grad = [-1e-6 * w[i] for i in range(k)]
        hess = [[1e-6 if i == j else 0.0 for j in range(k)] for i in range(k)]
        for x, y in zip(xs, ys):
            p = 1 / (1 + math.exp(-sum(a * b for a, b in zip(w, x))))
            for i in range(k):
                grad[i] += (y - p) * x[i]
                for j in range(k):
                    hess[i][j] += p * (1 - p) * x[i] * x[j]
        w = [a + b for a, b in zip(w, solve(hess, grad))]
    return w


def features(f, with_bpi):
    base = [1.0, logit(f["price"])]
    return base + [logit(f["bpi"]) - logit(f["price"])] if with_bpi else base


def loss(p, won):
    p = min(max(p, 1e-6), 1 - 1e-6)
    return -math.log(p if won else 1 - p)


def walk_forward(favs):
    """Out-of-season log loss with and without BPI: fit on the earlier seasons, test on the
    next. Returns (rows of the report, {id of favourite: fitted chance with BPI})."""
    lines, chance, gains = [], {}, []
    seasons = sorted({f["season"] for f in favs})
    for season in seasons[1:]:
        train = [f for f in favs if f["season"] < season]
        test = [f for f in favs if f["season"] == season]
        models = {flag: fit([features(f, flag) for f in train], [f["won"] for f in train])
                  for flag in (False, True)}
        part = []
        for f in test:
            ps = {flag: 1 / (1 + math.exp(-sum(a * b for a, b in zip(w, features(f, flag)))))
                  for flag, w in models.items()}
            chance[id(f)] = ps[True]
            part.append(loss(ps[False], f["won"]) - loss(ps[True], f["won"]))
        gains += part
        lines.append(f"| {season} | {len(test)} | {models[True][2]:+.3f} | "
                     f"{1e4 * sum(part) / len(part):+.1f} |")
    if gains:
        n, mean = len(gains), sum(gains) / len(gains)
        se = math.sqrt(sum((g - mean) ** 2 for g in gains) / max(n - 1, 1) / n)
        lines.append(f"| all tested | {n} | - | {1e4 * mean:+.1f} ± {1e4 * se:.1f} |")
    return lines, chance


RULES = {
    "price (the live rule)": (lambda f, m: f["price"], None),
    "quarter BPI": (lambda f, m: 0.75 * f["price"] + 0.25 * f["bpi"], None),
    "half BPI": (lambda f, m: 0.5 * (f["price"] + f["bpi"]), None),
    "lower of the two": (lambda f, m: min(f["price"], f["bpi"]), None),
    "veto: BPI 10+ points below price": (lambda f, m: f["price"],
                                         lambda f: f["bpi"] >= f["price"] - 0.10),
    "veto: BPI below price": (lambda f, m: f["price"], lambda f: f["bpi"] >= f["price"]),
    "walk-forward fit": (lambda f, m: m.get(id(f), f["price"]), None),
}


def day_picks(favs, rule, model):
    """{date: the day's single under the rule} (odds 1.05 or more, price chance 70%+)."""
    chance, keep = RULES[rule]
    best = {}
    for f in favs:
        if f["odds"] < 1.05 or f["price"] < 0.70 or (keep and not keep(f)):
            continue
        key = (chance(f, model), f["price"])
        if f["date"] not in best or key > best[f["date"]][0]:
            best[f["date"]] = (key, f)
    return {d: f for d, (_, f) in best.items()}


def rule_lines(favs, model, seasons):
    part = [f for f in favs if f["season"] in seasons]
    base = day_picks(part, "price (the live rule)", model)
    lines = ["| Rule | Days | Won | Win rate | Days with another pick | Wins there: rule v live |",
             "|---|---|---|---|---|---|"]
    for name in RULES:
        picks = day_picks(part, name, model)
        differ = [d for d, f in picks.items() if d in base and f is not base[d]]
        wins = sum(f["won"] for f in picks.values())
        pair = f"{sum(picks[d]['won'] for d in differ)} v {sum(base[d]['won'] for d in differ)}"
        lines.append(f"| {name} | {len(picks)} | {wins} | {wins / max(len(picks), 1):.1%} "
                     f"| {len(differ)} | {pair if differ else '-'} |")
    return lines


GAPS = (("BPI 10+ below price", -9, -0.10), ("BPI 3 to 10 below", -0.10, -0.03),
        ("within 3", -0.03, 0.03), ("BPI 3 to 10 above", 0.03, 0.10),
        ("BPI 10+ above", 0.10, 9))


def gap_lines(favs):
    lines = ["| Price chance | BPI against price | Games | Won | Priced | Gap (points) |",
             "|---|---|---|---|---|---|"]
    for lo, hi in ((0.70, 0.85), (0.85, 0.93), (0.93, 1.01)):
        for label, a, b in GAPS:
            part = [f for f in favs if lo <= f["price"] < hi and a <= f["bpi"] - f["price"] < b]
            if part:
                lines.append(f"| {lo:.0%}-{min(hi, 1):.0%} " + study.line(label, part, "price"))
    return lines


def report(rows, projections):
    favs = joined(rows, projections)
    out = ["# ESPN's BPI against the price on heavy favourites", "",
           "Built by bpi_study.py. \"price\" is the chance the live rule ranks on; the odds are "
           "US closing moneylines.", ""]
    for league in sorted({f["league"] for f in favs}):
        group = [f for f in favs if f["league"] == league]
        n = len(group)
        out += [f"## {league}: {n} favourites with a projection", "",
                f"Log loss: price {sum(loss(f['price'], f['won']) for f in group) / n:.4f}, "
                f"BPI alone {sum(loss(f['bpi'], f['won']) for f in group) / n:.4f}. "
                f"Projections changed after game day: {sum(f['late'] for f in group) / n:.0%} "
                "(a BPI far better than the price would mean it saw the result).", "",
                "### Won against price, by how BPI differs", ""]
        out += gap_lines(group)
        fitted, model = walk_forward(group)
        out += ["", "### Out of season: log loss gain from adding BPI (x0.0001, positive is "
                "better)", "", "| Test season | Games | BPI weight | Gain |", "|---|---|---|---|"]
        out += fitted
        seasons = sorted({f["season"] for f in group})
        out += ["", "### The day's single, all seasons", ""]
        out += rule_lines(group, model, seasons)
        out += ["", "### The day's single, seasons after the first (the fit is out of sample)", ""]
        out += rule_lines(group, model, seasons[1:])
        out.append("")
    return "\n".join(out) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--report-only", action="store_true")
    args = p.parse_args(argv)
    rows = read_rows(STUDY)
    projections = read_rows(PATH)
    if not args.report_only:
        projections = collect(rows, projections)
        if len(projections) < 100:
            sys.exit(f"Only {len(projections)} projections; nothing written. "
                     f"{study.FAILED[:3]}")
        with gzip.open(PATH, "wt", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(projections)
    text = report(rows, projections)
    (OUT / "bpi.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
