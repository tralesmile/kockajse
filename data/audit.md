# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 26 strategies with 20+ scored bets beats the tax; best is late_power at -1.7% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 78 settled tickets (win rate 42%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 93% of runs end below the start and 74% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 54 | 1.1 | 1.38 | 72% | -4.7% |
| 1.60-2.24 | average | 54 | 1.2 | 1.71 | 58% | -6.9% |
| 2.00-2.80 | average | 54 | 1.9 | 2.12 | 46% | -9.8% |
| 2.50-3.50 | average | 54 | 2.1 | 2.61 | 37% | -11.7% |
| 1.30-1.82 | best | 54 | 1.1 | 1.44 | 73% | -0.8% |
| 1.60-2.24 | best | 54 | 1.6 | 1.79 | 59% | -1.9% |
| 2.00-2.80 | best | 54 | 2.3 | 2.25 | 47% | -2.7% |
| 2.50-3.50 | best | 54 | 2.5 | 2.76 | 39% | -3.2% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 577 different legs won 383 times against 368.0 expected; 493 different fully settled tickets won 284 against 261.1 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 77 | 23 | 24.5 |
| 45-70% | 270 | 160 | 157.4 |
| 70-100% | 230 | 200 | 186.1 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 54 | 5 | +0.39 | +0.40 | 0.20 | +0.02 |
| from 2026-12-01 | average | 2.80 | 26 | 3 | +0.49 | +0.51 | 0.35 | +0.05 |
| all days | average | 2.65 | 54 | 12 | +0.61 | +0.61 | 0.21 | -0.10 |
| from 2026-12-01 | average | 2.65 | 26 | 8 | +0.85 | +0.87 | 0.38 | -0.11 |
| all days | best | 2.80 | 54 | 18 | +1.72 | +1.76 | 0.40 | +0.01 |
| from 2026-12-01 | best | 2.80 | 26 | 6 | +0.72 | +0.78 | 0.31 | +0.02 |
| all days | best | 2.65 | 54 | 27 | +2.32 | +2.33 | 0.46 | -0.27 |
| from 2026-12-01 | best | 2.65 | 26 | 11 | +1.35 | +1.35 | 0.45 | -0.40 |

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
| banker_double | 74 | 68 | 92% | 83% | +0.5% | 3.5 | 37 | 84% |
| fav_wide | 135 | 121 | 90% | 83% | +3.7% | 3.1 | 30 | 70% |
| fav_flat | 136 | 121 | 89% | 83% | +0.8% | 3.1 | 34 | 71% |
| late_wide | 100 | 84 | 84% | 76% | -3.7% | 4.3 | 30 | 57% |
| late_power | 23 | 21 | 91% | 73% | +13.9% | 8.3 | 14 | 86% |
| banker | 38 | 33 | 87% | 73% | -5.6% | 6.1 | 38 | 87% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| h2h_ticket_best | 113 | 87 | 77% | 68% | +8.1% | 5.8 | 43 | 51% |
| power_value | 36 | 30 | 83% | 68% | +2.8% | 8.9 | 24 | 83% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 95 | 70 | 74% | 64% | +8.1% | 6.9 | 43 | 51% |
| floor_ticket | 62 | 47 | 76% | 64% | -6.1% | 6.9 | 32 | 56% |
| power_ticket | 126 | 89 | 71% | 62% | -2.9% | 5.7 | 51 | 43% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| tax_market | 102 | 71 | 70% | 60% | +3.8% | 7.1 | 48 | 46% |
| lead_ticket_best | 76 | 54 | 71% | 60% | -3.4% | 7.2 | 28 | 36% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| actual_best | 101 | 68 | 67% | 58% | -7.1% | 6.8 | 51 | 47% |
| actual | 105 | 70 | 67% | 57% | -10.5% | 6.5 | 53 | 47% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| market | 113 | 73 | 65% | 55% | -5.6% | 6.7 | 52 | 40% |
| safe_momentum | 12 | 10 | 83% | 55% | -11.4% | 12.0 | 12 | 83% |
| lead_ticket | 61 | 41 | 67% | 55% | -3.3% | 8.9 | 28 | 32% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| late_floor | 53 | 35 | 66% | 53% | -13.0% | 8.7 | 28 | 54% |
| safe_110 | 11 | 9 | 82% | 52% | -10.5% | 13.3 | 11 | 82% |
| safe_no_tennis | 11 | 9 | 82% | 52% | -14.0% | 12.8 | 11 | 82% |
| league_tilt | 40 | 27 | 68% | 52% | -4.3% | 10.9 | 17 | 41% |
| max_chance | 52 | 34 | 65% | 52% | -7.9% | 9.6 | 23 | 39% |
| safe_cal | 16 | 12 | 75% | 51% | -20.5% | 11.9 | 16 | 75% |
| safe_maximin | 10 | 8 | 80% | 49% | -16.3% | 13.9 | 10 | 80% |
| close_tilt | 39 | 24 | 62% | 46% | -12.5% | 11.5 | 17 | 35% |
| momentum_tilt | 31 | 18 | 58% | 41% | -17.2% | 13.2 | 13 | 31% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 42 | 17 | 40% | 27% | +1.9% | 19.7 | 39 | 38% |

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
| 30-45% | 546 | 45% | 36% | 2.2 |
| 45-60% | 37 | 51% | 52% | 2.2 |
| 60-75% | 41 | 44% | 65% | 1.7 |
| 75-100% | 140 | 86% | 87% | 1.3 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 445 | +0.85 | 0.18 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 284 so far) | 284 | +0.87 | 0.23 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.47 +- 0.24 (123); lead books below Pinnacle -0.55 +- 0.19 (322).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| tax_market | 42 | -1.37 | 0.82 |
| h2h_ticket_best | 58 | -0.86 | 0.49 |
| banker | 25 | -0.78 | 0.45 |
| max_chance | 34 | -0.73 | 0.99 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| banker_double | 50 | -0.61 | 0.27 |
| edge_first | 12 | -0.60 | 0.86 |
| fav_wide | 81 | -0.59 | 0.22 |
| league_tilt | 32 | -0.57 | 1.07 |
| floor_ticket | 45 | -0.55 | 0.38 |
| close_tilt | 32 | -0.55 | 0.95 |
| actual_best | 53 | -0.53 | 0.58 |
| fav_flat | 80 | -0.53 | 0.22 |
| actual | 54 | -0.51 | 0.57 |
| prev_rule | 9 | -0.50 | 1.21 |
| h2h_ticket | 51 | -0.47 | 0.67 |
| lead_ticket_best | 49 | -0.40 | 0.48 |
| safe_cal | 11 | -0.23 | 0.82 |
| power_ticket | 51 | -0.19 | 0.64 |
| safe_maximin | 9 | -0.17 | 0.39 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| safe_110 | 11 | -0.02 | 0.59 |
| market | 37 | +0.06 | 0.91 |
| likely_ticket | 20 | +0.16 | 0.81 |
| lead_ticket | 35 | +0.26 | 0.82 |
| tax_best | 38 | +0.26 | 0.52 |
| safe_momentum | 8 | +0.33 | 0.28 |
| value_ticket | 25 | +0.39 | 0.40 |
| safe_no_tennis | 8 | +0.57 | 0.36 |
| momentum_tilt | 25 | +1.09 | 0.54 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

471 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0336, average of all books 0.0337; paired absolute-error gain of the average over Pinnacle -0.0010 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 112 | -0.0022 | 0.0297 |
| betonlineag | 439 | -0.0008 | 0.0320 |
| pinnacle | 471 | +0.0030 | 0.0336 |
| betsson | 419 | +0.0022 | 0.0349 |
| nordicbet | 413 | +0.0023 | 0.0351 |
| mybookieag | 223 | +0.0002 | 0.0359 |
| coolbet | 326 | -0.0025 | 0.0359 |
| betclic_fr | 274 | +0.0062 | 0.0360 |
| winamax_de | 332 | +0.0009 | 0.0360 |
| codere_it | 310 | -0.0016 | 0.0362 |
| matchbook | 316 | -0.0022 | 0.0362 |
| sport888 | 483 | -0.0003 | 0.0366 |
| gtbets | 322 | -0.0014 | 0.0368 |
| unibet_nl | 479 | -0.0038 | 0.0376 |
| onexbet | 488 | -0.0027 | 0.0376 |
| williamhill | 409 | -0.0017 | 0.0379 |
| unibet_se | 493 | -0.0021 | 0.0387 |
| leovegas_se | 516 | +0.0002 | 0.0388 |
| winamax_fr | 310 | +0.0079 | 0.0391 |
| marathonbet | 338 | -0.0006 | 0.0392 |
| everygame | 149 | +0.0077 | 0.0392 |
| betfair_ex_eu | 421 | -0.0014 | 0.0396 |
| unibet_fr | 318 | +0.0118 | 0.0402 |
| tipico_de | 258 | +0.0155 | 0.0415 |
| pmu_fr | 308 | +0.0103 | 0.0434 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 1013 | 0.956 | ok |
| Football | 643 | 0.961 | ok |
| Handball | 41 | 0.959 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 10 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 10 | 1 | 1 | +4.2 | - | 1 | 1 | 1 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 13 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 12 | 10 | 9 | +4.9 | 1.2 | 9 | 9 | 9 |
| safe_cal | safe_no_tennis | 12 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_deep | safe_cal | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 11 | 5 | 5 | -1.7 | 0.7 | 5 | 5 | 5 |
| momentum_tilt | max_chance | 15 | 6 | 6 | +0.1 | 1.6 | 6 | 1 | 2 |
| close_tilt | max_chance | 19 | 8 | 7 | -1.3 | 1.3 | 7 | 3 | 3 |
| league_tilt | max_chance | 19 | 4 | 3 | -2.3 | 1.9 | 3 | 2 | 1 |
| max_chance | actual | 25 | 18 | 15 | -53.0 | 2.8 | 16 | 7 | 11 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 19 | 9.5 | 66 | 8.3 | 38.1% |
