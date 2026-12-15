# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 16 strategies with 20+ scored bets beats the tax; best is late_power at -2.0% after tax on 21 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 67 settled tickets (win rate 36%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 33, 93% of runs end below the start and 77% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 43 | 1.1 | 1.39 | 72% | -4.8% |
| 1.60-2.24 | average | 43 | 1.1 | 1.71 | 58% | -7.0% |
| 2.00-2.80 | average | 43 | 1.9 | 2.12 | 46% | -10.0% |
| 2.50-3.50 | average | 43 | 2.1 | 2.59 | 38% | -11.9% |
| 1.30-1.82 | best | 43 | 1.1 | 1.44 | 73% | -0.9% |
| 1.60-2.24 | best | 43 | 1.6 | 1.78 | 59% | -1.8% |
| 2.00-2.80 | best | 43 | 2.3 | 2.22 | 48% | -2.7% |
| 2.50-3.50 | best | 43 | 2.5 | 2.78 | 39% | -3.2% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 421 different legs won 269 times against 259.4 expected; 350 different fully settled tickets won 196 against 177.6 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 70 | 19 | 22.1 |
| 45-70% | 197 | 117 | 113.9 |
| 70-100% | 154 | 133 | 123.4 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 43 | 2 | +0.19 | +0.20 | 0.14 | -0.01 |
| from 2026-12-01 | average | 2.80 | 15 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 43 | 7 | +0.32 | +0.30 | 0.14 | -0.11 |
| from 2026-12-01 | average | 2.65 | 15 | 3 | +0.19 | +0.15 | 0.08 | -0.13 |
| all days | best | 2.80 | 43 | 16 | +2.04 | +2.05 | 0.49 | -0.02 |
| from 2026-12-01 | best | 2.80 | 15 | 4 | +0.91 | +0.91 | 0.44 | -0.05 |
| all days | best | 2.65 | 43 | 22 | +2.56 | +2.58 | 0.54 | -0.16 |
| from 2026-12-01 | best | 2.65 | 15 | 6 | +1.33 | +1.33 | 0.58 | -0.19 |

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
| totals | 567 | 53.4% | 52.1% | -10.3% | 3.5 |
| totals Over | 305 | 54.1% | 52.4% | -10.1% | 4.8 |
| totals Under | 262 | 52.7% | 51.7% | -10.7% | 5.3 |

## Favourite-longshot check: results by market-chance band

Settled picks at the average price, flat stake, after the tax. A calibration slope above 1 means favourites win more often than priced and longshots less often (now 1.32).

| Market chance | Picks | Won | Priced | Return after tax | se |
|---|---|---|---|---|---|
| 45-55% | 890 | 50.9% | 50.3% | -11.4% | 2.9 |
| 55-65% | 196 | 60.7% | 58.8% | -8.8% | 5.3 |
| 65-75% | 126 | 80.2% | 71.1% | +0.4% | 4.5 |
| 75-100% | 77 | 84.4% | 77.0% | +0.3% | 4.9 |

## Who leads? Win rate and return after tax by shadow strategy

Settled shadow legs, flat stake at the recorded odds, after the tax. Sorted by the lower bound of the 95% win-rate interval, so a small lucky sample does not top the table. Return leader: prev_rule (+33.0%, 26 legs); a return of 0 would be break-even.

