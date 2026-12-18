# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 44 of 46 | 41 | 93.2% | 90.9% | -1.7% | 0 | - |
| without the point spread | 44 of 46 | 39 | 88.6% | 91.0% | -6.5% | 3 | 1 v 3 |
| power chance everywhere | 45 of 46 | 41 | 91.1% | 92.4% | -3.6% | 7 | 6 v 7 |
| sharp price, no power step | 43 of 46 | 39 | 90.7% | 89.1% | -4.3% | 9 | 8 v 9 |
| average of all bookmakers | 43 of 46 | 39 | 90.7% | 88.4% | -4.3% | 9 | 8 v 9 |
| lowest chance any source gives | 43 of 46 | 39 | 90.7% | 88.4% | -4.3% | 9 | 8 v 9 |
| at most 2 points above the average bookmaker | 44 of 46 | 41 | 93.2% | 90.1% | -1.7% | 6 | 6 v 6 |
| handball without the power step | 43 of 46 | 40 | 93.0% | 90.9% | -1.8% | 0 | - |
| shortest average price | 44 of 46 | 40 | 90.9% | 93.8% | -4.2% | 9 | 8 v 9 |
| lead bookmakers' tilt | 45 of 46 | 41 | 91.1% | 92.3% | -3.6% | 8 | 7 v 8 |
| college basketball left out | 39 of 46 | 33 | 84.6% | 88.2% | -7.7% | 24 | 19 v 22 |
| handball left out | 43 of 46 | 40 | 93.0% | 90.9% | -1.8% | 0 | - |
| home favourites only | 44 of 46 | 41 | 93.2% | 90.9% | -1.7% | 3 | 3 v 3 |
| price 1.07 or shorter first | 44 of 46 | 41 | 93.2% | 90.9% | -1.8% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 42 of 46 | 39 | 92.9% | 90.5% | -1.2% | 9 | 8 v 8 |
| football and tennis chance cut by 3 points | 45 of 46 | 42 | 93.3% | 90.4% | -1.6% | 7 | 7 v 7 |
| tennis left out | 44 of 46 | 41 | 93.2% | 90.9% | -1.7% | 1 | 1 v 1 |
| football left out | 45 of 46 | 43 | 95.6% | 90.2% | +1.1% | 10 | 10 v 9 |
| basketball only (college and NBA) | 44 of 46 | 42 | 95.5% | 89.9% | +1.1% | 11 | 11 v 10 |
| no college basketball in November | 41 of 46 | 35 | 85.4% | 89.6% | -8.7% | 13 | 10 v 13 |
| real rule, floor 1.02 | 40 of 46 | 38 | 95.0% | 94.0% | -2.3% | 30 | 29 v 28 |
| real rule, floor 1.10 | 43 of 46 | 32 | 74.4% | 86.8% | -18.2% | 39 | 30 v 38 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 44 | 100% | 41 | 93.2% | 90.9% | -1.7% |
| 85% | 43 | 98% | 41 | 95.3% | 91.2% | +0.6% |
| 88% | 40 | 91% | 39 | 97.5% | 91.5% | +2.7% |
| 90% | 36 | 82% | 35 | 97.2% | 91.8% | +2.3% |
| 92% | 13 | 30% | 13 | 100.0% | 92.9% | +4.6% |
| 93% | 5 | 11% | 5 | 100.0% | 93.9% | +4.4% |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 44 | 41 | 93.2% | 90.9% | -1.7% |
| -2 | 27 | 25 | 92.6% | 91.2% | -2.4% |
| -1.5 | 23 | 22 | 95.7% | 91.7% | +0.9% |
| -1 | 22 | 21 | 95.5% | 91.7% | +0.7% |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| without the point spread | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| power chance everywhere | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| sharp price, no power step | 1 of 2 | 1 | 100.0% | 91.3% | +4.2% | 0 | - |
| average of all bookmakers | 1 of 2 | 1 | 100.0% | 88.3% | +4.2% | 0 | - |
| lowest chance any source gives | 1 of 2 | 1 | 100.0% | 88.3% | +4.2% | 0 | - |
| at most 2 points above the average bookmaker | 1 of 2 | 1 | 100.0% | 90.3% | +4.2% | 0 | - |
| handball without the power step | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| shortest average price | 1 of 2 | 1 | 100.0% | 95.6% | +4.2% | 0 | - |
| lead bookmakers' tilt | 1 of 2 | 1 | 100.0% | 93.7% | +4.2% | 0 | - |
| college basketball left out | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| handball left out | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| home favourites only | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| price 1.07 or shorter first | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| only matches the sharp bookmaker prices | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| football and tennis chance cut by 3 points | 1 of 2 | 1 | 100.0% | 91.5% | +4.2% | 0 | - |
| tennis left out | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| football left out | 1 of 2 | 1 | 100.0% | 84.7% | +11.0% | 1 | 1 v 1 |
| basketball only (college and NBA) | 1 of 2 | 1 | 100.0% | 84.7% | +11.0% | 1 | 1 v 1 |
| no college basketball in November | 1 of 2 | 1 | 100.0% | 94.5% | +4.2% | 0 | - |
| real rule, floor 1.02 | 1 of 2 | 1 | 100.0% | 95.6% | +2.6% | 1 | 1 v 1 |
| real rule, floor 1.10 | 0 | - | - | - | - | - | - |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 135 | 95.6% | 93.8% | -1.7% |
| 1.07 to under 1.12 | 110 | 81.8% | 88.3% | -11.8% |
| 1.12 to under 1.18 | 166 | 79.5% | 84.3% | -10.9% |
| 1.18 to under 1.25 | 171 | 78.9% | 79.3% | -6.8% |
| 1.25 to under 1.60 | 326 | 72.7% | 73.7% | -8.3% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 909 | 79.5% | -1.9 (-1.5) | -2.8 (-2.3) | -0.4 (-0.3) | +0.1 (+0.0) |
| 70%-80% | 431 | 74.0% | -0.7 (-0.3) | -1.3 (-0.6) | +0.5 (+0.2) | +0.9 (+0.4) |
| 80%-85% | 183 | 77.6% | -5.0 (-1.8) | -6.0 (-2.2) | -3.6 (-1.2) | -3.0 (-1.0) |
| 85%-90% | 143 | 83.2% | -4.1 (-1.5) | -5.4 (-2.1) | -2.4 (-0.8) | -1.9 (-0.6) |
| 90%-101% | 152 | 94.1% | +0.6 (+0.3) | -1.0 (-0.6) | +2.8 (+1.2) | +3.3 (+1.4) |
| basketball_ncaab, 80%+ | 326 | 85.3% | -3.2 (-1.8) | -4.8 (-2.9) | -1.6 (-0.9) | -1.2 (-0.7) |
| basketball_nba, 80%+ | 38 | 86.8% | +2.5 (+0.4) | +0.5 (+0.1) | +2.5 (+0.4) | +3.2 (+0.5) |
| soccer, 80%+ | 93 | 81.7% | -4.2 (-1.2) | -4.2 (-1.2) | -1.3 (-0.3) | -0.3 (-0.1) |
| handball, 80%+ | 8 | 87.5% | +0.7 (+0.1) | +0.7 (+0.1) | +7.0 (+0.5) | +5.1 (+0.4) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |
