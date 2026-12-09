# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -1.9% after tax on 43 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 61 settled tickets (win rate 34%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 91% of runs end below the start and 74% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 37 | 1.1 | 1.38 | 72% | -4.5% |
| 1.60-2.24 | average | 37 | 1.2 | 1.70 | 59% | -6.7% |
| 2.00-2.80 | average | 37 | 1.9 | 2.12 | 46% | -9.7% |
| 2.50-3.50 | average | 37 | 2.1 | 2.59 | 38% | -11.7% |
| 1.30-1.82 | best | 37 | 1.1 | 1.45 | 73% | -0.6% |
| 1.60-2.24 | best | 37 | 1.6 | 1.78 | 59% | -1.5% |
| 2.00-2.80 | best | 37 | 2.3 | 2.22 | 48% | -2.4% |
| 2.50-3.50 | best | 37 | 2.5 | 2.80 | 39% | -2.9% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 338 different legs won 215 times against 205.1 expected; 276 different fully settled tickets won 156 against 137.3 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 64 | 17 | 20.1 |
| 45-70% | 151 | 92 | 86.3 |
| 70-100% | 123 | 106 | 98.7 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 37 | 2 | +0.23 | +0.23 | 0.16 | -0.01 |
| from 2026-12-01 | average | 2.80 | 9 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 37 | 6 | +0.35 | +0.32 | 0.17 | -0.11 |
| from 2026-12-01 | average | 2.65 | 9 | 2 | +0.22 | +0.16 | 0.11 | -0.18 |
| all days | best | 2.80 | 37 | 14 | +2.26 | +2.26 | 0.55 | -0.02 |
| from 2026-12-01 | best | 2.80 | 9 | 2 | +1.04 | +1.00 | 0.67 | -0.08 |
| all days | best | 2.65 | 37 | 20 | +2.80 | +2.81 | 0.61 | -0.16 |
| from 2026-12-01 | best | 2.65 | 9 | 4 | +1.48 | +1.46 | 0.87 | -0.21 |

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
| fav_wide | 79 | 69 | 87% | 78% | +2.3% | 4.5 | 16 | 69% |
| banker_double | 42 | 38 | 90% | 78% | -1.0% | 5.0 | 21 | 81% |
| fav_flat | 85 | 72 | 85% | 76% | -3.6% | 4.5 | 21 | 62% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| floor_ticket | 30 | 25 | 83% | 66% | +3.6% | 8.8 | 15 | 67% |
| h2h_ticket_best | 70 | 54 | 77% | 66% | +9.1% | 7.4 | 27 | 56% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| banker | 21 | 18 | 86% | 65% | -7.0% | 8.5 | 21 | 86% |
| late_wide | 43 | 34 | 79% | 65% | -7.6% | 7.5 | 17 | 53% |
| late_power | 16 | 14 | 88% | 64% | +10.0% | 11.7 | 8 | 75% |
| h2h_ticket | 59 | 44 | 75% | 62% | +7.4% | 8.6 | 27 | 52% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| tax_market | 68 | 48 | 71% | 59% | +4.6% | 8.6 | 32 | 50% |
| power_value | 26 | 20 | 77% | 58% | -3.6% | 11.9 | 17 | 76% |
| actual_best | 84 | 57 | 68% | 57% | -2.5% | 7.6 | 35 | 37% |
| power_ticket | 85 | 57 | 67% | 57% | -8.4% | 7.2 | 35 | 37% |
| actual | 87 | 58 | 67% | 56% | -6.6% | 7.3 | 36 | 36% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| lead_ticket_best | 33 | 24 | 73% | 56% | -3.4% | 10.6 | 12 | 50% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| market | 78 | 50 | 64% | 53% | -6.7% | 8.1 | 36 | 39% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| max_chance | 16 | 12 | 75% | 51% | +0.6% | 15.4 | 7 | 43% |
| late_floor | 25 | 17 | 68% | 48% | -9.4% | 12.8 | 14 | 57% |
| lead_ticket | 26 | 17 | 65% | 46% | -7.9% | 13.7 | 12 | 25% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.9% | 10.2 | 30 | 7% |
| value_ticket | 28 | 11 | 39% | 24% | -2.2% | 24.0 | 26 | 38% |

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
| 30-45% | 381 | 48% | 36% | 2.3 |
| 45-60% | 19 | 53% | 52% | 2.1 |
| 60-75% | 16 | 62% | 64% | 1.8 |
| 75-100% | 21 | 86% | 82% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 263 | +0.84 | 0.27 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 102 so far) | 102 | +0.93 | 0.53 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.62 +- 0.32 (78); lead books below Pinnacle -0.62 +- 0.25 (185).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| tax_market | 22 | -2.32 | 1.22 |
| lead_ticket_best | 17 | -1.26 | 0.65 |
| fav_wide | 31 | -1.11 | 0.29 |
| h2h_ticket_best | 22 | -1.02 | 0.66 |
| floor_ticket | 16 | -0.96 | 0.54 |
| fav_flat | 34 | -0.95 | 0.27 |
| power_ticket | 26 | -0.93 | 0.86 |
| market | 20 | -0.78 | 1.35 |
| banker_double | 24 | -0.74 | 0.35 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| actual | 41 | -0.61 | 0.70 |
| actual_best | 41 | -0.61 | 0.70 |
| edge_first | 12 | -0.60 | 0.86 |
| banker | 11 | -0.51 | 0.55 |
| prev_rule | 9 | -0.50 | 1.21 |
| h2h_ticket | 24 | -0.26 | 0.81 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| lead_ticket | 10 | +0.06 | 0.59 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 13 | +0.90 | 0.49 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

