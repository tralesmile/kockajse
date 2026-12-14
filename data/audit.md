# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 16 strategies with 20+ scored bets beats the tax; best is late_power at -2.0% after tax on 21 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 66 settled tickets (win rate 36%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 92% of runs end below the start and 75% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 42 | 1.1 | 1.39 | 72% | -4.7% |
| 1.60-2.24 | average | 42 | 1.1 | 1.71 | 58% | -6.9% |
| 2.00-2.80 | average | 42 | 1.9 | 2.12 | 46% | -10.0% |
| 2.50-3.50 | average | 42 | 2.1 | 2.59 | 38% | -11.8% |
| 1.30-1.82 | best | 42 | 1.1 | 1.44 | 72% | -0.9% |
| 1.60-2.24 | best | 42 | 1.6 | 1.79 | 59% | -1.8% |
| 2.00-2.80 | best | 42 | 2.3 | 2.23 | 48% | -2.7% |
| 2.50-3.50 | best | 42 | 2.5 | 2.78 | 39% | -3.1% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 406 different legs won 262 times against 250.4 expected; 337 different fully settled tickets won 193 against 171.7 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 69 | 19 | 21.8 |
| 45-70% | 189 | 113 | 109.7 |
| 70-100% | 148 | 130 | 119.0 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 42 | 2 | +0.20 | +0.20 | 0.14 | -0.01 |
| from 2026-12-01 | average | 2.80 | 14 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 42 | 7 | +0.33 | +0.30 | 0.15 | -0.11 |
| from 2026-12-01 | average | 2.65 | 14 | 3 | +0.20 | +0.16 | 0.09 | -0.13 |
| all days | best | 2.80 | 42 | 15 | +2.02 | +2.03 | 0.50 | -0.02 |
| from 2026-12-01 | best | 2.80 | 14 | 3 | +0.78 | +0.76 | 0.44 | -0.07 |
| all days | best | 2.65 | 42 | 21 | +2.56 | +2.57 | 0.55 | -0.17 |
| from 2026-12-01 | best | 2.65 | 14 | 5 | +1.23 | +1.21 | 0.61 | -0.22 |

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
| banker_double | 52 | 48 | 92% | 82% | +0.8% | 4.1 | 26 | 85% |
| fav_wide | 93 | 82 | 88% | 80% | +3.1% | 4.0 | 20 | 70% |
| fav_flat | 98 | 84 | 86% | 77% | -2.5% | 4.1 | 25 | 64% |
| late_power | 21 | 19 | 90% | 71% | +14.2% | 9.1 | 12 | 83% |
| banker | 26 | 23 | 88% | 71% | -4.2% | 7.0 | 26 | 88% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| late_wide | 64 | 51 | 80% | 68% | -7.2% | 6.0 | 21 | 48% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| floor_ticket | 39 | 31 | 79% | 64% | -1.9% | 8.2 | 20 | 60% |
| h2h_ticket | 69 | 52 | 75% | 64% | +9.3% | 7.9 | 32 | 56% |
| h2h_ticket_best | 82 | 61 | 74% | 64% | +4.9% | 7.1 | 32 | 50% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| power_value | 29 | 23 | 79% | 62% | -1.9% | 10.7 | 19 | 79% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| tax_market | 78 | 55 | 71% | 60% | +4.5% | 8.0 | 37 | 51% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| power_ticket | 97 | 67 | 69% | 59% | -5.1% | 6.6 | 40 | 40% |
| market | 89 | 60 | 67% | 57% | -2.0% | 7.4 | 41 | 44% |
| lead_ticket_best | 45 | 32 | 71% | 57% | -3.9% | 9.4 | 17 | 41% |
| actual_best | 90 | 60 | 67% | 56% | -5.3% | 7.4 | 40 | 40% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual | 93 | 61 | 66% | 55% | -9.1% | 7.1 | 41 | 39% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| max_chance | 26 | 19 | 73% | 54% | +1.3% | 12.6 | 12 | 50% |
| lead_ticket | 36 | 25 | 69% | 53% | -0.8% | 11.4 | 17 | 35% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| late_floor | 33 | 23 | 70% | 53% | -6.9% | 10.9 | 18 | 61% |
| league_tilt | 12 | 8 | 67% | 39% | -4.3% | 20.7 | 6 | 50% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.9% | 10.2 | 30 | 7% |
| value_ticket | 33 | 13 | 39% | 25% | +0.5% | 22.5 | 31 | 39% |
| momentum_tilt | 10 | 5 | 50% | 24% | -27.3% | 24.7 | 5 | 40% |
| close_tilt | 12 | 5 | 42% | 19% | -43.0% | 20.5 | 6 | 17% |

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
| 30-45% | 439 | 49% | 36% | 2.2 |
| 45-60% | 22 | 55% | 52% | 2.0 |
| 60-75% | 21 | 57% | 64% | 1.8 |
| 75-100% | 48 | 88% | 83% | 1.5 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 320 | +0.84 | 0.25 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 159 so far) | 159 | +0.86 | 0.40 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.50 +- 0.29 (90); lead books below Pinnacle -0.50 +- 0.23 (230).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 9 | -2.45 | 1.68 |
| tax_market | 30 | -1.31 | 1.08 |
| close_tilt | 10 | -0.99 | 2.11 |
| h2h_ticket_best | 32 | -0.84 | 0.77 |
| banker_double | 32 | -0.83 | 0.28 |
| banker | 15 | -0.79 | 0.45 |
| fav_wide | 44 | -0.78 | 0.29 |
| max_chance | 14 | -0.75 | 1.87 |
| floor_ticket | 25 | -0.72 | 0.44 |
| actual | 46 | -0.69 | 0.66 |
| actual_best | 46 | -0.69 | 0.66 |
| fav_flat | 46 | -0.69 | 0.28 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| power_ticket | 34 | -0.65 | 0.86 |
| edge_first | 12 | -0.60 | 0.86 |
| league_tilt | 10 | -0.52 | 2.61 |
| prev_rule | 9 | -0.50 | 1.21 |
| lead_ticket_best | 26 | -0.17 | 0.77 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| market | 25 | +0.10 | 1.26 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| h2h_ticket | 33 | +0.27 | 0.78 |
| value_ticket | 18 | +0.65 | 0.37 |
| lead_ticket | 19 | +0.87 | 0.92 |
| momentum_tilt | 8 | +1.83 | 1.10 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

