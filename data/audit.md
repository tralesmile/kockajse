# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 19 strategies with 20+ scored bets beats the tax; best is late_power at -1.9% after tax on 21 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 69 settled tickets (win rate 38%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 33, 92% of runs end below the start and 75% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 45 | 1.1 | 1.38 | 72% | -4.8% |
| 1.60-2.24 | average | 45 | 1.2 | 1.70 | 58% | -7.0% |
| 2.00-2.80 | average | 45 | 1.9 | 2.12 | 46% | -10.0% |
| 2.50-3.50 | average | 45 | 2.1 | 2.59 | 38% | -11.9% |
| 1.30-1.82 | best | 45 | 1.1 | 1.44 | 73% | -1.0% |
| 1.60-2.24 | best | 45 | 1.6 | 1.78 | 59% | -1.9% |
| 2.00-2.80 | best | 45 | 2.3 | 2.24 | 48% | -2.8% |
| 2.50-3.50 | best | 45 | 2.5 | 2.77 | 39% | -3.3% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 447 different legs won 288 times against 278.3 expected; 377 different fully settled tickets won 215 against 193.7 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 71 | 20 | 22.4 |
| 45-70% | 206 | 122 | 119.0 |
| 70-100% | 170 | 146 | 136.9 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 45 | 2 | +0.19 | +0.19 | 0.13 | -0.01 |
| from 2026-12-01 | average | 2.80 | 17 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 45 | 7 | +0.31 | +0.28 | 0.14 | -0.10 |
| from 2026-12-01 | average | 2.65 | 17 | 3 | +0.16 | +0.13 | 0.07 | -0.11 |
| all days | best | 2.80 | 45 | 16 | +1.95 | +1.96 | 0.47 | -0.02 |
| from 2026-12-01 | best | 2.80 | 17 | 4 | +0.80 | +0.80 | 0.39 | -0.05 |
| all days | best | 2.65 | 45 | 23 | +2.47 | +2.47 | 0.52 | -0.22 |
| from 2026-12-01 | best | 2.65 | 17 | 7 | +1.24 | +1.19 | 0.52 | -0.33 |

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
| banker_double | 58 | 53 | 91% | 81% | -0.2% | 4.1 | 29 | 83% |
| fav_wide | 104 | 91 | 88% | 80% | +1.8% | 3.9 | 23 | 65% |
| fav_flat | 107 | 92 | 86% | 78% | -2.5% | 3.9 | 27 | 63% |
| banker | 29 | 26 | 90% | 74% | -2.6% | 6.3 | 29 | 90% |
| late_wide | 72 | 59 | 82% | 72% | -5.3% | 5.4 | 24 | 54% |
| late_power | 21 | 19 | 90% | 71% | +14.2% | 9.1 | 12 | 83% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket_best | 90 | 67 | 74% | 65% | +5.1% | 6.7 | 35 | 49% |
| h2h_ticket | 76 | 57 | 75% | 64% | +9.8% | 7.6 | 35 | 54% |
| floor_ticket | 45 | 35 | 78% | 64% | -4.3% | 7.8 | 23 | 57% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| power_value | 29 | 23 | 79% | 62% | -1.9% | 10.7 | 19 | 79% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| tax_market | 83 | 58 | 70% | 59% | +3.4% | 7.8 | 39 | 49% |
| power_ticket | 105 | 72 | 69% | 59% | -5.9% | 6.4 | 43 | 40% |
| lead_ticket_best | 53 | 38 | 72% | 58% | -2.3% | 8.7 | 20 | 40% |
| actual_best | 93 | 62 | 67% | 57% | -6.0% | 7.2 | 43 | 42% |
| market | 95 | 63 | 66% | 56% | -3.6% | 7.2 | 44 | 43% |
| late_floor | 39 | 28 | 72% | 56% | -5.0% | 9.7 | 21 | 62% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual | 96 | 63 | 66% | 56% | -9.8% | 6.9 | 44 | 41% |
| league_tilt | 21 | 16 | 76% | 55% | +6.7% | 13.8 | 9 | 56% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| max_chance | 34 | 24 | 71% | 54% | -2.0% | 11.3 | 15 | 47% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| lead_ticket | 42 | 27 | 64% | 49% | -8.5% | 10.8 | 20 | 30% |
| momentum_tilt | 16 | 10 | 62% | 39% | -10.6% | 18.4 | 7 | 43% |
| close_tilt | 20 | 11 | 55% | 34% | -20.0% | 17.0 | 9 | 22% |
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
| 30-45% | 464 | 47% | 36% | 2.2 |
| 45-60% | 26 | 54% | 53% | 2.0 |
| 60-75% | 24 | 54% | 64% | 1.8 |
| 75-100% | 69 | 84% | 84% | 1.4 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 356 | +0.90 | 0.24 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 195 so far) | 195 | +0.97 | 0.37 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.54 +- 0.28 (98); lead books below Pinnacle -0.59 +- 0.23 (258).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 9 | -2.45 | 1.68 |
| league_tilt | 18 | -1.78 | 1.83 |
| close_tilt | 18 | -1.64 | 1.56 |
| max_chance | 22 | -1.30 | 1.47 |
| tax_market | 33 | -1.08 | 1.00 |
| h2h_ticket_best | 40 | -0.97 | 0.64 |
| banker | 18 | -0.96 | 0.61 |
| floor_ticket | 31 | -0.86 | 0.50 |
| banker_double | 38 | -0.77 | 0.33 |
| fav_wide | 55 | -0.72 | 0.26 |
| power_ticket | 40 | -0.70 | 0.77 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| edge_first | 12 | -0.60 | 0.86 |
| actual | 48 | -0.60 | 0.64 |
| actual_best | 48 | -0.60 | 0.64 |
| fav_flat | 55 | -0.59 | 0.26 |
| prev_rule | 9 | -0.50 | 1.21 |
| lead_ticket_best | 34 | -0.48 | 0.63 |
| h2h_ticket | 40 | -0.39 | 0.81 |
| market | 29 | -0.13 | 1.13 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| lead_ticket | 25 | +0.08 | 1.08 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 19 | +0.63 | 0.35 |
| momentum_tilt | 14 | +1.18 | 0.78 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

