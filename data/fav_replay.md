# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 46 of 48 | 43 | 93.5% | 90.9% | -1.4% | 0 | - |
| without the point spread | 46 of 48 | 41 | 89.1% | 91.0% | -6.0% | 3 | 1 v 3 |
| power chance everywhere | 47 of 48 | 43 | 91.5% | 92.4% | -3.1% | 8 | 7 v 8 |
| sharp price, no power step | 45 of 48 | 41 | 91.1% | 89.1% | -3.8% | 9 | 8 v 9 |
| average of all bookmakers | 45 of 48 | 41 | 91.1% | 88.4% | -3.9% | 9 | 8 v 9 |
| lowest chance any source gives | 45 of 48 | 41 | 91.1% | 88.4% | -3.9% | 9 | 8 v 9 |
| at most 2 points above the average bookmaker | 46 of 48 | 43 | 93.5% | 90.1% | -1.4% | 6 | 6 v 6 |
| handball without the power step | 45 of 48 | 42 | 93.3% | 90.8% | -1.5% | 0 | - |
| shortest average price | 46 of 48 | 42 | 91.3% | 93.9% | -3.8% | 9 | 8 v 9 |
| lead bookmakers' tilt | 47 of 48 | 43 | 91.5% | 92.4% | -3.1% | 9 | 8 v 9 |
| college basketball left out | 41 of 48 | 35 | 85.4% | 88.1% | -6.8% | 26 | 21 v 24 |
| handball left out | 45 of 48 | 42 | 93.3% | 90.8% | -1.5% | 0 | - |
| home favourites only | 46 of 48 | 43 | 93.5% | 90.9% | -1.4% | 3 | 3 v 3 |
| price 1.07 or shorter first | 46 of 48 | 43 | 93.5% | 90.8% | -1.5% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 44 of 48 | 41 | 93.2% | 90.4% | -0.9% | 10 | 9 v 9 |
| football and tennis chance cut by 3 points | 47 of 48 | 44 | 93.6% | 90.4% | -1.3% | 7 | 7 v 7 |
| tennis left out | 46 of 48 | 43 | 93.5% | 90.9% | -1.4% | 1 | 1 v 1 |
| football left out | 47 of 48 | 45 | 95.7% | 90.2% | +1.2% | 10 | 10 v 9 |
| basketball only (college and NBA) | 46 of 48 | 44 | 95.7% | 89.9% | +1.3% | 11 | 11 v 10 |
| no college basketball in November | 43 of 48 | 37 | 86.0% | 89.6% | -8.1% | 13 | 10 v 13 |
| chance minus half the source disagreement | 45 of 48 | 42 | 93.3% | 88.8% | -1.5% | 2 | 2 v 2 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 47 of 48 | 44 | 93.6% | 82.3% | -0.6% | 13 | 12 v 12 |
| median of the sources' chances | 46 of 48 | 43 | 93.5% | 90.2% | -1.4% | 3 | 3 v 3 |
| unanimous sources: every source gives 85%+ (else no bet) | 45 of 48 | 43 | 95.6% | 91.2% | +0.7% | 0 | - |
| tight sources: all four chances within 3 points (else no bet) | 47 of 48 | 37 | 78.7% | 86.0% | -13.4% | 40 | 32 v 39 |
| real rule, floor 1.02 | 41 of 48 | 39 | 95.1% | 94.0% | -2.2% | 31 | 30 v 29 |
| real rule, floor 1.10 | 46 of 48 | 35 | 76.1% | 87.0% | -16.4% | 42 | 33 v 41 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 46 | 100% | 43 | 93.5% | 90.9% | -1.4% |
| 85% | 45 | 98% | 43 | 95.6% | 91.1% | +0.8% |
| 88% | 42 | 91% | 41 | 97.6% | 91.4% | +2.8% |
| 90% | 37 | 80% | 36 | 97.3% | 91.7% | +2.3% |
| 92% | 13 | 28% | 13 | 100.0% | 92.9% | +4.6% |
| 93% | 5 | 11% | 5 | 100.0% | 93.9% | +4.4% |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 46 | 43 | 93.5% | 90.9% | -1.4% |
| -2 | 29 | 27 | 93.1% | 91.1% | -1.9% |
| -1.5 | 23 | 22 | 95.7% | 91.7% | +0.9% |
| -1 | 22 | 21 | 95.5% | 91.7% | +0.7% |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 3 of 4 | 3 | 100.0% | 91.7% | +4.8% | 0 | - |
| without the point spread | 3 of 4 | 3 | 100.0% | 92.1% | +4.8% | 0 | - |
| power chance everywhere | 3 of 4 | 3 | 100.0% | 94.2% | +6.2% | 1 | 1 v 1 |
| sharp price, no power step | 3 of 4 | 3 | 100.0% | 89.8% | +4.8% | 0 | - |
| average of all bookmakers | 3 of 4 | 3 | 100.0% | 88.6% | +4.8% | 0 | - |
| lowest chance any source gives | 3 of 4 | 3 | 100.0% | 88.6% | +4.8% | 0 | - |
| at most 2 points above the average bookmaker | 3 of 4 | 3 | 100.0% | 90.3% | +4.8% | 0 | - |
| handball without the power step | 3 of 4 | 3 | 100.0% | 91.7% | +4.8% | 0 | - |
| shortest average price | 3 of 4 | 3 | 100.0% | 94.7% | +4.8% | 0 | - |
| lead bookmakers' tilt | 3 of 4 | 3 | 100.0% | 93.9% | +6.2% | 1 | 1 v 1 |
| college basketball left out | 3 of 4 | 3 | 100.0% | 89.7% | +8.5% | 2 | 2 v 2 |
| handball left out | 3 of 4 | 3 | 100.0% | 91.7% | +4.8% | 0 | - |
| home favourites only | 3 of 4 | 3 | 100.0% | 91.7% | +4.8% | 0 | - |
| price 1.07 or shorter first | 3 of 4 | 3 | 100.0% | 91.7% | +4.8% | 0 | - |
| only matches the sharp bookmaker prices | 3 of 4 | 3 | 100.0% | 91.2% | +5.1% | 1 | 1 v 1 |
| football and tennis chance cut by 3 points | 3 of 4 | 3 | 100.0% | 90.7% | +4.8% | 0 | - |
| tennis left out | 3 of 4 | 3 | 100.0% | 91.7% | +4.8% | 0 | - |
| football left out | 3 of 4 | 3 | 100.0% | 88.5% | +7.1% | 1 | 1 v 1 |
| basketball only (college and NBA) | 3 of 4 | 3 | 100.0% | 88.5% | +7.1% | 1 | 1 v 1 |
| no college basketball in November | 3 of 4 | 3 | 100.0% | 91.7% | +4.8% | 0 | - |
| chance minus half the source disagreement | 3 of 4 | 3 | 100.0% | 89.4% | +4.8% | 0 | - |
| lower confidence bound (chance minus one standard error over the bookmakers) | 3 of 4 | 3 | 100.0% | 83.3% | +6.0% | 1 | 1 v 1 |
| median of the sources' chances | 3 of 4 | 3 | 100.0% | 91.1% | +4.8% | 0 | - |
| unanimous sources: every source gives 85%+ (else no bet) | 3 of 4 | 3 | 100.0% | 91.7% | +4.8% | 0 | - |
| tight sources: all four chances within 3 points (else no bet) | 3 of 4 | 3 | 100.0% | 85.8% | +10.5% | 3 | 3 v 3 |
| real rule, floor 1.02 | 2 of 4 | 2 | 100.0% | 95.5% | +2.1% | 2 | 2 v 2 |
| real rule, floor 1.10 | 3 of 4 | 3 | 100.0% | 89.1% | +9.1% | 3 | 3 v 3 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 144 | 95.1% | 93.8% | -2.1% |
| 1.07 to under 1.12 | 123 | 83.7% | 88.3% | -9.7% |
| 1.12 to under 1.18 | 174 | 79.9% | 84.2% | -10.4% |
| 1.18 to under 1.25 | 184 | 79.9% | 79.3% | -5.7% |
| 1.25 to under 1.60 | 348 | 72.7% | 73.6% | -8.3% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 974 | 80.0% | -1.4 (-1.2) | -2.4 (-2.0) | +0.1 (+0.1) | +0.5 (+0.4) |
| 70%-80% | 464 | 74.6% | -0.2 (-0.1) | -0.8 (-0.4) | +1.1 (+0.5) | +1.4 (+0.7) |
| 80%-85% | 192 | 77.6% | -5.0 (-1.8) | -6.0 (-2.3) | -3.6 (-1.3) | -3.1 (-1.1) |
| 85%-90% | 158 | 84.8% | -2.5 (-1.0) | -3.9 (-1.6) | -0.8 (-0.3) | -0.4 (-0.1) |
| 90%-101% | 160 | 93.8% | +0.2 (+0.1) | -1.3 (-0.8) | +2.5 (+1.1) | +2.9 (+1.3) |
| basketball_ncaab, 80%+ | 348 | 85.6% | -2.8 (-1.6) | -4.4 (-2.8) | -1.2 (-0.7) | -0.9 (-0.5) |
| basketball_nba, 80%+ | 40 | 85.0% | +0.7 (+0.1) | -1.3 (-0.2) | +0.7 (+0.1) | +1.4 (+0.2) |
| soccer, 80%+ | 99 | 82.8% | -3.3 (-1.0) | -3.3 (-1.0) | -0.4 (-0.1) | +0.6 (+0.1) |
| handball, 80%+ | 8 | 87.5% | +0.7 (+0.1) | +0.7 (+0.1) | +7.0 (+0.5) | +5.1 (+0.4) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |
