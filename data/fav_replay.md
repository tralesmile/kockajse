# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 54 of 57 | 48 | 88.9% | 90.4% | -6.3% | 0 | - |
| without the point spread | 54 of 57 | 46 | 85.2% | 90.6% | -10.2% | 3 | 1 v 3 |
| power chance everywhere | 55 of 57 | 48 | 87.3% | 92.0% | -7.4% | 11 | 10 v 11 |
| sharp price, no power step | 53 of 57 | 46 | 86.8% | 88.7% | -8.5% | 12 | 11 v 12 |
| average of all bookmakers | 53 of 57 | 46 | 86.8% | 88.0% | -8.6% | 13 | 12 v 13 |
| lowest chance any source gives | 53 of 57 | 46 | 86.8% | 88.0% | -8.6% | 13 | 12 v 13 |
| at most 2 points above the average bookmaker | 54 of 57 | 48 | 88.9% | 89.7% | -6.3% | 9 | 9 v 9 |
| handball without the power step | 53 of 57 | 47 | 88.7% | 90.4% | -6.5% | 1 | 1 v 1 |
| shortest average price | 54 of 57 | 47 | 87.0% | 93.4% | -8.4% | 12 | 11 v 12 |
| lead bookmakers' tilt | 55 of 57 | 48 | 87.3% | 91.9% | -7.4% | 14 | 13 v 14 |
| college basketball left out | 49 of 57 | 40 | 81.6% | 87.9% | -11.2% | 28 | 23 v 26 |
| handball left out | 53 of 57 | 47 | 88.7% | 90.4% | -6.5% | 1 | 1 v 1 |
| home favourites only | 54 of 57 | 48 | 88.9% | 90.4% | -6.3% | 5 | 5 v 5 |
| price 1.07 or shorter first | 54 of 57 | 48 | 88.9% | 90.4% | -6.3% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 52 of 57 | 46 | 88.5% | 90.0% | -6.0% | 10 | 9 v 9 |
| football and tennis chance cut by 3 points | 55 of 57 | 49 | 89.1% | 89.9% | -6.1% | 8 | 8 v 8 |
| tennis left out | 54 of 57 | 48 | 88.9% | 90.4% | -6.2% | 1 | 1 v 1 |
| football left out | 54 of 57 | 50 | 92.6% | 89.9% | -2.2% | 12 | 12 v 11 |
| basketball only (college and NBA) | 53 of 57 | 49 | 92.5% | 89.7% | -2.2% | 14 | 14 v 13 |
| no college basketball in November | 51 of 57 | 42 | 82.4% | 89.3% | -12.2% | 13 | 10 v 13 |
| chance minus half the source disagreement | 53 of 57 | 47 | 88.7% | 88.4% | -6.5% | 5 | 5 v 5 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 54 of 57 | 49 | 90.7% | 82.3% | -3.7% | 16 | 15 v 15 |
| median of the sources' chances | 54 of 57 | 48 | 88.9% | 89.7% | -6.3% | 5 | 5 v 5 |
| unanimous sources: every source gives 85%+ (else no bet) | 51 of 57 | 48 | 94.1% | 91.2% | -0.8% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 55 of 57 | 43 | 78.2% | 85.8% | -14.0% | 46 | 38 v 44 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 47 of 57 | 46 | 97.9% | 91.4% | +3.2% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 46 of 57 | 45 | 97.8% | 91.6% | +3.0% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 46 of 57 | 46 | 100.0% | 90.5% | +5.7% | 14 | 14 v 13 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 49 of 57 | 48 | 98.0% | 91.3% | +3.3% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 40 of 57 | 39 | 97.5% | 91.7% | +2.7% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 41 of 57 | 40 | 97.6% | 91.7% | +2.8% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 35 of 57 | 34 | 97.1% | 91.6% | +2.5% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 54 of 57 | 49 | 90.7% | 90.3% | -4.2% | 2 | 2 v 1 |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 51 of 57 | 48 | 94.1% | 91.2% | -0.7% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 52 of 57 | 49 | 94.2% | 91.1% | -0.6% | 0 | - |
| earliest kick-off within 2 points of the top chance | 55 of 57 | 49 | 89.1% | 90.2% | -6.0% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 52 of 57 | 46 | 88.5% | 89.9% | -6.6% | 11 | 11 v 11 |
| well covered: priced by 12+ bookmakers | 51 of 57 | 44 | 86.3% | 87.7% | -5.9% | 30 | 26 v 28 |
| real rule, floor 1.02 | 48 of 57 | 43 | 89.6% | 93.2% | -8.0% | 35 | 34 v 33 |
| real rule, floor 1.10 | 54 of 57 | 41 | 75.9% | 86.3% | -16.3% | 48 | 39 v 46 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 54 | 100% | 48 | 88.9% | 90.4% | -6.3% |
| 85% | 51 | 94% | 48 | 94.1% | 91.2% | -0.7% |
| 88% | 47 | 87% | 46 | 97.9% | 91.6% | +3.0% |
| 90% | 42 | 78% | 41 | 97.6% | 91.8% | +2.7% |
| 92% | 14 | 26% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 11% | 6 | 100.0% | 94.2% | +4.4% |

