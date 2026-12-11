# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 13 strategies with 20+ scored bets beats the tax; best is late_wide at -2.8% after tax on 52 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 63 settled tickets (win rate 33%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 33, 93% of runs end below the start and 78% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 39 | 1.1 | 1.39 | 72% | -4.6% |
| 1.60-2.24 | average | 39 | 1.2 | 1.70 | 58% | -6.8% |
| 2.00-2.80 | average | 39 | 1.9 | 2.12 | 46% | -9.8% |
| 2.50-3.50 | average | 39 | 2.1 | 2.59 | 38% | -11.7% |
| 1.30-1.82 | best | 39 | 1.1 | 1.44 | 73% | -0.8% |
| 1.60-2.24 | best | 39 | 1.6 | 1.78 | 59% | -1.6% |
| 2.00-2.80 | best | 39 | 2.3 | 2.23 | 48% | -2.5% |
| 2.50-3.50 | best | 39 | 2.5 | 2.79 | 39% | -3.0% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 367 different legs won 231 times against 223.7 expected; 304 different fully settled tickets won 169 against 152.0 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 66 | 17 | 20.9 |
| 45-70% | 172 | 102 | 99.3 |
| 70-100% | 129 | 112 | 103.5 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 39 | 2 | +0.21 | +0.22 | 0.15 | -0.01 |
| from 2026-12-01 | average | 2.80 | 11 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 39 | 6 | +0.33 | +0.31 | 0.16 | -0.11 |
| from 2026-12-01 | average | 2.65 | 11 | 2 | +0.18 | +0.13 | 0.09 | -0.14 |
| all days | best | 2.80 | 39 | 14 | +2.14 | +2.14 | 0.53 | -0.02 |
| from 2026-12-01 | best | 2.80 | 11 | 2 | +0.85 | +0.82 | 0.55 | -0.06 |
| all days | best | 2.65 | 39 | 20 | +2.65 | +2.67 | 0.58 | -0.16 |
| from 2026-12-01 | best | 2.65 | 11 | 4 | +1.21 | +1.19 | 0.72 | -0.18 |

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
| banker_double | 46 | 42 | 91% | 80% | -0.3% | 4.6 | 23 | 83% |
| fav_wide | 88 | 77 | 88% | 79% | +2.5% | 4.3 | 18 | 67% |
| fav_flat | 93 | 79 | 85% | 76% | -3.4% | 4.3 | 23 | 61% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| banker | 23 | 20 | 87% | 68% | -5.8% | 7.8 | 23 | 87% |
| floor_ticket | 34 | 28 | 82% | 66% | +2.0% | 8.4 | 17 | 65% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| late_wide | 52 | 41 | 79% | 66% | -8.9% | 6.8 | 18 | 50% |
| late_power | 17 | 15 | 88% | 66% | +10.3% | 11.0 | 9 | 78% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket_best | 75 | 56 | 75% | 64% | +5.4% | 7.4 | 29 | 52% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| h2h_ticket | 63 | 46 | 73% | 61% | +5.4% | 8.4 | 29 | 52% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| power_value | 27 | 21 | 78% | 59% | -3.0% | 11.5 | 18 | 78% |
| lead_ticket_best | 38 | 28 | 74% | 58% | -1.0% | 9.9 | 14 | 50% |
| tax_market | 72 | 49 | 68% | 57% | +0.7% | 8.5 | 34 | 47% |
| power_ticket | 90 | 60 | 67% | 56% | -8.8% | 7.0 | 37 | 35% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual_best | 87 | 57 | 66% | 55% | -5.8% | 7.6 | 37 | 35% |
| actual | 90 | 58 | 64% | 54% | -9.7% | 7.3 | 38 | 34% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| market | 82 | 53 | 65% | 54% | -5.7% | 7.9 | 38 | 39% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| lead_ticket | 30 | 20 | 67% | 49% | -5.6% | 12.7 | 14 | 29% |
| late_floor | 27 | 17 | 63% | 44% | -16.1% | 12.7 | 15 | 53% |
| max_chance | 20 | 13 | 65% | 43% | -13.5% | 14.8 | 9 | 33% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.9% | 10.2 | 30 | 7% |
| value_ticket | 30 | 11 | 37% | 22% | -8.7% | 22.8 | 28 | 36% |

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
| 30-45% | 405 | 46% | 36% | 2.3 |
| 45-60% | 20 | 50% | 52% | 2.0 |
| 60-75% | 18 | 61% | 64% | 1.8 |
| 75-100% | 27 | 78% | 82% | 1.9 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 285 | +0.85 | 0.26 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 124 so far) | 124 | +0.92 | 0.47 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.54 +- 0.31 (82); lead books below Pinnacle -0.61 +- 0.24 (203).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| max_chance | 9 | -2.85 | 2.13 |
| tax_market | 25 | -2.30 | 1.08 |
| h2h_ticket_best | 27 | -1.60 | 0.67 |
| lead_ticket_best | 21 | -1.13 | 0.54 |
| power_ticket | 29 | -1.08 | 0.82 |
| market | 20 | -0.78 | 1.35 |
| actual | 44 | -0.75 | 0.69 |
| actual_best | 44 | -0.75 | 0.69 |
| banker_double | 27 | -0.72 | 0.31 |
| floor_ticket | 20 | -0.72 | 0.53 |
| fav_wide | 39 | -0.71 | 0.31 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| fav_flat | 41 | -0.61 | 0.30 |
| edge_first | 12 | -0.60 | 0.86 |
| banker | 12 | -0.54 | 0.51 |
| prev_rule | 9 | -0.50 | 1.21 |
| h2h_ticket | 28 | -0.32 | 0.73 |
| veto_ticket | 14 | -0.11 | 0.91 |
| lead_ticket | 14 | -0.08 | 0.58 |
| value_single | 55 | -0.03 | 0.31 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 15 | +0.77 | 0.44 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

