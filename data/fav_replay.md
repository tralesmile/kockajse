# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 53 of 56 | 47 | 88.7% | 90.4% | -6.5% | 0 | - |
| without the point spread | 53 of 56 | 45 | 84.9% | 90.5% | -10.5% | 3 | 1 v 3 |
| power chance everywhere | 54 of 56 | 47 | 87.0% | 91.9% | -7.7% | 11 | 10 v 11 |
| sharp price, no power step | 52 of 56 | 45 | 86.5% | 88.7% | -8.8% | 12 | 11 v 12 |
| average of all bookmakers | 52 of 56 | 45 | 86.5% | 88.0% | -8.8% | 13 | 12 v 13 |
| lowest chance any source gives | 52 of 56 | 45 | 86.5% | 88.0% | -8.8% | 13 | 12 v 13 |
| at most 2 points above the average bookmaker | 53 of 56 | 47 | 88.7% | 89.6% | -6.6% | 9 | 9 v 9 |
| handball without the power step | 52 of 56 | 46 | 88.5% | 90.4% | -6.7% | 1 | 1 v 1 |
| shortest average price | 53 of 56 | 46 | 86.8% | 93.4% | -8.6% | 11 | 10 v 11 |
| lead bookmakers' tilt | 54 of 56 | 47 | 87.0% | 91.9% | -7.7% | 13 | 12 v 13 |
| college basketball left out | 48 of 56 | 39 | 81.2% | 87.9% | -11.6% | 27 | 22 v 25 |
| handball left out | 52 of 56 | 46 | 88.5% | 90.4% | -6.7% | 1 | 1 v 1 |
| home favourites only | 53 of 56 | 47 | 88.7% | 90.3% | -6.6% | 5 | 5 v 5 |
| price 1.07 or shorter first | 53 of 56 | 47 | 88.7% | 90.4% | -6.6% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 51 of 56 | 45 | 88.2% | 90.0% | -6.3% | 10 | 9 v 9 |
| football and tennis chance cut by 3 points | 54 of 56 | 48 | 88.9% | 89.9% | -6.4% | 8 | 8 v 8 |
| tennis left out | 53 of 56 | 47 | 88.7% | 90.4% | -6.5% | 1 | 1 v 1 |
| football left out | 53 of 56 | 49 | 92.5% | 89.9% | -2.4% | 12 | 12 v 11 |
| basketball only (college and NBA) | 52 of 56 | 48 | 92.3% | 89.7% | -2.4% | 14 | 14 v 13 |
| no college basketball in November | 50 of 56 | 41 | 82.0% | 89.3% | -12.5% | 13 | 10 v 13 |
| chance minus half the source disagreement | 52 of 56 | 46 | 88.5% | 88.4% | -6.8% | 5 | 5 v 5 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 53 of 56 | 48 | 90.6% | 82.3% | -3.9% | 15 | 14 v 14 |
| median of the sources' chances | 53 of 56 | 47 | 88.7% | 89.7% | -6.6% | 5 | 5 v 5 |
| unanimous sources: every source gives 85%+ (else no bet) | 50 of 56 | 47 | 94.0% | 91.2% | -1.0% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 54 of 56 | 42 | 77.8% | 86.0% | -14.7% | 45 | 37 v 43 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 46 of 56 | 45 | 97.8% | 91.4% | +3.1% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 45 of 56 | 44 | 97.8% | 91.6% | +3.0% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 45 of 56 | 45 | 100.0% | 90.5% | +5.7% | 14 | 14 v 13 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 48 of 56 | 47 | 97.9% | 91.4% | +3.2% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 39 of 56 | 38 | 97.4% | 91.7% | +2.6% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 40 of 56 | 39 | 97.5% | 91.7% | +2.7% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 34 of 56 | 33 | 97.1% | 91.6% | +2.4% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 53 of 56 | 48 | 90.6% | 90.3% | -4.4% | 2 | 2 v 1 |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 50 of 56 | 47 | 94.0% | 91.2% | -0.9% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 51 of 56 | 48 | 94.1% | 91.1% | -0.7% | 0 | - |
| earliest kick-off within 2 points of the top chance | 54 of 56 | 48 | 88.9% | 90.2% | -6.3% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 51 of 56 | 45 | 88.2% | 89.9% | -6.8% | 11 | 11 v 11 |
| well covered: priced by 12+ bookmakers | 50 of 56 | 43 | 86.0% | 87.6% | -6.1% | 30 | 26 v 28 |
| real rule, floor 1.02 | 47 of 56 | 42 | 89.4% | 93.1% | -8.2% | 34 | 33 v 32 |
| real rule, floor 1.10 | 53 of 56 | 40 | 75.5% | 86.4% | -17.0% | 47 | 38 v 45 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 53 | 100% | 47 | 88.7% | 90.4% | -6.5% |
| 85% | 50 | 94% | 47 | 94.0% | 91.2% | -0.9% |
| 88% | 46 | 87% | 45 | 97.8% | 91.6% | +3.0% |
| 90% | 41 | 77% | 40 | 97.6% | 91.8% | +2.6% |
| 92% | 14 | 26% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 11% | 6 | 100.0% | 94.2% | +4.4% |

