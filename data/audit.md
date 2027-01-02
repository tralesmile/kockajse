# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 30 strategies with 20+ scored bets beats the tax; best is late_power at -1.7% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 84 settled tickets (win rate 44%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 93% of runs end below the start and 74% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 60 | 1.1 | 1.38 | 72% | -4.9% |
| 1.60-2.24 | average | 60 | 1.2 | 1.71 | 58% | -7.1% |
| 2.00-2.80 | average | 60 | 1.9 | 2.12 | 46% | -10.0% |
| 2.50-3.50 | average | 60 | 2.1 | 2.62 | 37% | -12.0% |
| 1.30-1.82 | best | 60 | 1.1 | 1.44 | 72% | -1.1% |
| 1.60-2.24 | best | 60 | 1.6 | 1.78 | 59% | -2.1% |
| 2.00-2.80 | best | 60 | 2.3 | 2.25 | 47% | -3.0% |
| 2.50-3.50 | best | 60 | 2.5 | 2.75 | 39% | -3.5% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 650 different legs won 438 times against 416.8 expected; 558 different fully settled tickets won 328 against 296.0 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 80 | 25 | 25.6 |
| 45-70% | 310 | 189 | 180.4 |
| 70-100% | 260 | 224 | 210.9 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 60 | 5 | +0.35 | +0.36 | 0.18 | +0.02 |
| from 2026-12-01 | average | 2.80 | 32 | 3 | +0.40 | +0.41 | 0.29 | +0.04 |
| all days | average | 2.65 | 60 | 14 | +0.59 | +0.58 | 0.19 | -0.14 |
| from 2026-12-01 | average | 2.65 | 32 | 10 | +0.75 | +0.76 | 0.31 | -0.17 |
| all days | best | 2.80 | 60 | 19 | +1.61 | +1.64 | 0.37 | +0.00 |
| from 2026-12-01 | best | 2.80 | 32 | 7 | +0.70 | +0.74 | 0.27 | +0.00 |
| all days | best | 2.65 | 60 | 28 | +2.15 | +2.16 | 0.42 | -0.25 |
| from 2026-12-01 | best | 2.65 | 32 | 12 | +1.21 | +1.21 | 0.38 | -0.33 |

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
| fav_wide | 141 | 127 | 90% | 84% | +4.1% | 3.0 | 33 | 73% |
| fav_flat | 142 | 127 | 89% | 83% | +1.3% | 3.0 | 37 | 73% |
| banker_double | 86 | 78 | 91% | 83% | -0.7% | 3.5 | 43 | 81% |
| late_wide | 107 | 90 | 84% | 76% | -3.7% | 4.2 | 34 | 59% |
| banker | 44 | 38 | 86% | 73% | -6.0% | 5.7 | 44 | 86% |
| late_power | 23 | 21 | 91% | 73% | +13.9% | 8.3 | 14 | 86% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| h2h_ticket_best | 126 | 99 | 79% | 71% | +11.2% | 5.4 | 49 | 55% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| power_value | 36 | 30 | 83% | 68% | +2.8% | 8.9 | 24 | 83% |
| h2h_ticket | 108 | 83 | 77% | 68% | +13.3% | 6.3 | 49 | 57% |
| floor_ticket | 74 | 57 | 77% | 66% | -4.6% | 6.2 | 38 | 61% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| power_ticket | 142 | 102 | 72% | 64% | -1.2% | 5.3 | 57 | 44% |
| lead_ticket_best | 88 | 64 | 73% | 63% | +0.9% | 6.8 | 34 | 41% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| tax_market | 114 | 79 | 69% | 60% | +3.6% | 6.7 | 54 | 46% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| lead_ticket | 74 | 52 | 70% | 59% | +2.2% | 8.0 | 34 | 38% |
| safe_momentum | 17 | 14 | 82% | 59% | -12.2% | 10.2 | 17 | 82% |
| actual_best | 107 | 72 | 67% | 58% | -8.3% | 6.5 | 57 | 49% |
| actual | 111 | 74 | 67% | 57% | -11.5% | 6.2 | 59 | 49% |
| market | 125 | 82 | 66% | 57% | -3.9% | 6.3 | 58 | 43% |
| league_tilt | 53 | 37 | 70% | 56% | -0.4% | 9.4 | 23 | 43% |
| max_chance | 66 | 45 | 68% | 56% | -3.9% | 8.4 | 29 | 41% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| late_floor | 63 | 43 | 68% | 56% | -10.3% | 7.8 | 33 | 55% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| safe_110 | 17 | 13 | 76% | 53% | -15.2% | 11.8 | 17 | 76% |
| safe_no_tennis | 17 | 13 | 76% | 53% | -19.2% | 11.2 | 17 | 76% |
| safe_cal | 22 | 16 | 73% | 52% | -22.7% | 10.3 | 22 | 73% |
| close_tilt | 52 | 34 | 65% | 52% | -6.6% | 9.8 | 23 | 39% |
| safe_maximin | 16 | 12 | 75% | 51% | -21.0% | 11.8 | 16 | 75% |
| momentum_tilt | 43 | 28 | 65% | 50% | -7.4% | 10.7 | 18 | 39% |
| safe_prop | 15 | 11 | 73% | 48% | -22.2% | 12.5 | 15 | 73% |
| safe_nospread | 15 | 11 | 73% | 48% | -22.5% | 12.5 | 15 | 73% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 45 | 19 | 42% | 29% | +7.0% | 19.3 | 42 | 40% |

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
| 30-45% | 605 | 46% | 36% | 2.2 |
| 45-60% | 41 | 56% | 52% | 2.2 |
| 60-75% | 50 | 46% | 65% | 1.8 |
| 75-100% | 199 | 81% | 87% | 1.2 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 503 | +0.78 | 0.17 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 342 so far) | 342 | +0.76 | 0.20 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.52 +- 0.22 (133); lead books below Pinnacle -0.50 +- 0.18 (370).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| tax_market | 49 | -1.22 | 0.73 |
| h2h_ticket_best | 70 | -0.70 | 0.42 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| edge_first | 12 | -0.60 | 0.86 |
| fav_wide | 87 | -0.56 | 0.21 |
| prev_rule | 9 | -0.50 | 1.21 |
| fav_flat | 86 | -0.50 | 0.21 |
| banker_double | 61 | -0.48 | 0.25 |
| h2h_ticket | 62 | -0.47 | 0.57 |
| banker | 31 | -0.41 | 0.40 |
| floor_ticket | 56 | -0.41 | 0.33 |
| league_tilt | 44 | -0.39 | 0.81 |
| close_tilt | 44 | -0.38 | 0.73 |
| actual_best | 57 | -0.37 | 0.54 |
| actual | 58 | -0.35 | 0.53 |
| lead_ticket_best | 60 | -0.35 | 0.40 |
| max_chance | 47 | -0.32 | 0.74 |
| market | 43 | -0.12 | 0.80 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| lead_ticket | 46 | -0.02 | 0.65 |
| safe_110 | 14 | +0.00 | 0.48 |
| power_ticket | 63 | +0.01 | 0.54 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 28 | +0.27 | 0.39 |
| safe_cal | 15 | +0.30 | 0.65 |
| safe_maximin | 13 | +0.43 | 0.39 |
| safe_prop | 11 | +0.59 | 0.43 |
| safe_momentum | 12 | +0.81 | 0.30 |
| safe_nospread | 10 | +0.84 | 0.36 |
| momentum_tilt | 36 | +0.89 | 0.42 |
| safe_no_tennis | 12 | +0.97 | 0.31 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

