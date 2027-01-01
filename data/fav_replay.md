# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 57 of 60 | 50 | 87.7% | 90.4% | -7.4% | 0 | - |
| without the point spread | 57 of 60 | 48 | 84.2% | 90.5% | -11.1% | 3 | 1 v 3 |
| power chance everywhere | 58 of 60 | 50 | 86.2% | 91.9% | -8.5% | 12 | 11 v 12 |
| sharp price, no power step | 56 of 60 | 48 | 85.7% | 88.7% | -9.5% | 14 | 13 v 14 |
| average of all bookmakers | 56 of 60 | 48 | 85.7% | 88.0% | -9.6% | 13 | 12 v 13 |
| lowest chance any source gives | 56 of 60 | 48 | 85.7% | 88.0% | -9.6% | 13 | 12 v 13 |
| at most 2 points above the average bookmaker | 57 of 60 | 50 | 87.7% | 89.7% | -7.5% | 9 | 9 v 9 |
| handball without the power step | 56 of 60 | 49 | 87.5% | 90.4% | -7.6% | 1 | 1 v 1 |
| shortest average price | 57 of 60 | 49 | 86.0% | 93.4% | -9.4% | 12 | 11 v 12 |
| lead bookmakers' tilt | 58 of 60 | 50 | 86.2% | 91.9% | -8.5% | 15 | 14 v 15 |
| college basketball left out | 52 of 60 | 43 | 82.7% | 87.7% | -9.9% | 30 | 25 v 27 |
| handball left out | 56 of 60 | 49 | 87.5% | 90.4% | -7.6% | 1 | 1 v 1 |
| home favourites only | 57 of 60 | 50 | 87.7% | 90.3% | -7.5% | 5 | 5 v 5 |
| price 1.07 or shorter first | 57 of 60 | 50 | 87.7% | 90.4% | -7.5% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 55 of 60 | 49 | 89.1% | 90.0% | -5.3% | 12 | 11 v 10 |
| football and tennis chance cut by 3 points | 58 of 60 | 51 | 87.9% | 89.9% | -7.3% | 9 | 9 v 9 |
| tennis left out | 57 of 60 | 50 | 87.7% | 90.4% | -7.4% | 1 | 1 v 1 |
| football left out | 57 of 60 | 52 | 91.2% | 89.9% | -3.6% | 13 | 13 v 12 |
| basketball only (college and NBA) | 56 of 60 | 51 | 91.1% | 89.7% | -3.6% | 15 | 15 v 14 |
| no college basketball in November | 54 of 60 | 44 | 81.5% | 89.4% | -13.1% | 13 | 10 v 13 |
| chance minus half the source disagreement | 56 of 60 | 49 | 87.5% | 88.4% | -7.7% | 5 | 5 v 5 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 57 of 60 | 51 | 89.5% | 82.2% | -5.0% | 16 | 15 v 15 |
| median of the sources' chances | 57 of 60 | 50 | 87.7% | 89.7% | -7.5% | 5 | 5 v 5 |
| unanimous sources: every source gives 85%+ (else no bet) | 53 of 60 | 49 | 92.5% | 91.2% | -2.6% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 58 of 60 | 45 | 77.6% | 85.9% | -14.7% | 49 | 40 v 46 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 48 of 60 | 47 | 97.9% | 91.4% | +3.2% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 47 of 60 | 46 | 97.9% | 91.6% | +3.1% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 47 of 60 | 47 | 100.0% | 90.5% | +5.7% | 14 | 14 v 13 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 51 of 60 | 49 | 96.1% | 91.4% | +1.3% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 41 of 60 | 40 | 97.6% | 91.7% | +2.7% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 42 of 60 | 41 | 97.6% | 91.7% | +2.8% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 35 of 60 | 34 | 97.1% | 91.6% | +2.5% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 57 of 60 | 51 | 89.5% | 90.3% | -5.5% | 2 | 2 v 1 |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 54 of 60 | 50 | 92.6% | 91.1% | -2.3% | 0 | - |
| sure pick on a day with 2+ matches at 85%+ (31 Dec: both gates stacked, else no bet) | 51 of 60 | 49 | 96.1% | 91.4% | +1.3% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 54 of 60 | 50 | 92.6% | 91.1% | -2.3% | 0 | - |
| earliest kick-off within 2 points of the top chance | 58 of 60 | 51 | 87.9% | 90.2% | -7.2% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 55 of 60 | 48 | 87.3% | 89.9% | -7.8% | 12 | 12 v 12 |
| well covered: priced by 12+ bookmakers | 54 of 60 | 47 | 87.0% | 87.6% | -5.0% | 32 | 28 v 29 |
| real rule, floor 1.02 | 51 of 60 | 45 | 88.2% | 93.1% | -9.2% | 36 | 35 v 34 |
| real rule, floor 1.10 | 57 of 60 | 43 | 75.4% | 86.2% | -16.8% | 50 | 40 v 47 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 57 | 100% | 50 | 87.7% | 90.4% | -7.4% |
| 85% | 54 | 95% | 50 | 92.6% | 91.1% | -2.3% |
| 88% | 49 | 86% | 47 | 95.9% | 91.6% | +0.9% |
| 90% | 44 | 77% | 42 | 95.5% | 91.8% | +0.4% |
| 92% | 15 | 26% | 14 | 93.3% | 93.1% | -2.4% |
| 93% | 6 | 11% | 6 | 100.0% | 94.2% | +4.4% |

