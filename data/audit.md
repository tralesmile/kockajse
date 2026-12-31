# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 30 strategies with 20+ scored bets beats the tax; best is late_power at -1.7% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 82 settled tickets (win rate 44%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 35, 93% of runs end below the start and 73% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 58 | 1.1 | 1.38 | 72% | -4.8% |
| 1.60-2.24 | average | 58 | 1.2 | 1.71 | 58% | -7.0% |
| 2.00-2.80 | average | 58 | 1.9 | 2.12 | 46% | -10.0% |
| 2.50-3.50 | average | 58 | 2.1 | 2.62 | 37% | -11.9% |
| 1.30-1.82 | best | 58 | 1.1 | 1.44 | 73% | -1.0% |
| 1.60-2.24 | best | 58 | 1.6 | 1.79 | 59% | -2.1% |
| 2.00-2.80 | best | 58 | 2.3 | 2.25 | 47% | -2.9% |
| 2.50-3.50 | best | 58 | 2.5 | 2.76 | 39% | -3.5% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 626 different legs won 421 times against 401.4 expected; 538 different fully settled tickets won 316 against 286.0 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 79 | 25 | 25.2 |
| 45-70% | 295 | 178 | 172.0 |
| 70-100% | 252 | 218 | 204.2 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 58 | 5 | +0.36 | +0.37 | 0.19 | +0.02 |
| from 2026-12-01 | average | 2.80 | 30 | 3 | +0.42 | +0.44 | 0.30 | +0.05 |
| all days | average | 2.65 | 58 | 14 | +0.61 | +0.60 | 0.20 | -0.14 |
| from 2026-12-01 | average | 2.65 | 30 | 10 | +0.80 | +0.81 | 0.33 | -0.18 |
| all days | best | 2.80 | 58 | 19 | +1.66 | +1.70 | 0.38 | +0.00 |
| from 2026-12-01 | best | 2.80 | 30 | 7 | +0.74 | +0.79 | 0.29 | +0.00 |
| all days | best | 2.65 | 58 | 28 | +2.22 | +2.23 | 0.43 | -0.25 |
| from 2026-12-01 | best | 2.65 | 30 | 12 | +1.29 | +1.29 | 0.41 | -0.36 |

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
| fav_wide | 141 | 127 | 90% | 84% | +4.1% | 3.0 | 33 | 73% |
| banker_double | 82 | 75 | 91% | 83% | +0.2% | 3.4 | 41 | 83% |
| fav_flat | 142 | 127 | 89% | 83% | +1.3% | 3.0 | 37 | 73% |
| late_wide | 106 | 89 | 84% | 76% | -3.8% | 4.2 | 33 | 58% |
| late_power | 23 | 21 | 91% | 73% | +13.9% | 8.3 | 14 | 86% |
| banker | 42 | 36 | 86% | 72% | -6.7% | 6.0 | 42 | 86% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| h2h_ticket_best | 122 | 95 | 78% | 70% | +9.7% | 5.5 | 47 | 53% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| power_value | 36 | 30 | 83% | 68% | +2.8% | 8.9 | 24 | 83% |
| h2h_ticket | 104 | 79 | 76% | 67% | +11.7% | 6.5 | 47 | 55% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| floor_ticket | 70 | 53 | 76% | 65% | -6.1% | 6.5 | 36 | 58% |
| power_ticket | 137 | 98 | 72% | 63% | -1.6% | 5.4 | 55 | 44% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| lead_ticket_best | 84 | 60 | 71% | 61% | -1.7% | 7.0 | 32 | 38% |
| tax_market | 110 | 76 | 69% | 60% | +3.2% | 6.8 | 52 | 46% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| lead_ticket | 70 | 49 | 70% | 58% | +1.6% | 8.2 | 32 | 38% |
| actual_best | 105 | 71 | 68% | 58% | -7.6% | 6.6 | 55 | 49% |
| actual | 109 | 73 | 67% | 58% | -10.9% | 6.3 | 57 | 49% |
| safe_momentum | 16 | 13 | 81% | 57% | -13.5% | 10.7 | 16 | 81% |
| market | 121 | 79 | 65% | 56% | -4.4% | 6.5 | 56 | 43% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| league_tilt | 49 | 34 | 69% | 55% | -1.0% | 9.8 | 21 | 43% |
| max_chance | 62 | 42 | 68% | 55% | -4.6% | 8.7 | 27 | 41% |
| safe_110 | 15 | 12 | 80% | 55% | -11.3% | 11.9 | 15 | 80% |
| safe_no_tennis | 15 | 12 | 80% | 55% | -15.6% | 11.3 | 15 | 80% |
| late_floor | 61 | 41 | 67% | 55% | -11.8% | 8.0 | 32 | 53% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| safe_cal | 20 | 15 | 75% | 53% | -20.4% | 10.6 | 20 | 75% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| safe_maximin | 14 | 11 | 79% | 52% | -17.4% | 12.0 | 14 | 79% |
| close_tilt | 48 | 31 | 65% | 50% | -7.6% | 10.3 | 21 | 38% |
| safe_prop | 13 | 10 | 77% | 50% | -18.6% | 12.9 | 13 | 77% |
| safe_nospread | 13 | 10 | 77% | 50% | -18.9% | 12.8 | 13 | 77% |
| momentum_tilt | 41 | 26 | 63% | 48% | -10.2% | 11.1 | 17 | 35% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_ticket | 44 | 19 | 43% | 30% | +9.4% | 19.6 | 41 | 41% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |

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
| 0-30% | 53 | 45% | 26% | 2.8 |
| 30-45% | 584 | 46% | 36% | 2.2 |
| 45-60% | 40 | 55% | 52% | 2.2 |
| 60-75% | 48 | 44% | 65% | 1.8 |
| 75-100% | 179 | 84% | 87% | 1.2 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 484 | +0.81 | 0.17 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 323 so far) | 323 | +0.80 | 0.21 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.52 +- 0.23 (129); lead books below Pinnacle -0.49 +- 0.18 (355).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| tax_market | 47 | -1.16 | 0.75 |
| h2h_ticket_best | 67 | -0.72 | 0.44 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| edge_first | 12 | -0.60 | 0.86 |
| fav_wide | 87 | -0.56 | 0.21 |
| banker_double | 58 | -0.52 | 0.26 |
| league_tilt | 40 | -0.51 | 0.88 |
| prev_rule | 9 | -0.50 | 1.21 |
| fav_flat | 86 | -0.50 | 0.21 |
| banker | 29 | -0.49 | 0.42 |
| close_tilt | 40 | -0.49 | 0.78 |
| floor_ticket | 53 | -0.44 | 0.35 |
| h2h_ticket | 59 | -0.42 | 0.59 |
| max_chance | 43 | -0.42 | 0.80 |
| actual_best | 56 | -0.39 | 0.55 |
| actual | 57 | -0.37 | 0.54 |
| lead_ticket_best | 57 | -0.35 | 0.42 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| power_ticket | 60 | -0.01 | 0.56 |
| safe_110 | 13 | +0.06 | 0.52 |
| market | 41 | +0.07 | 0.83 |
| lead_ticket | 43 | +0.08 | 0.68 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| safe_cal | 14 | +0.27 | 0.70 |
| value_ticket | 27 | +0.40 | 0.38 |
| safe_maximin | 12 | +0.40 | 0.42 |
| safe_prop | 10 | +0.58 | 0.48 |
| safe_momentum | 11 | +0.82 | 0.33 |
| safe_nospread | 9 | +0.86 | 0.40 |
| safe_no_tennis | 11 | +0.99 | 0.34 |
| momentum_tilt | 34 | +1.04 | 0.43 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

