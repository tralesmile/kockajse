# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 26 strategies with 20+ scored bets beats the tax; best is late_power at -1.7% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 77 settled tickets (win rate 43%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 36, 92% of runs end below the start and 72% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 53 | 1.1 | 1.38 | 72% | -4.7% |
| 1.60-2.24 | average | 53 | 1.2 | 1.71 | 58% | -6.8% |
| 2.00-2.80 | average | 53 | 1.9 | 2.12 | 46% | -9.8% |
| 2.50-3.50 | average | 53 | 2.1 | 2.61 | 37% | -11.7% |
| 1.30-1.82 | best | 53 | 1.1 | 1.44 | 73% | -0.8% |
| 1.60-2.24 | best | 53 | 1.6 | 1.79 | 59% | -1.8% |
| 2.00-2.80 | best | 53 | 2.3 | 2.25 | 47% | -2.7% |
| 2.50-3.50 | best | 53 | 2.5 | 2.77 | 39% | -3.2% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 561 different legs won 376 times against 358.2 expected; 481 different fully settled tickets won 282 against 255.8 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 76 | 23 | 24.2 |
| 45-70% | 259 | 154 | 151.0 |
| 70-100% | 226 | 199 | 183.0 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 53 | 5 | +0.40 | +0.41 | 0.20 | +0.02 |
| from 2026-12-01 | average | 2.80 | 25 | 3 | +0.51 | +0.53 | 0.36 | +0.05 |
| all days | average | 2.65 | 53 | 11 | +0.57 | +0.57 | 0.21 | -0.09 |
| from 2026-12-01 | average | 2.65 | 25 | 7 | +0.77 | +0.79 | 0.38 | -0.09 |
| all days | best | 2.80 | 53 | 18 | +1.75 | +1.79 | 0.41 | +0.01 |
| from 2026-12-01 | best | 2.80 | 25 | 6 | +0.75 | +0.81 | 0.32 | +0.02 |
| all days | best | 2.65 | 53 | 27 | +2.37 | +2.38 | 0.46 | -0.27 |
| from 2026-12-01 | best | 2.65 | 25 | 11 | +1.41 | +1.40 | 0.47 | -0.41 |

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
| banker_double | 72 | 67 | 93% | 85% | +1.6% | 3.3 | 36 | 86% |
| fav_wide | 135 | 121 | 90% | 83% | +3.7% | 3.1 | 30 | 70% |
| fav_flat | 136 | 121 | 89% | 83% | +0.8% | 3.1 | 34 | 71% |
| late_wide | 100 | 84 | 84% | 76% | -3.7% | 4.3 | 30 | 57% |
| banker | 37 | 33 | 89% | 75% | -3.0% | 5.7 | 37 | 89% |
| late_power | 23 | 21 | 91% | 73% | +13.9% | 8.3 | 14 | 86% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| h2h_ticket_best | 111 | 86 | 77% | 69% | +8.4% | 5.8 | 42 | 52% |
| power_value | 36 | 30 | 83% | 68% | +2.8% | 8.9 | 24 | 83% |
| floor_ticket | 60 | 47 | 78% | 66% | -3.0% | 6.8 | 31 | 58% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 93 | 69 | 74% | 64% | +8.6% | 7.0 | 42 | 52% |
| safe_momentum | 11 | 10 | 91% | 62% | -3.3% | 9.7 | 11 | 91% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| power_ticket | 124 | 87 | 70% | 62% | -3.7% | 5.8 | 50 | 42% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| lead_ticket_best | 74 | 53 | 72% | 60% | -3.2% | 7.2 | 27 | 37% |
| tax_market | 100 | 70 | 70% | 60% | +4.3% | 7.1 | 47 | 47% |
| safe_110 | 10 | 9 | 90% | 60% | -1.6% | 11.0 | 10 | 90% |
| safe_no_tennis | 10 | 9 | 90% | 60% | -5.4% | 10.5 | 10 | 90% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| actual_best | 100 | 68 | 68% | 58% | -6.2% | 6.8 | 50 | 48% |
| actual | 104 | 70 | 67% | 58% | -9.7% | 6.5 | 52 | 48% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| safe_cal | 15 | 12 | 80% | 55% | -15.2% | 11.3 | 15 | 80% |
| market | 111 | 71 | 64% | 55% | -6.6% | 6.8 | 51 | 39% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| lead_ticket | 59 | 39 | 66% | 53% | -5.4% | 9.1 | 27 | 30% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| league_tilt | 38 | 26 | 68% | 53% | -3.1% | 11.2 | 16 | 44% |
| max_chance | 50 | 33 | 66% | 52% | -7.1% | 9.8 | 22 | 41% |
| late_floor | 51 | 33 | 65% | 51% | -14.4% | 9.0 | 27 | 52% |
| close_tilt | 37 | 23 | 62% | 46% | -11.6% | 11.8 | 16 | 38% |
| momentum_tilt | 29 | 18 | 62% | 44% | -11.5% | 13.4 | 12 | 33% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 41 | 17 | 41% | 28% | +4.4% | 20.1 | 38 | 39% |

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
| 30-45% | 535 | 45% | 36% | 2.3 |
| 45-60% | 37 | 51% | 52% | 2.2 |
| 60-75% | 38 | 45% | 65% | 1.7 |
| 75-100% | 131 | 92% | 87% | 1.3 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 432 | +0.85 | 0.18 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 271 so far) | 271 | +0.87 | 0.23 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.50 +- 0.24 (115); lead books below Pinnacle -0.55 +- 0.20 (317).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| tax_market | 41 | -1.20 | 0.83 |
| h2h_ticket_best | 56 | -0.90 | 0.50 |
| banker | 24 | -0.85 | 0.47 |
| max_chance | 32 | -0.76 | 1.05 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| banker_double | 48 | -0.66 | 0.28 |
| edge_first | 12 | -0.60 | 0.86 |
| floor_ticket | 43 | -0.60 | 0.40 |
| league_tilt | 30 | -0.60 | 1.15 |
| fav_wide | 81 | -0.59 | 0.22 |
| close_tilt | 30 | -0.57 | 1.01 |
| h2h_ticket | 49 | -0.56 | 0.69 |
| actual_best | 52 | -0.56 | 0.59 |
| actual | 53 | -0.53 | 0.58 |
| fav_flat | 80 | -0.53 | 0.22 |
| prev_rule | 9 | -0.50 | 1.21 |
| safe_cal | 10 | -0.33 | 0.90 |
| lead_ticket_best | 47 | -0.29 | 0.48 |
| safe_maximin | 8 | -0.28 | 0.42 |
| power_ticket | 51 | -0.19 | 0.64 |
| veto_ticket | 14 | -0.11 | 0.91 |
| safe_110 | 10 | -0.09 | 0.65 |
| value_single | 55 | -0.03 | 0.31 |
| market | 37 | +0.06 | 0.91 |
| likely_ticket | 20 | +0.16 | 0.81 |
| lead_ticket | 33 | +0.21 | 0.86 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 24 | +0.38 | 0.42 |
| momentum_tilt | 23 | +0.93 | 0.57 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

