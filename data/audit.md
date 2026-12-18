# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 19 strategies with 20+ scored bets beats the tax; best is late_power at -1.9% after tax on 21 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 70 settled tickets (win rate 39%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 92% of runs end below the start and 75% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 46 | 1.1 | 1.38 | 72% | -4.8% |
| 1.60-2.24 | average | 46 | 1.2 | 1.70 | 58% | -7.0% |
| 2.00-2.80 | average | 46 | 1.9 | 2.12 | 46% | -10.0% |
| 2.50-3.50 | average | 46 | 2.1 | 2.59 | 37% | -11.9% |
| 1.30-1.82 | best | 46 | 1.1 | 1.44 | 73% | -1.0% |
| 1.60-2.24 | best | 46 | 1.6 | 1.79 | 59% | -1.9% |
| 2.00-2.80 | best | 46 | 2.3 | 2.24 | 48% | -2.8% |
| 2.50-3.50 | best | 46 | 2.5 | 2.78 | 39% | -3.3% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 465 different legs won 302 times against 291.0 expected; 391 different fully settled tickets won 225 against 201.8 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 72 | 21 | 22.8 |
| 45-70% | 214 | 126 | 123.9 |
| 70-100% | 179 | 155 | 144.3 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 46 | 3 | +0.26 | +0.27 | 0.16 | +0.03 |
| from 2026-12-01 | average | 2.80 | 18 | 1 | +0.19 | +0.23 | 0.23 | +0.09 |
| all days | average | 2.65 | 46 | 8 | +0.38 | +0.37 | 0.16 | -0.06 |
| from 2026-12-01 | average | 2.65 | 18 | 4 | +0.34 | +0.36 | 0.23 | -0.01 |
| all days | best | 2.80 | 46 | 17 | +1.99 | +2.02 | 0.46 | +0.01 |
| from 2026-12-01 | best | 2.80 | 18 | 5 | +0.97 | +1.01 | 0.42 | +0.02 |
| all days | best | 2.65 | 46 | 24 | +2.56 | +2.57 | 0.52 | -0.20 |
| from 2026-12-01 | best | 2.65 | 18 | 8 | +1.52 | +1.52 | 0.59 | -0.28 |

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
| banker_double | 59 | 54 | 92% | 82% | -0.1% | 4.0 | 29 | 83% |
| fav_wide | 109 | 96 | 88% | 81% | +2.4% | 3.7 | 23 | 65% |
| fav_flat | 112 | 97 | 87% | 79% | -1.8% | 3.7 | 27 | 63% |
| banker | 30 | 27 | 90% | 74% | -2.3% | 6.1 | 30 | 90% |
| late_wide | 76 | 63 | 83% | 73% | -4.2% | 5.2 | 23 | 52% |
| late_power | 21 | 19 | 90% | 71% | +14.2% | 9.1 | 12 | 83% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| h2h_ticket_best | 93 | 70 | 75% | 66% | +5.9% | 6.5 | 36 | 50% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| floor_ticket | 47 | 37 | 79% | 65% | -3.1% | 7.6 | 24 | 58% |
| h2h_ticket | 78 | 59 | 76% | 65% | +10.9% | 7.5 | 36 | 56% |
| power_value | 30 | 24 | 80% | 63% | -1.7% | 10.4 | 20 | 80% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| lead_ticket_best | 56 | 41 | 73% | 60% | -0.5% | 8.3 | 21 | 43% |
| power_ticket | 108 | 75 | 69% | 60% | -4.8% | 6.2 | 44 | 41% |
| tax_market | 85 | 60 | 71% | 60% | +4.6% | 7.7 | 40 | 50% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| actual_best | 94 | 63 | 67% | 57% | -5.9% | 7.1 | 44 | 43% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual | 97 | 64 | 66% | 56% | -9.6% | 6.9 | 45 | 42% |
| market | 97 | 64 | 66% | 56% | -4.0% | 7.1 | 45 | 42% |
| late_floor | 41 | 29 | 71% | 56% | -6.5% | 9.6 | 22 | 59% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| league_tilt | 23 | 17 | 74% | 54% | +4.6% | 13.7 | 10 | 50% |
| max_chance | 36 | 25 | 69% | 53% | -2.9% | 11.2 | 16 | 44% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| lead_ticket | 44 | 28 | 64% | 49% | -9.1% | 10.7 | 21 | 29% |
| momentum_tilt | 18 | 11 | 61% | 39% | -11.4% | 17.6 | 8 | 38% |
| close_tilt | 22 | 12 | 55% | 35% | -21.3% | 16.1 | 10 | 20% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 35 | 14 | 40% | 26% | +2.4% | 22.0 | 33 | 39% |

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
| 30-45% | 475 | 47% | 36% | 2.2 |
| 45-60% | 27 | 52% | 53% | 2.0 |
| 60-75% | 25 | 56% | 64% | 1.8 |
| 75-100% | 76 | 86% | 85% | 1.4 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 372 | +0.89 | 0.23 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 211 so far) | 211 | +0.93 | 0.35 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.54 +- 0.28 (98); lead books below Pinnacle -0.50 +- 0.22 (274).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 10 | -2.29 | 1.51 |
| league_tilt | 20 | -1.72 | 1.64 |
| close_tilt | 19 | -1.48 | 1.49 |
| max_chance | 24 | -1.29 | 1.34 |
| tax_market | 35 | -1.14 | 0.94 |
| banker | 19 | -0.96 | 0.57 |
| h2h_ticket_best | 43 | -0.93 | 0.60 |
| banker_double | 40 | -0.72 | 0.32 |
| floor_ticket | 33 | -0.70 | 0.48 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| fav_wide | 61 | -0.61 | 0.25 |
| actual | 49 | -0.60 | 0.62 |
| actual_best | 49 | -0.60 | 0.62 |
| edge_first | 12 | -0.60 | 0.86 |
| prev_rule | 9 | -0.50 | 1.21 |
| fav_flat | 61 | -0.49 | 0.24 |
| h2h_ticket | 42 | -0.48 | 0.77 |
| lead_ticket_best | 37 | -0.47 | 0.59 |
| power_ticket | 43 | -0.44 | 0.74 |
| market | 29 | -0.13 | 1.13 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| lead_ticket | 27 | +0.31 | 1.02 |
| value_ticket | 20 | +0.84 | 0.39 |
| momentum_tilt | 16 | +0.88 | 0.71 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

393 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0348, average of all books 0.0351; paired absolute-error gain of the average over Pinnacle -0.0013 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 98 | -0.0033 | 0.0285 |
| betonlineag | 355 | -0.0003 | 0.0322 |
| pinnacle | 393 | +0.0028 | 0.0348 |
| betsson | 356 | +0.0022 | 0.0353 |
| nordicbet | 352 | +0.0023 | 0.0354 |
| winamax_de | 281 | +0.0022 | 0.0361 |
| betclic_fr | 235 | +0.0078 | 0.0361 |
| coolbet | 272 | -0.0024 | 0.0362 |
| codere_it | 259 | -0.0010 | 0.0364 |
| matchbook | 264 | -0.0019 | 0.0371 |
| mybookieag | 168 | +0.0001 | 0.0374 |
| gtbets | 254 | -0.0008 | 0.0375 |
| sport888 | 395 | -0.0004 | 0.0375 |
| onexbet | 407 | -0.0024 | 0.0383 |
| unibet_nl | 389 | -0.0042 | 0.0385 |
| williamhill | 347 | -0.0010 | 0.0386 |
| betfair_ex_eu | 350 | -0.0018 | 0.0388 |
| everygame | 121 | +0.0100 | 0.0389 |
| unibet_se | 400 | -0.0024 | 0.0395 |
| winamax_fr | 259 | +0.0096 | 0.0396 |
| leovegas_se | 421 | -0.0005 | 0.0397 |
| marathonbet | 285 | -0.0001 | 0.0400 |
| unibet_fr | 264 | +0.0134 | 0.0414 |
| tipico_de | 213 | +0.0163 | 0.0422 |
| pmu_fr | 256 | +0.0108 | 0.0440 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 879 | 0.956 | ok |
| Football | 557 | 0.962 | ok |
| Handball | 27 | 0.957 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 2 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 2 | 1 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 7 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 4 | 4 | 3 | +4.4 | 0.8 | 2 | 2 | 2 |
| safe_cal | safe_no_tennis | 4 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 3 | 1 | 1 | -2.2 | - | 1 | 1 | 1 |
| momentum_tilt | max_chance | 9 | 4 | 3 | +0.2 | 2.9 | 3 | 1 | 2 |
| close_tilt | max_chance | 11 | 6 | 5 | -0.8 | 1.8 | 5 | 1 | 3 |
| league_tilt | max_chance | 11 | 2 | 1 | -4.8 | - | 1 | 1 | 0 |
| max_chance | actual | 17 | 10 | 7 | -56.4 | 4.8 | 9 | 5 | 6 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 10 | 11.2 | 71 | 8.9 | 37.7% |
