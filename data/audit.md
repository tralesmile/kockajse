# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -2.0% after tax on 39 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 60 settled tickets (win rate 35%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 90% of runs end below the start and 73% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 36 | 1.1 | 1.38 | 72% | -4.4% |
| 1.60-2.24 | average | 36 | 1.2 | 1.71 | 59% | -6.6% |
| 2.00-2.80 | average | 36 | 1.9 | 2.12 | 46% | -9.7% |
| 2.50-3.50 | average | 36 | 2.1 | 2.59 | 38% | -11.6% |
| 1.30-1.82 | best | 36 | 1.1 | 1.45 | 73% | -0.6% |
| 1.60-2.24 | best | 36 | 1.6 | 1.78 | 59% | -1.4% |
| 2.00-2.80 | best | 36 | 2.3 | 2.22 | 48% | -2.3% |
| 2.50-3.50 | best | 36 | 2.5 | 2.81 | 39% | -2.8% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 324 different legs won 206 times against 196.2 expected; 265 different fully settled tickets won 150 against 131.5 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 63 | 16 | 19.7 |
| 45-70% | 143 | 89 | 81.8 |
| 70-100% | 118 | 101 | 94.7 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 36 | 2 | +0.23 | +0.24 | 0.17 | -0.01 |
| from 2026-12-01 | average | 2.80 | 8 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 36 | 6 | +0.36 | +0.33 | 0.17 | -0.12 |
| from 2026-12-01 | average | 2.65 | 8 | 2 | +0.24 | +0.18 | 0.12 | -0.20 |
| all days | best | 2.80 | 36 | 14 | +2.32 | +2.32 | 0.57 | -0.02 |
| from 2026-12-01 | best | 2.80 | 8 | 2 | +1.17 | +1.13 | 0.74 | -0.09 |
| all days | best | 2.65 | 36 | 20 | +2.88 | +2.89 | 0.62 | -0.17 |
| from 2026-12-01 | best | 2.65 | 8 | 4 | +1.67 | +1.64 | 0.96 | -0.24 |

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
| fav_wide | 76 | 66 | 87% | 77% | +1.9% | 4.7 | 15 | 67% |
| banker_double | 40 | 36 | 90% | 77% | -1.6% | 5.3 | 20 | 80% |
| fav_flat | 82 | 69 | 84% | 75% | -4.2% | 4.7 | 20 | 60% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| floor_ticket | 28 | 24 | 86% | 69% | +7.2% | 8.6 | 14 | 71% |
| h2h_ticket_best | 68 | 54 | 79% | 68% | +12.3% | 7.3 | 26 | 58% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| late_wide | 39 | 31 | 79% | 64% | -8.5% | 7.7 | 15 | 53% |
| banker | 20 | 17 | 85% | 64% | -7.7% | 9.0 | 20 | 85% |
| h2h_ticket | 57 | 43 | 75% | 63% | +8.4% | 8.6 | 26 | 54% |
| late_power | 15 | 13 | 87% | 62% | +5.3% | 11.4 | 7 | 71% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| lead_ticket_best | 31 | 24 | 77% | 60% | +2.8% | 10.3 | 11 | 55% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| power_ticket | 83 | 57 | 69% | 58% | -6.2% | 7.1 | 34 | 38% |
| tax_market | 66 | 46 | 70% | 58% | +3.1% | 8.8 | 31 | 48% |
| actual_best | 82 | 56 | 68% | 58% | -1.6% | 7.7 | 34 | 38% |
| power_value | 25 | 19 | 76% | 57% | -4.1% | 12.4 | 16 | 75% |
| actual | 85 | 57 | 67% | 57% | -5.9% | 7.4 | 35 | 37% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| market | 76 | 50 | 66% | 55% | -4.2% | 8.1 | 35 | 40% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| max_chance | 14 | 11 | 79% | 52% | +6.1% | 15.9 | 6 | 50% |
| late_floor | 22 | 15 | 68% | 47% | -10.1% | 13.5 | 12 | 58% |
| lead_ticket | 24 | 15 | 62% | 43% | -12.8% | 14.4 | 11 | 18% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.9% | 10.2 | 30 | 7% |
| value_ticket | 27 | 10 | 37% | 22% | -8.9% | 23.9 | 25 | 36% |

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
| 30-45% | 369 | 49% | 36% | 2.3 |
| 45-60% | 18 | 56% | 52% | 2.1 |
| 60-75% | 14 | 64% | 64% | 1.9 |
| 75-100% | 20 | 85% | 82% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 254 | +0.72 | 0.24 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 93 so far) | 93 | +0.58 | 0.37 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.62 +- 0.32 (78); lead books below Pinnacle -0.63 +- 0.23 (176).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| tax_market | 21 | -1.58 | 1.01 |
| lead_ticket_best | 15 | -1.55 | 0.70 |
| h2h_ticket_best | 20 | -1.31 | 0.68 |
| fav_wide | 29 | -1.13 | 0.30 |
| floor_ticket | 15 | -1.13 | 0.55 |
| power_ticket | 25 | -0.98 | 0.90 |
| fav_flat | 32 | -0.95 | 0.28 |
| h2h_ticket | 22 | -0.89 | 0.61 |
| market | 20 | -0.78 | 1.35 |
| banker_double | 24 | -0.74 | 0.35 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| edge_first | 12 | -0.60 | 0.86 |
| banker | 11 | -0.51 | 0.55 |
| prev_rule | 9 | -0.50 | 1.21 |
| actual | 39 | -0.13 | 0.57 |
| actual_best | 39 | -0.13 | 0.57 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| likely_ticket | 20 | +0.16 | 0.81 |
| lead_ticket | 9 | +0.21 | 0.65 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 12 | +1.04 | 0.50 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

