# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 20 strategies with 20+ scored bets beats the tax; best is late_power at -1.9% after tax on 21 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 71 settled tickets (win rate 39%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 92% of runs end below the start and 74% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 47 | 1.1 | 1.38 | 72% | -4.8% |
| 1.60-2.24 | average | 47 | 1.2 | 1.71 | 58% | -7.0% |
| 2.00-2.80 | average | 47 | 1.9 | 2.12 | 46% | -10.0% |
| 2.50-3.50 | average | 47 | 2.1 | 2.59 | 37% | -11.9% |
| 1.30-1.82 | best | 47 | 1.1 | 1.44 | 72% | -1.0% |
| 1.60-2.24 | best | 47 | 1.6 | 1.79 | 59% | -1.9% |
| 2.00-2.80 | best | 47 | 2.3 | 2.25 | 47% | -2.8% |
| 2.50-3.50 | best | 47 | 2.6 | 2.78 | 39% | -3.3% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 480 different legs won 313 times against 301.9 expected; 409 different fully settled tickets won 235 against 212.5 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 73 | 21 | 23.1 |
| 45-70% | 218 | 127 | 126.4 |
| 70-100% | 189 | 165 | 152.4 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 47 | 3 | +0.25 | +0.27 | 0.15 | +0.03 |
| from 2026-12-01 | average | 2.80 | 19 | 1 | +0.18 | +0.22 | 0.22 | +0.09 |
| all days | average | 2.65 | 47 | 8 | +0.37 | +0.36 | 0.15 | -0.06 |
| from 2026-12-01 | average | 2.65 | 19 | 4 | +0.33 | +0.34 | 0.22 | -0.01 |
| all days | best | 2.80 | 47 | 17 | +1.95 | +1.97 | 0.45 | +0.01 |
| from 2026-12-01 | best | 2.80 | 19 | 5 | +0.92 | +0.96 | 0.40 | +0.02 |
| all days | best | 2.65 | 47 | 25 | +2.56 | +2.55 | 0.51 | -0.25 |
| from 2026-12-01 | best | 2.65 | 19 | 9 | +1.58 | +1.52 | 0.56 | -0.40 |

## Which bet types pay after tax?

Settled picks at the average price, flat stake, after the tax. Handicaps and totals are coin flips that only cost margin and tax; moneyline favourites are the one group near break-even (a return of 0 would be break-even).

| Group | Picks | Won | Market chance | Return after tax | se |
|---|---|---|---|---|---|
| dc | 140 | 67.9% | 65.4% | -12.0% | 5.3 |
| h2h | 208 | 72.1% | 65.8% | -0.8% | 4.4 |
| h2h, odds < 1.30 | 74 | 83.8% | 76.5% | +0.7% | 5.2 |
| h2h, odds >= 1.30 | 134 | 65.7% | 59.9% | -1.7% | 6.3 |
| spreads | 376 | 50.8% | 50.1% | -11.0% | 4.5 |
| spreads, |line| <= 15 | 198 | 51.0% | 50.2% | -10.4% | 6.3 |
| spreads, |line| > 15 | 178 | 50.6% | 50.0% | -11.6% | 6.6 |
| totals | 567 | 53.3% | 52.1% | -10.6% | 3.5 |
| totals Over | 305 | 53.8% | 52.4% | -10.6% | 4.8 |
| totals Under | 262 | 52.7% | 51.7% | -10.7% | 5.3 |

## Favourite-longshot check: results by market-chance band

Settled picks at the average price, flat stake, after the tax. A calibration slope above 1 means favourites win more often than priced and longshots less often (now 1.32).

| Market chance | Picks | Won | Priced | Return after tax | se |
|---|---|---|---|---|---|
| 45-55% | 890 | 50.9% | 50.3% | -11.4% | 2.9 |
| 55-65% | 196 | 60.2% | 58.8% | -9.6% | 5.3 |
| 65-75% | 126 | 80.2% | 71.1% | +0.4% | 4.5 |
| 75-100% | 77 | 84.4% | 77.0% | +0.3% | 4.9 |

## Who leads? Win rate and return after tax by shadow strategy

Settled shadow legs, flat stake at the recorded odds, after the tax. Sorted by the lower bound of the 95% win-rate interval, so a small lucky sample does not top the table. Return leader: prev_rule (+33.0%, 26 legs); a return of 0 would be break-even.

