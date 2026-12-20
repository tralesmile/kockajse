# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 20 strategies with 20+ scored bets beats the tax; best is late_power at -1.8% after tax on 22 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 72 settled tickets (win rate 40%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 35, 92% of runs end below the start and 73% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 48 | 1.1 | 1.38 | 72% | -4.4% |
| 1.60-2.24 | average | 48 | 1.2 | 1.71 | 58% | -6.7% |
| 2.00-2.80 | average | 48 | 1.9 | 2.13 | 46% | -9.6% |
| 2.50-3.50 | average | 48 | 2.1 | 2.61 | 37% | -11.5% |
| 1.30-1.82 | best | 48 | 1.1 | 1.44 | 73% | -0.6% |
| 1.60-2.24 | best | 48 | 1.6 | 1.79 | 59% | -1.5% |
| 2.00-2.80 | best | 48 | 2.3 | 2.26 | 47% | -2.3% |
| 2.50-3.50 | best | 48 | 2.6 | 2.78 | 39% | -2.7% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 499 different legs won 327 times against 315.1 expected; 424 different fully settled tickets won 244 against 221.2 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 74 | 22 | 23.4 |
| 45-70% | 228 | 134 | 132.6 |
| 70-100% | 197 | 171 | 159.1 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 48 | 4 | +0.43 | +0.44 | 0.22 | -0.00 |
| from 2026-12-01 | average | 2.80 | 20 | 2 | +0.62 | +0.62 | 0.45 | +0.02 |
| all days | average | 2.65 | 48 | 9 | +0.55 | +0.52 | 0.22 | -0.09 |
| from 2026-12-01 | average | 2.65 | 20 | 5 | +0.76 | +0.73 | 0.45 | -0.08 |
| all days | best | 2.80 | 48 | 17 | +1.91 | +1.93 | 0.45 | +0.01 |
| from 2026-12-01 | best | 2.80 | 20 | 5 | +0.87 | +0.91 | 0.39 | +0.02 |
| all days | best | 2.65 | 48 | 26 | +2.53 | +2.51 | 0.50 | -0.31 |
| from 2026-12-01 | best | 2.65 | 20 | 10 | +1.56 | +1.49 | 0.53 | -0.55 |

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
| banker_double | 64 | 59 | 92% | 83% | +0.7% | 3.7 | 32 | 84% |
| fav_wide | 118 | 105 | 89% | 82% | +3.5% | 3.5 | 26 | 69% |
| fav_flat | 120 | 105 | 88% | 80% | -0.7% | 3.5 | 30 | 67% |
| banker | 32 | 29 | 91% | 76% | -1.6% | 5.7 | 32 | 91% |
| late_wide | 82 | 69 | 84% | 75% | -3.1% | 4.8 | 26 | 58% |
| late_power | 22 | 20 | 91% | 72% | +14.2% | 8.6 | 13 | 85% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| h2h_ticket_best | 99 | 75 | 76% | 66% | +6.3% | 6.3 | 38 | 50% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| power_value | 33 | 27 | 82% | 66% | -0.2% | 9.4 | 22 | 82% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| floor_ticket | 51 | 40 | 78% | 65% | -3.6% | 7.3 | 26 | 58% |
| h2h_ticket | 82 | 61 | 74% | 64% | +9.4% | 7.4 | 38 | 53% |
| lead_ticket_best | 62 | 46 | 74% | 62% | +0.6% | 7.7 | 23 | 43% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| power_ticket | 113 | 79 | 70% | 61% | -4.2% | 6.1 | 46 | 41% |
| tax_market | 89 | 62 | 70% | 59% | +3.4% | 7.5 | 42 | 48% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| actual_best | 96 | 65 | 68% | 58% | -5.6% | 7.0 | 46 | 46% |
| actual | 99 | 66 | 67% | 57% | -9.3% | 6.7 | 47 | 45% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| market | 102 | 66 | 65% | 55% | -6.1% | 7.0 | 47 | 40% |
| late_floor | 45 | 31 | 69% | 54% | -9.0% | 9.3 | 24 | 58% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| league_tilt | 28 | 20 | 71% | 53% | +1.4% | 12.8 | 12 | 42% |
| max_chance | 40 | 27 | 68% | 52% | -5.0% | 10.9 | 18 | 39% |
| safe_cal | 10 | 8 | 80% | 49% | -14.7% | 14.2 | 10 | 80% |
| lead_ticket | 48 | 30 | 62% | 48% | -10.3% | 10.3 | 23 | 26% |
| close_tilt | 27 | 17 | 63% | 44% | -10.2% | 13.9 | 12 | 33% |
| momentum_tilt | 23 | 14 | 61% | 41% | -11.9% | 15.5 | 10 | 30% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 37 | 15 | 41% | 26% | +4.0% | 21.4 | 35 | 40% |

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
| 30-45% | 497 | 46% | 36% | 2.3 |
| 45-60% | 29 | 52% | 53% | 2.0 |
| 60-75% | 27 | 56% | 64% | 1.9 |
| 75-100% | 96 | 89% | 86% | 1.3 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 394 | +0.93 | 0.22 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 233 so far) | 233 | +0.99 | 0.30 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.58 +- 0.27 (103); lead books below Pinnacle -0.51 +- 0.21 (291).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| league_tilt | 23 | -1.32 | 1.45 |
| max_chance | 26 | -1.17 | 1.24 |
| tax_market | 37 | -1.01 | 0.90 |
| close_tilt | 24 | -0.96 | 1.21 |
| banker | 20 | -0.95 | 0.54 |
| fav_wide | 68 | -0.76 | 0.25 |
| h2h_ticket_best | 47 | -0.75 | 0.56 |
| floor_ticket | 37 | -0.73 | 0.46 |
| banker_double | 43 | -0.73 | 0.30 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| fav_flat | 67 | -0.68 | 0.25 |
| actual | 50 | -0.61 | 0.61 |
| actual_best | 50 | -0.61 | 0.61 |
| edge_first | 12 | -0.60 | 0.86 |
| prev_rule | 9 | -0.50 | 1.21 |
| h2h_ticket | 44 | -0.40 | 0.74 |
| lead_ticket_best | 41 | -0.35 | 0.53 |
| power_ticket | 46 | -0.23 | 0.70 |
| veto_ticket | 14 | -0.11 | 0.91 |
| market | 33 | -0.03 | 1.01 |
| value_single | 55 | -0.03 | 0.31 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| lead_ticket | 29 | +0.38 | 0.95 |
| value_ticket | 22 | +0.44 | 0.45 |
| momentum_tilt | 20 | +1.04 | 0.58 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

