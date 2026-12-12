# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 14 strategies with 20+ scored bets beats the tax; best is late_wide at -2.8% after tax on 55 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 64 settled tickets (win rate 34%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 33, 92% of runs end below the start and 76% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 40 | 1.1 | 1.38 | 72% | -4.7% |
| 1.60-2.24 | average | 40 | 1.1 | 1.70 | 58% | -6.8% |
| 2.00-2.80 | average | 40 | 1.9 | 2.12 | 46% | -9.9% |
| 2.50-3.50 | average | 40 | 2.1 | 2.59 | 38% | -11.8% |
| 1.30-1.82 | best | 40 | 1.1 | 1.44 | 73% | -0.8% |
| 1.60-2.24 | best | 40 | 1.6 | 1.78 | 59% | -1.7% |
| 2.00-2.80 | best | 40 | 2.3 | 2.23 | 48% | -2.6% |
| 2.50-3.50 | best | 40 | 2.5 | 2.78 | 39% | -3.0% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 378 different legs won 239 times against 231.3 expected; 314 different fully settled tickets won 176 against 158.0 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 67 | 18 | 21.2 |
| 45-70% | 177 | 104 | 102.5 |
| 70-100% | 134 | 117 | 107.6 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 40 | 2 | +0.21 | +0.21 | 0.15 | -0.01 |
| from 2026-12-01 | average | 2.80 | 12 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 40 | 6 | +0.33 | +0.30 | 0.15 | -0.11 |
| from 2026-12-01 | average | 2.65 | 12 | 2 | +0.16 | +0.12 | 0.08 | -0.13 |
| all days | best | 2.80 | 40 | 14 | +2.09 | +2.09 | 0.52 | -0.02 |
| from 2026-12-01 | best | 2.80 | 12 | 2 | +0.78 | +0.75 | 0.51 | -0.06 |
| all days | best | 2.65 | 40 | 20 | +2.59 | +2.60 | 0.57 | -0.15 |
| from 2026-12-01 | best | 2.65 | 12 | 4 | +1.11 | +1.09 | 0.67 | -0.16 |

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
| banker_double | 48 | 44 | 92% | 80% | +0.1% | 4.4 | 24 | 83% |
| fav_wide | 88 | 77 | 88% | 79% | +2.5% | 4.3 | 18 | 67% |
| fav_flat | 93 | 79 | 85% | 76% | -3.4% | 4.3 | 23 | 61% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| banker | 24 | 21 | 88% | 69% | -5.3% | 7.5 | 24 | 88% |
| late_wide | 55 | 44 | 80% | 68% | -7.2% | 6.5 | 20 | 55% |
| late_power | 18 | 16 | 89% | 67% | +11.8% | 10.5 | 10 | 80% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket_best | 77 | 58 | 75% | 65% | +6.6% | 7.2 | 30 | 53% |
| floor_ticket | 35 | 28 | 80% | 64% | -0.9% | 8.6 | 18 | 61% |
| h2h_ticket | 65 | 48 | 74% | 62% | +6.7% | 8.2 | 30 | 53% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| power_value | 27 | 21 | 78% | 59% | -3.0% | 11.5 | 18 | 78% |
| tax_market | 74 | 51 | 69% | 58% | +2.0% | 8.3 | 35 | 49% |
| power_ticket | 92 | 62 | 67% | 57% | -7.5% | 6.9 | 38 | 37% |
| lead_ticket_best | 40 | 29 | 72% | 57% | -1.8% | 9.8 | 15 | 47% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual_best | 88 | 58 | 66% | 56% | -5.7% | 7.5 | 38 | 37% |
| market | 84 | 55 | 65% | 55% | -4.4% | 7.7 | 39 | 41% |
| actual | 91 | 59 | 65% | 55% | -9.5% | 7.2 | 39 | 36% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| lead_ticket | 32 | 22 | 69% | 51% | -2.1% | 12.1 | 15 | 33% |
| late_floor | 29 | 19 | 66% | 47% | -12.3% | 12.1 | 16 | 56% |
| max_chance | 22 | 15 | 68% | 47% | -7.6% | 14.0 | 10 | 40% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.9% | 10.2 | 30 | 7% |
| value_ticket | 31 | 12 | 39% | 24% | -2.5% | 22.9 | 29 | 38% |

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
| 30-45% | 416 | 47% | 36% | 2.2 |
| 45-60% | 21 | 52% | 52% | 2.0 |
| 60-75% | 19 | 58% | 64% | 1.8 |
| 75-100% | 34 | 82% | 82% | 1.7 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 295 | +0.89 | 0.26 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 134 so far) | 134 | +0.99 | 0.47 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.53 +- 0.30 (85); lead books below Pinnacle -0.51 +- 0.25 (210).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| tax_market | 27 | -1.61 | 1.19 |
| max_chance | 11 | -1.08 | 2.36 |
| h2h_ticket_best | 29 | -0.99 | 0.85 |
| floor_ticket | 21 | -0.75 | 0.50 |
| actual | 44 | -0.75 | 0.69 |
| actual_best | 44 | -0.75 | 0.69 |
| banker_double | 29 | -0.73 | 0.29 |
| fav_wide | 39 | -0.71 | 0.31 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| fav_flat | 41 | -0.61 | 0.30 |
| edge_first | 12 | -0.60 | 0.86 |
| power_ticket | 31 | -0.57 | 0.92 |
| banker | 13 | -0.57 | 0.47 |
| prev_rule | 9 | -0.50 | 1.21 |
| lead_ticket_best | 23 | -0.27 | 0.87 |
| veto_ticket | 14 | -0.11 | 0.91 |
| market | 22 | -0.09 | 1.42 |
| value_single | 55 | -0.03 | 0.31 |
| likely_ticket | 20 | +0.16 | 0.81 |
| h2h_ticket | 30 | +0.16 | 0.85 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 16 | +0.74 | 0.41 |
| lead_ticket | 16 | +0.80 | 1.08 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