| Strategy | Legs | Won | Win rate | 95% lower | Return after tax | se | Days | Days all legs won |
|---|---|---|---|---|---|---|---|---|
| banker_double | 62 | 57 | 92% | 82% | +0.4% | 3.8 | 31 | 84% |
| fav_wide | 114 | 101 | 89% | 81% | +3.1% | 3.6 | 25 | 68% |
| fav_flat | 116 | 101 | 87% | 80% | -1.2% | 3.6 | 29 | 66% |
| banker | 31 | 28 | 90% | 75% | -2.1% | 5.9 | 31 | 90% |
| late_wide | 79 | 66 | 84% | 74% | -3.6% | 5.0 | 26 | 58% |
| late_power | 21 | 19 | 90% | 71% | +14.2% | 9.1 | 12 | 83% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| floor_ticket | 49 | 39 | 80% | 66% | -2.1% | 7.3 | 25 | 60% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket_best | 96 | 72 | 75% | 65% | +5.5% | 6.4 | 37 | 49% |
| power_value | 32 | 26 | 81% | 65% | -0.6% | 9.7 | 21 | 81% |
| h2h_ticket | 80 | 60 | 75% | 65% | +9.9% | 7.4 | 37 | 54% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| power_ticket | 111 | 78 | 70% | 61% | -3.8% | 6.1 | 45 | 42% |
| lead_ticket_best | 59 | 43 | 73% | 60% | -1.2% | 8.0 | 22 | 41% |
| tax_market | 87 | 61 | 70% | 60% | +3.8% | 7.6 | 41 | 49% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| actual_best | 95 | 64 | 67% | 57% | -5.8% | 7.0 | 45 | 44% |
| actual | 98 | 65 | 66% | 57% | -9.5% | 6.8 | 46 | 43% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| market | 99 | 65 | 66% | 56% | -4.4% | 7.1 | 46 | 41% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| league_tilt | 26 | 19 | 73% | 54% | +2.4% | 12.8 | 11 | 45% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| max_chance | 38 | 26 | 68% | 53% | -4.7% | 10.9 | 17 | 41% |
| late_floor | 43 | 29 | 67% | 53% | -10.8% | 9.6 | 23 | 57% |
| lead_ticket | 46 | 29 | 63% | 49% | -10.3% | 10.4 | 22 | 27% |
| momentum_tilt | 21 | 13 | 62% | 41% | -11.9% | 15.9 | 9 | 33% |
| close_tilt | 25 | 15 | 60% | 41% | -15.1% | 14.5 | 11 | 27% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 36 | 14 | 39% | 25% | -0.5% | 21.5 | 34 | 38% |

## Does the AI add anything to the sharp chance?

1291 settled picks. Brier score (lower is better) of the sharp chance shifted toward the AI's chance by weight w:

| w | Brier |
|---|---|
| 0.00 | 0.23291 |
| 0.10 | 0.23307 |
| 0.20 | 0.23325 |
| 0.35 | 0.23355 |
| 0.50 | 0.23390 |
| 1.00 | 0.23538 |

Live weight 0.20 vs 0: Brier gain -3.4 +- 1.7 (x0.0001; positive means the AI helps). Correlation of (AI chance - sharp chance) with (outcome - sharp chance): -0.042 +- 0.028. No measurable benefit from the AI shift yet.

Won minus sharp chance by verdict (picks, mean): AGREE +2.6 points (333), AVOID -0.4 points (323), RISKY +2.8 points (635)

## Does a ticket's joint chance predict its win rate? (no-bet gate test)

Settled shadow tickets of every ticket strategy pooled (one ticket = one strategy on one day); joint chance = product of the legs' sharp chances. A win rate that follows the joint chance means a gate on a high joint chance buys a higher hit rate for fewer bets.

