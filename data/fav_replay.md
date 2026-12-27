# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 52 of 55 | 47 | 90.4% | 90.5% | -4.7% | 0 | - |
| without the point spread | 52 of 55 | 45 | 86.5% | 90.6% | -8.8% | 3 | 1 v 3 |
| power chance everywhere | 53 of 55 | 47 | 88.7% | 92.0% | -5.9% | 11 | 10 v 11 |
| sharp price, no power step | 51 of 55 | 45 | 88.2% | 88.7% | -7.0% | 12 | 11 v 12 |
| average of all bookmakers | 51 of 55 | 45 | 88.2% | 88.0% | -7.0% | 13 | 12 v 13 |
| lowest chance any source gives | 51 of 55 | 45 | 88.2% | 88.0% | -7.0% | 13 | 12 v 13 |
| at most 2 points above the average bookmaker | 52 of 55 | 47 | 90.4% | 89.7% | -4.8% | 9 | 9 v 9 |
| handball without the power step | 51 of 55 | 46 | 90.2% | 90.4% | -4.9% | 1 | 1 v 1 |
| shortest average price | 52 of 55 | 46 | 88.5% | 93.4% | -6.9% | 11 | 10 v 11 |
| lead bookmakers' tilt | 53 of 55 | 47 | 88.7% | 92.0% | -5.9% | 13 | 12 v 13 |
| college basketball left out | 47 of 55 | 39 | 83.0% | 87.9% | -9.7% | 27 | 22 v 25 |
| handball left out | 51 of 55 | 46 | 90.2% | 90.4% | -4.9% | 1 | 1 v 1 |
| home favourites only | 52 of 55 | 47 | 90.4% | 90.4% | -4.8% | 5 | 5 v 5 |
| price 1.07 or shorter first | 52 of 55 | 47 | 90.4% | 90.4% | -4.8% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 50 of 55 | 45 | 90.0% | 90.1% | -4.4% | 10 | 9 v 9 |
| football and tennis chance cut by 3 points | 53 of 55 | 48 | 90.6% | 89.9% | -4.6% | 8 | 8 v 8 |
| tennis left out | 52 of 55 | 47 | 90.4% | 90.5% | -4.7% | 1 | 1 v 1 |
| football left out | 52 of 55 | 49 | 94.2% | 89.9% | -0.5% | 12 | 12 v 11 |
| basketball only (college and NBA) | 51 of 55 | 48 | 94.1% | 89.7% | -0.5% | 14 | 14 v 13 |
| no college basketball in November | 49 of 55 | 41 | 83.7% | 89.3% | -10.8% | 13 | 10 v 13 |
| chance minus half the source disagreement | 51 of 55 | 46 | 90.2% | 88.4% | -5.0% | 5 | 5 v 5 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 52 of 55 | 48 | 92.3% | 82.3% | -2.1% | 15 | 14 v 14 |
| median of the sources' chances | 52 of 55 | 47 | 90.4% | 89.7% | -4.8% | 5 | 5 v 5 |
| unanimous sources: every source gives 85%+ (else no bet) | 49 of 55 | 47 | 95.9% | 91.3% | +1.1% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 53 of 55 | 42 | 79.2% | 86.0% | -13.1% | 45 | 37 v 43 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 46 of 55 | 45 | 97.8% | 91.4% | +3.1% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 45 of 55 | 44 | 97.8% | 91.6% | +3.0% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 45 of 55 | 45 | 100.0% | 90.5% | +5.7% | 14 | 14 v 13 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 48 of 55 | 47 | 97.9% | 91.4% | +3.2% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 39 of 55 | 38 | 97.4% | 91.7% | +2.6% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 40 of 55 | 39 | 97.5% | 91.7% | +2.7% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 34 of 55 | 33 | 97.1% | 91.6% | +2.4% | 0 | - |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 49 of 55 | 47 | 95.9% | 91.3% | +1.1% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 50 of 55 | 48 | 96.0% | 91.2% | +1.3% | 0 | - |
| earliest kick-off within 2 points of the top chance | 53 of 55 | 48 | 90.6% | 90.2% | -4.5% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 50 of 55 | 45 | 90.0% | 90.0% | -5.0% | 11 | 11 v 11 |
| well covered: priced by 12+ bookmakers | 49 of 55 | 43 | 87.8% | 87.6% | -4.2% | 30 | 26 v 28 |
| real rule, floor 1.02 | 46 of 55 | 42 | 91.3% | 93.3% | -6.2% | 34 | 33 v 32 |
| real rule, floor 1.10 | 52 of 55 | 39 | 75.0% | 86.5% | -17.6% | 46 | 37 v 45 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 52 | 100% | 47 | 90.4% | 90.5% | -4.7% |
| 85% | 49 | 94% | 47 | 95.9% | 91.3% | +1.1% |
| 88% | 46 | 88% | 45 | 97.8% | 91.6% | +3.0% |
| 90% | 41 | 79% | 40 | 97.6% | 91.8% | +2.6% |
| 92% | 14 | 27% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 12% | 6 | 100.0% | 94.2% | +4.4% |

