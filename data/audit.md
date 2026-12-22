# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 23 strategies with 20+ scored bets beats the tax; best is late_power at -1.7% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 74 settled tickets (win rate 42%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 35, 91% of runs end below the start and 71% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 50 | 1.1 | 1.38 | 72% | -4.5% |
| 1.60-2.24 | average | 50 | 1.2 | 1.71 | 58% | -6.7% |
| 2.00-2.80 | average | 50 | 1.9 | 2.12 | 46% | -9.7% |
| 2.50-3.50 | average | 50 | 2.1 | 2.60 | 38% | -11.5% |
| 1.30-1.82 | best | 50 | 1.1 | 1.44 | 73% | -0.7% |
| 1.60-2.24 | best | 50 | 1.6 | 1.78 | 59% | -1.6% |
| 2.00-2.80 | best | 50 | 2.3 | 2.25 | 48% | -2.4% |
| 2.50-3.50 | best | 50 | 2.6 | 2.77 | 39% | -2.9% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 525 different legs won 349 times against 333.7 expected; 450 different fully settled tickets won 263 against 238.0 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 75 | 23 | 23.8 |
| 45-70% | 240 | 142 | 139.7 |
| 70-100% | 210 | 184 | 170.1 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 50 | 4 | +0.42 | +0.42 | 0.22 | -0.00 |
| from 2026-12-01 | average | 2.80 | 22 | 2 | +0.57 | +0.56 | 0.41 | +0.02 |
| all days | average | 2.65 | 50 | 9 | +0.53 | +0.50 | 0.22 | -0.08 |
| from 2026-12-01 | average | 2.65 | 22 | 5 | +0.70 | +0.67 | 0.41 | -0.07 |
| all days | best | 2.80 | 50 | 17 | +1.83 | +1.86 | 0.43 | +0.01 |
| from 2026-12-01 | best | 2.80 | 22 | 5 | +0.80 | +0.83 | 0.35 | +0.02 |
| all days | best | 2.65 | 50 | 26 | +2.43 | +2.41 | 0.48 | -0.30 |
| from 2026-12-01 | best | 2.65 | 22 | 10 | +1.42 | +1.35 | 0.49 | -0.50 |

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
| banker_double | 68 | 63 | 93% | 84% | +1.3% | 3.5 | 34 | 85% |
| fav_wide | 130 | 116 | 89% | 83% | +3.4% | 3.2 | 28 | 68% |
| fav_flat | 131 | 116 | 89% | 82% | +0.4% | 3.2 | 32 | 69% |
| banker | 34 | 31 | 91% | 77% | -0.6% | 5.4 | 34 | 91% |
| late_wide | 95 | 79 | 83% | 74% | -4.4% | 4.6 | 29 | 55% |
| late_power | 23 | 21 | 91% | 73% | +13.9% | 8.3 | 14 | 86% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| power_value | 35 | 29 | 83% | 67% | +0.7% | 8.9 | 23 | 83% |
| floor_ticket | 54 | 43 | 80% | 67% | -1.7% | 7.0 | 28 | 61% |
| h2h_ticket_best | 103 | 78 | 76% | 67% | +6.0% | 6.1 | 39 | 49% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 86 | 63 | 73% | 63% | +7.4% | 7.3 | 39 | 51% |
| lead_ticket_best | 66 | 49 | 74% | 63% | +0.5% | 7.5 | 24 | 42% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| power_ticket | 117 | 82 | 70% | 61% | -4.1% | 5.9 | 47 | 43% |
| safe_momentum | 10 | 9 | 90% | 60% | -4.1% | 10.7 | 10 | 90% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| tax_market | 94 | 65 | 69% | 59% | +2.3% | 7.3 | 44 | 45% |
| actual_best | 98 | 67 | 68% | 59% | -5.4% | 6.8 | 48 | 48% |
| league_tilt | 32 | 24 | 75% | 58% | +5.6% | 11.3 | 13 | 46% |
| actual | 101 | 68 | 67% | 58% | -9.0% | 6.6 | 49 | 47% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| max_chance | 44 | 31 | 70% | 56% | -1.3% | 10.0 | 19 | 42% |
| safe_cal | 12 | 10 | 83% | 55% | -11.4% | 12.0 | 12 | 83% |
| market | 105 | 67 | 64% | 54% | -7.3% | 6.9 | 48 | 40% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| late_floor | 47 | 31 | 66% | 52% | -12.8% | 9.3 | 25 | 56% |
| close_tilt | 31 | 21 | 68% | 50% | -4.3% | 12.4 | 13 | 38% |
| lead_ticket | 52 | 33 | 63% | 50% | -9.1% | 9.8 | 24 | 25% |
| momentum_tilt | 27 | 18 | 67% | 48% | -4.9% | 13.6 | 11 | 36% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 40 | 17 | 42% | 29% | +7.0% | 20.4 | 37 | 41% |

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
| 30-45% | 503 | 46% | 36% | 2.3 |
| 45-60% | 36 | 53% | 52% | 2.2 |
| 60-75% | 28 | 57% | 64% | 1.8 |
| 75-100% | 115 | 90% | 87% | 1.3 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 408 | +0.92 | 0.20 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 247 so far) | 247 | +0.97 | 0.27 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.57 +- 0.26 (105); lead books below Pinnacle -0.51 +- 0.20 (303).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| tax_market | 38 | -1.09 | 0.88 |
| max_chance | 28 | -1.05 | 1.17 |
| banker | 21 | -0.91 | 0.52 |
| league_tilt | 26 | -0.89 | 1.30 |
| close_tilt | 26 | -0.85 | 1.14 |
| floor_ticket | 38 | -0.71 | 0.44 |
| h2h_ticket_best | 50 | -0.69 | 0.54 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| banker_double | 45 | -0.68 | 0.29 |
| fav_wide | 77 | -0.63 | 0.23 |
| edge_first | 12 | -0.60 | 0.86 |
| safe_cal | 8 | -0.60 | 1.12 |
| actual | 51 | -0.58 | 0.60 |
| actual_best | 51 | -0.58 | 0.60 |
| fav_flat | 76 | -0.56 | 0.23 |
| prev_rule | 9 | -0.50 | 1.21 |
| h2h_ticket | 46 | -0.34 | 0.72 |
| power_ticket | 49 | -0.25 | 0.67 |
| lead_ticket_best | 43 | -0.22 | 0.52 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| market | 35 | +0.03 | 0.96 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 23 | +0.44 | 0.43 |
| lead_ticket | 30 | +0.52 | 0.92 |
| momentum_tilt | 22 | +0.99 | 0.59 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

433 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0341, average of all books 0.0343; paired absolute-error gain of the average over Pinnacle -0.0011 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 101 | -0.0035 | 0.0282 |
| betonlineag | 399 | -0.0011 | 0.0319 |
| pinnacle | 433 | +0.0028 | 0.0341 |
| betsson | 386 | +0.0020 | 0.0350 |
| nordicbet | 381 | +0.0021 | 0.0352 |
| betclic_fr | 256 | +0.0066 | 0.0357 |
| coolbet | 296 | -0.0029 | 0.0360 |
| winamax_de | 308 | +0.0010 | 0.0360 |
| codere_it | 283 | -0.0017 | 0.0363 |
| mybookieag | 191 | +0.0005 | 0.0365 |
| matchbook | 287 | -0.0025 | 0.0366 |
| sport888 | 442 | -0.0003 | 0.0371 |
| gtbets | 291 | -0.0017 | 0.0373 |
| onexbet | 452 | -0.0031 | 0.0378 |
| unibet_nl | 438 | -0.0044 | 0.0380 |
| williamhill | 377 | -0.0018 | 0.0382 |
| everygame | 134 | +0.0084 | 0.0385 |
| unibet_se | 452 | -0.0027 | 0.0392 |
| leovegas_se | 474 | -0.0005 | 0.0392 |
| winamax_fr | 286 | +0.0084 | 0.0393 |
| marathonbet | 309 | -0.0010 | 0.0396 |
| betfair_ex_eu | 389 | -0.0016 | 0.0402 |
| unibet_fr | 292 | +0.0126 | 0.0408 |
| tipico_de | 235 | +0.0152 | 0.0410 |
| pmu_fr | 283 | +0.0099 | 0.0436 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 977 | 0.956 | ok |
| Football | 608 | 0.961 | ok |
| Handball | 38 | 0.960 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 6 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 6 | 1 | 1 | +4.2 | - | 1 | 1 | 1 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 11 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 8 | 8 | 7 | +3.5 | 0.6 | 7 | 7 | 7 |
| safe_cal | safe_no_tennis | 8 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 7 | 4 | 3 | -1.2 | 0.6 | 3 | 3 | 3 |
| momentum_tilt | max_chance | 13 | 5 | 5 | -0.6 | 1.7 | 5 | 1 | 2 |
| close_tilt | max_chance | 15 | 7 | 7 | -1.3 | 1.3 | 7 | 3 | 3 |
| league_tilt | max_chance | 15 | 3 | 3 | -2.3 | 1.9 | 3 | 2 | 1 |
| max_chance | actual | 21 | 14 | 11 | -55.2 | 3.2 | 12 | 6 | 9 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 14 | 11.0 | 80 | 10.1 | 38.4% |