510 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0329, average of all books 0.0332; paired absolute-error gain of the average over Pinnacle -0.0010 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 118 | -0.0018 | 0.0292 |
| betonlineag | 480 | -0.0014 | 0.0316 |
| pinnacle | 510 | +0.0025 | 0.0329 |
| betsson | 453 | +0.0020 | 0.0343 |
| nordicbet | 447 | +0.0021 | 0.0345 |
| coolbet | 357 | -0.0027 | 0.0351 |
| mybookieag | 247 | -0.0004 | 0.0352 |
| matchbook | 347 | -0.0026 | 0.0353 |
| winamax_de | 361 | +0.0006 | 0.0354 |
| betclic_fr | 297 | +0.0059 | 0.0355 |
| codere_it | 337 | -0.0021 | 0.0356 |
| gtbets | 358 | -0.0022 | 0.0359 |
| sport888 | 526 | -0.0006 | 0.0359 |
| onexbet | 523 | -0.0031 | 0.0370 |
| unibet_nl | 522 | -0.0036 | 0.0371 |
| williamhill | 443 | -0.0020 | 0.0372 |
| leovegas_se | 559 | +0.0002 | 0.0382 |
| unibet_se | 536 | -0.0020 | 0.0382 |
| marathonbet | 369 | -0.0005 | 0.0382 |
| winamax_fr | 339 | +0.0075 | 0.0384 |
| everygame | 167 | +0.0068 | 0.0384 |
| betfair_ex_eu | 454 | -0.0018 | 0.0386 |
| unibet_fr | 348 | +0.0110 | 0.0393 |
| tipico_de | 283 | +0.0150 | 0.0405 |
| pmu_fr | 338 | +0.0107 | 0.0428 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 1102 | 0.956 | ok |
| Football | 674 | 0.961 | ok |
| Handball | 41 | 0.959 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 14 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 14 | 2 | 2 | +2.6 | 1.6 | 2 | 2 | 2 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 16 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 16 | 13 | 12 | +6.7 | 1.4 | 12 | 11 | 11 |
| safe_cal | safe_no_tennis | 16 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_deep | safe_cal | 3 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_sure | safe_cal | 4 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 15 | 5 | 5 | -1.7 | 0.7 | 5 | 5 | 5 |
| momentum_tilt | max_chance | 18 | 8 | 8 | -0.1 | 1.2 | 8 | 2 | 3 |
| close_tilt | max_chance | 23 | 8 | 8 | -1.8 | 1.2 | 8 | 3 | 3 |
| league_tilt | max_chance | 23 | 4 | 4 | -3.0 | 1.5 | 4 | 2 | 1 |
| max_chance | actual | 29 | 22 | 19 | -53.5 | 2.3 | 20 | 9 | 14 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 23 | 8.9 | 65 | 8.2 | 37.6% |