271 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0318, average of all books 0.0320; paired absolute-error gain of the average over Pinnacle -0.0013 +- 0.0005.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 93 | -0.0049 | 0.0276 |
| betonlineag | 246 | +0.0007 | 0.0302 |
| pinnacle | 271 | +0.0032 | 0.0318 |
| matchbook | 190 | -0.0007 | 0.0327 |
| winamax_de | 217 | +0.0019 | 0.0334 |
| mybookieag | 118 | +0.0016 | 0.0337 |
| betsson | 251 | +0.0035 | 0.0338 |
| codere_it | 198 | -0.0008 | 0.0338 |
| nordicbet | 249 | +0.0037 | 0.0339 |
| coolbet | 193 | -0.0010 | 0.0341 |
| betclic_fr | 171 | +0.0079 | 0.0343 |
| onexbet | 288 | -0.0015 | 0.0344 |
| sport888 | 273 | +0.0005 | 0.0345 |
| williamhill | 238 | +0.0002 | 0.0349 |
| gtbets | 183 | -0.0006 | 0.0358 |
| everygame | 104 | +0.0082 | 0.0359 |
| marathonbet | 210 | +0.0008 | 0.0360 |
| unibet_nl | 265 | -0.0021 | 0.0365 |
| betfair_ex_eu | 251 | -0.0008 | 0.0365 |
| unibet_se | 289 | -0.0023 | 0.0368 |
| leovegas_se | 296 | +0.0006 | 0.0373 |
| winamax_fr | 196 | +0.0094 | 0.0374 |
| unibet_fr | 188 | +0.0153 | 0.0405 |
| pmu_fr | 192 | +0.0103 | 0.0416 |
| tipico_de | 166 | +0.0143 | 0.0416 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 674 | 0.956 | ok |
| Football | 426 | 0.962 | ok |
| Handball | 22 | 0.955 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| close_tilt | max_chance | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| league_tilt | max_chance | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| max_chance | actual | 7 | 1 | 0 | - | - | 1 | 1 | 0 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
