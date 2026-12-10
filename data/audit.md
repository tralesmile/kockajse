# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -3.0% after tax on 48 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 62 settled tickets (win rate 34%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 92% of runs end below the start and 76% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 38 | 1.1 | 1.38 | 72% | -4.5% |
| 1.60-2.24 | average | 38 | 1.2 | 1.71 | 58% | -6.7% |
| 2.00-2.80 | average | 38 | 1.9 | 2.12 | 46% | -9.8% |
| 2.50-3.50 | average | 38 | 2.1 | 2.59 | 38% | -11.7% |
| 1.30-1.82 | best | 38 | 1.1 | 1.44 | 73% | -0.7% |
| 1.60-2.24 | best | 38 | 1.6 | 1.78 | 59% | -1.5% |
| 2.00-2.80 | best | 38 | 2.3 | 2.23 | 48% | -2.4% |
| 2.50-3.50 | best | 38 | 2.5 | 2.80 | 39% | -2.9% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 354 different legs won 222 times against 214.7 expected; 289 different fully settled tickets won 160 against 143.2 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 65 | 17 | 20.6 |
| 45-70% | 166 | 98 | 95.6 |
| 70-100% | 123 | 107 | 98.5 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 38 | 2 | +0.22 | +0.22 | 0.16 | -0.01 |
| from 2026-12-01 | average | 2.80 | 10 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 38 | 6 | +0.34 | +0.31 | 0.16 | -0.11 |
| from 2026-12-01 | average | 2.65 | 10 | 2 | +0.19 | +0.14 | 0.10 | -0.16 |
| all days | best | 2.80 | 38 | 14 | +2.20 | +2.20 | 0.54 | -0.02 |
| from 2026-12-01 | best | 2.80 | 10 | 2 | +0.94 | +0.90 | 0.60 | -0.07 |
| all days | best | 2.65 | 38 | 20 | +2.72 | +2.74 | 0.60 | -0.16 |
| from 2026-12-01 | best | 2.65 | 10 | 4 | +1.33 | +1.31 | 0.79 | -0.19 |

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
| banker_double | 44 | 40 | 91% | 79% | -0.7% | 4.8 | 22 | 82% |
| fav_wide | 82 | 71 | 87% | 78% | +1.1% | 4.5 | 17 | 65% |
| fav_flat | 88 | 74 | 84% | 75% | -4.5% | 4.5 | 22 | 59% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| banker | 22 | 19 | 86% | 67% | -6.4% | 8.2 | 22 | 86% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| late_wide | 48 | 38 | 79% | 66% | -8.3% | 7.0 | 18 | 50% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| floor_ticket | 32 | 26 | 81% | 65% | +0.7% | 8.8 | 16 | 62% |
| late_power | 16 | 14 | 88% | 64% | +10.0% | 11.7 | 8 | 75% |
| h2h_ticket_best | 72 | 54 | 75% | 64% | +6.1% | 7.5 | 28 | 54% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| h2h_ticket | 61 | 44 | 72% | 60% | +3.8% | 8.6 | 28 | 50% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| power_value | 26 | 20 | 77% | 58% | -3.6% | 11.9 | 17 | 76% |
| tax_market | 70 | 48 | 69% | 57% | +1.6% | 8.6 | 33 | 48% |
| power_ticket | 87 | 58 | 67% | 56% | -8.8% | 7.1 | 36 | 36% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual_best | 86 | 57 | 66% | 56% | -4.7% | 7.6 | 36 | 36% |
| lead_ticket_best | 35 | 25 | 71% | 55% | -4.2% | 10.5 | 13 | 46% |
| actual | 89 | 58 | 65% | 55% | -8.7% | 7.3 | 37 | 35% |
| market | 80 | 52 | 65% | 54% | -5.3% | 7.9 | 37 | 41% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| lead_ticket | 28 | 18 | 64% | 46% | -9.7% | 13.2 | 13 | 23% |
| late_floor | 27 | 17 | 63% | 44% | -16.1% | 12.7 | 15 | 53% |
| max_chance | 18 | 12 | 67% | 44% | -10.6% | 15.6 | 8 | 38% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.9% | 10.2 | 30 | 7% |
| value_ticket | 29 | 11 | 38% | 23% | -5.6% | 23.4 | 27 | 37% |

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
| 30-45% | 394 | 47% | 36% | 2.3 |
| 45-60% | 20 | 50% | 52% | 2.0 |
| 60-75% | 17 | 59% | 64% | 1.8 |
| 75-100% | 22 | 86% | 82% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 275 | +0.85 | 0.26 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 114 so far) | 114 | +0.95 | 0.48 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.55 +- 0.32 (81); lead books below Pinnacle -0.66 +- 0.25 (194).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| max_chance | 8 | -3.11 | 2.40 |
| tax_market | 24 | -2.38 | 1.12 |
| h2h_ticket_best | 24 | -1.43 | 0.70 |
| lead_ticket_best | 18 | -1.32 | 0.61 |
| fav_wide | 34 | -1.04 | 0.27 |
| floor_ticket | 18 | -1.01 | 0.50 |
| fav_flat | 37 | -0.90 | 0.25 |
| power_ticket | 27 | -0.84 | 0.84 |
| market | 20 | -0.78 | 1.35 |
| banker_double | 26 | -0.72 | 0.32 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| edge_first | 12 | -0.60 | 0.86 |
| actual | 43 | -0.58 | 0.68 |
| actual_best | 43 | -0.58 | 0.68 |
| banker | 12 | -0.54 | 0.51 |
| prev_rule | 9 | -0.50 | 1.21 |
| h2h_ticket | 26 | -0.47 | 0.77 |
| lead_ticket | 12 | -0.36 | 0.59 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 14 | +0.89 | 0.45 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

