# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 48 of 50 | 45 | 93.8% | 91.0% | -1.1% | 0 | - |
| without the point spread | 48 of 50 | 43 | 89.6% | 91.1% | -5.5% | 3 | 1 v 3 |
| power chance everywhere | 49 of 50 | 45 | 91.8% | 92.5% | -2.5% | 10 | 9 v 10 |
| sharp price, no power step | 47 of 50 | 43 | 91.5% | 89.2% | -3.5% | 11 | 10 v 11 |
| average of all bookmakers | 47 of 50 | 43 | 91.5% | 88.5% | -3.6% | 11 | 10 v 11 |
| lowest chance any source gives | 47 of 50 | 43 | 91.5% | 88.5% | -3.6% | 11 | 10 v 11 |
| at most 2 points above the average bookmaker | 48 of 50 | 45 | 93.8% | 90.2% | -1.2% | 8 | 8 v 8 |
| handball without the power step | 47 of 50 | 44 | 93.6% | 91.0% | -1.2% | 0 | - |
| shortest average price | 48 of 50 | 44 | 91.7% | 93.9% | -3.5% | 10 | 9 v 10 |
| lead bookmakers' tilt | 49 of 50 | 45 | 91.8% | 92.5% | -2.5% | 11 | 10 v 11 |
| college basketball left out | 43 of 50 | 37 | 86.0% | 88.4% | -6.3% | 26 | 21 v 24 |
| handball left out | 47 of 50 | 44 | 93.6% | 91.0% | -1.2% | 0 | - |
| home favourites only | 48 of 50 | 45 | 93.8% | 90.9% | -1.2% | 5 | 5 v 5 |
| price 1.07 or shorter first | 48 of 50 | 45 | 93.8% | 91.0% | -1.2% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 46 of 50 | 43 | 93.5% | 90.6% | -0.6% | 10 | 9 v 9 |
| football and tennis chance cut by 3 points | 49 of 50 | 46 | 93.9% | 90.5% | -1.1% | 8 | 8 v 8 |
| tennis left out | 48 of 50 | 45 | 93.8% | 91.0% | -1.1% | 1 | 1 v 1 |
| football left out | 49 of 50 | 47 | 95.9% | 90.2% | +1.3% | 12 | 12 v 11 |
| basketball only (college and NBA) | 48 of 50 | 46 | 95.8% | 90.0% | +1.4% | 13 | 13 v 12 |
| no college basketball in November | 45 of 50 | 39 | 86.7% | 89.8% | -7.5% | 13 | 10 v 13 |
| chance minus half the source disagreement | 47 of 50 | 44 | 93.6% | 88.9% | -1.3% | 3 | 3 v 3 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 49 of 50 | 46 | 93.9% | 82.5% | -0.3% | 13 | 12 v 12 |
| median of the sources' chances | 48 of 50 | 45 | 93.8% | 90.3% | -1.2% | 4 | 4 v 4 |
| unanimous sources: every source gives 85%+ (else no bet) | 47 of 50 | 45 | 95.7% | 91.3% | +0.9% | 0 | - |
| tight sources: all four chances within 3 points (else no bet) | 49 of 50 | 39 | 79.6% | 86.2% | -12.7% | 42 | 34 v 41 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 44 of 50 | 43 | 97.7% | 91.4% | +3.1% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 43 of 50 | 42 | 97.7% | 91.6% | +2.9% | 0 | - |
| earliest kick-off within 2 points of the top chance | 49 of 50 | 46 | 93.9% | 90.8% | -1.0% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 46 of 50 | 43 | 93.5% | 90.5% | -1.2% | 9 | 9 v 9 |
| real rule, floor 1.02 | 42 of 50 | 40 | 95.2% | 94.0% | -2.2% | 32 | 31 v 30 |
| real rule, floor 1.10 | 48 of 50 | 37 | 77.1% | 87.0% | -15.4% | 44 | 35 v 43 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 48 | 100% | 45 | 93.8% | 91.0% | -1.1% |
| 85% | 47 | 98% | 45 | 95.7% | 91.3% | +1.0% |
| 88% | 44 | 92% | 43 | 97.7% | 91.6% | +2.9% |
| 90% | 39 | 81% | 38 | 97.4% | 91.8% | +2.5% |
| 92% | 14 | 29% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 12% | 6 | 100.0% | 94.2% | +4.4% |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 48 | 45 | 93.8% | 91.0% | -1.1% |
| -2 | 31 | 29 | 93.5% | 91.3% | -1.4% |
| -1.5 | 25 | 24 | 96.0% | 91.9% | +1.2% |
| -1 | 24 | 23 | 95.8% | 91.8% | +1.1% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 48 | 43 | 89.6% | -5.2% | 11 | 9 v 11 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 5 of 6 | 5 | 100.0% | 92.6% | +4.9% | 0 | - |
| without the point spread | 5 of 6 | 5 | 100.0% | 92.8% | +4.9% | 0 | - |
| power chance everywhere | 5 of 6 | 5 | 100.0% | 94.5% | +8.3% | 3 | 3 v 3 |
| sharp price, no power step | 5 of 6 | 5 | 100.0% | 90.1% | +4.6% | 2 | 2 v 2 |
| average of all bookmakers | 5 of 6 | 5 | 100.0% | 89.2% | +4.6% | 2 | 2 v 2 |
| lowest chance any source gives | 5 of 6 | 5 | 100.0% | 89.2% | +4.6% | 2 | 2 v 2 |
| at most 2 points above the average bookmaker | 5 of 6 | 5 | 100.0% | 90.9% | +4.6% | 2 | 2 v 2 |
| handball without the power step | 5 of 6 | 5 | 100.0% | 92.6% | +4.9% | 0 | - |
| shortest average price | 5 of 6 | 5 | 100.0% | 95.0% | +4.6% | 1 | 1 v 1 |
| lead bookmakers' tilt | 5 of 6 | 5 | 100.0% | 94.4% | +8.3% | 3 | 3 v 3 |
| college basketball left out | 5 of 6 | 5 | 100.0% | 91.3% | +7.1% | 2 | 2 v 2 |
| handball left out | 5 of 6 | 5 | 100.0% | 92.6% | +4.9% | 0 | - |
| home favourites only | 5 of 6 | 5 | 100.0% | 91.8% | +4.6% | 2 | 2 v 2 |
| price 1.07 or shorter first | 5 of 6 | 5 | 100.0% | 92.6% | +4.9% | 0 | - |
| only matches the sharp bookmaker prices | 5 of 6 | 5 | 100.0% | 92.2% | +5.1% | 1 | 1 v 1 |
| football and tennis chance cut by 3 points | 5 of 6 | 5 | 100.0% | 91.3% | +4.6% | 1 | 1 v 1 |
| tennis left out | 5 of 6 | 5 | 100.0% | 92.6% | +4.9% | 0 | - |
| football left out | 5 of 6 | 5 | 100.0% | 89.8% | +5.9% | 3 | 3 v 3 |
| basketball only (college and NBA) | 5 of 6 | 5 | 100.0% | 89.8% | +5.9% | 3 | 3 v 3 |
| no college basketball in November | 5 of 6 | 5 | 100.0% | 92.6% | +4.9% | 0 | - |
| chance minus half the source disagreement | 5 of 6 | 5 | 100.0% | 90.1% | +4.6% | 1 | 1 v 1 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 5 of 6 | 5 | 100.0% | 84.9% | +5.6% | 1 | 1 v 1 |
| median of the sources' chances | 5 of 6 | 5 | 100.0% | 91.3% | +4.6% | 1 | 1 v 1 |
| unanimous sources: every source gives 85%+ (else no bet) | 5 of 6 | 5 | 100.0% | 92.6% | +4.9% | 0 | - |
| tight sources: all four chances within 3 points (else no bet) | 5 of 6 | 5 | 100.0% | 87.6% | +8.3% | 5 | 5 v 5 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 5 of 6 | 5 | 100.0% | 92.6% | +4.9% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 5 of 6 | 5 | 100.0% | 92.6% | +4.9% | 0 | - |
| earliest kick-off within 2 points of the top chance | 5 of 6 | 5 | 100.0% | 91.9% | +4.6% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 5 of 6 | 5 | 100.0% | 92.0% | +5.6% | 1 | 1 v 1 |
| real rule, floor 1.02 | 3 of 6 | 3 | 100.0% | 95.2% | +2.0% | 3 | 3 v 3 |
| real rule, floor 1.10 | 5 of 6 | 5 | 100.0% | 89.0% | +8.8% | 5 | 5 v 5 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 151 | 94.0% | 93.8% | -3.2% |
| 1.07 to under 1.12 | 133 | 85.0% | 88.4% | -8.4% |
| 1.12 to under 1.18 | 178 | 79.8% | 84.2% | -10.5% |
| 1.18 to under 1.25 | 193 | 80.3% | 79.4% | -5.2% |
| 1.25 to under 1.60 | 363 | 72.7% | 73.6% | -8.3% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1019 | 80.1% | -1.4 (-1.2) | -2.4 (-2.0) | +0.1 (+0.1) | +0.5 (+0.4) |
| 70%-80% | 483 | 74.7% | +0.0 (+0.0) | -0.6 (-0.3) | +1.2 (+0.6) | +1.6 (+0.8) |
| 80%-85% | 199 | 77.9% | -4.7 (-1.7) | -5.7 (-2.2) | -3.3 (-1.2) | -2.8 (-1.0) |
| 85%-90% | 168 | 85.1% | -2.3 (-0.9) | -3.7 (-1.5) | -0.5 (-0.2) | -0.0 (-0.0) |
| 90%-101% | 169 | 92.9% | -0.6 (-0.3) | -2.1 (-1.3) | +1.7 (+0.8) | +2.1 (+1.0) |
| basketball_ncaab, 80%+ | 364 | 85.4% | -3.0 (-1.8) | -4.7 (-3.0) | -1.4 (-0.8) | -1.1 (-0.6) |
| basketball_nba, 80%+ | 43 | 86.0% | +1.8 (+0.3) | -0.1 (-0.0) | +1.8 (+0.3) | +2.5 (+0.4) |
| soccer, 80%+ | 106 | 83.0% | -3.3 (-1.0) | -3.3 (-1.0) | -0.3 (-0.1) | +0.6 (+0.2) |
| handball, 80%+ | 8 | 87.5% | +0.7 (+0.1) | +0.7 (+0.1) | +7.0 (+0.5) | +5.1 (+0.4) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |

Failed ESPN requests in the last run: 15