| Strategy | Legs | Won | Win rate | 95% lower | Return after tax | se | Days | Days all legs won |
|---|---|---|---|---|---|---|---|---|
| banker_double | 54 | 49 | 91% | 80% | -0.7% | 4.4 | 27 | 81% |
| fav_wide | 94 | 82 | 87% | 79% | +2.0% | 4.1 | 21 | 67% |
| fav_flat | 98 | 84 | 86% | 77% | -2.5% | 4.1 | 25 | 64% |
| banker | 27 | 24 | 89% | 72% | -3.3% | 6.8 | 27 | 89% |
| late_power | 21 | 19 | 90% | 71% | +14.2% | 9.1 | 12 | 83% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| late_wide | 64 | 51 | 80% | 68% | -7.2% | 6.0 | 21 | 48% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket_best | 84 | 62 | 74% | 64% | +4.4% | 7.0 | 33 | 48% |
| h2h_ticket | 71 | 53 | 75% | 63% | +8.8% | 7.9 | 33 | 55% |
| floor_ticket | 41 | 32 | 78% | 63% | -3.8% | 8.2 | 21 | 57% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| power_value | 29 | 23 | 79% | 62% | -1.9% | 10.7 | 19 | 79% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| tax_market | 80 | 56 | 70% | 59% | +4.1% | 8.0 | 38 | 50% |
| power_ticket | 99 | 68 | 69% | 59% | -5.7% | 6.6 | 41 | 39% |
| market | 91 | 61 | 67% | 57% | -2.6% | 7.3 | 42 | 43% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| lead_ticket_best | 47 | 33 | 70% | 56% | -4.4% | 9.3 | 18 | 39% |
| actual_best | 91 | 60 | 66% | 56% | -6.3% | 7.4 | 41 | 39% |
| late_floor | 35 | 25 | 71% | 55% | -4.8% | 10.4 | 19 | 63% |
| actual | 94 | 61 | 65% | 55% | -10.1% | 7.1 | 42 | 38% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| lead_ticket | 38 | 25 | 66% | 50% | -6.0% | 11.4 | 18 | 33% |
| max_chance | 28 | 19 | 68% | 49% | -5.9% | 12.7 | 13 | 46% |
| league_tilt | 15 | 11 | 73% | 48% | +2.9% | 16.9 | 7 | 57% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.9% | 10.2 | 30 | 7% |
| close_tilt | 14 | 7 | 50% | 27% | -29.5% | 19.8 | 7 | 29% |
| momentum_tilt | 12 | 6 | 50% | 25% | -28.8% | 21.9 | 6 | 33% |
| value_ticket | 34 | 13 | 38% | 24% | -2.4% | 22.1 | 32 | 38% |

## Does the AI add anything to the sharp chance?

1291 settled picks. Brier score (lower is better) of the sharp chance shifted toward the AI's chance by weight w:

| w | Brier |
|---|---|
| 0.00 | 0.23282 |
| 0.10 | 0.23298 |
| 0.20 | 0.23316 |
| 0.35 | 0.23346 |
| 0.50 | 0.23381 |
| 1.00 | 0.23529 |

Live weight 0.20 vs 0: Brier gain -3.4 +- 1.7 (x0.0001; positive means the AI helps). Correlation of (AI chance - sharp chance) with (outcome - sharp chance): -0.042 +- 0.028. No measurable benefit from the AI shift yet.

Won minus sharp chance by verdict (picks, mean): AGREE +2.6 points (333), AVOID -0.0 points (323), RISKY +2.8 points (635)

## Does a ticket's joint chance predict its win rate? (no-bet gate test)

Settled shadow tickets of every ticket strategy pooled (one ticket = one strategy on one day); joint chance = product of the legs' sharp chances. A win rate that follows the joint chance means a gate on a high joint chance buys a higher hit rate for fewer bets.