281 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0340, average of all books 0.0343; paired absolute-error gain of the average over Pinnacle -0.0013 +- 0.0005.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 95 | -0.0044 | 0.0274 |
| betonlineag | 253 | +0.0004 | 0.0300 |
| mybookieag | 123 | +0.0016 | 0.0331 |
| winamax_de | 221 | +0.0019 | 0.0333 |
| betsson | 261 | +0.0033 | 0.0333 |
| nordicbet | 259 | +0.0035 | 0.0334 |
| codere_it | 203 | -0.0011 | 0.0336 |
| coolbet | 198 | -0.0012 | 0.0339 |
| betclic_fr | 176 | +0.0078 | 0.0340 |
| pinnacle | 281 | +0.0033 | 0.0340 |
| gtbets | 192 | -0.0009 | 0.0354 |
| matchbook | 197 | -0.0007 | 0.0357 |
| everygame | 104 | +0.0082 | 0.0359 |
| onexbet | 300 | -0.0013 | 0.0365 |
| sport888 | 285 | +0.0004 | 0.0367 |
| unibet_nl | 276 | -0.0031 | 0.0372 |
| winamax_fr | 201 | +0.0094 | 0.0372 |
| williamhill | 249 | +0.0001 | 0.0375 |
| unibet_se | 301 | -0.0026 | 0.0386 |
| betfair_ex_eu | 260 | -0.0005 | 0.0386 |
| marathonbet | 217 | +0.0010 | 0.0389 |
| leovegas_se | 308 | +0.0002 | 0.0390 |
| unibet_fr | 193 | +0.0155 | 0.0403 |
| tipico_de | 169 | +0.0142 | 0.0413 |
| pmu_fr | 197 | +0.0102 | 0.0415 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 689 | 0.956 | ok |
| Football | 434 | 0.962 | ok |
| Handball | 22 | 0.955 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| momentum_tilt | max_chance | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| close_tilt | max_chance | 2 | 0 | 0 | - | - | 0 | 0 | 0 |
| league_tilt | max_chance | 2 | 0 | 0 | - | - | 0 | 0 | 0 |
| max_chance | actual | 8 | 1 | 0 | - | - | 1 | 1 | 0 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 1 | 9.0 | 64 | 6.0 | 37.4% |
