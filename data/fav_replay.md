# Favourite replay

Built by fav_replay.py. Every match the bot priced that had a favourite, with its result from ESPN (handball and other sports ESPN lacks: only from the bot's own logs, so those rows are the bets some rule chose).

## The daily single, replayed with other ranking rules

Morning prices of each archived day; one bet a day; average price; 15% tax. The rules were written after many of these days, and the real rule changed during them, so treat differences as leads to test, not proof. Days with different bets are what count: fewer than about 20 cannot separate two rules.

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 47 of 49 | 44 | 93.6% | 91.0% | -1.3% | 0 | - |
| without the point spread | 47 of 49 | 42 | 89.4% | 91.1% | -5.8% | 3 | 1 v 3 |
| power chance everywhere | 48 of 49 | 44 | 91.7% | 92.5% | -2.6% | 9 | 8 v 9 |
| sharp price, no power step | 46 of 49 | 42 | 91.3% | 89.2% | -3.7% | 10 | 9 v 10 |
| average of all bookmakers | 46 of 49 | 42 | 91.3% | 88.4% | -3.7% | 10 | 9 v 10 |
| lowest chance any source gives | 46 of 49 | 42 | 91.3% | 88.4% | -3.7% | 10 | 9 v 10 |
| at most 2 points above the average bookmaker | 47 of 49 | 44 | 93.6% | 90.2% | -1.3% | 7 | 7 v 7 |
| handball without the power step | 46 of 49 | 43 | 93.5% | 90.9% | -1.4% | 0 | - |
| shortest average price | 47 of 49 | 43 | 91.5% | 93.9% | -3.6% | 9 | 8 v 9 |
| lead bookmakers' tilt | 48 of 49 | 44 | 91.7% | 92.5% | -2.7% | 10 | 9 v 10 |
| college basketball left out | 42 of 49 | 36 | 85.7% | 88.3% | -6.6% | 26 | 21 v 24 |
| handball left out | 46 of 49 | 43 | 93.5% | 90.9% | -1.4% | 0 | - |
| home favourites only | 47 of 49 | 44 | 93.6% | 90.9% | -1.3% | 4 | 4 v 4 |
| price 1.07 or shorter first | 47 of 49 | 44 | 93.6% | 90.9% | -1.3% | 2 | 2 v 2 |
| only matches the sharp bookmaker prices | 45 of 49 | 42 | 93.3% | 90.6% | -0.8% | 10 | 9 v 9 |
| football and tennis chance cut by 3 points | 48 of 49 | 45 | 93.8% | 90.4% | -1.2% | 7 | 7 v 7 |
| tennis left out | 47 of 49 | 44 | 93.6% | 91.0% | -1.2% | 1 | 1 v 1 |
| football left out | 48 of 49 | 46 | 95.8% | 90.2% | +1.3% | 11 | 11 v 10 |
| basketball only (college and NBA) | 47 of 49 | 45 | 95.7% | 90.0% | +1.3% | 12 | 12 v 11 |
| no college basketball in November | 44 of 49 | 38 | 86.4% | 89.7% | -7.8% | 13 | 10 v 13 |
| chance minus half the source disagreement | 46 of 49 | 43 | 93.5% | 88.9% | -1.4% | 2 | 2 v 2 |
| lower confidence bound (chance minus one standard error over the bookmakers) | 48 of 49 | 45 | 93.8% | 82.4% | -0.5% | 13 | 12 v 12 |
| median of the sources' chances | 47 of 49 | 44 | 93.6% | 90.2% | -1.3% | 3 | 3 v 3 |
| unanimous sources: every source gives 85%+ (else no bet) | 46 of 49 | 44 | 95.7% | 91.3% | +0.8% | 0 | - |
| tight sources: all four chances within 3 points (else no bet) | 47 of 49 | 37 | 78.7% | 86.0% | -13.4% | 40 | 32 v 39 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 43 of 49 | 42 | 97.7% | 91.4% | +3.0% | 0 | - |
| real rule, floor 1.02 | 41 of 49 | 39 | 95.1% | 94.0% | -2.2% | 31 | 30 v 29 |
| real rule, floor 1.10 | 47 of 49 | 36 | 76.6% | 87.0% | -15.9% | 43 | 34 v 42 |

## Betting only on strong days

The real rule's pick, skipped when its chance is under the gate. Days skipped are days without a bet. With only a few losses the won share is largely luck: the mean claimed chance is the better guide to what a gate buys.

| Bet only when the chance is at least | Days with a bet | Share of days | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|---|
| any (today's rule) | 47 | 100% | 44 | 93.6% | 91.0% | -1.3% |
| 85% | 46 | 98% | 44 | 95.7% | 91.2% | +0.9% |
| 88% | 43 | 91% | 42 | 97.7% | 91.5% | +2.8% |
| 90% | 38 | 81% | 37 | 97.4% | 91.8% | +2.4% |
| 92% | 14 | 30% | 14 | 100.0% | 93.1% | +4.6% |
| 93% | 6 | 13% | 6 | 100.0% | 94.2% | +4.4% |

## Learned abstention (walk-forward)

The real rule's pick, skipped when favourites of 70%+ in the same sport group on earlier days won clearly less than claimed (needs 30 of them). No day looks at its own or later results.

| Skip a day when its sport's earlier favourites fell short by z | Days with a bet | Won | Win rate | Mean claimed chance | Return after tax per bet |
|---|---|---|---|---|---|
| never (today's rule) | 47 | 44 | 93.6% | 91.0% | -1.3% |
| -2 | 30 | 28 | 93.3% | 91.3% | -1.7% |
| -1.5 | 24 | 23 | 95.8% | 91.9% | +1.0% |
| -1 | 23 | 22 | 95.7% | 91.8% | +0.9% |

## Walk-forward per-sport recalibration as the ranking chance

Each day multiplies every chance by (wins + 30) / (claimed + 30) of earlier favourites in its sport group, then picks as the real rule does.

| Rule | Days settled | Won | Win rate | Return after tax | Days with another bet | Wins there: rule v real |
|---|---|---|---|---|---|---|
| walk-forward sport shrinkage (k=30) | 47 | 42 | 89.4% | -5.5% | 11 | 9 v 11 |

### Only days from 2026-12-17 (a fair test of every rule above)

| Rule | Days settled | Won | Win rate | Mean claimed chance | Return after tax | Days with another bet than the real rule | Wins there: rule v real |
|---|---|---|---|---|---|---|---|
| real rule (calibrated chance) | 4 of 5 | 4 | 100.0% | 92.8% | +4.7% | 0 | - |
| without the point spread | 4 of 5 | 4 | 100.0% | 93.0% | +4.7% | 0 | - |
| power chance everywhere | 4 of 5 | 4 | 100.0% | 94.9% | +9.4% | 2 | 2 v 2 |
| sharp price, no power step | 4 of 5 | 4 | 100.0% | 90.1% | +4.7% | 1 | 1 v 1 |
| average of all bookmakers | 4 of 5 | 4 | 100.0% | 89.0% | +4.7% | 1 | 1 v 1 |
| lowest chance any source gives | 4 of 5 | 4 | 100.0% | 89.0% | +4.7% | 1 | 1 v 1 |
| at most 2 points above the average bookmaker | 4 of 5 | 4 | 100.0% | 90.7% | +4.7% | 1 | 1 v 1 |
| handball without the power step | 4 of 5 | 4 | 100.0% | 92.8% | +4.7% | 0 | - |
| shortest average price | 4 of 5 | 4 | 100.0% | 94.9% | +4.7% | 0 | - |
| lead bookmakers' tilt | 4 of 5 | 4 | 100.0% | 94.7% | +9.4% | 2 | 2 v 2 |
| college basketball left out | 4 of 5 | 4 | 100.0% | 91.2% | +7.4% | 2 | 2 v 2 |
| handball left out | 4 of 5 | 4 | 100.0% | 92.8% | +4.7% | 0 | - |
| home favourites only | 4 of 5 | 4 | 100.0% | 91.9% | +4.7% | 1 | 1 v 1 |
| price 1.07 or shorter first | 4 of 5 | 4 | 100.0% | 92.8% | +4.7% | 0 | - |
| only matches the sharp bookmaker prices | 4 of 5 | 4 | 100.0% | 92.3% | +4.9% | 1 | 1 v 1 |
| football and tennis chance cut by 3 points | 4 of 5 | 4 | 100.0% | 91.3% | +4.7% | 0 | - |
| tennis left out | 4 of 5 | 4 | 100.0% | 92.8% | +4.7% | 0 | - |
| football left out | 4 of 5 | 4 | 100.0% | 89.4% | +6.4% | 2 | 2 v 2 |
| basketball only (college and NBA) | 4 of 5 | 4 | 100.0% | 89.4% | +6.4% | 2 | 2 v 2 |
| no college basketball in November | 4 of 5 | 4 | 100.0% | 92.8% | +4.7% | 0 | - |
| chance minus half the source disagreement | 4 of 5 | 4 | 100.0% | 90.0% | +4.7% | 0 | - |
| lower confidence bound (chance minus one standard error over the bookmakers) | 4 of 5 | 4 | 100.0% | 85.1% | +5.5% | 1 | 1 v 1 |
| median of the sources' chances | 4 of 5 | 4 | 100.0% | 91.3% | +4.7% | 0 | - |
| unanimous sources: every source gives 85%+ (else no bet) | 4 of 5 | 4 | 100.0% | 92.8% | +4.7% | 0 | - |
| tight sources: all four chances within 3 points (else no bet) | 3 of 5 | 3 | 100.0% | 85.8% | +10.5% | 3 | 3 v 3 |
| deep days only: 3+ different matches at 85%+ (else no bet) | 4 of 5 | 4 | 100.0% | 92.8% | +4.7% | 0 | - |
| real rule, floor 1.02 | 2 of 5 | 2 | 100.0% | 95.5% | +2.1% | 2 | 2 v 2 |
| real rule, floor 1.10 | 4 of 5 | 4 | 100.0% | 89.2% | +8.9% | 4 | 4 v 4 |

## Every settled favourite by average price

| Average price | Matches | Won | Calibrated chance | Return after tax |
|---|---|---|---|---|
| 1.00 to under 1.07 | 146 | 95.2% | 93.8% | -2.0% |
| 1.07 to under 1.12 | 127 | 84.3% | 88.3% | -9.2% |
| 1.12 to under 1.18 | 175 | 80.0% | 84.2% | -10.3% |
| 1.18 to under 1.25 | 188 | 79.8% | 79.4% | -5.8% |
| 1.25 to under 1.60 | 351 | 72.6% | 73.6% | -8.4% |

## Are the chances right? Every settled favourite

Positive: favourites won more often than the method said. z beyond 2 either way deserves a look.

| Group (calibrated chance) | Matches | Won | Won minus calibrated (z) | Won minus power (z) | Won minus sharp (z) | Won minus average (z) |
|---|---|---|---|---|---|---|
| all favourites 70%+ | 988 | 80.1% | -1.4 (-1.2) | -2.4 (-2.0) | +0.1 (+0.1) | +0.5 (+0.4) |
| 70%-80% | 467 | 74.5% | -0.2 (-0.1) | -0.8 (-0.4) | +1.0 (+0.5) | +1.4 (+0.7) |
| 80%-85% | 196 | 77.6% | -5.0 (-1.9) | -6.1 (-2.3) | -3.6 (-1.3) | -3.1 (-1.1) |
| 85%-90% | 162 | 85.2% | -2.2 (-0.8) | -3.6 (-1.5) | -0.4 (-0.1) | +0.1 (+0.0) |
| 90%-101% | 163 | 93.9% | +0.4 (+0.2) | -1.2 (-0.7) | +2.6 (+1.2) | +3.1 (+1.4) |
| basketball_ncaab, 80%+ | 354 | 85.9% | -2.5 (-1.5) | -4.2 (-2.7) | -1.0 (-0.5) | -0.6 (-0.3) |
| basketball_nba, 80%+ | 40 | 85.0% | +0.7 (+0.1) | -1.3 (-0.2) | +0.7 (+0.1) | +1.4 (+0.2) |
| soccer, 80%+ | 104 | 82.7% | -3.5 (-1.1) | -3.5 (-1.1) | -0.5 (-0.2) | +0.4 (+0.1) |
| handball, 80%+ | 8 | 87.5% | +0.7 (+0.1) | +0.7 (+0.1) | +7.0 (+0.5) | +5.1 (+0.4) |
| tennis, 80%+ | 9 | 66.7% | -16.7 (-1.4) | -16.7 (-1.4) | -15.1 (-1.2) | -13.5 (-1.0) |