| Joint chance | Tickets | Won | Mean joint chance | Mean legs |
|---|---|---|---|---|
| 0-30% | 41 | 32% | 27% | 2.6 |
| 30-45% | 450 | 48% | 36% | 2.2 |
| 45-60% | 25 | 52% | 53% | 2.0 |
| 60-75% | 21 | 57% | 64% | 1.8 |
| 75-100% | 54 | 80% | 83% | 1.5 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 331 | +0.86 | 0.24 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 170 so far) | 170 | +0.90 | 0.40 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.52 +- 0.28 (92); lead books below Pinnacle -0.52 +- 0.23 (239).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 9 | -2.45 | 1.68 |
| tax_market | 31 | -1.31 | 1.05 |
| banker | 16 | -1.27 | 0.64 |
| league_tilt | 12 | -1.04 | 2.26 |
| banker_double | 34 | -1.01 | 0.35 |
| h2h_ticket_best | 34 | -0.97 | 0.73 |
| floor_ticket | 27 | -0.96 | 0.50 |
| fav_wide | 45 | -0.79 | 0.28 |
| actual | 46 | -0.69 | 0.66 |
| actual_best | 46 | -0.69 | 0.66 |
| fav_flat | 46 | -0.69 | 0.28 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| edge_first | 12 | -0.60 | 0.86 |
| power_ticket | 35 | -0.60 | 0.84 |
| close_tilt | 12 | -0.59 | 1.76 |
| max_chance | 16 | -0.57 | 1.63 |
| prev_rule | 9 | -0.50 | 1.21 |
| lead_ticket_best | 28 | -0.37 | 0.73 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| market | 26 | +0.14 | 1.21 |
| likely_ticket | 20 | +0.16 | 0.81 |
| h2h_ticket | 35 | +0.23 | 0.74 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 19 | +0.63 | 0.35 |
| lead_ticket | 21 | +0.67 | 0.84 |
| momentum_tilt | 10 | +1.78 | 0.87 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

352 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0338, average of all books 0.0344; paired absolute-error gain of the average over Pinnacle -0.0015 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 98 | -0.0033 | 0.0285 |
| betonlineag | 321 | -0.0000 | 0.0310 |
| pinnacle | 352 | +0.0029 | 0.0338 |
| betsson | 324 | +0.0023 | 0.0342 |
| betclic_fr | 214 | +0.0075 | 0.0343 |
| nordicbet | 321 | +0.0024 | 0.0344 |
| winamax_de | 263 | +0.0015 | 0.0345 |
| codere_it | 245 | -0.0019 | 0.0346 |
| coolbet | 247 | -0.0024 | 0.0349 |
| everygame | 118 | +0.0080 | 0.0355 |
| matchbook | 243 | -0.0018 | 0.0358 |
| mybookieag | 148 | -0.0002 | 0.0358 |
| gtbets | 235 | -0.0014 | 0.0364 |
| sport888 | 354 | -0.0002 | 0.0371 |
| onexbet | 366 | -0.0021 | 0.0374 |
| unibet_nl | 349 | -0.0040 | 0.0378 |
| betfair_ex_eu | 316 | -0.0017 | 0.0379 |
| williamhill | 310 | -0.0010 | 0.0380 |
| winamax_fr | 242 | +0.0087 | 0.0383 |
| unibet_se | 371 | -0.0028 | 0.0389 |
| marathonbet | 264 | -0.0003 | 0.0390 |
| leovegas_se | 382 | -0.0003 | 0.0392 |
| tipico_de | 201 | +0.0146 | 0.0400 |
| unibet_fr | 237 | +0.0137 | 0.0406 |
| pmu_fr | 238 | +0.0094 | 0.0426 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 818 | 0.956 | ok |
| Football | 520 | 0.962 | ok |
| Handball | 27 | 0.957 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_power | 6 | 2 | 1 | -9.0 | - | 1 | 0 | 1 |
| safe_momentum | safe_cal | 5 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 1 | 1 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_no_tennis | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| momentum_tilt | max_chance | 7 | 3 | 3 | +0.2 | 2.9 | 3 | 1 | 2 |
| close_tilt | max_chance | 8 | 3 | 3 | -1.0 | 2.1 | 3 | 1 | 2 |
| league_tilt | max_chance | 8 | 1 | 1 | -4.8 | - | 1 | 1 | 0 |
| max_chance | actual | 14 | 7 | 4 | -47.5 | 2.3 | 6 | 4 | 3 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 7 | 11.0 | 72 | 8.1 | 37.6% |