458 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0337, average of all books 0.0338; paired absolute-error gain of the average over Pinnacle -0.0010 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 107 | -0.0021 | 0.0294 |
| betonlineag | 426 | -0.0010 | 0.0320 |
| pinnacle | 458 | +0.0030 | 0.0337 |
| betsson | 406 | +0.0021 | 0.0349 |
| nordicbet | 400 | +0.0022 | 0.0352 |
| mybookieag | 217 | +0.0004 | 0.0359 |
| coolbet | 313 | -0.0027 | 0.0359 |
| winamax_de | 324 | +0.0010 | 0.0361 |
| betclic_fr | 266 | +0.0064 | 0.0361 |
| codere_it | 298 | -0.0016 | 0.0363 |
| matchbook | 303 | -0.0024 | 0.0365 |
| sport888 | 470 | -0.0001 | 0.0368 |
| gtbets | 316 | -0.0013 | 0.0369 |
| unibet_nl | 466 | -0.0038 | 0.0377 |
| onexbet | 475 | -0.0028 | 0.0378 |
| williamhill | 396 | -0.0016 | 0.0381 |
| unibet_se | 480 | -0.0022 | 0.0388 |
| leovegas_se | 503 | +0.0001 | 0.0389 |
| winamax_fr | 302 | +0.0083 | 0.0393 |
| everygame | 144 | +0.0081 | 0.0394 |
| marathonbet | 325 | -0.0007 | 0.0395 |
| betfair_ex_eu | 408 | -0.0015 | 0.0398 |
| unibet_fr | 309 | +0.0121 | 0.0405 |
| tipico_de | 245 | +0.0150 | 0.0413 |
| pmu_fr | 299 | +0.0102 | 0.0435 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 1007 | 0.956 | ok |
| Football | 633 | 0.961 | ok |
| Handball | 41 | 0.959 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 9 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 9 | 1 | 1 | +4.2 | - | 1 | 1 | 1 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 12 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 11 | 9 | 9 | +4.9 | 1.2 | 9 | 9 | 9 |
| safe_cal | safe_no_tennis | 11 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_deep | safe_cal | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 10 | 5 | 5 | -1.7 | 0.7 | 5 | 5 | 5 |
| momentum_tilt | max_chance | 14 | 6 | 5 | -0.6 | 1.7 | 5 | 1 | 2 |
| close_tilt | max_chance | 18 | 7 | 7 | -1.3 | 1.3 | 7 | 3 | 3 |
| league_tilt | max_chance | 18 | 3 | 3 | -2.3 | 1.9 | 3 | 2 | 1 |
| max_chance | actual | 24 | 17 | 14 | -53.5 | 3.0 | 15 | 7 | 11 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 18 | 9.6 | 68 | 8.6 | 38.2% |
