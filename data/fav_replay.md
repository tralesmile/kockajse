# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 55 of 58 | 49 | 89.1% | 90.5% | -6.1% | 0 | - |
| without the point spread | 55 of 58 | 47 | 85.5% | 90.6% | -9.9% | 3 | 1 v 3 |
| power chance everywhere | 56 of 58 | 49 | 87.5% | 92.0% | -7.2% | 11 | 10 v 11 |
| sharp price, no power step | 54 of 58 | 47 | 87.0% | 88.7% | -8.2% | 13 | 12 v 13 |
| average of all bookmakers | 54 of 58 | 47 | 87.0% | 88.1% | -8.3% | 13 | 12 v 13 |
| lowest chance any source gives | 54 of 58 | 47 | 87.0% | 88.0% | -8.3% | 13 | 12 v 13 |
| at most 2 points above the average bookmaker | 55 of 58 | 49 | 89.1% | 89.7% | -6.1% | 9 | 9 v 9 |
| handball without the power step | 54 of 58 | 48 | 88.9% | 90.4% | -6.3% | 1 | 1 v 1 |
| shortest average price | 55 of 58 | 48 | 87.3% | 93.5% | -8.1% | 12 | 11 v 12 |
| lead bookmakers' tilt | 56 of 58 | 49 | 87.5% | 92.0% | -7.2% | 14 | 13 v 14 |
| college basketball left out | 50 of 58 | 41 | 82.0% | 87.8% | -10.7% | 29 | 24 v 27 |
| handball left out | 54 of 58 | 48 | 88.9% | 90.4% | -6.3% | 1 | 1 v 1 |
| home favourites only | 55 of 58 | 49 | 89.1% | 90.4% | -6.1% | 5 | 5 v 5 |
| price 1.07 or shorter first | 55 of 58 | 49 | 89.1% | 90.4% | -6.1% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 53 of 58 | 47 | 88.7% | 90.1% | -5.8% | 11 | 10 v 10 |
| football and tennis chance cut by 3 points | 56 of 58 | 50 | 89.3% | 89.9% | -6.0% | 8 | 8 v 8 |
| tennis left out | 55 of 58 | 49 | 89.1% | 90.5% | -6.1% | 1 | 1 v 1 |
| football left out | 55 of 58 | 51 | 92.7% | 89.9% | -2.1% | 12 | 12 v 11 |
| basketball only (college and NBA) | 54 of 58 | 50 | 92.6% | 89.7% | -2.1% | 14 | 14 v 13 |
| no college basketball in November | 52 of 58 | 43 | 82.7% | 89.4% | -11.9% | 13 | 10 v 13 |
| chance minus half the source disagreement | 54 of 58 | 48 | 88.9% | 88.4% | -6.3% | 5 | 5 v 5 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 55 of 58 | 50 | 90.9% | 82.3% | -3.6% | 16 | 15 v 15 |
| median of the sources' chances | 55 of 58 | 49 | 89.1% | 89.8% | -6.1% | 5 | 5 v 5 |
| unanimous sources: every source gives 85%+ (else no bet) | 52 of 58 | 49 | 94.2% | 91.2% | -0.7% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 56 of 58 | 43 | 76.8% | 85.8% | -15.6% | 47 | 38 v 45 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 48 of 58 | 47 | 97.9% | 91.4% | +3.2% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 47 of 58 | 46 | 97.9% | 91.6% | +3.1% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 47 of 58 | 47 | 100.0% | 90.5% | +5.7% | 14 | 14 v 13 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 50 of 58 | 49 | 98.0% | 91.4% | +3.3% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 41 of 58 | 40 | 97.6% | 91.7% | +2.7% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 42 of 58 | 41 | 97.6% | 91.7% | +2.8% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 35 of 58 | 34 | 97.1% | 91.6% | +2.5% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 55 of 58 | 50 | 90.9% | 90.3% | -4.1% | 2 | 2 v 1 |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 52 of 58 | 49 | 94.2% | 91.2% | -0.7% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 53 of 58 | 50 | 94.3% | 91.1% | -0.5% | 0 | - |
| earliest kick-off within 2 points of the top chance | 56 of 58 | 50 | 89.3% | 90.2% | -5.9% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 53 of 58 | 47 | 88.7% | 89.9% | -6.4% | 12 | 12 v 12 |
| well covered: priced by 12+ bookmakers | 52 of 58 | 45 | 86.5% | 87.6% | -5.5% | 31 | 27 v 29 |
| real rule, floor 1.02 | 49 of 58 | 44 | 89.8% | 93.2% | -7.8% | 36 | 35 v 34 |
| real rule, floor 1.10 | 55 of 58 | 41 | 74.5% | 86.3% | -17.8% | 49 | 39 v 47 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 55 | 100% | 49 | 89.1% | 90.5% | -6.1% |
| 85% | 52 | 95% | 49 | 94.2% | 91.2% | -0.7% |
| 88% | 48 | 87% | 47 | 97.9% | 91.6% | +3.1% |
| 90% | 43 | 78% | 42 | 97.7% | 91.8% | +2.7% |
| 92% | 14 | 25% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 11% | 6 | 100.0% | 94.2% | +4.4% |

