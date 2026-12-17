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
| real rule, floor 1.02 | 39 of 45 | 37 | 94.9% | 93.9% | -2.5% | 29 | 28 v 27 |
| real rule, floor 1.10 | 43 of 45 | 32 | 74.4% | 86.8% | -18.2% | 39 | 30 v 38 |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 892 | 79.1% | -2.2 (-1.7) | -3.2 (-2.6) | -0.7 (-0.5) | -0.3 (-0.2) |
| 70%-80% | 424 | 73.6% | -1.1 (-0.5) | -1.7 (-0.8) | +0.1 (+0.1) | +0.5 (+0.2) |
| 80%-85% | 179 | 77.1% | -5.5 (-1.9) | -6.5 (-2.4) | -4.1 (-1.4) | -3.6 (-1.2) |
| 85%-90% | 142 | 83.1% | -4.2 (-1.5) | -5.6 (-2.1) | -2.5 (-0.9) | -2.0 (-0.7) |
| 90%-101% | 147 | 93.9% | +0.4 (+0.2) | -1.1 (-0.6) | +2.7 (+1.2) | +3.1 (+1.3) |
| basketball_ncaab, 80%+ | 324 | 85.2% | -3.2 (-1.8) | -4.8 (-2.9) | -1.6 (-0.9) | -1.3 (-0.7) |
| basketball_nba, 80%+ | 38 | 86.8% | +2.5 (+0.4) | +0.5 (+0.1) | +2.5 (+0.4) | +3.2 (+0.5) |
| soccer, 80%+ | 86 | 80.2% | -5.5 (-1.5) | -5.5 (-1.5) | -2.6 (-0.6) | -1.7 (-0.4) |
| handball, 80%+ | 8 | 87.5% | +0.7 (+0.1) | +0.7 (+0.1) | +7.0 (+0.5) | +5.1 (+0.4) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |
