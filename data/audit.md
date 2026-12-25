# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 24 strategies with 20+ scored bets beats the tax; best is late_power at -1.7% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 76 settled tickets (win rate 43%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 36, 91% of runs end below the start and 70% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 52 | 1.1 | 1.38 | 72% | -4.6% |
| 1.60-2.24 | average | 52 | 1.2 | 1.71 | 58% | -6.8% |
| 2.00-2.80 | average | 52 | 1.9 | 2.12 | 46% | -9.8% |
| 2.50-3.50 | average | 52 | 2.1 | 2.61 | 37% | -11.6% |
| 1.30-1.82 | best | 52 | 1.1 | 1.44 | 73% | -0.8% |
| 1.60-2.24 | best | 52 | 1.6 | 1.79 | 59% | -1.8% |
| 2.00-2.80 | best | 52 | 2.3 | 2.25 | 47% | -2.6% |
| 2.50-3.50 | best | 52 | 2.6 | 2.77 | 39% | -3.1% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 553 different legs won 371 times against 353.4 expected; 474 different fully settled tickets won 280 against 253.0 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 76 | 23 | 24.2 |
| 45-70% | 252 | 149 | 147.0 |
| 70-100% | 225 | 199 | 182.3 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 52 | 5 | +0.41 | +0.42 | 0.21 | +0.02 |
| from 2026-12-01 | average | 2.80 | 24 | 3 | +0.53 | +0.55 | 0.38 | +0.06 |
| all days | average | 2.65 | 52 | 10 | +0.55 | +0.56 | 0.22 | -0.07 |
| from 2026-12-01 | average | 2.65 | 24 | 6 | +0.73 | +0.77 | 0.40 | -0.04 |
| all days | best | 2.80 | 52 | 18 | +1.79 | +1.82 | 0.42 | +0.01 |
| from 2026-12-01 | best | 2.80 | 24 | 6 | +0.78 | +0.85 | 0.33 | +0.02 |
| all days | best | 2.65 | 52 | 27 | +2.41 | +2.42 | 0.47 | -0.28 |
| from 2026-12-01 | best | 2.65 | 24 | 11 | +1.47 | +1.46 | 0.48 | -0.43 |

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
| banker | 36 | 33 | 92% | 78% | -0.3% | 5.1 | 36 | 92% |
| late_wide | 100 | 84 | 84% | 76% | -3.7% | 4.3 | 30 | 57% |
| late_power | 23 | 21 | 91% | 73% | +13.9% | 8.3 | 14 | 86% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| h2h_ticket_best | 109 | 84 | 77% | 68% | +7.4% | 5.8 | 41 | 51% |
| power_value | 36 | 30 | 83% | 68% | +2.8% | 8.9 | 24 | 83% |
| floor_ticket | 58 | 46 | 79% | 67% | -2.0% | 6.7 | 30 | 60% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 91 | 67 | 74% | 64% | +7.5% | 7.1 | 41 | 51% |
| safe_momentum | 11 | 10 | 91% | 62% | -3.3% | 9.7 | 11 | 91% |
| lead_ticket_best | 71 | 52 | 73% | 62% | -1.2% | 7.3 | 26 | 38% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| power_ticket | 122 | 86 | 70% | 62% | -3.6% | 5.8 | 49 | 43% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| safe_cal | 14 | 12 | 86% | 60% | -9.1% | 10.3 | 14 | 86% |
| tax_market | 98 | 68 | 69% | 60% | +3.2% | 7.2 | 46 | 46% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| actual_best | 99 | 68 | 69% | 59% | -5.3% | 6.8 | 49 | 49% |
| actual | 103 | 70 | 68% | 58% | -8.8% | 6.5 | 51 | 49% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| league_tilt | 36 | 26 | 72% | 56% | +2.3% | 11.1 | 15 | 47% |
| market | 109 | 70 | 64% | 55% | -6.6% | 6.8 | 50 | 40% |
| max_chance | 48 | 33 | 69% | 55% | -3.2% | 9.8 | 21 | 43% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| lead_ticket | 57 | 37 | 65% | 52% | -7.6% | 9.3 | 26 | 27% |
| late_floor | 51 | 33 | 65% | 51% | -14.4% | 9.0 | 27 | 52% |
| close_tilt | 35 | 23 | 66% | 49% | -6.6% | 11.9 | 15 | 40% |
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
| 30-45% | 525 | 46% | 36% | 2.3 |
| 45-60% | 36 | 53% | 52% | 2.2 |
| 60-75% | 31 | 55% | 63% | 1.8 |
| 75-100% | 131 | 92% | 87% | 1.3 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 426 | +0.87 | 0.19 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 265 so far) | 265 | +0.89 | 0.23 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.56 +- 0.25 (111); lead books below Pinnacle -0.52 +- 0.20 (315).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| tax_market | 40 | -1.09 | 0.84 |
| max_chance | 30 | -1.01 | 1.10 |
| banker | 23 | -0.91 | 0.49 |
| league_tilt | 28 | -0.86 | 1.21 |
| close_tilt | 28 | -0.83 | 1.06 |
| h2h_ticket_best | 54 | -0.71 | 0.50 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| banker_double | 48 | -0.66 | 0.28 |
| floor_ticket | 41 | -0.65 | 0.41 |
| edge_first | 12 | -0.60 | 0.86 |
| fav_wide | 81 | -0.59 | 0.22 |
| actual_best | 51 | -0.58 | 0.60 |
| actual | 52 | -0.55 | 0.59 |
| fav_flat | 80 | -0.53 | 0.22 |
| prev_rule | 9 | -0.50 | 1.21 |
| safe_cal | 9 | -0.43 | 1.00 |
| h2h_ticket | 47 | -0.34 | 0.70 |
| power_ticket | 50 | -0.20 | 0.66 |
| lead_ticket_best | 44 | -0.19 | 0.51 |
| safe_110 | 9 | -0.16 | 0.72 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| market | 36 | +0.04 | 0.93 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 24 | +0.38 | 0.42 |
| lead_ticket | 31 | +0.48 | 0.89 |
| momentum_tilt | 23 | +0.93 | 0.57 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