| Joint chance | Tickets | Won | Mean joint chance | Mean legs |
|---|---|---|---|---|
| 0-30% | 47 | 38% | 26% | 2.8 |
| 30-45% | 486 | 46% | 36% | 2.3 |
| 45-60% | 28 | 50% | 53% | 2.0 |
| 60-75% | 26 | 58% | 64% | 1.8 |
| 75-100% | 87 | 87% | 86% | 1.3 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 384 | +0.92 | 0.23 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 223 so far) | 223 | +1.00 | 0.33 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.54 +- 0.28 (98); lead books below Pinnacle -0.50 +- 0.21 (286).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| league_tilt | 22 | -1.35 | 1.51 |
| max_chance | 25 | -1.19 | 1.29 |
| tax_market | 36 | -1.02 | 0.92 |
| banker | 20 | -0.95 | 0.54 |
| close_tilt | 22 | -0.90 | 1.32 |
| floor_ticket | 35 | -0.78 | 0.48 |
| fav_wide | 65 | -0.78 | 0.26 |
| banker_double | 42 | -0.76 | 0.31 |
| h2h_ticket_best | 46 | -0.74 | 0.57 |
| fav_flat | 64 | -0.70 | 0.26 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| actual | 50 | -0.61 | 0.61 |
| actual_best | 50 | -0.61 | 0.61 |
| edge_first | 12 | -0.60 | 0.86 |
| prev_rule | 9 | -0.50 | 1.21 |
| h2h_ticket | 43 | -0.39 | 0.76 |
| lead_ticket_best | 40 | -0.33 | 0.55 |
| power_ticket | 46 | -0.23 | 0.70 |
| market | 31 | -0.14 | 1.06 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| lead_ticket | 28 | +0.35 | 0.98 |
| value_ticket | 21 | +0.67 | 0.41 |
| momentum_tilt | 18 | +1.05 | 0.64 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

405 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0348, average of all books 0.0351; paired absolute-error gain of the average over Pinnacle -0.0013 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 99 | -0.0034 | 0.0284 |
| betonlineag | 366 | -0.0006 | 0.0326 |
| pinnacle | 405 | +0.0029 | 0.0348 |
| betsson | 366 | +0.0020 | 0.0356 |
| nordicbet | 362 | +0.0021 | 0.0357 |
| betclic_fr | 241 | +0.0070 | 0.0365 |
| winamax_de | 293 | +0.0016 | 0.0366 |
| coolbet | 282 | -0.0027 | 0.0366 |
| codere_it | 270 | -0.0013 | 0.0369 |
| matchbook | 274 | -0.0022 | 0.0373 |
| mybookieag | 174 | +0.0007 | 0.0376 |
| sport888 | 409 | -0.0009 | 0.0378 |
| gtbets | 265 | -0.0015 | 0.0381 |
| onexbet | 420 | -0.0028 | 0.0384 |
| unibet_nl | 401 | -0.0046 | 0.0388 |
| betfair_ex_eu | 362 | -0.0021 | 0.0388 |
| williamhill | 359 | -0.0014 | 0.0389 |
| everygame | 125 | +0.0085 | 0.0396 |
| unibet_se | 414 | -0.0029 | 0.0397 |
| leovegas_se | 435 | -0.0009 | 0.0398 |
| winamax_fr | 271 | +0.0089 | 0.0401 |
| marathonbet | 295 | -0.0007 | 0.0402 |
| unibet_fr | 276 | +0.0131 | 0.0417 |
| tipico_de | 220 | +0.0154 | 0.0422 |
| pmu_fr | 268 | +0.0103 | 0.0444 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 921 | 0.956 | ok |
| Football | 585 | 0.961 | ok |
| Handball | 31 | 0.958 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 3 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 3 | 1 | 1 | +4.2 | - | 1 | 1 | 1 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 8 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 5 | 5 | 4 | +4.3 | 0.6 | 4 | 4 | 4 |
| safe_cal | safe_no_tennis | 5 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 4 | 1 | 1 | -2.2 | - | 1 | 1 | 1 |
| momentum_tilt | max_chance | 10 | 5 | 4 | -0.7 | 2.2 | 4 | 1 | 2 |
| close_tilt | max_chance | 12 | 7 | 6 | -1.2 | 1.5 | 6 | 2 | 3 |
| league_tilt | max_chance | 12 | 2 | 2 | -4.2 | 0.6 | 2 | 1 | 0 |
| max_chance | actual | 18 | 11 | 8 | -55.0 | 4.4 | 10 | 5 | 7 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 11 | 11.3 | 79 | 10.1 | 37.8% |