## Is the depth gate's lead out of sample?

The real rule and the depth gate (3+ matches at 85%+) on the first and second half of the settled days, and on the days the gate skips or bets. If the real rule loses mainly on skipped days, abstaining there is what lifts the rate.

| Days | Count | Real rule won | Gate won |
|---|---|---|---|
| first half | 26 | 25 of 26 | 25 of 26 |
| second half | 26 | 22 of 26 | 20 of 20 |
| days the gate skips | 6 | 2 of 6 | no bet |
| days the gate bets | 46 | 45 of 46 | 45 of 46 |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 52 | 47 | 90.4% | 90.5% | -4.7% |
| -2 | 35 | 31 | 88.6% | 90.5% | -6.7% |
| -1.5 | 29 | 26 | 89.7% | 90.8% | -5.5% |
| -1 | 27 | 24 | 88.9% | 90.7% | -6.3% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 51 | 45 | 88.2% | -6.7% | 11 | 9 v 11 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 9 of 11 | 7 | 77.8% | 88.9% | -18.4% | 0 | - |
| without the point spread | 9 of 11 | 7 | 77.8% | 89.0% | -18.4% | 0 | - |
| power chance everywhere | 9 of 11 | 7 | 77.8% | 90.4% | -16.6% | 4 | 4 v 4 |
| sharp price, no power step | 9 of 11 | 7 | 77.8% | 87.0% | -18.6% | 3 | 3 v 3 |
| average of all bookmakers | 9 of 11 | 7 | 77.8% | 86.3% | -18.7% | 4 | 4 v 4 |
| lowest chance any source gives | 9 of 11 | 7 | 77.8% | 86.3% | -18.7% | 4 | 4 v 4 |
| at most 2 points above the average bookmaker | 9 of 11 | 7 | 77.8% | 87.7% | -18.6% | 3 | 3 v 3 |
| handball without the power step | 9 of 11 | 7 | 77.8% | 88.8% | -18.4% | 1 | 1 v 1 |
| shortest average price | 9 of 11 | 7 | 77.8% | 91.8% | -18.7% | 2 | 2 v 2 |
| lead bookmakers' tilt | 9 of 11 | 7 | 77.8% | 90.4% | -16.6% | 5 | 5 v 5 |
| college basketball left out | 9 of 11 | 7 | 77.8% | 87.5% | -16.6% | 3 | 3 v 3 |
| handball left out | 9 of 11 | 7 | 77.8% | 88.8% | -18.4% | 1 | 1 v 1 |
| home favourites only | 9 of 11 | 7 | 77.8% | 88.4% | -18.6% | 2 | 2 v 2 |
| price 1.07 or shorter first | 9 of 11 | 7 | 77.8% | 88.9% | -18.4% | 0 | - |
| only matches the sharp bookmaker prices | 9 of 11 | 7 | 77.8% | 88.7% | -18.3% | 1 | 1 v 1 |
| football and tennis chance cut by 3 points | 9 of 11 | 7 | 77.8% | 87.8% | -18.6% | 1 | 1 v 1 |
| tennis left out | 9 of 11 | 7 | 77.8% | 88.9% | -18.4% | 0 | - |
| football left out | 8 of 11 | 7 | 87.5% | 88.0% | -7.6% | 3 | 3 v 3 |
| basketball only (college and NBA) | 8 of 11 | 7 | 87.5% | 87.9% | -7.6% | 4 | 4 v 4 |
| no college basketball in November | 9 of 11 | 7 | 77.8% | 88.9% | -18.4% | 0 | - |
| chance minus half the source disagreement | 9 of 11 | 7 | 77.8% | 86.8% | -18.7% | 3 | 3 v 3 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 8 of 11 | 7 | 87.5% | 82.9% | -7.9% | 3 | 3 v 3 |
| median of the sources' chances | 9 of 11 | 7 | 77.8% | 87.9% | -18.6% | 2 | 2 v 2 |
| unanimous sources: every source gives 85%+ (else no bet) | 7 of 11 | 7 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 9 of 11 | 8 | 88.9% | 85.6% | -3.4% | 8 | 8 v 7 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 7 of 11 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 7 of 11 | 7 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 7 of 11 | 7 | 100.0% | 90.3% | +5.6% | 4 | 4 v 4 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 7 of 11 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 6 of 11 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 7 of 11 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 7 of 11 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 7 of 11 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 7 of 11 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| earliest kick-off within 2 points of the top chance | 9 of 11 | 7 | 77.8% | 88.2% | -18.6% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 9 of 11 | 7 | 77.8% | 88.4% | -18.2% | 3 | 3 v 3 |
| well covered: priced by 12+ bookmakers | 8 of 11 | 7 | 87.5% | 89.5% | -6.3% | 4 | 4 v 4 |
| real rule, floor 1.02 | 7 of 11 | 5 | 71.4% | 89.7% | -27.1% | 5 | 5 v 5 |
| real rule, floor 1.10 | 9 of 11 | 7 | 77.8% | 85.3% | -14.8% | 7 | 7 v 7 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 163 | 94.5% | 93.7% | -2.8% |
| 1.07 to under 1.12 | 137 | 84.7% | 88.4% | -8.7% |
| 1.12 to under 1.18 | 186 | 80.6% | 84.2% | -9.5% |
| 1.18 to under 1.25 | 203 | 80.3% | 79.4% | -5.2% |
| 1.25 to under 1.60 | 382 | 72.3% | 73.6% | -8.9% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1072 | 80.1% | -1.4 (-1.2) | -2.3 (-2.1) | +0.2 (+0.1) | +0.6 (+0.5) |
| 70%-80% | 507 | 74.4% | -0.4 (-0.2) | -1.0 (-0.5) | +0.8 (+0.4) | +1.2 (+0.6) |
| 80%-85% | 211 | 78.7% | -3.9 (-1.5) | -4.9 (-1.9) | -2.5 (-0.9) | -2.0 (-0.7) |
| 85%-90% | 172 | 85.5% | -1.9 (-0.8) | -3.4 (-1.4) | -0.1 (-0.1) | +0.3 (+0.1) |
| 90%-101% | 182 | 92.9% | -0.6 (-0.3) | -2.1 (-1.3) | +1.7 (+0.8) | +2.1 (+1.0) |
| basketball_ncaab, 80%+ | 386 | 86.0% | -2.5 (-1.5) | -4.1 (-2.8) | -0.9 (-0.5) | -0.6 (-0.3) |
| basketball_nba, 80%+ | 44 | 86.4% | +2.2 (+0.4) | +0.3 (+0.1) | +2.2 (+0.4) | +2.9 (+0.5) |
| soccer, 80%+ | 109 | 82.6% | -3.7 (-1.1) | -3.7 (-1.1) | -0.7 (-0.2) | +0.3 (+0.1) |
| handball, 80%+ | 11 | 90.9% | +4.0 (+0.4) | +4.0 (+0.4) | +10.3 (+0.9) | +8.9 (+0.8) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |

Failed ESPN requests in the last run: 12
