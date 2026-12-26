# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 51 of 54 | 47 | 92.2% | 90.7% | -2.8% | 0 | - |
| without the point spread | 51 of 54 | 45 | 88.2% | 90.8% | -7.0% | 3 | 1 v 3 |
| power chance everywhere | 52 of 54 | 47 | 90.4% | 92.2% | -4.1% | 11 | 10 v 11 |
| sharp price, no power step | 50 of 54 | 45 | 90.0% | 88.9% | -5.1% | 12 | 11 v 12 |
| average of all bookmakers | 50 of 54 | 45 | 90.0% | 88.2% | -5.2% | 13 | 12 v 13 |
| lowest chance any source gives | 50 of 54 | 45 | 90.0% | 88.2% | -5.2% | 13 | 12 v 13 |
| at most 2 points above the average bookmaker | 51 of 54 | 47 | 92.2% | 89.9% | -2.9% | 9 | 9 v 9 |
| handball without the power step | 50 of 54 | 46 | 92.0% | 90.6% | -3.0% | 1 | 1 v 1 |
| shortest average price | 51 of 54 | 46 | 90.2% | 93.6% | -5.1% | 11 | 10 v 11 |
| lead bookmakers' tilt | 52 of 54 | 47 | 90.4% | 92.2% | -4.1% | 13 | 12 v 13 |
| college basketball left out | 46 of 54 | 39 | 84.8% | 88.0% | -7.7% | 27 | 22 v 25 |
| handball left out | 50 of 54 | 46 | 92.0% | 90.6% | -3.0% | 1 | 1 v 1 |
| home favourites only | 51 of 54 | 47 | 92.2% | 90.6% | -2.9% | 5 | 5 v 5 |
| price 1.07 or shorter first | 51 of 54 | 47 | 92.2% | 90.6% | -2.9% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 49 of 54 | 45 | 91.8% | 90.2% | -2.4% | 10 | 9 v 9 |
| football and tennis chance cut by 3 points | 52 of 54 | 48 | 92.3% | 90.1% | -2.8% | 8 | 8 v 8 |
| tennis left out | 51 of 54 | 47 | 92.2% | 90.7% | -2.8% | 1 | 1 v 1 |
| football left out | 52 of 54 | 49 | 94.2% | 89.9% | -0.5% | 12 | 12 v 11 |
| basketball only (college and NBA) | 51 of 54 | 48 | 94.1% | 89.7% | -0.5% | 14 | 14 v 13 |
| no college basketball in November | 48 of 54 | 41 | 85.4% | 89.5% | -8.9% | 13 | 10 v 13 |
| chance minus half the source disagreement | 50 of 54 | 46 | 92.0% | 88.6% | -3.1% | 5 | 5 v 5 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 51 of 54 | 48 | 94.1% | 82.5% | -0.1% | 15 | 14 v 14 |
| median of the sources' chances | 51 of 54 | 47 | 92.2% | 89.9% | -2.9% | 5 | 5 v 5 |
| unanimous sources: every source gives 85%+ (else no bet) | 49 of 54 | 47 | 95.9% | 91.3% | +1.1% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 52 of 54 | 41 | 78.8% | 86.1% | -13.7% | 44 | 36 v 43 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 46 of 54 | 45 | 97.8% | 91.4% | +3.1% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 45 of 54 | 44 | 97.8% | 91.6% | +3.0% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 45 of 54 | 45 | 100.0% | 90.5% | +5.7% | 14 | 14 v 13 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 48 of 54 | 47 | 97.9% | 91.4% | +3.2% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 39 of 54 | 38 | 97.4% | 91.7% | +2.6% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 40 of 54 | 39 | 97.5% | 91.7% | +2.7% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 34 of 54 | 33 | 97.1% | 91.6% | +2.4% | 0 | - |
| earliest kick-off within 2 points of the top chance | 52 of 54 | 48 | 92.3% | 90.4% | -2.7% | 6 | 6 v 6 |
| latest kick-off within 2 points of the top chance | 49 of 54 | 45 | 91.8% | 90.1% | -3.0% | 11 | 11 v 11 |
| well covered: priced by 12+ bookmakers | 48 of 54 | 43 | 89.6% | 87.7% | -2.2% | 30 | 26 v 28 |
| real rule, floor 1.02 | 45 of 54 | 42 | 93.3% | 93.5% | -4.1% | 34 | 33 v 32 |
| real rule, floor 1.10 | 51 of 54 | 39 | 76.5% | 86.6% | -16.0% | 46 | 37 v 45 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 51 | 100% | 47 | 92.2% | 90.7% | -2.8% |
| 85% | 49 | 96% | 47 | 95.9% | 91.3% | +1.1% |
| 88% | 46 | 90% | 45 | 97.8% | 91.6% | +3.0% |
| 90% | 41 | 80% | 40 | 97.6% | 91.8% | +2.6% |
| 92% | 14 | 27% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 12% | 6 | 100.0% | 94.2% | +4.4% |