416 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0345, average of all books 0.0347; paired absolute-error gain of the average over Pinnacle -0.0011 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 100 | -0.0033 | 0.0283 |
| betonlineag | 382 | -0.0009 | 0.0324 |
| pinnacle | 416 | +0.0029 | 0.0345 |
| betsson | 374 | +0.0020 | 0.0354 |
| nordicbet | 370 | +0.0021 | 0.0356 |
| betclic_fr | 246 | +0.0072 | 0.0363 |
| coolbet | 288 | -0.0027 | 0.0363 |
| winamax_de | 298 | +0.0018 | 0.0364 |
| codere_it | 276 | -0.0014 | 0.0366 |
| mybookieag | 184 | +0.0002 | 0.0369 |
| matchbook | 280 | -0.0022 | 0.0370 |
| sport888 | 424 | -0.0008 | 0.0375 |
| gtbets | 277 | -0.0018 | 0.0378 |
| onexbet | 432 | -0.0031 | 0.0382 |
| unibet_nl | 418 | -0.0045 | 0.0382 |
| betfair_ex_eu | 374 | -0.0020 | 0.0387 |
| williamhill | 366 | -0.0016 | 0.0387 |
| everygame | 130 | +0.0087 | 0.0390 |
| unibet_se | 431 | -0.0029 | 0.0392 |
| leovegas_se | 452 | -0.0008 | 0.0394 |
| winamax_fr | 276 | +0.0092 | 0.0399 |
| marathonbet | 301 | -0.0006 | 0.0399 |
| unibet_fr | 281 | +0.0132 | 0.0414 |
| tipico_de | 226 | +0.0155 | 0.0417 |
| pmu_fr | 273 | +0.0104 | 0.0441 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 932 | 0.956 | ok |
| Football | 601 | 0.961 | ok |
| Handball | 34 | 0.960 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 4 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 4 | 1 | 1 | +4.2 | - | 1 | 1 | 1 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 9 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 6 | 6 | 5 | +3.6 | 0.8 | 5 | 5 | 5 |
| safe_cal | safe_no_tennis | 6 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 5 | 2 | 1 | -2.2 | - | 1 | 1 | 1 |
| momentum_tilt | max_chance | 11 | 5 | 5 | -0.6 | 1.7 | 5 | 1 | 2 |
| close_tilt | max_chance | 13 | 7 | 7 | -1.3 | 1.3 | 7 | 3 | 3 |
| league_tilt | max_chance | 13 | 3 | 2 | -4.2 | 0.6 | 2 | 1 | 0 |
| max_chance | actual | 19 | 12 | 9 | -54.7 | 3.9 | 11 | 5 | 8 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 12 | 11.3 | 80 | 10.2 | 38.5% |