304 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0342, average of all books 0.0345; paired absolute-error gain of the average over Pinnacle -0.0013 +- 0.0005.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 97 | -0.0033 | 0.0287 |
| betonlineag | 274 | +0.0006 | 0.0305 |
| mybookieag | 125 | +0.0024 | 0.0338 |
| winamax_de | 233 | +0.0025 | 0.0340 |
| betsson | 281 | +0.0032 | 0.0341 |
| codere_it | 214 | -0.0010 | 0.0341 |
| nordicbet | 278 | +0.0032 | 0.0342 |
| pinnacle | 304 | +0.0035 | 0.0342 |
| coolbet | 214 | -0.0017 | 0.0346 |
| betclic_fr | 189 | +0.0079 | 0.0347 |
| gtbets | 204 | -0.0004 | 0.0358 |
| everygame | 104 | +0.0082 | 0.0359 |
| matchbook | 212 | -0.0009 | 0.0360 |
| sport888 | 308 | +0.0006 | 0.0368 |
| onexbet | 323 | -0.0014 | 0.0369 |
| unibet_nl | 298 | -0.0034 | 0.0375 |
| williamhill | 268 | -0.0001 | 0.0377 |
| winamax_fr | 213 | +0.0099 | 0.0378 |
| betfair_ex_eu | 277 | -0.0007 | 0.0387 |
| unibet_se | 320 | -0.0024 | 0.0387 |
| leovegas_se | 331 | +0.0001 | 0.0390 |
| marathonbet | 232 | +0.0005 | 0.0391 |
| unibet_fr | 209 | +0.0152 | 0.0404 |
| tipico_de | 172 | +0.0143 | 0.0412 |
| pmu_fr | 209 | +0.0105 | 0.0420 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 721 | 0.956 | ok |
| Football | 461 | 0.962 | ok |
| Handball | 24 | 0.956 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_power | 2 | 1 | 1 | -9.0 | - | 1 | 0 | 1 |
| safe_momentum | safe_cal | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 1 | 1 | 0 | - | - | 0 | 0 | 0 |
| momentum_tilt | max_chance | 3 | 1 | 0 | - | - | 0 | 0 | 0 |
| close_tilt | max_chance | 4 | 1 | 0 | - | - | 0 | 0 | 0 |
| league_tilt | max_chance | 4 | 0 | 0 | - | - | 0 | 0 | 0 |
| max_chance | actual | 10 | 3 | 0 | - | - | 2 | 1 | 0 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 3 | 10.3 | 59 | 7.3 | 37.7% |
