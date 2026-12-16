# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 18 strategies with 20+ scored bets beats the tax; best is late_power at -2.0% after tax on 21 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 68 settled tickets (win rate 37%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 33, 92% of runs end below the start and 76% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 44 | 1.1 | 1.39 | 72% | -4.8% |
| 1.60-2.24 | average | 44 | 1.2 | 1.70 | 58% | -7.0% |
| 2.00-2.80 | average | 44 | 1.9 | 2.12 | 46% | -10.0% |
| 2.50-3.50 | average | 44 | 2.1 | 2.59 | 38% | -11.8% |
| 1.30-1.82 | best | 44 | 1.1 | 1.44 | 72% | -0.9% |
| 1.60-2.24 | best | 44 | 1.6 | 1.79 | 59% | -1.9% |
| 2.00-2.80 | best | 44 | 2.3 | 2.24 | 48% | -2.7% |
| 2.50-3.50 | best | 44 | 2.5 | 2.78 | 39% | -3.2% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 434 different legs won 280 times against 268.6 expected; 365 different fully settled tickets won 209 against 185.8 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 70 | 20 | 22.1 |
| 45-70% | 202 | 121 | 116.7 |
| 70-100% | 162 | 139 | 129.8 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 44 | 2 | +0.19 | +0.19 | 0.14 | -0.01 |
| from 2026-12-01 | average | 2.80 | 16 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 44 | 7 | +0.32 | +0.29 | 0.14 | -0.10 |
| from 2026-12-01 | average | 2.65 | 16 | 3 | +0.17 | +0.14 | 0.08 | -0.12 |
| all days | best | 2.80 | 44 | 16 | +1.99 | +2.01 | 0.48 | -0.02 |
| from 2026-12-01 | best | 2.80 | 16 | 4 | +0.85 | +0.85 | 0.41 | -0.05 |
| all days | best | 2.65 | 44 | 23 | +2.53 | +2.52 | 0.53 | -0.22 |
| from 2026-12-01 | best | 2.65 | 16 | 7 | +1.32 | +1.26 | 0.55 | -0.35 |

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
| banker_double | 56 | 51 | 91% | 81% | -0.4% | 4.2 | 28 | 82% |
| fav_wide | 100 | 88 | 88% | 80% | +2.6% | 3.9 | 22 | 68% |
| fav_flat | 103 | 89 | 86% | 78% | -1.9% | 3.9 | 26 | 65% |
| banker | 28 | 25 | 89% | 73% | -2.9% | 6.5 | 28 | 89% |
| late_power | 21 | 19 | 90% | 71% | +14.2% | 9.1 | 12 | 83% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| late_wide | 68 | 55 | 81% | 70% | -6.2% | 5.7 | 23 | 52% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 74 | 56 | 76% | 65% | +11.1% | 7.7 | 34 | 56% |
| h2h_ticket_best | 87 | 65 | 75% | 65% | +5.5% | 6.8 | 34 | 50% |
| floor_ticket | 43 | 33 | 77% | 62% | -5.7% | 8.1 | 22 | 55% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| power_value | 29 | 23 | 79% | 62% | -1.9% | 10.7 | 19 | 79% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| power_ticket | 103 | 72 | 70% | 60% | -4.0% | 6.4 | 42 | 40% |
| tax_market | 81 | 57 | 70% | 60% | +4.4% | 7.9 | 38 | 50% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| lead_ticket_best | 50 | 36 | 72% | 58% | -2.0% | 8.9 | 19 | 42% |
| market | 93 | 63 | 68% | 58% | -1.5% | 7.2 | 43 | 44% |
| league_tilt | 19 | 15 | 79% | 57% | +11.5% | 14.1 | 8 | 62% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual_best | 92 | 61 | 66% | 56% | -6.1% | 7.3 | 42 | 40% |
| actual | 95 | 62 | 65% | 55% | -9.9% | 7.0 | 43 | 40% |
| max_chance | 32 | 23 | 72% | 55% | +0.3% | 11.6 | 14 | 50% |
| late_floor | 37 | 26 | 70% | 54% | -6.6% | 10.2 | 20 | 60% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| lead_ticket | 40 | 26 | 65% | 50% | -7.0% | 11.1 | 19 | 32% |
| momentum_tilt | 16 | 10 | 62% | 39% | -10.6% | 18.4 | 7 | 43% |
| close_tilt | 18 | 10 | 56% | 34% | -17.9% | 18.3 | 8 | 25% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 34 | 13 | 38% | 24% | -2.4% | 22.1 | 32 | 38% |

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
| 30-45% | 454 | 48% | 36% | 2.2 |
| 45-60% | 25 | 52% | 53% | 2.0 |
| 60-75% | 23 | 52% | 64% | 1.8 |
| 75-100% | 62 | 82% | 84% | 1.4 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 343 | +0.88 | 0.24 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 182 so far) | 182 | +0.94 | 0.37 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.61 +- 0.28 (95); lead books below Pinnacle -0.49 +- 0.22 (248).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 9 | -2.45 | 1.68 |
| banker | 17 | -1.15 | 0.61 |
| tax_market | 32 | -1.13 | 1.03 |
| banker_double | 36 | -0.90 | 0.33 |
| league_tilt | 16 | -0.86 | 1.72 |
| h2h_ticket_best | 37 | -0.86 | 0.69 |
| floor_ticket | 29 | -0.85 | 0.51 |
| fav_wide | 51 | -0.84 | 0.27 |
| close_tilt | 16 | -0.70 | 1.33 |
| fav_flat | 51 | -0.70 | 0.27 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| actual | 47 | -0.66 | 0.65 |
| actual_best | 47 | -0.66 | 0.65 |
| edge_first | 12 | -0.60 | 0.86 |
| max_chance | 20 | -0.52 | 1.33 |
| power_ticket | 38 | -0.52 | 0.78 |
| prev_rule | 9 | -0.50 | 1.21 |
| lead_ticket_best | 31 | -0.30 | 0.68 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| h2h_ticket | 38 | +0.07 | 0.69 |
| likely_ticket | 20 | +0.16 | 0.81 |
| market | 27 | +0.18 | 1.16 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 19 | +0.63 | 0.35 |
| lead_ticket | 23 | +0.88 | 0.79 |
| momentum_tilt | 14 | +1.18 | 0.78 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

