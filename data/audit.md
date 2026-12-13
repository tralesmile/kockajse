# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 15 strategies with 20+ scored bets beats the tax; best is late_power at -2.1% after tax on 20 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 65 settled tickets (win rate 35%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 33, 92% of runs end below the start and 76% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 41 | 1.1 | 1.39 | 72% | -4.7% |
| 1.60-2.24 | average | 41 | 1.1 | 1.70 | 59% | -6.8% |
| 2.00-2.80 | average | 41 | 1.9 | 2.12 | 46% | -9.9% |
| 2.50-3.50 | average | 41 | 2.1 | 2.59 | 38% | -11.7% |
| 1.30-1.82 | best | 41 | 1.1 | 1.44 | 72% | -0.9% |
| 1.60-2.24 | best | 41 | 1.6 | 1.79 | 59% | -1.7% |
| 2.00-2.80 | best | 41 | 2.3 | 2.23 | 48% | -2.6% |
| 2.50-3.50 | best | 41 | 2.5 | 2.79 | 39% | -3.1% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 396 different legs won 253 times against 243.3 expected; 327 different fully settled tickets won 185 against 165.4 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 68 | 18 | 21.5 |
| 45-70% | 186 | 110 | 107.8 |
| 70-100% | 142 | 125 | 114.0 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 41 | 2 | +0.20 | +0.21 | 0.15 | -0.01 |
| from 2026-12-01 | average | 2.80 | 13 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 41 | 6 | +0.32 | +0.29 | 0.15 | -0.10 |
| from 2026-12-01 | average | 2.65 | 13 | 2 | +0.15 | +0.11 | 0.07 | -0.12 |
| all days | best | 2.80 | 41 | 15 | +2.07 | +2.08 | 0.51 | -0.02 |
| from 2026-12-01 | best | 2.80 | 13 | 3 | +0.84 | +0.82 | 0.47 | -0.07 |
| all days | best | 2.65 | 41 | 21 | +2.62 | +2.63 | 0.56 | -0.18 |
| from 2026-12-01 | best | 2.65 | 13 | 5 | +1.33 | +1.31 | 0.65 | -0.24 |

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
| banker_double | 50 | 46 | 92% | 81% | +0.4% | 4.3 | 25 | 84% |
| fav_wide | 89 | 78 | 88% | 79% | +2.5% | 4.2 | 19 | 68% |
| fav_flat | 94 | 80 | 85% | 77% | -3.3% | 4.2 | 24 | 62% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| banker | 25 | 22 | 88% | 70% | -4.8% | 7.2 | 25 | 88% |
| late_power | 20 | 18 | 90% | 70% | +14.2% | 9.5 | 11 | 82% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| late_wide | 61 | 49 | 80% | 69% | -6.4% | 6.1 | 21 | 52% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| floor_ticket | 37 | 30 | 81% | 66% | +0.4% | 8.2 | 19 | 63% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket_best | 79 | 59 | 75% | 64% | +5.4% | 7.2 | 31 | 52% |
| h2h_ticket | 67 | 50 | 75% | 63% | +8.1% | 8.1 | 31 | 55% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| power_value | 27 | 21 | 78% | 59% | -3.0% | 11.5 | 18 | 78% |
| tax_market | 76 | 53 | 70% | 59% | +3.3% | 8.2 | 36 | 50% |
| power_ticket | 94 | 64 | 68% | 58% | -6.8% | 6.8 | 38 | 37% |
| lead_ticket_best | 42 | 30 | 71% | 56% | -3.6% | 9.7 | 16 | 44% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual_best | 89 | 59 | 66% | 56% | -5.5% | 7.4 | 39 | 38% |
| market | 86 | 57 | 66% | 56% | -3.8% | 7.6 | 39 | 41% |
| actual | 92 | 60 | 65% | 55% | -9.3% | 7.2 | 40 | 38% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| late_floor | 33 | 23 | 70% | 53% | -6.9% | 10.9 | 18 | 61% |
| lead_ticket | 34 | 23 | 68% | 51% | -3.8% | 11.8 | 16 | 31% |
| max_chance | 24 | 17 | 71% | 51% | -2.8% | 13.3 | 11 | 45% |
| league_tilt | 10 | 6 | 60% | 31% | -15.3% | 23.5 | 5 | 40% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.9% | 10.2 | 30 | 7% |
| value_ticket | 32 | 12 | 38% | 23% | -5.6% | 22.4 | 30 | 37% |
| close_tilt | 10 | 3 | 30% | 11% | -61.7% | 19.6 | 5 | 0% |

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
| 30-45% | 426 | 47% | 36% | 2.2 |
| 45-60% | 22 | 55% | 52% | 2.0 |
| 60-75% | 20 | 60% | 64% | 1.8 |
| 75-100% | 41 | 85% | 83% | 1.6 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 313 | +0.85 | 0.25 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 152 so far) | 152 | +0.89 | 0.42 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.50 +- 0.29 (90); lead books below Pinnacle -0.50 +- 0.24 (223).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| tax_market | 29 | -1.47 | 1.11 |
| close_tilt | 9 | -1.45 | 2.30 |
| max_chance | 13 | -1.05 | 1.99 |
| h2h_ticket_best | 30 | -0.94 | 0.82 |
| league_tilt | 9 | -0.94 | 2.88 |
| power_ticket | 33 | -0.77 | 0.88 |
| banker_double | 31 | -0.74 | 0.27 |
| actual | 45 | -0.71 | 0.68 |
| actual_best | 45 | -0.71 | 0.68 |
| fav_wide | 40 | -0.71 | 0.30 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| floor_ticket | 23 | -0.65 | 0.46 |
| fav_flat | 42 | -0.61 | 0.29 |
| edge_first | 12 | -0.60 | 0.86 |
| banker | 14 | -0.60 | 0.43 |
| prev_rule | 9 | -0.50 | 1.21 |
| lead_ticket_best | 24 | -0.23 | 0.83 |
| veto_ticket | 14 | -0.11 | 0.91 |
| market | 24 | -0.03 | 1.30 |
| value_single | 55 | -0.03 | 0.31 |
| likely_ticket | 20 | +0.16 | 0.81 |
| h2h_ticket | 32 | +0.18 | 0.80 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 17 | +0.69 | 0.39 |
| lead_ticket | 18 | +0.73 | 0.96 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