## Is the depth gate's lead out of sample?

The real rule and the depth gate (3+ matches at 85%+) on the first and second half of the settled days, and on the days the gate skips or bets. If the real rule loses mainly on skipped days, abstaining there is what lifts the rate.

| Days | Count | Real rule won | Gate won |
|---|---|---|---|
| first half | 26 | 25 of 26 | 25 of 26 |
| second half | 27 | 22 of 27 | 20 of 20 |
| days the gate skips | 7 | 2 of 7 | no bet |
| days the gate bets | 46 | 45 of 46 | 45 of 46 |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 53 | 47 | 88.7% | 90.4% | -6.5% |
| -2 | 36 | 31 | 86.1% | 90.4% | -9.3% |
| -1.5 | 30 | 26 | 86.7% | 90.7% | -8.7% |
| -1 | 28 | 24 | 85.7% | 90.6% | -9.6% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 52 | 45 | 86.5% | -8.5% | 11 | 9 v 11 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 10 of 12 | 7 | 70.0% | 88.7% | -26.6% | 0 | - |
| without the point spread | 10 of 12 | 7 | 70.0% | 88.8% | -26.6% | 0 | - |
| power chance everywhere | 10 of 12 | 7 | 70.0% | 90.3% | -24.9% | 4 | 4 v 4 |
| sharp price, no power step | 10 of 12 | 7 | 70.0% | 87.0% | -26.8% | 3 | 3 v 3 |
| average of all bookmakers | 10 of 12 | 7 | 70.0% | 86.4% | -26.9% | 4 | 4 v 4 |
| lowest chance any source gives | 10 of 12 | 7 | 70.0% | 86.3% | -26.9% | 4 | 4 v 4 |
| at most 2 points above the average bookmaker | 10 of 12 | 7 | 70.0% | 87.7% | -26.8% | 3 | 3 v 3 |
| handball without the power step | 10 of 12 | 7 | 70.0% | 88.7% | -26.6% | 1 | 1 v 1 |
| shortest average price | 10 of 12 | 7 | 70.0% | 91.8% | -26.9% | 2 | 2 v 2 |
| lead bookmakers' tilt | 10 of 12 | 7 | 70.0% | 90.4% | -25.0% | 5 | 5 v 5 |
| college basketball left out | 10 of 12 | 7 | 70.0% | 87.5% | -24.9% | 3 | 3 v 3 |
| handball left out | 10 of 12 | 7 | 70.0% | 88.7% | -26.6% | 1 | 1 v 1 |
| home favourites only | 10 of 12 | 7 | 70.0% | 88.3% | -26.8% | 2 | 2 v 2 |
| price 1.07 or shorter first | 10 of 12 | 7 | 70.0% | 88.7% | -26.6% | 0 | - |
| only matches the sharp bookmaker prices | 10 of 12 | 7 | 70.0% | 88.5% | -26.5% | 1 | 1 v 1 |
| football and tennis chance cut by 3 points | 10 of 12 | 7 | 70.0% | 87.8% | -26.8% | 1 | 1 v 1 |
| tennis left out | 10 of 12 | 7 | 70.0% | 88.7% | -26.6% | 0 | - |
| football left out | 9 of 12 | 7 | 77.8% | 87.9% | -17.9% | 3 | 3 v 3 |
| basketball only (college and NBA) | 9 of 12 | 7 | 77.8% | 87.8% | -17.9% | 4 | 4 v 4 |
| no college basketball in November | 10 of 12 | 7 | 70.0% | 88.7% | -26.6% | 0 | - |
| chance minus half the source disagreement | 10 of 12 | 7 | 70.0% | 86.7% | -26.9% | 3 | 3 v 3 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 9 of 12 | 7 | 77.8% | 82.6% | -18.2% | 3 | 3 v 3 |
| median of the sources' chances | 10 of 12 | 7 | 70.0% | 87.8% | -26.8% | 2 | 2 v 2 |
| unanimous sources: every source gives 85%+ (else no bet) | 8 of 12 | 7 | 87.5% | 91.6% | -8.2% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 10 of 12 | 8 | 80.0% | 85.8% | -13.0% | 8 | 8 v 7 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 7 of 12 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 7 of 12 | 7 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 7 of 12 | 7 | 100.0% | 90.3% | +5.6% | 4 | 4 v 4 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 7 of 12 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 6 of 12 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 7 of 12 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 7 of 12 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 10 of 12 | 7 | 70.0% | 88.7% | -26.6% | 0 | - |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 8 of 12 | 7 | 87.5% | 91.7% | -8.2% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 8 of 12 | 7 | 87.5% | 91.7% | -8.2% | 0 | - |
| earliest kick-off within 2 points of the top chance | 10 of 12 | 7 | 70.0% | 88.0% | -26.8% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 10 of 12 | 7 | 70.0% | 88.3% | -26.3% | 3 | 3 v 3 |
| well covered: priced by 12+ bookmakers | 9 of 12 | 7 | 77.8% | 89.3% | -16.7% | 4 | 4 v 4 |
| real rule, floor 1.02 | 8 of 12 | 5 | 62.5% | 89.3% | -36.2% | 5 | 5 v 5 |
| real rule, floor 1.10 | 10 of 12 | 8 | 80.0% | 84.9% | -11.7% | 8 | 8 v 7 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 163 | 94.5% | 93.7% | -2.8% |
| 1.07 to under 1.12 | 138 | 84.1% | 88.4% | -9.4% |
| 1.12 to under 1.18 | 186 | 80.6% | 84.2% | -9.5% |
| 1.18 to under 1.25 | 207 | 80.2% | 79.4% | -5.4% |
| 1.25 to under 1.60 | 383 | 72.1% | 73.6% | -9.2% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1078 | 80.0% | -1.5 (-1.3) | -2.5 (-2.2) | -0.0 (-0.0) | +0.4 (+0.3) |
| 70%-80% | 510 | 74.1% | -0.6 (-0.3) | -1.2 (-0.6) | +0.6 (+0.3) | +0.9 (+0.5) |
| 80%-85% | 213 | 78.9% | -3.7 (-1.4) | -4.7 (-1.9) | -2.3 (-0.9) | -1.8 (-0.7) |
| 85%-90% | 173 | 85.0% | -2.4 (-1.0) | -3.9 (-1.6) | -0.6 (-0.2) | -0.2 (-0.1) |
| 90%-101% | 182 | 92.9% | -0.6 (-0.3) | -2.1 (-1.3) | +1.7 (+0.8) | +2.1 (+1.0) |
| basketball_ncaab, 80%+ | 386 | 86.0% | -2.5 (-1.5) | -4.1 (-2.8) | -0.9 (-0.5) | -0.6 (-0.3) |
| basketball_nba, 80%+ | 47 | 85.1% | +1.0 (+0.2) | -0.9 (-0.2) | +1.0 (+0.2) | +1.7 (+0.3) |
| soccer, 80%+ | 109 | 82.6% | -3.7 (-1.1) | -3.7 (-1.1) | -0.7 (-0.2) | +0.3 (+0.1) |
| handball, 80%+ | 11 | 90.9% | +4.0 (+0.4) | +4.0 (+0.4) | +10.3 (+0.9) | +8.9 (+0.8) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |
