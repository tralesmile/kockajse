# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 56 of 59 | 50 | 89.3% | 90.4% | -5.8% | 0 | - |
| without the point spread | 56 of 59 | 48 | 85.7% | 90.5% | -9.5% | 3 | 1 v 3 |
| power chance everywhere | 56 of 59 | 49 | 87.5% | 92.0% | -7.2% | 11 | 10 v 11 |
| sharp price, no power step | 55 of 59 | 48 | 87.3% | 88.6% | -7.9% | 14 | 13 v 14 |
| average of all bookmakers | 55 of 59 | 48 | 87.3% | 88.0% | -8.0% | 13 | 12 v 13 |
| lowest chance any source gives | 55 of 59 | 48 | 87.3% | 88.0% | -8.0% | 13 | 12 v 13 |
| at most 2 points above the average bookmaker | 56 of 59 | 50 | 89.3% | 89.6% | -5.9% | 9 | 9 v 9 |
| handball without the power step | 55 of 59 | 49 | 89.1% | 90.3% | -6.0% | 1 | 1 v 1 |
| shortest average price | 56 of 59 | 49 | 87.5% | 93.4% | -7.8% | 12 | 11 v 12 |
| lead bookmakers' tilt | 56 of 59 | 49 | 87.5% | 92.0% | -7.2% | 14 | 13 v 14 |
| college basketball left out | 51 of 59 | 42 | 82.4% | 87.8% | -10.3% | 29 | 24 v 27 |
| handball left out | 55 of 59 | 49 | 89.1% | 90.3% | -6.0% | 1 | 1 v 1 |
| home favourites only | 56 of 59 | 50 | 89.3% | 90.3% | -5.8% | 5 | 5 v 5 |
| price 1.07 or shorter first | 56 of 59 | 50 | 89.3% | 90.4% | -5.8% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 54 of 59 | 48 | 88.9% | 90.0% | -5.5% | 11 | 10 v 10 |
| football and tennis chance cut by 3 points | 57 of 59 | 51 | 89.5% | 89.8% | -5.7% | 9 | 9 v 9 |
| tennis left out | 56 of 59 | 50 | 89.3% | 90.4% | -5.8% | 1 | 1 v 1 |
| football left out | 56 of 59 | 52 | 92.9% | 89.8% | -1.8% | 13 | 13 v 12 |
| basketball only (college and NBA) | 55 of 59 | 51 | 92.7% | 89.6% | -1.9% | 15 | 15 v 14 |
| no college basketball in November | 53 of 59 | 44 | 83.0% | 89.3% | -11.4% | 13 | 10 v 13 |
| chance minus half the source disagreement | 55 of 59 | 49 | 89.1% | 88.4% | -6.0% | 5 | 5 v 5 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 56 of 59 | 51 | 91.1% | 82.2% | -3.3% | 16 | 15 v 15 |
| median of the sources' chances | 56 of 59 | 50 | 89.3% | 89.7% | -5.8% | 5 | 5 v 5 |
| unanimous sources: every source gives 85%+ (else no bet) | 52 of 59 | 49 | 94.2% | 91.2% | -0.7% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 56 of 59 | 43 | 76.8% | 85.8% | -15.6% | 47 | 38 v 45 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 48 of 59 | 47 | 97.9% | 91.4% | +3.2% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 47 of 59 | 46 | 97.9% | 91.6% | +3.1% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 47 of 59 | 47 | 100.0% | 90.5% | +5.7% | 14 | 14 v 13 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 50 of 59 | 49 | 98.0% | 91.4% | +3.3% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 41 of 59 | 40 | 97.6% | 91.7% | +2.7% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 42 of 59 | 41 | 97.6% | 91.7% | +2.8% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 35 of 59 | 34 | 97.1% | 91.6% | +2.5% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 56 of 59 | 51 | 91.1% | 90.3% | -3.8% | 2 | 2 v 1 |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 53 of 59 | 50 | 94.3% | 91.1% | -0.4% | 0 | - |
| sure pick on a day with 2+ matches at 85%+ (31 Dec: both gates stacked, else no bet) | 50 of 59 | 49 | 98.0% | 91.4% | +3.3% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 53 of 59 | 50 | 94.3% | 91.1% | -0.5% | 0 | - |
| earliest kick-off within 2 points of the top chance | 57 of 59 | 51 | 89.5% | 90.1% | -5.6% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 54 of 59 | 48 | 88.9% | 89.9% | -6.1% | 12 | 12 v 12 |
| well covered: priced by 12+ bookmakers | 53 of 59 | 46 | 86.8% | 87.6% | -5.2% | 31 | 27 v 29 |
| real rule, floor 1.02 | 50 of 59 | 45 | 90.0% | 93.1% | -7.4% | 36 | 35 v 34 |
| real rule, floor 1.10 | 56 of 59 | 42 | 75.0% | 86.3% | -17.3% | 49 | 39 v 47 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 56 | 100% | 50 | 89.3% | 90.4% | -5.8% |
| 85% | 53 | 95% | 50 | 94.3% | 91.1% | -0.4% |
| 88% | 48 | 86% | 47 | 97.9% | 91.6% | +3.1% |
| 90% | 43 | 77% | 42 | 97.7% | 91.8% | +2.7% |
| 92% | 14 | 25% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 11% | 6 | 100.0% | 94.2% | +4.4% |

