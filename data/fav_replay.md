# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 45 of 47 | 42 | 93.3% | 90.9% | -1.5% | 0 | - |
| without the point spread | 45 of 47 | 40 | 88.9% | 91.0% | -6.2% | 3 | 1 v 3 |
| power chance everywhere | 46 of 47 | 42 | 91.3% | 92.4% | -3.4% | 7 | 6 v 7 |
| sharp price, no power step | 44 of 47 | 40 | 90.9% | 89.1% | -4.0% | 9 | 8 v 9 |
| average of all bookmakers | 44 of 47 | 40 | 90.9% | 88.4% | -4.1% | 9 | 8 v 9 |
| lowest chance any source gives | 44 of 47 | 40 | 90.9% | 88.4% | -4.1% | 9 | 8 v 9 |
| at most 2 points above the average bookmaker | 45 of 47 | 42 | 93.3% | 90.1% | -1.6% | 6 | 6 v 6 |
| handball without the power step | 44 of 47 | 41 | 93.2% | 90.8% | -1.6% | 0 | - |
| shortest average price | 45 of 47 | 41 | 91.1% | 93.8% | -4.0% | 9 | 8 v 9 |
| lead bookmakers' tilt | 46 of 47 | 42 | 91.3% | 92.3% | -3.4% | 8 | 7 v 8 |
| college basketball left out | 40 of 47 | 34 | 85.0% | 88.2% | -7.3% | 25 | 20 v 23 |
| handball left out | 44 of 47 | 41 | 93.2% | 90.8% | -1.6% | 0 | - |
| home favourites only | 45 of 47 | 42 | 93.3% | 90.9% | -1.5% | 3 | 3 v 3 |
| price 1.07 or shorter first | 45 of 47 | 42 | 93.3% | 90.8% | -1.6% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 43 of 47 | 40 | 93.0% | 90.5% | -1.0% | 9 | 8 v 8 |
| football and tennis chance cut by 3 points | 46 of 47 | 43 | 93.5% | 90.4% | -1.4% | 7 | 7 v 7 |
| tennis left out | 45 of 47 | 42 | 93.3% | 90.9% | -1.5% | 1 | 1 v 1 |
| football left out | 46 of 47 | 44 | 95.7% | 90.2% | +1.2% | 10 | 10 v 9 |
| basketball only (college and NBA) | 45 of 47 | 43 | 95.6% | 89.9% | +1.2% | 11 | 11 v 10 |
| no college basketball in November | 42 of 47 | 36 | 85.7% | 89.6% | -8.4% | 13 | 10 v 13 |
| chance minus half the source disagreement | 44 of 47 | 41 | 93.2% | 88.8% | -1.7% | 2 | 2 v 2 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 46 of 47 | 43 | 93.5% | 82.3% | -0.7% | 13 | 12 v 12 |
| median of the sources' chances | 45 of 47 | 42 | 93.3% | 90.2% | -1.5% | 3 | 3 v 3 |
| real rule, floor 1.02 | 41 of 47 | 39 | 95.1% | 94.0% | -2.2% | 31 | 30 v 29 |
| real rule, floor 1.10 | 45 of 47 | 34 | 75.6% | 86.9% | -17.0% | 41 | 32 v 40 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 45 | 100% | 42 | 93.3% | 90.9% | -1.5% |
| 85% | 44 | 98% | 42 | 95.5% | 91.1% | +0.7% |
| 88% | 41 | 91% | 40 | 97.6% | 91.5% | +2.7% |
| 90% | 36 | 80% | 35 | 97.2% | 91.8% | +2.3% |
| 92% | 13 | 29% | 13 | 100.0% | 92.9% | +4.6% |
| 93% | 5 | 11% | 5 | 100.0% | 93.9% | +4.4% |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 45 | 42 | 93.3% | 90.9% | -1.5% |
| -2 | 28 | 26 | 92.9% | 91.1% | -2.1% |
| -1.5 | 23 | 22 | 95.7% | 91.7% | +0.9% |
| -1 | 22 | 21 | 95.5% | 91.7% | +0.7% |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 2 of 3 | 2 | 100.0% | 92.1% | +5.1% | 0 | - |
| without the point spread | 2 of 3 | 2 | 100.0% | 92.4% | +5.1% | 0 | - |
| power chance everywhere | 2 of 3 | 2 | 100.0% | 93.0% | +5.1% | 0 | - |
| sharp price, no power step | 2 of 3 | 2 | 100.0% | 90.1% | +5.1% | 0 | - |
| average of all bookmakers | 2 of 3 | 2 | 100.0% | 88.3% | +5.1% | 0 | - |
| lowest chance any source gives | 2 of 3 | 2 | 100.0% | 88.3% | +5.1% | 0 | - |
| at most 2 points above the average bookmaker | 2 of 3 | 2 | 100.0% | 90.0% | +5.1% | 0 | - |
| handball without the power step | 2 of 3 | 2 | 100.0% | 92.1% | +5.1% | 0 | - |
| shortest average price | 2 of 3 | 2 | 100.0% | 94.5% | +5.1% | 0 | - |
| lead bookmakers' tilt | 2 of 3 | 2 | 100.0% | 92.6% | +5.1% | 0 | - |
| college basketball left out | 2 of 3 | 2 | 100.0% | 91.8% | +6.8% | 1 | 1 v 1 |
| handball left out | 2 of 3 | 2 | 100.0% | 92.1% | +5.1% | 0 | - |
| home favourites only | 2 of 3 | 2 | 100.0% | 92.1% | +5.1% | 0 | - |
| price 1.07 or shorter first | 2 of 3 | 2 | 100.0% | 92.1% | +5.1% | 0 | - |
| only matches the sharp bookmaker prices | 2 of 3 | 2 | 100.0% | 92.1% | +5.1% | 0 | - |
| football and tennis chance cut by 3 points | 2 of 3 | 2 | 100.0% | 90.6% | +5.1% | 0 | - |
| tennis left out | 2 of 3 | 2 | 100.0% | 92.1% | +5.1% | 0 | - |
| football left out | 2 of 3 | 2 | 100.0% | 87.2% | +8.5% | 1 | 1 v 1 |
| basketball only (college and NBA) | 2 of 3 | 2 | 100.0% | 87.2% | +8.5% | 1 | 1 v 1 |
| no college basketball in November | 2 of 3 | 2 | 100.0% | 92.1% | +5.1% | 0 | - |
| chance minus half the source disagreement | 2 of 3 | 2 | 100.0% | 89.8% | +5.1% | 0 | - |
| lower confidence bound (chance minus one standard error over the bookmakers) | 2 of 3 | 2 | 100.0% | 84.5% | +6.8% | 1 | 1 v 1 |
| median of the sources' chances | 2 of 3 | 2 | 100.0% | 91.1% | +5.1% | 0 | - |
| real rule, floor 1.02 | 2 of 3 | 2 | 100.0% | 95.5% | +2.1% | 2 | 2 v 2 |
| real rule, floor 1.10 | 2 of 3 | 2 | 100.0% | 89.1% | +9.4% | 2 | 2 v 2 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 138 | 95.7% | 93.8% | -1.6% |
| 1.07 to under 1.12 | 116 | 82.8% | 88.3% | -10.8% |
| 1.12 to under 1.18 | 171 | 79.5% | 84.2% | -10.8% |
| 1.18 to under 1.25 | 175 | 79.4% | 79.3% | -6.2% |
| 1.25 to under 1.60 | 332 | 72.6% | 73.7% | -8.5% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 933 | 79.7% | -1.7 (-1.4) | -2.7 (-2.2) | -0.2 (-0.2) | +0.2 (+0.2) |
| 70%-80% | 441 | 74.1% | -0.6 (-0.3) | -1.2 (-0.6) | +0.6 (+0.3) | +1.0 (+0.5) |
| 80%-85% | 188 | 77.7% | -4.9 (-1.8) | -6.0 (-2.2) | -3.6 (-1.2) | -3.0 (-1.0) |
| 85%-90% | 149 | 83.9% | -3.4 (-1.3) | -4.8 (-1.8) | -1.7 (-0.6) | -1.2 (-0.4) |
| 90%-101% | 155 | 94.2% | +0.7 (+0.4) | -0.9 (-0.5) | +3.0 (+1.3) | +3.4 (+1.5) |
| basketball_ncaab, 80%+ | 334 | 85.6% | -2.8 (-1.6) | -4.5 (-2.8) | -1.3 (-0.7) | -0.9 (-0.5) |
| basketball_nba, 80%+ | 40 | 85.0% | +0.7 (+0.1) | -1.3 (-0.2) | +0.7 (+0.1) | +1.4 (+0.2) |
| soccer, 80%+ | 95 | 82.1% | -3.9 (-1.1) | -3.9 (-1.1) | -0.9 (-0.2) | -0.0 (-0.0) |
| handball, 80%+ | 8 | 87.5% | +0.7 (+0.1) | +0.7 (+0.1) | +7.0 (+0.5) | +5.1 (+0.4) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |
