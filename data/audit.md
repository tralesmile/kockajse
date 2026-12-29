# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 26 strategies with 20+ scored bets beats the tax; best is late_power at -1.7% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 80 settled tickets (win rate 42%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 93% of runs end below the start and 74% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 56 | 1.1 | 1.39 | 72% | -4.8% |
| 1.60-2.24 | average | 56 | 1.2 | 1.71 | 58% | -6.9% |
| 2.00-2.80 | average | 56 | 1.9 | 2.13 | 46% | -10.0% |
| 2.50-3.50 | average | 56 | 2.1 | 2.62 | 37% | -11.9% |
| 1.30-1.82 | best | 56 | 1.1 | 1.44 | 72% | -0.9% |
| 1.60-2.24 | best | 56 | 1.6 | 1.78 | 59% | -2.0% |
| 2.00-2.80 | best | 56 | 2.3 | 2.25 | 47% | -2.8% |
| 2.50-3.50 | best | 56 | 2.5 | 2.76 | 39% | -3.4% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 596 different legs won 399 times against 380.7 expected; 512 different fully settled tickets won 297 against 271.5 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 78 | 24 | 24.8 |
| 45-70% | 280 | 169 | 163.2 |
| 70-100% | 238 | 206 | 192.7 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 56 | 5 | +0.38 | +0.39 | 0.19 | +0.02 |
| from 2026-12-01 | average | 2.80 | 28 | 3 | +0.46 | +0.47 | 0.33 | +0.05 |
| all days | average | 2.65 | 56 | 12 | +0.59 | +0.59 | 0.21 | -0.10 |
| from 2026-12-01 | average | 2.65 | 28 | 8 | +0.79 | +0.80 | 0.35 | -0.10 |
| all days | best | 2.80 | 56 | 18 | +1.66 | +1.69 | 0.39 | +0.01 |
| from 2026-12-01 | best | 2.80 | 28 | 6 | +0.67 | +0.72 | 0.29 | +0.01 |
| all days | best | 2.65 | 56 | 27 | +2.24 | +2.25 | 0.44 | -0.26 |
| from 2026-12-01 | best | 2.65 | 28 | 11 | +1.26 | +1.25 | 0.42 | -0.37 |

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
| fav_wide | 137 | 123 | 90% | 84% | +3.8% | 3.1 | 31 | 71% |
| fav_flat | 138 | 123 | 89% | 83% | +0.9% | 3.0 | 35 | 71% |
| banker_double | 78 | 71 | 91% | 83% | -0.4% | 3.6 | 39 | 82% |
| late_wide | 102 | 85 | 83% | 75% | -4.6% | 4.4 | 32 | 56% |
| late_power | 23 | 21 | 91% | 73% | +13.9% | 8.3 | 14 | 86% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| banker | 40 | 34 | 85% | 71% | -7.6% | 6.3 | 40 | 85% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| h2h_ticket_best | 117 | 90 | 77% | 69% | +8.4% | 5.7 | 45 | 51% |
| power_value | 36 | 30 | 83% | 68% | +2.8% | 8.9 | 24 | 83% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| h2h_ticket | 100 | 75 | 75% | 66% | +10.0% | 6.6 | 45 | 53% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| power_ticket | 131 | 93 | 71% | 63% | -2.2% | 5.6 | 53 | 43% |
| floor_ticket | 66 | 49 | 74% | 63% | -8.0% | 6.8 | 34 | 56% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| lead_ticket_best | 80 | 57 | 71% | 61% | -2.4% | 7.1 | 30 | 37% |
| tax_market | 106 | 73 | 69% | 60% | +3.0% | 7.0 | 50 | 46% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| lead_ticket | 66 | 46 | 70% | 58% | +0.4% | 8.4 | 30 | 37% |
| safe_110 | 13 | 11 | 85% | 58% | -6.2% | 11.6 | 13 | 85% |
| actual_best | 103 | 69 | 67% | 57% | -7.9% | 6.7 | 53 | 47% |
| actual | 107 | 71 | 66% | 57% | -11.2% | 6.4 | 55 | 47% |
| market | 117 | 77 | 66% | 57% | -3.7% | 6.5 | 54 | 43% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| max_chance | 58 | 39 | 67% | 54% | -5.5% | 9.0 | 25 | 40% |
| league_tilt | 45 | 31 | 69% | 54% | -1.9% | 10.2 | 19 | 42% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| late_floor | 57 | 38 | 67% | 54% | -12.1% | 8.4 | 30 | 53% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| safe_momentum | 14 | 11 | 79% | 52% | -16.4% | 12.1 | 14 | 79% |
| safe_no_tennis | 13 | 10 | 77% | 50% | -19.1% | 12.8 | 13 | 77% |
| safe_cal | 18 | 13 | 72% | 49% | -23.4% | 11.5 | 18 | 72% |
| close_tilt | 44 | 28 | 64% | 49% | -9.1% | 10.8 | 19 | 37% |
| safe_maximin | 12 | 9 | 75% | 47% | -21.5% | 13.7 | 12 | 75% |
| momentum_tilt | 37 | 23 | 62% | 46% | -11.9% | 11.7 | 15 | 33% |
| safe_prop | 11 | 8 | 73% | 43% | -23.3% | 14.9 | 11 | 73% |
| safe_nospread | 11 | 8 | 73% | 43% | -23.6% | 14.8 | 11 | 73% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 43 | 18 | 42% | 28% | +6.4% | 19.8 | 40 | 40% |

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
| 30-45% | 562 | 45% | 36% | 2.2 |
| 45-60% | 39 | 54% | 52% | 2.2 |
| 60-75% | 44 | 41% | 65% | 1.7 |
| 75-100% | 159 | 83% | 87% | 1.2 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 458 | +0.87 | 0.18 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 297 so far) | 297 | +0.89 | 0.23 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.49 +- 0.23 (124); lead books below Pinnacle -0.56 +- 0.19 (334).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| tax_market | 44 | -1.31 | 0.79 |
| h2h_ticket_best | 62 | -0.85 | 0.46 |
| league_tilt | 36 | -0.69 | 0.96 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| close_tilt | 36 | -0.67 | 0.85 |
| banker_double | 54 | -0.61 | 0.28 |
| edge_first | 12 | -0.60 | 0.86 |
| max_chance | 39 | -0.58 | 0.87 |
| fav_wide | 83 | -0.57 | 0.22 |
| banker | 27 | -0.55 | 0.45 |
| fav_flat | 82 | -0.51 | 0.22 |
| floor_ticket | 49 | -0.50 | 0.36 |
| prev_rule | 9 | -0.50 | 1.21 |
| h2h_ticket | 55 | -0.47 | 0.62 |
| actual_best | 55 | -0.43 | 0.56 |
| lead_ticket_best | 53 | -0.42 | 0.45 |
| actual | 56 | -0.41 | 0.55 |
| power_ticket | 55 | -0.17 | 0.60 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| safe_110 | 11 | -0.02 | 0.59 |
| market | 38 | -0.01 | 0.88 |
| likely_ticket | 20 | +0.16 | 0.81 |
| safe_cal | 13 | +0.16 | 0.74 |
| lead_ticket | 39 | +0.19 | 0.74 |
| tax_best | 38 | +0.26 | 0.52 |
| safe_maximin | 11 | +0.28 | 0.44 |
| value_ticket | 26 | +0.34 | 0.39 |
| safe_prop | 8 | +0.52 | 0.58 |
| safe_momentum | 10 | +0.73 | 0.35 |
| safe_nospread | 8 | +0.75 | 0.43 |
| safe_no_tennis | 10 | +0.92 | 0.37 |
| momentum_tilt | 30 | +0.98 | 0.47 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

484 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0334, average of all books 0.0336; paired absolute-error gain of the average over Pinnacle -0.0010 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 114 | -0.0020 | 0.0295 |
| betonlineag | 454 | -0.0006 | 0.0318 |
| pinnacle | 484 | +0.0031 | 0.0334 |
| betsson | 434 | +0.0026 | 0.0347 |
| nordicbet | 428 | +0.0027 | 0.0349 |
| coolbet | 340 | -0.0020 | 0.0355 |
| mybookieag | 233 | +0.0005 | 0.0355 |
| winamax_de | 346 | +0.0011 | 0.0357 |
| betclic_fr | 287 | +0.0066 | 0.0357 |
| matchbook | 330 | -0.0020 | 0.0357 |
| codere_it | 321 | -0.0012 | 0.0358 |
| sport888 | 498 | -0.0000 | 0.0364 |
| gtbets | 335 | -0.0014 | 0.0365 |
| onexbet | 499 | -0.0026 | 0.0374 |
| unibet_nl | 494 | -0.0032 | 0.0374 |
| williamhill | 424 | -0.0013 | 0.0376 |
| unibet_se | 508 | -0.0017 | 0.0385 |
| winamax_fr | 324 | +0.0083 | 0.0387 |
| leovegas_se | 531 | +0.0008 | 0.0388 |
| everygame | 158 | +0.0080 | 0.0388 |
| marathonbet | 352 | +0.0000 | 0.0388 |
| betfair_ex_eu | 435 | -0.0012 | 0.0391 |
| unibet_fr | 332 | +0.0119 | 0.0398 |
| tipico_de | 271 | +0.0157 | 0.0411 |
| pmu_fr | 322 | +0.0113 | 0.0435 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 1039 | 0.956 | ok |
| Football | 664 | 0.961 | ok |
| Handball | 41 | 0.959 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 12 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 12 | 2 | 1 | +4.2 | - | 1 | 1 | 1 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 15 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 14 | 12 | 11 | +6.7 | 1.6 | 11 | 10 | 11 |
| safe_cal | safe_no_tennis | 14 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_deep | safe_cal | 3 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_sure | safe_cal | 2 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 13 | 5 | 5 | -1.7 | 0.7 | 5 | 5 | 5 |
| momentum_tilt | max_chance | 17 | 7 | 6 | +0.1 | 1.6 | 6 | 1 | 2 |
| close_tilt | max_chance | 21 | 8 | 8 | -1.8 | 1.2 | 8 | 3 | 3 |
| league_tilt | max_chance | 21 | 4 | 4 | -3.0 | 1.5 | 4 | 2 | 1 |
| max_chance | actual | 27 | 20 | 17 | -53.8 | 2.6 | 18 | 8 | 12 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 21 | 9.2 | 66 | 8.2 | 37.6% |