## Is the depth gate's lead out of sample?

The real rule and the depth gate (3+ matches at 85%+) on the first and second half of the settled days, and on the days the gate skips or bets. If the real rule loses mainly on skipped days, abstaining there is what lifts the rate.

| Days | Count | Real rule won | Gate won |
|---|---|---|---|
| first half | 28 | 27 of 28 | 26 of 27 |
| second half | 28 | 23 of 28 | 21 of 21 |
| days the gate skips | 8 | 3 of 8 | no bet |
| days the gate bets | 48 | 47 of 48 | 47 of 48 |

## Is a skipping rule's lead more than luck?

Pure gates only (same bet as the real rule, or no bet). If skipping days at random would often dodge as many losses, the lead is not evidence.

| Gate | Days skipped | Real-rule losses on them | Chance random skipping does as well | After allowing for 7 gates |
|---|---|---|---|---|
| deep days only: 3+ different matches at 85%+ (else no bet) | 8 | 5 of 6 | 0.000 | 0.001 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 6 | 5 of 6 | 0.000 | 0.000 |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 15 | 5 of 6 | 0.004 | 0.028 |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 14 | 5 of 6 | 0.003 | 0.019 |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 21 | 5 of 6 | 0.024 | 0.165 |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 3 | 3 of 6 | 0.001 | 0.005 |
| sure pick on a day with 2+ matches at 85%+ (31 Dec: both gates stacked, else no bet) | 6 | 5 of 6 | 0.000 | 0.000 |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 56 | 50 | 89.3% | 90.4% | -5.8% |
| -2 | 39 | 34 | 87.2% | 90.4% | -8.0% |
| -1.5 | 33 | 29 | 87.9% | 90.6% | -7.3% |
| -1 | 29 | 25 | 86.2% | 90.5% | -8.9% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 55 | 48 | 87.3% | -7.7% | 12 | 10 v 12 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 13 of 15 | 10 | 76.9% | 88.9% | -18.9% | 0 | - |
| without the point spread | 13 of 15 | 10 | 76.9% | 89.1% | -18.9% | 0 | - |
| power chance everywhere | 12 of 15 | 9 | 75.0% | 90.8% | -19.9% | 4 | 4 v 4 |
| sharp price, no power step | 13 of 15 | 10 | 76.9% | 87.3% | -18.9% | 5 | 5 v 5 |
| average of all bookmakers | 13 of 15 | 10 | 76.9% | 86.6% | -19.1% | 4 | 4 v 4 |
| lowest chance any source gives | 13 of 15 | 10 | 76.9% | 86.5% | -19.1% | 4 | 4 v 4 |
| at most 2 points above the average bookmaker | 13 of 15 | 10 | 76.9% | 88.0% | -19.0% | 3 | 3 v 3 |
| handball without the power step | 13 of 15 | 10 | 76.9% | 88.9% | -18.9% | 1 | 1 v 1 |
| shortest average price | 13 of 15 | 10 | 76.9% | 92.1% | -19.1% | 3 | 3 v 3 |
| lead bookmakers' tilt | 12 of 15 | 9 | 75.0% | 90.8% | -20.0% | 6 | 6 v 6 |
| college basketball left out | 13 of 15 | 10 | 76.9% | 87.3% | -16.8% | 5 | 5 v 5 |
| handball left out | 13 of 15 | 10 | 76.9% | 88.9% | -18.9% | 1 | 1 v 1 |
| home favourites only | 13 of 15 | 10 | 76.9% | 88.6% | -19.0% | 2 | 2 v 2 |
| price 1.07 or shorter first | 13 of 15 | 10 | 76.9% | 88.9% | -18.9% | 0 | - |
| only matches the sharp bookmaker prices | 13 of 15 | 10 | 76.9% | 88.8% | -18.8% | 2 | 2 v 2 |
| football and tennis chance cut by 3 points | 13 of 15 | 10 | 76.9% | 88.1% | -19.0% | 2 | 2 v 2 |
| tennis left out | 13 of 15 | 10 | 76.9% | 88.9% | -18.9% | 0 | - |
| football left out | 12 of 15 | 10 | 83.3% | 88.2% | -11.6% | 4 | 4 v 4 |
| basketball only (college and NBA) | 12 of 15 | 10 | 83.3% | 88.2% | -11.6% | 5 | 5 v 5 |
| no college basketball in November | 13 of 15 | 10 | 76.9% | 88.9% | -18.9% | 0 | - |
| chance minus half the source disagreement | 13 of 15 | 10 | 76.9% | 87.0% | -19.1% | 3 | 3 v 3 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 12 of 15 | 10 | 83.3% | 82.2% | -11.8% | 4 | 4 v 4 |
| median of the sources' chances | 13 of 15 | 10 | 76.9% | 88.1% | -19.0% | 2 | 2 v 2 |
| unanimous sources: every source gives 85%+ (else no bet) | 10 of 15 | 9 | 90.0% | 91.6% | -5.6% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 12 of 15 | 9 | 75.0% | 85.1% | -17.6% | 10 | 9 v 9 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 9 of 15 | 9 | 100.0% | 92.1% | +4.9% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 9 of 15 | 9 | 100.0% | 92.1% | +4.9% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 9 of 15 | 9 | 100.0% | 90.6% | +5.5% | 4 | 4 v 4 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 9 of 15 | 9 | 100.0% | 92.1% | +4.9% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 8 of 15 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 9 of 15 | 9 | 100.0% | 92.1% | +4.9% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 8 of 15 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 13 of 15 | 10 | 76.9% | 88.9% | -18.9% | 0 | - |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 11 of 15 | 10 | 90.9% | 91.2% | -4.1% | 0 | - |
| sure pick on a day with 2+ matches at 85%+ (31 Dec: both gates stacked, else no bet) | 9 of 15 | 9 | 100.0% | 92.1% | +4.9% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 10 of 15 | 9 | 90.0% | 91.6% | -5.6% | 0 | - |
| earliest kick-off within 2 points of the top chance | 13 of 15 | 10 | 76.9% | 88.4% | -19.0% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 13 of 15 | 10 | 76.9% | 88.4% | -18.6% | 4 | 4 v 4 |
| well covered: priced by 12+ bookmakers | 12 of 15 | 10 | 83.3% | 88.7% | -10.1% | 5 | 5 v 5 |
| real rule, floor 1.02 | 11 of 15 | 8 | 72.7% | 90.1% | -25.0% | 7 | 7 v 7 |
| real rule, floor 1.10 | 13 of 15 | 10 | 76.9% | 84.5% | -14.4% | 10 | 9 v 9 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 172 | 94.8% | 93.8% | -2.5% |
| 1.07 to under 1.12 | 144 | 84.0% | 88.4% | -9.5% |
| 1.12 to under 1.18 | 192 | 81.2% | 84.2% | -8.9% |
| 1.18 to under 1.25 | 212 | 80.7% | 79.4% | -4.8% |
| 1.25 to under 1.60 | 399 | 72.2% | 73.6% | -9.0% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1120 | 80.3% | -1.2 (-1.1) | -2.2 (-2.0) | +0.3 (+0.2) | +0.7 (+0.6) |
| 70%-80% | 529 | 74.3% | -0.4 (-0.2) | -1.0 (-0.5) | +0.8 (+0.4) | +1.1 (+0.6) |
| 80%-85% | 219 | 79.5% | -3.1 (-1.2) | -4.1 (-1.7) | -1.7 (-0.7) | -1.2 (-0.5) |
| 85%-90% | 180 | 85.0% | -2.4 (-1.0) | -3.8 (-1.6) | -0.6 (-0.2) | -0.2 (-0.1) |
| 90%-101% | 192 | 93.2% | -0.3 (-0.1) | -1.8 (-1.2) | +2.0 (+1.0) | +2.4 (+1.2) |
| basketball_ncaab, 80%+ | 405 | 86.4% | -2.1 (-1.3) | -3.8 (-2.6) | -0.5 (-0.3) | -0.2 (-0.1) |
| basketball_nba, 80%+ | 48 | 85.4% | +1.4 (+0.3) | -0.6 (-0.1) | +1.4 (+0.3) | +2.0 (+0.4) |
| soccer, 80%+ | 111 | 82.9% | -3.4 (-1.0) | -3.4 (-1.0) | -0.4 (-0.1) | +0.5 (+0.1) |
| handball, 80%+ | 11 | 90.9% | +4.0 (+0.4) | +4.0 (+0.4) | +10.3 (+0.9) | +8.9 (+0.8) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |

## Which source predicts best? Brier scores

Lower is better. If the sources differ only in the fourth decimal, a blend weighted by past accuracy has nothing to add.

| Source | All favourites: Brier | 80%+ favourites: Brier | Mean claimed | Won |
|---|---|---|---|---|
| calibrated | 0.1519 | 0.1201 | 87.6% | 85.6% |
| power | 0.1525 | 0.1205 | 88.9% | 85.6% |
| sharp | 0.1522 | 0.1195 | 85.8% | 85.6% |
| average | 0.1524 | 0.1199 | 85.3% | 85.6% |
| lead books | 0.1527 | 0.1206 | 88.7% | 85.6% |
| plain mean of the five | 0.1521 | 0.1198 | 87.3% | 85.6% |

Failed ESPN requests in the last run: 12