314 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0348, average of all books 0.0353; paired absolute-error gain of the average over Pinnacle -0.0014 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 97 | -0.0033 | 0.0287 |
| betonlineag | 284 | -0.0001 | 0.0316 |
| betclic_fr | 192 | +0.0076 | 0.0345 |
| betsson | 292 | +0.0023 | 0.0348 |
| pinnacle | 314 | +0.0029 | 0.0348 |
| nordicbet | 289 | +0.0024 | 0.0349 |
| winamax_de | 240 | +0.0016 | 0.0352 |
| codere_it | 220 | -0.0018 | 0.0355 |
| coolbet | 221 | -0.0025 | 0.0357 |
| everygame | 104 | +0.0082 | 0.0359 |
| mybookieag | 132 | +0.0006 | 0.0362 |
| matchbook | 219 | -0.0017 | 0.0368 |
| gtbets | 212 | -0.0014 | 0.0372 |
| sport888 | 319 | +0.0001 | 0.0376 |
| onexbet | 334 | -0.0021 | 0.0378 |
| williamhill | 279 | -0.0007 | 0.0385 |
| unibet_nl | 309 | -0.0044 | 0.0386 |
| winamax_fr | 220 | +0.0089 | 0.0389 |
| betfair_ex_eu | 285 | -0.0014 | 0.0392 |
| unibet_se | 331 | -0.0033 | 0.0396 |
| leovegas_se | 342 | -0.0008 | 0.0398 |
| marathonbet | 239 | -0.0002 | 0.0399 |
| tipico_de | 175 | +0.0142 | 0.0410 |
| unibet_fr | 216 | +0.0142 | 0.0412 |
| pmu_fr | 216 | +0.0093 | 0.0429 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 773 | 0.956 | ok |
| Football | 492 | 0.962 | ok |
| Handball | 25 | 0.956 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_power | 3 | 1 | 1 | -9.0 | - | 1 | 0 | 1 |
| safe_momentum | safe_cal | 2 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 2 | 2 | 1 | +13.1 | - | 1 | 1 | 1 |
| momentum_tilt | max_chance | 4 | 2 | 1 | -5.1 | - | 1 | 0 | 1 |
| close_tilt | max_chance | 5 | 2 | 1 | -5.1 | - | 1 | 0 | 1 |
| league_tilt | max_chance | 5 | 0 | 0 | - | - | 0 | 0 | 0 |
| max_chance | actual | 11 | 4 | 1 | -46.5 | - | 3 | 2 | 1 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 4 | 10.8 | 84 | 10.2 | 37.7% |
