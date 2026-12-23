# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 49 of 51 | 46 | 93.9% | 91.0% | -1.0% | 0 | - |
| without the point spread | 49 of 51 | 44 | 89.8% | 91.2% | -5.3% | 3 | 1 v 3 |
| power chance everywhere | 50 of 51 | 46 | 92.0% | 92.6% | -2.4% | 10 | 9 v 10 |
| sharp price, no power step | 48 of 51 | 44 | 91.7% | 89.2% | -3.3% | 11 | 10 v 11 |
| average of all bookmakers | 48 of 51 | 44 | 91.7% | 88.5% | -3.4% | 12 | 11 v 12 |
| lowest chance any source gives | 48 of 51 | 44 | 91.7% | 88.5% | -3.4% | 12 | 11 v 12 |
| at most 2 points above the average bookmaker | 49 of 51 | 46 | 93.9% | 90.2% | -1.1% | 8 | 8 v 8 |
| handball without the power step | 48 of 51 | 45 | 93.8% | 91.0% | -1.1% | 0 | - |
| shortest average price | 49 of 51 | 45 | 91.8% | 93.9% | -3.3% | 11 | 10 v 11 |
| lead bookmakers' tilt | 50 of 51 | 46 | 92.0% | 92.5% | -2.4% | 12 | 11 v 12 |
| college basketball left out | 44 of 51 | 38 | 86.4% | 88.3% | -5.9% | 27 | 22 v 25 |
| handball left out | 48 of 51 | 45 | 93.8% | 91.0% | -1.1% | 0 | - |
| home favourites only | 49 of 51 | 46 | 93.9% | 90.9% | -1.1% | 5 | 5 v 5 |
| price 1.07 or shorter first | 49 of 51 | 46 | 93.9% | 91.0% | -1.1% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 47 of 51 | 44 | 93.6% | 90.6% | -0.5% | 10 | 9 v 9 |
| football and tennis chance cut by 3 points | 50 of 51 | 47 | 94.0% | 90.5% | -1.0% | 8 | 8 v 8 |
| tennis left out | 49 of 51 | 46 | 93.9% | 91.0% | -1.0% | 1 | 1 v 1 |
| football left out | 50 of 51 | 48 | 96.0% | 90.3% | +1.4% | 12 | 12 v 11 |
| basketball only (college and NBA) | 49 of 51 | 47 | 95.9% | 90.1% | +1.5% | 13 | 13 v 12 |
| no college basketball in November | 46 of 51 | 40 | 87.0% | 89.8% | -7.2% | 13 | 10 v 13 |
| chance minus half the source disagreement | 48 of 51 | 45 | 93.8% | 88.9% | -1.2% | 4 | 4 v 4 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 50 of 51 | 47 | 94.0% | 82.5% | -0.2% | 14 | 13 v 13 |
| median of the sources' chances | 49 of 51 | 46 | 93.9% | 90.3% | -1.1% | 4 | 4 v 4 |
| unanimous sources: every source gives 85%+ (else no bet) | 48 of 51 | 46 | 95.8% | 91.3% | +1.0% | 0 | - |
| tight sources: all four chances within 3 points (else no bet) | 50 of 51 | 40 | 80.0% | 86.3% | -12.3% | 43 | 35 v 42 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 45 of 51 | 44 | 97.8% | 91.4% | +3.1% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 44 of 51 | 43 | 97.7% | 91.6% | +2.9% | 0 | - |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 44 of 51 | 44 | 100.0% | 90.5% | +5.8% | 13 | 13 v 12 |
| earliest kick-off within 2 points of the top chance | 50 of 51 | 47 | 94.0% | 90.8% | -0.8% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 47 of 51 | 44 | 93.6% | 90.5% | -1.1% | 10 | 10 v 10 |
| well covered: priced by 12+ bookmakers | 47 of 51 | 42 | 89.4% | 87.6% | -2.3% | 29 | 25 v 27 |
| real rule, floor 1.02 | 43 of 51 | 41 | 95.3% | 94.1% | -2.1% | 33 | 32 v 31 |
| real rule, floor 1.10 | 49 of 51 | 38 | 77.6% | 87.1% | -14.9% | 45 | 36 v 44 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 49 | 100% | 46 | 93.9% | 91.0% | -1.0% |
| 85% | 48 | 98% | 46 | 95.8% | 91.3% | +1.1% |
| 88% | 45 | 92% | 44 | 97.8% | 91.6% | +2.9% |
| 90% | 40 | 82% | 39 | 97.5% | 91.8% | +2.5% |
| 92% | 14 | 29% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 12% | 6 | 100.0% | 94.2% | +4.4% |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 49 | 46 | 93.9% | 91.0% | -1.0% |
| -2 | 32 | 30 | 93.8% | 91.3% | -1.2% |
| -1.5 | 26 | 25 | 96.2% | 91.9% | +1.4% |
| -1 | 24 | 23 | 95.8% | 91.8% | +1.1% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 49 | 44 | 89.8% | -5.0% | 11 | 9 v 11 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 6 of 7 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| without the point spread | 6 of 7 | 6 | 100.0% | 92.6% | +5.0% | 0 | - |
| power chance everywhere | 6 of 7 | 6 | 100.0% | 94.3% | +7.8% | 3 | 3 v 3 |
| sharp price, no power step | 6 of 7 | 6 | 100.0% | 90.2% | +4.7% | 2 | 2 v 2 |
| average of all bookmakers | 6 of 7 | 6 | 100.0% | 89.4% | +4.5% | 3 | 3 v 3 |
| lowest chance any source gives | 6 of 7 | 6 | 100.0% | 89.4% | +4.5% | 3 | 3 v 3 |
| at most 2 points above the average bookmaker | 6 of 7 | 6 | 100.0% | 91.0% | +4.7% | 2 | 2 v 2 |
| handball without the power step | 6 of 7 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| shortest average price | 6 of 7 | 6 | 100.0% | 95.0% | +4.5% | 2 | 2 v 2 |
| lead bookmakers' tilt | 6 of 7 | 6 | 100.0% | 94.3% | +7.7% | 4 | 4 v 4 |
| college basketball left out | 6 of 7 | 6 | 100.0% | 90.4% | +7.8% | 3 | 3 v 3 |
| handball left out | 6 of 7 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| home favourites only | 6 of 7 | 6 | 100.0% | 91.8% | +4.7% | 2 | 2 v 2 |
| price 1.07 or shorter first | 6 of 7 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| only matches the sharp bookmaker prices | 6 of 7 | 6 | 100.0% | 92.1% | +5.1% | 1 | 1 v 1 |
| football and tennis chance cut by 3 points | 6 of 7 | 6 | 100.0% | 91.4% | +4.7% | 1 | 1 v 1 |
| tennis left out | 6 of 7 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| football left out | 6 of 7 | 6 | 100.0% | 90.1% | +5.8% | 3 | 3 v 3 |
| basketball only (college and NBA) | 6 of 7 | 6 | 100.0% | 90.1% | +5.8% | 3 | 3 v 3 |
| no college basketball in November | 6 of 7 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| chance minus half the source disagreement | 6 of 7 | 6 | 100.0% | 90.0% | +4.5% | 2 | 2 v 2 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 6 of 7 | 6 | 100.0% | 84.4% | +5.4% | 2 | 2 v 2 |
| median of the sources' chances | 6 of 7 | 6 | 100.0% | 91.2% | +4.7% | 1 | 1 v 1 |
| unanimous sources: every source gives 85%+ (else no bet) | 6 of 7 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| tight sources: all four chances within 3 points (else no bet) | 6 of 7 | 6 | 100.0% | 88.2% | +7.7% | 6 | 6 v 6 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 6 of 7 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 6 of 7 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 6 of 7 | 6 | 100.0% | 90.1% | +5.8% | 3 | 3 v 3 |
| earliest kick-off within 2 points of the top chance | 6 of 7 | 6 | 100.0% | 91.8% | +4.7% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 6 of 7 | 6 | 100.0% | 91.9% | +5.4% | 2 | 2 v 2 |
| well covered: priced by 12+ bookmakers | 6 of 7 | 6 | 100.0% | 90.4% | +7.5% | 3 | 3 v 3 |
| real rule, floor 1.02 | 4 of 7 | 4 | 100.0% | 95.4% | +1.9% | 4 | 4 v 4 |
| real rule, floor 1.10 | 6 of 7 | 6 | 100.0% | 88.8% | +8.8% | 6 | 6 v 6 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 159 | 94.3% | 93.7% | -2.9% |
| 1.07 to under 1.12 | 137 | 84.7% | 88.4% | -8.7% |
| 1.12 to under 1.18 | 185 | 80.5% | 84.2% | -9.7% |
| 1.18 to under 1.25 | 199 | 80.4% | 79.4% | -5.1% |
| 1.25 to under 1.60 | 371 | 72.8% | 73.6% | -8.2% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1052 | 80.3% | -1.2 (-1.0) | -2.2 (-1.9) | +0.3 (+0.3) | +0.7 (+0.6) |
| 70%-80% | 493 | 74.6% | -0.1 (-0.0) | -0.7 (-0.3) | +1.1 (+0.6) | +1.5 (+0.7) |
| 80%-85% | 209 | 78.9% | -3.6 (-1.4) | -4.7 (-1.8) | -2.2 (-0.8) | -1.7 (-0.6) |
| 85%-90% | 172 | 85.5% | -1.9 (-0.8) | -3.4 (-1.4) | -0.1 (-0.1) | +0.3 (+0.1) |
| 90%-101% | 178 | 92.7% | -0.8 (-0.4) | -2.3 (-1.4) | +1.5 (+0.7) | +1.9 (+0.9) |
| basketball_ncaab, 80%+ | 383 | 85.9% | -2.5 (-1.6) | -4.2 (-2.8) | -1.0 (-0.6) | -0.6 (-0.4) |
| basketball_nba, 80%+ | 43 | 86.0% | +1.8 (+0.3) | -0.1 (-0.0) | +1.8 (+0.3) | +2.5 (+0.4) |
| soccer, 80%+ | 108 | 83.3% | -2.9 (-0.9) | -2.9 (-0.9) | +0.0 (+0.0) | +1.0 (+0.3) |
| handball, 80%+ | 10 | 90.0% | +3.6 (+0.3) | +3.6 (+0.3) | +9.8 (+0.8) | +8.4 (+0.7) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |

Failed ESPN requests in the last run: 12