## Is the depth gate's lead out of sample?

The real rule and the depth gate (3+ matches at 85%+) on the first and second half of the settled days, and on the days the gate skips or bets. If the real rule loses mainly on skipped days, abstaining there is what lifts the rate.

| Days | Count | Real rule won | Gate won |
|---|---|---|---|
| first half | 27 | 26 of 27 | 25 of 26 |
| second half | 27 | 22 of 27 | 21 of 21 |
| days the gate skips | 7 | 2 of 7 | no bet |
| days the gate bets | 47 | 46 of 47 | 46 of 47 |

## Is a skipping rule's lead more than luck?

Pure gates only (same bet as the real rule, or no bet). If skipping days at random would often dodge as many losses, the lead is not evidence.

| Gate | Days skipped | Real-rule losses on them | Chance random skipping does as well | After allowing for 6 gates |
|---|---|---|---|---|
| deep days only: 3+ different matches at 85%+ (else no bet) | 7 | 5 of 6 | 0.000 | 0.000 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 5 | 5 of 6 | 0.000 | 0.000 |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 14 | 5 of 6 | 0.003 | 0.019 |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 13 | 5 of 6 | 0.002 | 0.013 |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 19 | 5 of 6 | 0.017 | 0.101 |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 3 | 3 of 6 | 0.001 | 0.005 |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 54 | 48 | 88.9% | 90.4% | -6.3% |
| -2 | 37 | 32 | 86.5% | 90.4% | -8.9% |
| -1.5 | 31 | 27 | 87.1% | 90.7% | -8.2% |
| -1 | 28 | 24 | 85.7% | 90.6% | -9.6% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 53 | 46 | 86.8% | -8.2% | 11 | 9 v 11 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 11 of 13 | 8 | 72.7% | 88.9% | -23.6% | 0 | - |
| without the point spread | 11 of 13 | 8 | 72.7% | 89.0% | -23.6% | 0 | - |
| power chance everywhere | 11 of 13 | 8 | 72.7% | 90.5% | -22.1% | 4 | 4 v 4 |
| sharp price, no power step | 11 of 13 | 8 | 72.7% | 87.3% | -23.8% | 3 | 3 v 3 |
| average of all bookmakers | 11 of 13 | 8 | 72.7% | 86.6% | -23.9% | 4 | 4 v 4 |
| lowest chance any source gives | 11 of 13 | 8 | 72.7% | 86.5% | -23.9% | 4 | 4 v 4 |
| at most 2 points above the average bookmaker | 11 of 13 | 8 | 72.7% | 87.9% | -23.8% | 3 | 3 v 3 |
| handball without the power step | 11 of 13 | 8 | 72.7% | 88.9% | -23.6% | 1 | 1 v 1 |
| shortest average price | 11 of 13 | 8 | 72.7% | 92.0% | -23.9% | 3 | 3 v 3 |
| lead bookmakers' tilt | 11 of 13 | 8 | 72.7% | 90.5% | -22.2% | 6 | 6 v 6 |
| college basketball left out | 11 of 13 | 8 | 72.7% | 87.7% | -22.0% | 4 | 4 v 4 |
| handball left out | 11 of 13 | 8 | 72.7% | 88.9% | -23.6% | 1 | 1 v 1 |
| home favourites only | 11 of 13 | 8 | 72.7% | 88.5% | -23.8% | 2 | 2 v 2 |
| price 1.07 or shorter first | 11 of 13 | 8 | 72.7% | 88.9% | -23.6% | 0 | - |
| only matches the sharp bookmaker prices | 11 of 13 | 8 | 72.7% | 88.7% | -23.6% | 1 | 1 v 1 |
| football and tennis chance cut by 3 points | 11 of 13 | 8 | 72.7% | 88.0% | -23.8% | 1 | 1 v 1 |
| tennis left out | 11 of 13 | 8 | 72.7% | 88.9% | -23.6% | 0 | - |
| football left out | 10 of 13 | 8 | 80.0% | 88.2% | -15.5% | 3 | 3 v 3 |
| basketball only (college and NBA) | 10 of 13 | 8 | 80.0% | 88.1% | -15.5% | 4 | 4 v 4 |
| no college basketball in November | 11 of 13 | 8 | 72.7% | 88.9% | -23.6% | 0 | - |
| chance minus half the source disagreement | 11 of 13 | 8 | 72.7% | 86.9% | -23.9% | 3 | 3 v 3 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 10 of 13 | 8 | 80.0% | 82.7% | -15.7% | 4 | 4 v 4 |
| median of the sources' chances | 11 of 13 | 8 | 72.7% | 88.1% | -23.8% | 2 | 2 v 2 |
| unanimous sources: every source gives 85%+ (else no bet) | 9 of 13 | 8 | 88.9% | 91.6% | -6.7% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 11 of 13 | 9 | 81.8% | 85.0% | -10.1% | 9 | 9 v 8 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 8 of 13 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 8 of 13 | 8 | 100.0% | 92.1% | +5.0% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 8 of 13 | 8 | 100.0% | 90.4% | +5.6% | 4 | 4 v 4 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 8 of 13 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 7 of 13 | 7 | 100.0% | 92.2% | +5.1% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 8 of 13 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 8 of 13 | 8 | 100.0% | 92.2% | +5.0% | 0 | - |
| rested favourite: no match of its own in the 30 hours before kick-off (else next best, sports analytics: back-to-back fatigue) | 11 of 13 | 8 | 72.7% | 88.9% | -23.6% | 0 | - |
| sure pick: the day's best favourite only if its own chance is 85%+ (else no bet) | 9 of 13 | 8 | 88.9% | 91.6% | -6.7% | 0 | - |
| sure pick, football and tennis need 90%+ (else no bet) | 9 of 13 | 8 | 88.9% | 91.6% | -6.7% | 0 | - |
| earliest kick-off within 2 points of the top chance | 11 of 13 | 8 | 72.7% | 88.3% | -23.8% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 11 of 13 | 8 | 72.7% | 88.4% | -23.4% | 3 | 3 v 3 |
| well covered: priced by 12+ bookmakers | 10 of 13 | 8 | 80.0% | 89.4% | -14.5% | 4 | 4 v 4 |
| real rule, floor 1.02 | 9 of 13 | 6 | 66.7% | 89.9% | -31.9% | 6 | 6 v 6 |
| real rule, floor 1.10 | 11 of 13 | 9 | 81.8% | 84.2% | -8.8% | 9 | 9 v 8 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 165 | 94.5% | 93.8% | -2.7% |
| 1.07 to under 1.12 | 142 | 84.5% | 88.4% | -9.0% |
| 1.12 to under 1.18 | 186 | 80.6% | 84.2% | -9.5% |
| 1.18 to under 1.25 | 209 | 80.4% | 79.4% | -5.1% |
| 1.25 to under 1.60 | 386 | 72.0% | 73.6% | -9.2% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1089 | 80.1% | -1.4 (-1.2) | -2.4 (-2.1) | +0.1 (+0.1) | +0.5 (+0.4) |
| 70%-80% | 515 | 74.2% | -0.6 (-0.3) | -1.2 (-0.6) | +0.6 (+0.3) | +1.0 (+0.5) |
| 80%-85% | 213 | 78.9% | -3.7 (-1.4) | -4.7 (-1.9) | -2.3 (-0.9) | -1.8 (-0.7) |
| 85%-90% | 176 | 85.2% | -2.2 (-0.9) | -3.6 (-1.5) | -0.4 (-0.2) | +0.0 (+0.0) |
| 90%-101% | 185 | 93.0% | -0.5 (-0.3) | -2.0 (-1.3) | +1.8 (+0.8) | +2.2 (+1.0) |
| basketball_ncaab, 80%+ | 391 | 86.2% | -2.3 (-1.5) | -4.0 (-2.7) | -0.8 (-0.5) | -0.4 (-0.3) |
| basketball_nba, 80%+ | 47 | 85.1% | +1.0 (+0.2) | -0.9 (-0.2) | +1.0 (+0.2) | +1.7 (+0.3) |
| soccer, 80%+ | 110 | 82.7% | -3.5 (-1.1) | -3.5 (-1.1) | -0.6 (-0.2) | +0.4 (+0.1) |
| handball, 80%+ | 11 | 90.9% | +4.0 (+0.4) | +4.0 (+0.4) | +10.3 (+0.9) | +8.9 (+0.8) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |

## Which source predicts best? Brier scores

Lower is better. If the sources differ only in the fourth decimal, a blend weighted by past accuracy has nothing to add.

| Source | All favourites: Brier | 80%+ favourites: Brier | Mean claimed | Won |
|---|---|---|---|---|
| calibrated | 0.1531 | 0.1218 | 87.6% | 85.4% |
| power | 0.1538 | 0.1224 | 88.9% | 85.4% |
| sharp | 0.1533 | 0.1212 | 85.8% | 85.4% |
| average | 0.1535 | 0.1216 | 85.3% | 85.4% |
| lead books | 0.1539 | 0.1224 | 88.7% | 85.4% |
| plain mean of the five | 0.1533 | 0.1216 | 87.3% | 85.4% |