294 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0341, average of all books 0.0344; paired absolute-error gain of the average over Pinnacle -0.0013 +- 0.0005.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 97 | -0.0033 | 0.0287 |
| betonlineag | 264 | +0.0010 | 0.0303 |
| mybookieag | 125 | +0.0024 | 0.0338 |
| winamax_de | 226 | +0.0022 | 0.0339 |
| betsson | 271 | +0.0033 | 0.0340 |
| codere_it | 208 | -0.0010 | 0.0341 |
| pinnacle | 294 | +0.0038 | 0.0341 |
| nordicbet | 268 | +0.0035 | 0.0342 |
| coolbet | 204 | -0.0010 | 0.0343 |
| betclic_fr | 181 | +0.0082 | 0.0345 |
| everygame | 104 | +0.0082 | 0.0359 |
| gtbets | 202 | -0.0004 | 0.0359 |
| matchbook | 202 | -0.0004 | 0.0360 |
| onexbet | 313 | -0.0008 | 0.0368 |
| sport888 | 298 | +0.0010 | 0.0369 |
| unibet_nl | 288 | -0.0029 | 0.0374 |
| williamhill | 258 | +0.0003 | 0.0378 |
| winamax_fr | 206 | +0.0096 | 0.0378 |
| unibet_se | 313 | -0.0023 | 0.0387 |
| betfair_ex_eu | 267 | -0.0003 | 0.0387 |
| leovegas_se | 321 | +0.0005 | 0.0390 |
| marathonbet | 222 | +0.0011 | 0.0392 |
| unibet_fr | 199 | +0.0154 | 0.0406 |
| tipico_de | 172 | +0.0143 | 0.0412 |
| pmu_fr | 202 | +0.0102 | 0.0419 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 711 | 0.956 | ok |
| Football | 457 | 0.962 | ok |
| Handball | 23 | 0.955 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_power | 1 | 1 | 0 | - | - | 0 | 0 | 0 |
| momentum_tilt | max_chance | 2 | 0 | 0 | - | - | 0 | 0 | 0 |
| close_tilt | max_chance | 3 | 0 | 0 | - | - | 0 | 0 | 0 |
| league_tilt | max_chance | 3 | 0 | 0 | - | - | 0 | 0 | 0 |
| max_chance | actual | 9 | 2 | 0 | - | - | 1 | 1 | 0 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 2 | 9.5 | 70 | 9.5 | 37.9% |