377 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0352, average of all books 0.0355; paired absolute-error gain of the average over Pinnacle -0.0013 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 98 | -0.0033 | 0.0285 |
| betonlineag | 342 | +0.0004 | 0.0323 |
| pinnacle | 377 | +0.0033 | 0.0352 |
| betsson | 341 | +0.0030 | 0.0355 |
| nordicbet | 338 | +0.0031 | 0.0357 |
| winamax_de | 275 | +0.0024 | 0.0364 |
| coolbet | 258 | -0.0013 | 0.0365 |
| codere_it | 256 | -0.0010 | 0.0365 |
| betclic_fr | 223 | +0.0089 | 0.0366 |
| matchbook | 251 | -0.0007 | 0.0375 |
| gtbets | 250 | -0.0007 | 0.0376 |
| mybookieag | 165 | +0.0002 | 0.0377 |
| sport888 | 379 | +0.0003 | 0.0378 |
| onexbet | 391 | -0.0018 | 0.0386 |
| unibet_nl | 373 | -0.0035 | 0.0388 |
| everygame | 121 | +0.0100 | 0.0389 |
| williamhill | 331 | -0.0001 | 0.0389 |
| betfair_ex_eu | 334 | -0.0010 | 0.0392 |
| unibet_se | 393 | -0.0023 | 0.0398 |
| winamax_fr | 253 | +0.0097 | 0.0400 |
| leovegas_se | 404 | +0.0001 | 0.0401 |
| marathonbet | 272 | +0.0006 | 0.0405 |
| unibet_fr | 249 | +0.0147 | 0.0421 |
| tipico_de | 209 | +0.0161 | 0.0423 |
| pmu_fr | 251 | +0.0108 | 0.0444 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 854 | 0.956 | ok |
| Football | 547 | 0.962 | ok |
| Handball | 27 | 0.957 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 6 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 3 | 3 | 2 | +5.2 | 0.4 | 2 | 2 | 2 |
| safe_cal | safe_no_tennis | 3 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 2 | 1 | 1 | -2.2 | - | 1 | 1 | 1 |
| momentum_tilt | max_chance | 8 | 3 | 3 | +0.2 | 2.9 | 3 | 1 | 2 |
| close_tilt | max_chance | 10 | 5 | 4 | -1.9 | 1.8 | 4 | 1 | 3 |
| league_tilt | max_chance | 10 | 1 | 1 | -4.8 | - | 1 | 1 | 0 |
| max_chance | actual | 16 | 9 | 6 | -56.3 | 5.7 | 8 | 5 | 5 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 9 | 11.1 | 71 | 8.6 | 37.7% |