## Is the depth gate's lead out of sample?

The real rule and the depth gate (3+ matches at 85%+) on the first and second half of the settled days, and on the days the gate skips or bets. If the real rule loses mainly on skipped days, abstaining there is what lifts the rate.

| Days | Count | Real rule won | Gate won |
|---|---|---|---|
| first half | 27 | 26 of 27 | 25 of 26 |
| second half | 28 | 23 of 28 | 22 of 22 |
| days the gate skips | 7 | 2 of 7 | no bet |
| days the gate bets | 48 | 47 of 48 | 47 of 48 |

## Is a skipping rule's lead more than luck?

Pure gates only (same bet as the real rule, or no bet). If skipping days at random would often dodge as many losses, the lead is not evidence.

| Gate | Days skipped | Real-rule losses on them | Chance random skipping does as well | After allowing for 6 gates |
|---|---|---|---|---|
| deep days only: 3+ different matches at 85%+ (else no bet) | 7 | 5 of 6 | 0.000 | 0.000 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 5 | 5 of 6 | 0.000 | 0.000 |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 14 | 5 of 6 | 0.003 | 0.018 |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 13 | 5 of 6 | 0.002 | 0.012 |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 20 | 5 of 6 | 0.020 | 0.120 |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 3 | 3 of 6 | 0.001 | 0.005 |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 55 | 49 | 89.1% | 90.5% | -6.1% |
| -2 | 38 | 33 | 86.8% | 90.5% | -8.5% |
| -1.5 | 32 | 28 | 87.5% | 90.7% | -7.8% |
| -1 | 28 | 24 | 85.7% | 90.6% | -9.6% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 54 | 47 | 87.0% | -8.0% | 11 | 9 v 11 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 12 of 14 | 9 | 75.0% | 89.1% | -21.3% | 0 | - |
| without the point spread | 12 of 14 | 9 | 75.0% | 89.3% | -21.3% | 0 | - |
| power chance everywhere | 12 of 14 | 9 | 75.0% | 90.8% | -19.9% | 4 | 4 v 4 |
| sharp price, no power step | 12 of 14 | 9 | 75.0% | 87.5% | -21.4% | 4 | 4 v 4 |
| average of all bookmakers | 12 of 14 | 9 | 75.0% | 86.9% | -21.5% | 4 | 4 v 4 |
| lowest chance any source gives | 12 of 14 | 9 | 75.0% | 86.8% | -21.5% | 4 | 4 v 4 |
| at most 2 points above the average bookmaker | 12 of 14 | 9 | 75.0% | 88.3% | -21.5% | 3 | 3 v 3 |
| handball without the power step | 12 of 14 | 9 | 75.0% | 89.1% | -21.3% | 1 | 1 v 1 |
| shortest average price | 12 of 14 | 9 | 75.0% | 92.3% | -21.5% | 3 | 3 v 3 |
| lead bookmakers' tilt | 12 of 14 | 9 | 75.0% | 90.8% | -20.0% | 6 | 6 v 6 |
| college basketball left out | 12 of 14 | 9 | 75.0% | 87.3% | -19.1% | 5 | 5 v 5 |
| handball left out | 12 of 14 | 9 | 75.0% | 89.1% | -21.3% | 1 | 1 v 1 |
| home favourites only | 12 of 14 | 9 | 75.0% | 88.8% | -21.5% | 2 | 2 v 2 |
| price 1.07 or shorter first | 12 of 14 | 9 | 75.0% | 89.1% | -21.3% | 0 | - |
| only matches the sharp bookmaker prices | 12 of 14 | 9 | 75.0% | 88.9% | -21.2% | 2 | 2 v 2 |
| football and tennis chance cut by 3 points | 12 of 14 | 9 | 75.0% | 88.4% | -21.5% | 1 | 1 v 1 |
| tennis left out | 12 of 14 | 9 | 75.0% | 89.1% | -21.3% | 0 | - |
| football left out | 11 of 14 | 9 | 81.8% | 88.5% | -13.7% | 3 | 3 v 3 |
| basketball only (college and NBA) | 11 of 14 | 9 | 81.8% | 88.5% | -13.7% | 4 | 4 v 4 |
| no college basketball in November | 12 of 14 | 9 | 75.0% | 89.1% | -21.3% | 0 | - |
| chance minus half the source disagreement | 12 of 14 | 9 | 75.0% | 87.2% | -21.5% | 3 | 3 v 3 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 11 of 14 | 9 | 81.8% | 82.5% | -13.9% | 4 | 4 v 4 |
| median of the sources' chances | 12 of 14 | 9 | 75.0% | 88.4% | -21.5% | 2 | 2 v 2 |
| unanimous sources: every source gives 85%+ (else no bet) | 10 of 14 | 9 | 90.0% | 91.6% | -5.6% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 12 of 14 | 9 | 75.0% | 85.1% | -17.6% | 10 | 9 v 9 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 9 of 14 | 9 | 100.0% | 92.1% | +4.9% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 9 of 14 | 9 | 100.0% | 92.1% | +4.9% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 9 of 14 | 9 | 100.0% | 90.6% | +5.5% | 4 | 4 v 4 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 9 of 14 | 9 | 100.0% | 92.1% | +4.9% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 8 of 14 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 9 of 14 | 9 | 100.0% | 92.1% | +4.9% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 8 of 14 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 12 of 14 | 9 | 75.0% | 89.1% | -21.3% | 0 | - |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 10 of 14 | 9 | 90.0% | 91.6% | -5.6% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 10 of 14 | 9 | 90.0% | 91.6% | -5.6% | 0 | - |
| earliest kick-off within 2 points of the top chance | 12 of 14 | 9 | 75.0% | 88.5% | -21.5% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 12 of 14 | 9 | 75.0% | 88.6% | -21.0% | 4 | 4 v 4 |
| well covered: priced by 12+ bookmakers | 11 of 14 | 9 | 81.8% | 88.9% | -11.9% | 5 | 5 v 5 |
| real rule, floor 1.02 | 10 of 14 | 7 | 70.0% | 90.4% | -28.6% | 7 | 7 v 7 |
| real rule, floor 1.10 | 12 of 14 | 9 | 75.0% | 84.4% | -16.4% | 10 | 9 v 9 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 172 | 94.8% | 93.8% | -2.5% |
| 1.07 to under 1.12 | 144 | 84.0% | 88.4% | -9.5% |
| 1.12 to under 1.18 | 190 | 81.1% | 84.2% | -9.1% |
| 1.18 to under 1.25 | 211 | 80.6% | 79.4% | -4.9% |
| 1.25 to under 1.60 | 396 | 72.0% | 73.6% | -9.2% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1114 | 80.2% | -1.3 (-1.2) | -2.3 (-2.1) | +0.2 (+0.1) | +0.6 (+0.5) |
| 70%-80% | 525 | 74.1% | -0.6 (-0.3) | -1.2 (-0.6) | +0.6 (+0.3) | +0.9 (+0.5) |
| 80%-85% | 218 | 79.4% | -3.2 (-1.2) | -4.2 (-1.7) | -1.8 (-0.7) | -1.3 (-0.5) |
| 85%-90% | 179 | 84.9% | -2.5 (-1.0) | -3.9 (-1.7) | -0.7 (-0.3) | -0.3 (-0.1) |
| 90%-101% | 192 | 93.2% | -0.3 (-0.1) | -1.8 (-1.2) | +2.0 (+1.0) | +2.4 (+1.2) |
| basketball_ncaab, 80%+ | 405 | 86.4% | -2.1 (-1.3) | -3.8 (-2.6) | -0.5 (-0.3) | -0.2 (-0.1) |
| basketball_nba, 80%+ | 48 | 85.4% | +1.4 (+0.3) | -0.6 (-0.1) | +1.4 (+0.3) | +2.0 (+0.4) |
| soccer, 80%+ | 110 | 82.7% | -3.5 (-1.1) | -3.5 (-1.1) | -0.6 (-0.2) | +0.4 (+0.1) |
| handball, 80%+ | 11 | 90.9% | +4.0 (+0.4) | +4.0 (+0.4) | +10.3 (+0.9) | +8.9 (+0.8) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |

## Which source predicts best? Brier scores

Lower is better. If the sources differ only in the fourth decimal, a blend weighted by past accuracy has nothing to add.

| Source | All favourites: Brier | 80%+ favourites: Brier | Mean claimed | Won |
|---|---|---|---|---|
| calibrated | 0.1525 | 0.1204 | 87.6% | 85.6% |
| power | 0.1531 | 0.1209 | 88.9% | 85.6% |
| sharp | 0.1527 | 0.1198 | 85.8% | 85.6% |
| average | 0.1529 | 0.1202 | 85.3% | 85.6% |
| lead books | 0.1533 | 0.1209 | 88.8% | 85.6% |
| plain mean of the five | 0.1527 | 0.1202 | 87.3% | 85.6% |
