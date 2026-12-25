# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 50 of 53 | 47 | 94.0% | 91.1% | -0.9% | 0 | - |
| without the point spread | 50 of 53 | 45 | 90.0% | 91.2% | -5.1% | 3 | 1 v 3 |
| power chance everywhere | 51 of 53 | 47 | 92.2% | 92.6% | -2.2% | 11 | 10 v 11 |
| sharp price, no power step | 49 of 53 | 45 | 91.8% | 89.2% | -3.2% | 12 | 11 v 12 |
| average of all bookmakers | 49 of 53 | 45 | 91.8% | 88.6% | -3.3% | 13 | 12 v 13 |
| lowest chance any source gives | 49 of 53 | 45 | 91.8% | 88.6% | -3.3% | 13 | 12 v 13 |
| at most 2 points above the average bookmaker | 50 of 53 | 47 | 94.0% | 90.2% | -1.0% | 9 | 9 v 9 |
| handball without the power step | 49 of 53 | 46 | 93.9% | 91.0% | -1.0% | 1 | 1 v 1 |
| shortest average price | 50 of 53 | 46 | 92.0% | 94.0% | -3.2% | 11 | 10 v 11 |
| lead bookmakers' tilt | 51 of 53 | 47 | 92.2% | 92.5% | -2.3% | 13 | 12 v 13 |
| college basketball left out | 45 of 53 | 39 | 86.7% | 88.4% | -5.7% | 27 | 22 v 25 |
| handball left out | 49 of 53 | 46 | 93.9% | 91.0% | -1.0% | 1 | 1 v 1 |
| home favourites only | 50 of 53 | 47 | 94.0% | 90.9% | -1.0% | 5 | 5 v 5 |
| price 1.07 or shorter first | 50 of 53 | 47 | 94.0% | 91.0% | -1.0% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 48 of 53 | 45 | 93.8% | 90.6% | -0.4% | 10 | 9 v 9 |
| football and tennis chance cut by 3 points | 51 of 53 | 48 | 94.1% | 90.5% | -0.9% | 8 | 8 v 8 |
| tennis left out | 50 of 53 | 47 | 94.0% | 91.0% | -0.9% | 1 | 1 v 1 |
| football left out | 51 of 53 | 49 | 96.1% | 90.3% | +1.5% | 12 | 12 v 11 |
| basketball only (college and NBA) | 50 of 53 | 48 | 96.0% | 90.1% | +1.5% | 14 | 14 v 13 |
| no college basketball in November | 47 of 53 | 41 | 87.2% | 89.9% | -7.0% | 13 | 10 v 13 |
| chance minus half the source disagreement | 49 of 53 | 46 | 93.9% | 89.0% | -1.1% | 5 | 5 v 5 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 51 of 53 | 48 | 94.1% | 82.5% | -0.1% | 15 | 14 v 14 |
| median of the sources' chances | 50 of 53 | 47 | 94.0% | 90.3% | -1.0% | 5 | 5 v 5 |
| unanimous sources: every source gives 85%+ (else no bet) | 49 of 53 | 47 | 95.9% | 91.3% | +1.1% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 51 of 53 | 41 | 80.4% | 86.4% | -12.0% | 44 | 36 v 43 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 46 of 53 | 45 | 97.8% | 91.4% | +3.1% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 45 of 53 | 44 | 97.8% | 91.6% | +3.0% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 45 of 53 | 45 | 100.0% | 90.5% | +5.7% | 14 | 14 v 13 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 48 of 53 | 47 | 97.9% | 91.4% | +3.2% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 39 of 53 | 38 | 97.4% | 91.7% | +2.6% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 40 of 53 | 39 | 97.5% | 91.7% | +2.7% | 0 | - |
| earliest kick-off within 2 points of the top chance | 51 of 53 | 48 | 94.1% | 90.8% | -0.7% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 48 of 53 | 45 | 93.8% | 90.5% | -1.0% | 11 | 11 v 11 |
| well covered: priced by 12+ bookmakers | 48 of 53 | 43 | 89.6% | 87.7% | -2.2% | 30 | 26 v 28 |
| real rule, floor 1.02 | 44 of 53 | 42 | 95.5% | 94.0% | -2.0% | 34 | 33 v 32 |
| real rule, floor 1.10 | 50 of 53 | 39 | 78.0% | 86.9% | -14.3% | 46 | 37 v 45 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 50 | 100% | 47 | 94.0% | 91.1% | -0.9% |
| 85% | 49 | 98% | 47 | 95.9% | 91.3% | +1.1% |
| 88% | 46 | 92% | 45 | 97.8% | 91.6% | +3.0% |
| 90% | 41 | 82% | 40 | 97.6% | 91.8% | +2.6% |
| 92% | 14 | 28% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 12% | 6 | 100.0% | 94.2% | +4.4% |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 50 | 47 | 94.0% | 91.1% | -0.9% |
| -2 | 33 | 31 | 93.9% | 91.3% | -1.0% |
| -1.5 | 27 | 26 | 96.3% | 91.9% | +1.5% |
| -1 | 25 | 24 | 96.0% | 91.8% | +1.2% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 50 | 45 | 90.0% | -4.8% | 11 | 9 v 11 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| without the point spread | 7 of 9 | 7 | 100.0% | 92.5% | +4.9% | 0 | - |
| power chance everywhere | 7 of 9 | 7 | 100.0% | 94.1% | +7.3% | 4 | 4 v 4 |
| sharp price, no power step | 7 of 9 | 7 | 100.0% | 90.2% | +4.6% | 3 | 3 v 3 |
| average of all bookmakers | 7 of 9 | 7 | 100.0% | 89.5% | +4.5% | 4 | 4 v 4 |
| lowest chance any source gives | 7 of 9 | 7 | 100.0% | 89.5% | +4.5% | 4 | 4 v 4 |
| at most 2 points above the average bookmaker | 7 of 9 | 7 | 100.0% | 91.1% | +4.6% | 3 | 3 v 3 |
| handball without the power step | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| shortest average price | 7 of 9 | 7 | 100.0% | 95.0% | +4.5% | 2 | 2 v 2 |
| lead bookmakers' tilt | 7 of 9 | 7 | 100.0% | 94.0% | +7.2% | 5 | 5 v 5 |
| college basketball left out | 7 of 9 | 7 | 100.0% | 90.6% | +7.3% | 3 | 3 v 3 |
| handball left out | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| home favourites only | 7 of 9 | 7 | 100.0% | 91.8% | +4.6% | 2 | 2 v 2 |
| price 1.07 or shorter first | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| only matches the sharp bookmaker prices | 7 of 9 | 7 | 100.0% | 92.1% | +5.0% | 1 | 1 v 1 |
| football and tennis chance cut by 3 points | 7 of 9 | 7 | 100.0% | 91.4% | +4.6% | 1 | 1 v 1 |
| tennis left out | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| football left out | 7 of 9 | 7 | 100.0% | 90.4% | +5.6% | 3 | 3 v 3 |
| basketball only (college and NBA) | 7 of 9 | 7 | 100.0% | 90.3% | +5.6% | 4 | 4 v 4 |
| no college basketball in November | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| chance minus half the source disagreement | 7 of 9 | 7 | 100.0% | 90.1% | +4.5% | 3 | 3 v 3 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 7 of 9 | 7 | 100.0% | 84.3% | +5.2% | 3 | 3 v 3 |
| median of the sources' chances | 7 of 9 | 7 | 100.0% | 91.2% | +4.6% | 2 | 2 v 2 |
| unanimous sources: every source gives 85%+ (else no bet) | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 7 of 9 | 7 | 100.0% | 88.7% | +7.2% | 7 | 7 v 7 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 7 of 9 | 7 | 100.0% | 90.3% | +5.6% | 4 | 4 v 4 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 6 of 9 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 7 of 9 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| earliest kick-off within 2 points of the top chance | 7 of 9 | 7 | 100.0% | 91.6% | +4.6% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 7 of 9 | 7 | 100.0% | 91.8% | +5.2% | 3 | 3 v 3 |
| well covered: priced by 12+ bookmakers | 7 of 9 | 7 | 100.0% | 90.6% | +7.0% | 4 | 4 v 4 |
| real rule, floor 1.02 | 5 of 9 | 5 | 100.0% | 94.8% | +2.0% | 5 | 5 v 5 |
| real rule, floor 1.10 | 7 of 9 | 7 | 100.0% | 87.7% | +9.6% | 7 | 7 v 7 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 163 | 94.5% | 93.7% | -2.8% |
| 1.07 to under 1.12 | 137 | 84.7% | 88.4% | -8.7% |
| 1.12 to under 1.18 | 186 | 80.6% | 84.2% | -9.5% |
| 1.18 to under 1.25 | 201 | 80.6% | 79.4% | -4.9% |
| 1.25 to under 1.60 | 377 | 72.7% | 73.6% | -8.4% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1065 | 80.4% | -1.1 (-1.0) | -2.1 (-1.9) | +0.4 (+0.3) | +0.8 (+0.6) |
| 70%-80% | 501 | 74.7% | -0.1 (-0.0) | -0.7 (-0.4) | +1.1 (+0.6) | +1.4 (+0.7) |
| 80%-85% | 210 | 79.0% | -3.5 (-1.3) | -4.6 (-1.8) | -2.1 (-0.8) | -1.6 (-0.6) |
| 85%-90% | 172 | 85.5% | -1.9 (-0.8) | -3.4 (-1.4) | -0.1 (-0.1) | +0.3 (+0.1) |
| 90%-101% | 182 | 92.9% | -0.6 (-0.3) | -2.1 (-1.3) | +1.7 (+0.8) | +2.1 (+1.0) |
| basketball_ncaab, 80%+ | 386 | 86.0% | -2.5 (-1.5) | -4.1 (-2.8) | -0.9 (-0.5) | -0.6 (-0.3) |
| basketball_nba, 80%+ | 44 | 86.4% | +2.2 (+0.4) | +0.3 (+0.1) | +2.2 (+0.4) | +2.9 (+0.5) |
| soccer, 80%+ | 108 | 83.3% | -2.9 (-0.9) | -2.9 (-0.9) | +0.0 (+0.0) | +1.0 (+0.3) |
| handball, 80%+ | 11 | 90.9% | +4.0 (+0.4) | +4.0 (+0.4) | +10.3 (+0.9) | +8.9 (+0.8) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |

Failed ESPN requests in the last run: 12