529 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0328, average of all books 0.0330; paired absolute-error gain of the average over Pinnacle -0.0010 +- 0.0003.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 119 | -0.0019 | 0.0291 |
| betonlineag | 499 | -0.0012 | 0.0315 |
| pinnacle | 529 | +0.0026 | 0.0328 |
| betsson | 471 | +0.0022 | 0.0341 |
| nordicbet | 464 | +0.0024 | 0.0342 |
| mybookieag | 260 | +0.0002 | 0.0348 |
| coolbet | 367 | -0.0025 | 0.0350 |
| matchbook | 357 | -0.0025 | 0.0351 |
| winamax_de | 369 | +0.0006 | 0.0353 |
| betclic_fr | 305 | +0.0059 | 0.0354 |
| gtbets | 376 | -0.0022 | 0.0355 |
| codere_it | 347 | -0.0018 | 0.0355 |
| sport888 | 547 | -0.0003 | 0.0357 |
| unibet_nl | 543 | -0.0034 | 0.0367 |
| onexbet | 543 | -0.0028 | 0.0368 |
| williamhill | 460 | -0.0017 | 0.0370 |
| unibet_se | 557 | -0.0018 | 0.0379 |
| leovegas_se | 580 | +0.0005 | 0.0379 |
| everygame | 173 | +0.0067 | 0.0380 |
| winamax_fr | 347 | +0.0074 | 0.0381 |
| marathonbet | 379 | -0.0001 | 0.0382 |
| betfair_ex_eu | 466 | -0.0018 | 0.0384 |
| unibet_fr | 356 | +0.0109 | 0.0391 |
| tipico_de | 293 | +0.0153 | 0.0404 |
| pmu_fr | 346 | +0.0106 | 0.0426 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 1178 | 0.957 | ok |
| Football | 700 | 0.961 | ok |
| Handball | 41 | 0.959 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 16 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 16 | 3 | 2 | +2.6 | 1.6 | 2 | 2 | 2 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 18 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 18 | 15 | 13 | +6.3 | 1.4 | 14 | 12 | 12 |
| safe_cal | safe_no_tennis | 18 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_deep | safe_cal | 5 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_sure | safe_cal | 6 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 17 | 6 | 5 | -1.7 | 0.7 | 5 | 5 | 5 |
| momentum_tilt | max_chance | 20 | 10 | 9 | -0.1 | 1.0 | 9 | 3 | 4 |
| close_tilt | max_chance | 25 | 9 | 9 | -1.6 | 1.1 | 9 | 4 | 4 |
| league_tilt | max_chance | 25 | 4 | 4 | -3.0 | 1.5 | 4 | 2 | 1 |
| max_chance | actual | 31 | 24 | 21 | -53.4 | 2.1 | 22 | 10 | 15 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 25 | 9.0 | 70 | 8.9 | 37.7% |