451 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0336, average of all books 0.0338; paired absolute-error gain of the average over Pinnacle -0.0011 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 101 | -0.0035 | 0.0282 |
| betonlineag | 420 | -0.0013 | 0.0317 |
| pinnacle | 451 | +0.0028 | 0.0336 |
| betsson | 399 | +0.0018 | 0.0349 |
| nordicbet | 394 | +0.0019 | 0.0350 |
| mybookieag | 211 | -0.0000 | 0.0358 |
| coolbet | 306 | -0.0031 | 0.0359 |
| winamax_de | 318 | +0.0007 | 0.0360 |
| betclic_fr | 260 | +0.0062 | 0.0361 |
| codere_it | 292 | -0.0020 | 0.0363 |
| matchbook | 297 | -0.0028 | 0.0364 |
| sport888 | 464 | -0.0004 | 0.0368 |
| gtbets | 310 | -0.0017 | 0.0368 |
| onexbet | 469 | -0.0031 | 0.0376 |
| unibet_nl | 460 | -0.0041 | 0.0377 |
| williamhill | 390 | -0.0019 | 0.0382 |
| unibet_se | 474 | -0.0024 | 0.0388 |
| leovegas_se | 496 | -0.0002 | 0.0389 |
| everygame | 138 | +0.0075 | 0.0389 |
| winamax_fr | 296 | +0.0081 | 0.0392 |
| marathonbet | 319 | -0.0012 | 0.0394 |
| betfair_ex_eu | 401 | -0.0018 | 0.0399 |
| unibet_fr | 302 | +0.0120 | 0.0406 |
| tipico_de | 239 | +0.0147 | 0.0412 |
| pmu_fr | 293 | +0.0099 | 0.0435 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 1000 | 0.956 | ok |
| Football | 609 | 0.961 | ok |
| Handball | 41 | 0.959 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 8 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 8 | 1 | 1 | +4.2 | - | 1 | 1 | 1 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 11 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 10 | 9 | 9 | +4.9 | 1.2 | 9 | 9 | 9 |
| safe_cal | safe_no_tennis | 10 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_deep | safe_cal | 0 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 9 | 5 | 5 | -1.7 | 0.7 | 5 | 5 | 5 |
| momentum_tilt | max_chance | 13 | 5 | 5 | -0.6 | 1.7 | 5 | 1 | 2 |
| close_tilt | max_chance | 17 | 7 | 7 | -1.3 | 1.3 | 7 | 3 | 3 |
| league_tilt | max_chance | 17 | 3 | 3 | -2.3 | 1.9 | 3 | 2 | 1 |
| max_chance | actual | 23 | 16 | 13 | -55.0 | 2.7 | 14 | 7 | 11 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 17 | 9.6 | 68 | 8.6 | 38.2% |