## Is the depth gate's lead out of sample?

The real rule and the depth gate (3+ matches at 85%+) on the first and second half of the settled days, and on the days the gate skips or bets. If the real rule loses mainly on skipped days, abstaining there is what lifts the rate.

| Days | Count | Real rule won | Gate won |
|---|---|---|---|
| first half | 28 | 27 of 28 | 26 of 27 |
| second half | 29 | 23 of 29 | 21 of 21 |
| days the gate skips | 9 | 3 of 9 | no bet |
| days the gate bets | 48 | 47 of 48 | 47 of 48 |

## Is a skipping rule's lead more than luck?

Pure gates only (same bet as the real rule, or no bet). If skipping days at random would often dodge as many losses, the lead is not evidence.

| Gate | Days skipped | Real-rule losses on them | Chance random skipping does as well | After allowing for 7 gates |
|---|---|---|---|---|
| deep days only: 3+ different matches at 85%+ (else no bet) | 9 | 6 of 7 | 0.000 | 0.000 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 6 | 5 of 7 | 0.000 | 0.000 |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 16 | 6 of 7 | 0.001 | 0.009 |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 15 | 6 of 7 | 0.001 | 0.006 |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 22 | 6 of 7 | 0.011 | 0.074 |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 3 | 3 of 7 | 0.001 | 0.008 |
| sure pick on a day with 2+ matches at 85%+ (31 Dec: both gates stacked, else no bet) | 6 | 5 of 7 | 0.000 | 0.000 |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 57 | 50 | 87.7% | 90.4% | -7.4% |
| -2 | 40 | 34 | 85.0% | 90.4% | -10.3% |
| -1.5 | 34 | 29 | 85.3% | 90.7% | -10.0% |
| -1 | 30 | 25 | 83.3% | 90.5% | -12.0% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 56 | 48 | 85.7% | -9.3% | 12 | 10 v 12 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 14 of 16 | 10 | 71.4% | 89.2% | -24.7% | 0 | - |
| without the point spread | 14 of 16 | 10 | 71.4% | 89.3% | -24.7% | 0 | - |
| power chance everywhere | 14 of 16 | 10 | 71.4% | 90.7% | -23.4% | 5 | 5 v 5 |
| sharp price, no power step | 14 of 16 | 10 | 71.4% | 87.5% | -24.7% | 5 | 5 v 5 |
| average of all bookmakers | 14 of 16 | 10 | 71.4% | 86.8% | -24.9% | 4 | 4 v 4 |
| lowest chance any source gives | 14 of 16 | 10 | 71.4% | 86.8% | -24.9% | 4 | 4 v 4 |
| at most 2 points above the average bookmaker | 14 of 16 | 10 | 71.4% | 88.3% | -24.8% | 3 | 3 v 3 |
| handball without the power step | 14 of 16 | 10 | 71.4% | 89.1% | -24.7% | 1 | 1 v 1 |
| shortest average price | 14 of 16 | 10 | 71.4% | 92.3% | -24.9% | 3 | 3 v 3 |
| lead bookmakers' tilt | 14 of 16 | 10 | 71.4% | 90.8% | -23.5% | 7 | 7 v 7 |
| college basketball left out | 14 of 16 | 11 | 78.6% | 87.0% | -14.8% | 6 | 6 v 5 |
| handball left out | 14 of 16 | 10 | 71.4% | 89.1% | -24.7% | 1 | 1 v 1 |
| home favourites only | 14 of 16 | 10 | 71.4% | 88.9% | -24.8% | 2 | 2 v 2 |
| price 1.07 or shorter first | 14 of 16 | 10 | 71.4% | 89.2% | -24.7% | 0 | - |
| only matches the sharp bookmaker prices | 14 of 16 | 11 | 78.6% | 88.8% | -17.0% | 3 | 3 v 2 |
| football and tennis chance cut by 3 points | 14 of 16 | 10 | 71.4% | 88.4% | -24.7% | 2 | 2 v 2 |
| tennis left out | 14 of 16 | 10 | 71.4% | 89.2% | -24.7% | 0 | - |
| football left out | 13 of 16 | 10 | 76.9% | 88.5% | -18.4% | 4 | 4 v 4 |
| basketball only (college and NBA) | 13 of 16 | 10 | 76.9% | 88.5% | -18.4% | 5 | 5 v 5 |
| no college basketball in November | 14 of 16 | 10 | 71.4% | 89.2% | -24.7% | 0 | - |
| chance minus half the source disagreement | 14 of 16 | 10 | 71.4% | 87.2% | -24.9% | 3 | 3 v 3 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 13 of 16 | 10 | 76.9% | 82.3% | -18.6% | 4 | 4 v 4 |
| median of the sources' chances | 14 of 16 | 10 | 71.4% | 88.4% | -24.8% | 2 | 2 v 2 |
| unanimous sources: every source gives 85%+ (else no bet) | 11 of 16 | 9 | 81.8% | 91.6% | -14.2% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 14 of 16 | 11 | 78.6% | 85.4% | -13.8% | 12 | 11 v 10 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 9 of 16 | 9 | 100.0% | 92.1% | +4.9% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 9 of 16 | 9 | 100.0% | 92.1% | +4.9% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 9 of 16 | 9 | 100.0% | 90.6% | +5.5% | 4 | 4 v 4 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 10 of 16 | 9 | 90.0% | 92.1% | -5.6% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 8 of 16 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 9 of 16 | 9 | 100.0% | 92.1% | +4.9% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 8 of 16 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 14 of 16 | 10 | 71.4% | 89.2% | -24.7% | 0 | - |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 12 of 16 | 10 | 83.3% | 91.2% | -12.1% | 0 | - |
| sure pick on a day with 2+ matches at 85%+ (31 Dec: both gates stacked, else no bet) | 10 of 16 | 9 | 90.0% | 92.1% | -5.6% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 11 of 16 | 9 | 81.8% | 91.7% | -14.2% | 0 | - |
| earliest kick-off within 2 points of the top chance | 14 of 16 | 10 | 71.4% | 88.6% | -24.8% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 14 of 16 | 10 | 71.4% | 88.8% | -24.4% | 4 | 4 v 4 |
| well covered: priced by 12+ bookmakers | 13 of 16 | 11 | 84.6% | 88.7% | -8.8% | 6 | 6 v 5 |
| real rule, floor 1.02 | 12 of 16 | 8 | 66.7% | 90.2% | -31.3% | 7 | 7 v 7 |
| real rule, floor 1.10 | 14 of 16 | 11 | 78.6% | 84.5% | -12.5% | 11 | 10 v 9 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 173 | 94.2% | 93.7% | -3.0% |
| 1.07 to under 1.12 | 145 | 84.1% | 88.4% | -9.4% |
| 1.12 to under 1.18 | 201 | 82.1% | 84.1% | -7.9% |
| 1.18 to under 1.25 | 221 | 81.0% | 79.4% | -4.4% |
| 1.25 to under 1.60 | 415 | 72.3% | 73.6% | -8.8% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1156 | 80.4% | -1.0 (-0.9) | -2.0 (-1.8) | +0.5 (+0.4) | +0.9 (+0.7) |
| 70%-80% | 550 | 74.4% | -0.3 (-0.2) | -0.9 (-0.5) | +0.9 (+0.5) | +1.2 (+0.6) |
| 80%-85% | 232 | 80.6% | -1.9 (-0.8) | -3.0 (-1.2) | -0.6 (-0.2) | -0.1 (-0.0) |
| 85%-90% | 181 | 85.1% | -2.3 (-0.9) | -3.7 (-1.6) | -0.6 (-0.2) | -0.1 (-0.0) |
| 90%-101% | 193 | 92.7% | -0.7 (-0.4) | -2.3 (-1.5) | +1.5 (+0.8) | +2.0 (+0.9) |
| basketball_ncaab, 80%+ | 417 | 86.6% | -1.8 (-1.2) | -3.5 (-2.4) | -0.3 (-0.2) | +0.1 (+0.0) |
| basketball_nba, 80%+ | 51 | 86.3% | +2.3 (+0.5) | +0.4 (+0.1) | +2.3 (+0.5) | +3.0 (+0.6) |
| soccer, 80%+ | 111 | 82.9% | -3.4 (-1.0) | -3.4 (-1.0) | -0.4 (-0.1) | +0.5 (+0.1) |
| handball, 80%+ | 11 | 90.9% | +4.0 (+0.4) | +4.0 (+0.4) | +10.3 (+0.9) | +8.9 (+0.8) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |

## Which source predicts best? Brier scores

Lower is better. If the sources differ only in the fourth decimal, a blend weighted by past accuracy has nothing to add.

| Source | All favourites: Brier | 80%+ favourites: Brier | Mean claimed | Won |
|---|---|---|---|---|
| calibrated | 0.1515 | 0.1192 | 87.5% | 85.8% |
| power | 0.1520 | 0.1196 | 88.8% | 85.8% |
| sharp | 0.1517 | 0.1186 | 85.7% | 85.8% |
| average | 0.1520 | 0.1190 | 85.3% | 85.8% |
| lead books | 0.1522 | 0.1196 | 88.7% | 85.8% |
| plain mean of the five | 0.1517 | 0.1189 | 87.2% | 85.8% |