332 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0341, average of all books 0.0347; paired absolute-error gain of the average over Pinnacle -0.0014 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 97 | -0.0033 | 0.0287 |
| betonlineag | 302 | -0.0001 | 0.0311 |
| pinnacle | 332 | +0.0028 | 0.0341 |
| betclic_fr | 197 | +0.0076 | 0.0342 |
| betsson | 304 | +0.0022 | 0.0345 |
| nordicbet | 301 | +0.0023 | 0.0346 |
| winamax_de | 246 | +0.0016 | 0.0349 |
| codere_it | 229 | -0.0021 | 0.0350 |
| coolbet | 230 | -0.0026 | 0.0352 |
| everygame | 106 | +0.0083 | 0.0356 |
| mybookieag | 136 | +0.0002 | 0.0361 |
| matchbook | 226 | -0.0018 | 0.0364 |
| gtbets | 218 | -0.0013 | 0.0368 |
| sport888 | 338 | +0.0002 | 0.0373 |
| onexbet | 346 | -0.0022 | 0.0374 |
| unibet_nl | 328 | -0.0041 | 0.0381 |
| williamhill | 290 | -0.0007 | 0.0384 |
| betfair_ex_eu | 297 | -0.0016 | 0.0386 |
| winamax_fr | 225 | +0.0089 | 0.0387 |
| unibet_se | 350 | -0.0029 | 0.0392 |
| marathonbet | 247 | -0.0004 | 0.0394 |
| leovegas_se | 361 | -0.0005 | 0.0395 |
| tipico_de | 184 | +0.0144 | 0.0403 |
| unibet_fr | 221 | +0.0141 | 0.0409 |
| pmu_fr | 221 | +0.0092 | 0.0426 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 786 | 0.956 | ok |
| Football | 509 | 0.962 | ok |
| Handball | 27 | 0.957 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_power | 4 | 1 | 1 | -9.0 | - | 1 | 0 | 1 |
| safe_momentum | safe_cal | 3 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 3 | 3 | 2 | +12.1 | 0.9 | 2 | 2 | 2 |
| momentum_tilt | max_chance | 5 | 2 | 2 | -0.2 | 4.9 | 2 | 1 | 2 |
| close_tilt | max_chance | 6 | 2 | 2 | -1.7 | 3.4 | 2 | 0 | 2 |
| league_tilt | max_chance | 6 | 0 | 0 | - | - | 0 | 0 | 0 |
| max_chance | actual | 12 | 5 | 2 | -49.9 | 3.4 | 4 | 3 | 2 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 5 | 11.0 | 83 | 9.6 | 37.8% |