339 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0339, average of all books 0.0345; paired absolute-error gain of the average over Pinnacle -0.0014 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 98 | -0.0033 | 0.0285 |
| betonlineag | 309 | -0.0002 | 0.0310 |
| pinnacle | 339 | +0.0028 | 0.0339 |
| betsson | 310 | +0.0023 | 0.0344 |
| betclic_fr | 203 | +0.0078 | 0.0344 |
| nordicbet | 307 | +0.0023 | 0.0345 |
| winamax_de | 252 | +0.0015 | 0.0348 |
| codere_it | 235 | -0.0021 | 0.0348 |
| coolbet | 236 | -0.0026 | 0.0349 |
| everygame | 110 | +0.0077 | 0.0352 |
| matchbook | 232 | -0.0019 | 0.0361 |
| mybookieag | 138 | -0.0002 | 0.0361 |
| gtbets | 222 | -0.0016 | 0.0366 |
| sport888 | 341 | -0.0001 | 0.0372 |
| onexbet | 353 | -0.0023 | 0.0373 |
| unibet_nl | 335 | -0.0043 | 0.0379 |
| betfair_ex_eu | 304 | -0.0017 | 0.0383 |
| williamhill | 296 | -0.0008 | 0.0383 |
| winamax_fr | 231 | +0.0089 | 0.0386 |
| unibet_se | 357 | -0.0030 | 0.0390 |
| marathonbet | 253 | -0.0003 | 0.0392 |
| leovegas_se | 368 | -0.0006 | 0.0392 |
| tipico_de | 190 | +0.0147 | 0.0404 |
| unibet_fr | 226 | +0.0141 | 0.0409 |
| pmu_fr | 227 | +0.0091 | 0.0423 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 801 | 0.956 | ok |
| Football | 514 | 0.962 | ok |
| Handball | 27 | 0.957 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_power | 5 | 1 | 1 | -9.0 | - | 1 | 0 | 1 |
| safe_momentum | safe_cal | 4 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 3 | +10.1 | 2.2 | 3 | 3 | 3 |
| momentum_tilt | max_chance | 6 | 3 | 2 | -0.2 | 4.9 | 2 | 1 | 2 |
| close_tilt | max_chance | 7 | 3 | 2 | -1.7 | 3.4 | 2 | 0 | 2 |
| league_tilt | max_chance | 7 | 1 | 0 | - | - | 0 | 0 | 0 |
| max_chance | actual | 13 | 6 | 3 | -49.3 | 2.0 | 5 | 4 | 3 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 6 | 11.2 | 75 | 8.8 | 37.8% |