## Is the depth gate's lead out of sample?

The real rule and the depth gate (3+ matches at 85%+) on the first and second half of the settled days, and on the days the gate skips or bets. If the real rule loses mainly on skipped days, abstaining there is what lifts the rate.

| Days | Count | Real rule won | Gate won |
|---|---|---|---|
| first half | 25 | 24 of 25 | 24 of 25 |
| second half | 26 | 23 of 26 | 21 of 21 |
| days the gate skips | 5 | 2 of 5 | no bet |
| days the gate bets | 46 | 45 of 46 | 45 of 46 |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 51 | 47 | 92.2% | 90.7% | -2.8% |
| -2 | 34 | 31 | 91.2% | 90.7% | -3.9% |
| -1.5 | 28 | 26 | 92.9% | 91.1% | -2.1% |
| -1 | 26 | 24 | 92.3% | 91.0% | -2.7% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 50 | 45 | 90.0% | -4.8% | 11 | 9 v 11 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 8 of 10 | 7 | 87.5% | 89.7% | -8.2% | 0 | - |
| without the point spread | 8 of 10 | 7 | 87.5% | 89.8% | -8.2% | 0 | - |
| power chance everywhere | 8 of 10 | 7 | 87.5% | 91.4% | -6.1% | 4 | 4 v 4 |
| sharp price, no power step | 8 of 10 | 7 | 87.5% | 87.8% | -8.5% | 3 | 3 v 3 |
| average of all bookmakers | 8 of 10 | 7 | 87.5% | 87.2% | -8.6% | 4 | 4 v 4 |
| lowest chance any source gives | 8 of 10 | 7 | 87.5% | 87.2% | -8.6% | 4 | 4 v 4 |
| at most 2 points above the average bookmaker | 8 of 10 | 7 | 87.5% | 88.6% | -8.5% | 3 | 3 v 3 |
| handball without the power step | 8 of 10 | 7 | 87.5% | 89.6% | -8.2% | 1 | 1 v 1 |
| shortest average price | 8 of 10 | 7 | 87.5% | 92.6% | -8.6% | 2 | 2 v 2 |
| lead bookmakers' tilt | 8 of 10 | 7 | 87.5% | 91.4% | -6.2% | 5 | 5 v 5 |
| college basketball left out | 8 of 10 | 7 | 87.5% | 88.2% | -6.1% | 3 | 3 v 3 |
| handball left out | 8 of 10 | 7 | 87.5% | 89.6% | -8.2% | 1 | 1 v 1 |
| home favourites only | 8 of 10 | 7 | 87.5% | 89.2% | -8.5% | 2 | 2 v 2 |
| price 1.07 or shorter first | 8 of 10 | 7 | 87.5% | 89.7% | -8.2% | 0 | - |
| only matches the sharp bookmaker prices | 8 of 10 | 7 | 87.5% | 89.5% | -8.1% | 1 | 1 v 1 |
| football and tennis chance cut by 3 points | 8 of 10 | 7 | 87.5% | 88.9% | -8.5% | 1 | 1 v 1 |
| tennis left out | 8 of 10 | 7 | 87.5% | 89.7% | -8.2% | 0 | - |
| football left out | 8 of 10 | 7 | 87.5% | 88.0% | -7.6% | 3 | 3 v 3 |
| basketball only (college and NBA) | 8 of 10 | 7 | 87.5% | 87.9% | -7.6% | 4 | 4 v 4 |
| no college basketball in November | 8 of 10 | 7 | 87.5% | 89.7% | -8.2% | 0 | - |
| chance minus half the source disagreement | 8 of 10 | 7 | 87.5% | 87.6% | -8.6% | 3 | 3 v 3 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 7 of 10 | 7 | 100.0% | 84.3% | +5.2% | 3 | 3 v 3 |
| median of the sources' chances | 8 of 10 | 7 | 87.5% | 88.7% | -8.5% | 2 | 2 v 2 |
| unanimous sources: every source gives 85%+ (else no bet) | 7 of 10 | 7 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| tight sources: all four chances within 3 points (else no bet) | 8 of 10 | 7 | 87.5% | 86.5% | -6.2% | 7 | 7 v 7 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 7 of 10 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| stacked gates: deep day (3+ at 85%+) and unanimous sources (else no bet) | 7 of 10 | 7 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| basketball only on deep days (3+ matches at 85%+ in any sport, else no bet) | 7 of 10 | 7 | 100.0% | 90.3% | +5.6% | 4 | 4 v 4 |
| deep days, 2+ matches at 85%+ (threshold check, else no bet) | 7 of 10 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| deep days, 5+ matches at 85%+ (threshold check, else no bet) | 6 of 10 | 6 | 100.0% | 92.4% | +5.0% | 0 | - |
| deep days at a higher bar: 2+ matches at 90%+ (floor check, else no bet) | 7 of 10 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| deep days across sports: 2+ matches at 85%+ in at least 2 different sports (else no bet) | 7 of 10 | 7 | 100.0% | 92.3% | +4.9% | 0 | - |
| earliest kick-off within 2 points of the top chance | 8 of 10 | 7 | 87.5% | 89.0% | -8.5% | 1 | 1 v 1 |
| latest kick-off within 2 points of the top chance | 8 of 10 | 7 | 87.5% | 89.1% | -7.9% | 3 | 3 v 3 |
| well covered: priced by 12+ bookmakers | 7 of 10 | 7 | 100.0% | 90.6% | +7.0% | 4 | 4 v 4 |
| real rule, floor 1.02 | 6 of 10 | 5 | 83.3% | 90.9% | -15.0% | 5 | 5 v 5 |
| real rule, floor 1.10 | 8 of 10 | 7 | 87.5% | 85.6% | -4.1% | 7 | 7 v 7 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 163 | 94.5% | 93.7% | -2.8% |
| 1.07 to under 1.12 | 137 | 84.7% | 88.4% | -8.7% |
| 1.12 to under 1.18 | 186 | 80.6% | 84.2% | -9.5% |
| 1.18 to under 1.25 | 201 | 80.6% | 79.4% | -4.9% |
| 1.25 to under 1.60 | 378 | 72.5% | 73.6% | -8.6% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 1066 | 80.3% | -1.2 (-1.0) | -2.2 (-1.9) | +0.3 (+0.2) | +0.7 (+0.6) |
| 70%-80% | 502 | 74.5% | -0.2 (-0.1) | -0.8 (-0.4) | +1.0 (+0.5) | +1.3 (+0.7) |
| 80%-85% | 210 | 79.0% | -3.5 (-1.3) | -4.6 (-1.8) | -2.1 (-0.8) | -1.6 (-0.6) |
| 85%-90% | 172 | 85.5% | -1.9 (-0.8) | -3.4 (-1.4) | -0.1 (-0.1) | +0.3 (+0.1) |
| 90%-101% | 182 | 92.9% | -0.6 (-0.3) | -2.1 (-1.3) | +1.7 (+0.8) | +2.1 (+1.0) |
| basketball_ncaab, 80%+ | 386 | 86.0% | -2.5 (-1.5) | -4.1 (-2.8) | -0.9 (-0.5) | -0.6 (-0.3) |
| basketball_nba, 80%+ | 44 | 86.4% | +2.2 (+0.4) | +0.3 (+0.1) | +2.2 (+0.4) | +2.9 (+0.5) |
| soccer, 80%+ | 108 | 83.3% | -2.9 (-0.9) | -2.9 (-0.9) | +0.0 (+0.0) | +1.0 (+0.3) |
| handball, 80%+ | 11 | 90.9% | +4.0 (+0.4) | +4.0 (+0.4) | +10.3 (+0.9) | +8.9 (+0.8) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |

Failed ESPN requests in the last run: 15