364 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0336, average of all books 0.0342; paired absolute-error gain of the average over Pinnacle -0.0014 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 98 | -0.0033 | 0.0285 |
| betonlineag | 331 | -0.0003 | 0.0308 |
| pinnacle | 364 | +0.0025 | 0.0336 |
| betsson | 332 | +0.0022 | 0.0342 |
| betclic_fr | 215 | +0.0074 | 0.0343 |
| nordicbet | 329 | +0.0023 | 0.0343 |
| winamax_de | 269 | +0.0013 | 0.0346 |
| codere_it | 250 | -0.0022 | 0.0346 |
| coolbet | 251 | -0.0024 | 0.0348 |
| mybookieag | 157 | -0.0010 | 0.0354 |
| everygame | 118 | +0.0080 | 0.0355 |
| matchbook | 247 | -0.0018 | 0.0356 |
| gtbets | 242 | -0.0016 | 0.0361 |
| sport888 | 366 | -0.0006 | 0.0369 |
| onexbet | 378 | -0.0027 | 0.0374 |
| unibet_nl | 361 | -0.0044 | 0.0378 |
| williamhill | 320 | -0.0013 | 0.0378 |
| betfair_ex_eu | 324 | -0.0019 | 0.0378 |
| winamax_fr | 247 | +0.0086 | 0.0383 |
| unibet_se | 383 | -0.0031 | 0.0388 |
| marathonbet | 268 | -0.0004 | 0.0389 |
| leovegas_se | 394 | -0.0007 | 0.0391 |
| tipico_de | 204 | +0.0147 | 0.0400 |
| unibet_fr | 241 | +0.0134 | 0.0404 |
| pmu_fr | 243 | +0.0093 | 0.0427 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 844 | 0.956 | ok |
| Football | 533 | 0.962 | ok |
| Handball | 27 | 0.957 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 5 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 2 | 2 | 1 | +5.5 | - | 1 | 1 | 1 |
| safe_cal | safe_no_tennis | 2 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 1 | 1 | 0 | - | - | 0 | 0 | 0 |
| momentum_tilt | max_chance | 7 | 3 | 3 | +0.2 | 2.9 | 3 | 1 | 2 |
| close_tilt | max_chance | 9 | 4 | 4 | -1.9 | 1.8 | 4 | 1 | 3 |
| league_tilt | max_chance | 9 | 1 | 1 | -4.8 | - | 1 | 1 | 0 |
| max_chance | actual | 15 | 8 | 5 | -52.9 | 5.6 | 7 | 5 | 4 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 8 | 11.1 | 74 | 8.0 | 37.7% |
