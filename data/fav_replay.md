# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 43 of 45 | 40 | 93.0% | 90.8% | -1.8% | 0 | - |
| without the point spread | 43 of 45 | 38 | 88.4% | 91.0% | -6.7% | 3 | 1 v 3 |
| power chance everywhere | 44 of 45 | 40 | 90.9% | 92.3% | -3.7% | 7 | 6 v 7 |
| sharp price, no power step | 42 of 45 | 38 | 90.5% | 89.1% | -4.5% | 9 | 8 v 9 |
| average of all bookmakers | 42 of 45 | 38 | 90.5% | 88.4% | -4.5% | 9 | 8 v 9 |
| lowest chance any source gives | 42 of 45 | 38 | 90.5% | 88.4% | -4.5% | 9 | 8 v 9 |
| at most 2 points above the average bookmaker | 43 of 45 | 40 | 93.0% | 90.1% | -1.9% | 6 | 6 v 6 |
| handball without the power step | 42 of 45 | 39 | 92.9% | 90.8% | -2.0% | 0 | - |
| shortest average price | 43 of 45 | 39 | 90.7% | 93.8% | -4.4% | 9 | 8 v 9 |
| lead bookmakers' tilt | 44 of 45 | 40 | 90.9% | 92.3% | -3.8% | 8 | 7 v 8 |
| college basketball left out | 38 of 45 | 32 | 84.2% | 88.0% | -8.0% | 24 | 19 v 22 |
| handball left out | 42 of 45 | 39 | 92.9% | 90.8% | -2.0% | 0 | - |
| home favourites only | 43 of 45 | 40 | 93.0% | 90.8% | -1.9% | 3 | 3 v 3 |
| price 1.07 or shorter first | 43 of 45 | 40 | 93.0% | 90.8% | -1.9% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 41 of 45 | 38 | 92.7% | 90.4% | -1.3% | 9 | 8 v 8 |
| real rule, floor 1.02 | 39 of 45 | 37 | 94.9% | 93.9% | -2.5% | 29 | 28 v 27 |
| real rule, floor 1.10 | 43 of 45 | 32 | 74.4% | 86.8% | -18.2% | 39 | 30 v 38 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 43 | 100% | 40 | 93.0% | 90.8% | -1.8% |
| 85% | 42 | 98% | 40 | 95.2% | 91.1% | +0.5% |
| 88% | 39 | 91% | 38 | 97.4% | 91.4% | +2.6% |
| 90% | 35 | 81% | 34 | 97.1% | 91.7% | +2.2% |
| 92% | 12 | 28% | 12 | 100.0% | 92.8% | +4.6% |
| 93% | 4 | 9% | 4 | 100.0% | 93.8% | +4.5% |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 0 | - | - | - | - | - | - |
| without the point spread | 0 | - | - | - | - | - | - |
| power chance everywhere | 0 | - | - | - | - | - | - |
| sharp price, no power step | 0 | - | - | - | - | - | - |
| average of all bookmakers | 0 | - | - | - | - | - | - |
| lowest chance any source gives | 0 | - | - | - | - | - | - |
| at most 2 points above the average bookmaker | 0 | - | - | - | - | - | - |
| handball without the power step | 0 | - | - | - | - | - | - |
| shortest average price | 0 | - | - | - | - | - | - |
| lead bookmakers' tilt | 0 | - | - | - | - | - | - |
| college basketball left out | 0 | - | - | - | - | - | - |
| handball left out | 0 | - | - | - | - | - | - |
| home favourites only | 0 | - | - | - | - | - | - |
| price 1.07 or shorter first | 0 | - | - | - | - | - | - |
| only matches the sharp bookmaker prices | 0 | - | - | - | - | - | - |
| real rule, floor 1.02 | 0 | - | - | - | - | - | - |
| real rule, floor 1.10 | 0 | - | - | - | - | - | - |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 130 | 95.4% | 93.7% | -1.8% |
| 1.07 to under 1.12 | 110 | 81.8% | 88.3% | -11.8% |
| 1.12 to under 1.18 | 163 | 79.1% | 84.3% | -11.3% |
| 1.18 to under 1.25 | 167 | 78.4% | 79.3% | -7.4% |
| 1.25 to under 1.60 | 322 | 72.4% | 73.7% | -8.8% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 893 | 79.2% | -2.2 (-1.7) | -3.2 (-2.5) | -0.7 (-0.5) | -0.3 (-0.2) |
| 70%-80% | 425 | 73.6% | -1.1 (-0.5) | -1.6 (-0.8) | +0.2 (+0.1) | +0.5 (+0.2) |
| 80%-85% | 179 | 77.1% | -5.5 (-1.9) | -6.5 (-2.4) | -4.1 (-1.4) | -3.6 (-1.2) |
| 85%-90% | 142 | 83.1% | -4.2 (-1.5) | -5.6 (-2.1) | -2.5 (-0.9) | -2.0 (-0.7) |
| 90%-101% | 147 | 93.9% | +0.4 (+0.2) | -1.1 (-0.6) | +2.7 (+1.2) | +3.1 (+1.3) |
| basketball_ncaab, 80%+ | 324 | 85.2% | -3.2 (-1.8) | -4.8 (-2.9) | -1.6 (-0.9) | -1.3 (-0.7) |
| basketball_nba, 80%+ | 38 | 86.8% | +2.5 (+0.4) | +0.5 (+0.1) | +2.5 (+0.4) | +3.2 (+0.5) |
| soccer, 80%+ | 86 | 80.2% | -5.5 (-1.5) | -5.5 (-1.5) | -2.6 (-0.6) | -1.7 (-0.4) |
| handball, 80%+ | 8 | 87.5% | +0.7 (+0.1) | +0.7 (+0.1) | +7.0 (+0.5) | +5.1 (+0.4) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |
