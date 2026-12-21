# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 22 strategies with 20+ scored bets beats the tax; best is late_power at -1.7% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 73 settled tickets (win rate 41%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 35, 92% of runs end below the start and 72% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 49 | 1.1 | 1.38 | 72% | -4.5% |
| 1.60-2.24 | average | 49 | 1.2 | 1.71 | 58% | -6.7% |
| 2.00-2.80 | average | 49 | 1.9 | 2.12 | 46% | -9.7% |
| 2.50-3.50 | average | 49 | 2.1 | 2.60 | 37% | -11.5% |
| 1.30-1.82 | best | 49 | 1.1 | 1.44 | 73% | -0.6% |
| 1.60-2.24 | best | 49 | 1.6 | 1.79 | 59% | -1.5% |
| 2.00-2.80 | best | 49 | 2.3 | 2.25 | 47% | -2.4% |
| 2.50-3.50 | best | 49 | 2.6 | 2.77 | 39% | -2.8% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 514 different legs won 341 times against 326.5 expected; 441 different fully settled tickets won 256 against 232.0 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 74 | 22 | 23.4 |
| 45-70% | 233 | 138 | 135.7 |
| 70-100% | 207 | 181 | 167.4 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 49 | 4 | +0.43 | +0.43 | 0.22 | -0.00 |
| from 2026-12-01 | average | 2.80 | 21 | 2 | +0.59 | +0.59 | 0.43 | +0.02 |
| all days | average | 2.65 | 49 | 9 | +0.54 | +0.51 | 0.22 | -0.08 |
| from 2026-12-01 | average | 2.65 | 21 | 5 | +0.73 | +0.70 | 0.43 | -0.07 |
| all days | best | 2.80 | 49 | 17 | +1.87 | +1.89 | 0.44 | +0.01 |
| from 2026-12-01 | best | 2.80 | 21 | 5 | +0.83 | +0.87 | 0.37 | +0.02 |
| all days | best | 2.65 | 49 | 26 | +2.48 | +2.46 | 0.49 | -0.31 |
| from 2026-12-01 | best | 2.65 | 21 | 10 | +1.49 | +1.42 | 0.51 | -0.52 |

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
| banker_double | 66 | 61 | 92% | 83% | +1.1% | 3.6 | 33 | 85% |
| fav_wide | 127 | 113 | 89% | 82% | +3.3% | 3.3 | 27 | 67% |
| fav_flat | 128 | 113 | 88% | 82% | +0.2% | 3.3 | 31 | 68% |
| banker | 33 | 30 | 91% | 76% | -0.8% | 5.6 | 33 | 91% |
| late_wide | 91 | 76 | 84% | 75% | -3.7% | 4.6 | 27 | 56% |
| late_power | 23 | 21 | 91% | 73% | +13.9% | 8.3 | 14 | 86% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| power_value | 35 | 29 | 83% | 67% | +0.7% | 8.9 | 23 | 83% |
| floor_ticket | 53 | 42 | 79% | 67% | -2.6% | 7.0 | 27 | 59% |
| h2h_ticket_best | 102 | 77 | 75% | 66% | +5.6% | 6.2 | 39 | 49% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 85 | 63 | 74% | 64% | +8.7% | 7.3 | 39 | 51% |
| lead_ticket_best | 65 | 48 | 74% | 62% | -0.3% | 7.5 | 24 | 42% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| power_ticket | 116 | 82 | 71% | 62% | -3.3% | 5.9 | 47 | 43% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| tax_market | 92 | 64 | 70% | 60% | +3.0% | 7.4 | 43 | 47% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| actual_best | 97 | 66 | 68% | 58% | -5.5% | 6.9 | 47 | 47% |
| actual | 100 | 67 | 67% | 57% | -9.2% | 6.7 | 48 | 46% |
| league_tilt | 31 | 23 | 74% | 57% | +4.3% | 11.6 | 13 | 46% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| max_chance | 43 | 30 | 70% | 55% | -2.4% | 10.2 | 19 | 42% |
| market | 104 | 67 | 64% | 55% | -6.4% | 6.9 | 48 | 40% |
| late_floor | 45 | 31 | 69% | 54% | -9.0% | 9.3 | 24 | 58% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| safe_cal | 11 | 9 | 82% | 52% | -13.0% | 13.0 | 11 | 82% |
| lead_ticket | 51 | 32 | 63% | 49% | -10.2% | 10.0 | 24 | 25% |
| close_tilt | 30 | 20 | 67% | 49% | -6.0% | 12.7 | 13 | 38% |
| momentum_tilt | 26 | 17 | 65% | 46% | -6.9% | 14.0 | 11 | 36% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 144 | 53 | 37% | 29% | -10.7% | 10.3 | 30 | 7% |
| value_ticket | 39 | 16 | 41% | 27% | +3.1% | 20.6 | 36 | 39% |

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
| 30-45% | 502 | 46% | 36% | 2.3 |
| 45-60% | 35 | 54% | 52% | 2.2 |
| 60-75% | 27 | 56% | 64% | 1.9 |
| 75-100% | 106 | 90% | 87% | 1.3 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 403 | +0.91 | 0.21 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 242 so far) | 242 | +0.96 | 0.28 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.58 +- 0.26 (104); lead books below Pinnacle -0.50 +- 0.20 (299).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| max_chance | 27 | -1.26 | 1.20 |
| league_tilt | 25 | -1.10 | 1.34 |
| close_tilt | 25 | -1.07 | 1.17 |
| tax_market | 37 | -1.01 | 0.90 |
| banker | 20 | -0.95 | 0.54 |
| h2h_ticket_best | 48 | -0.73 | 0.55 |
| banker_double | 43 | -0.73 | 0.30 |
| floor_ticket | 38 | -0.71 | 0.44 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| fav_wide | 74 | -0.68 | 0.24 |
| fav_flat | 73 | -0.61 | 0.24 |
| actual | 50 | -0.61 | 0.61 |
| actual_best | 50 | -0.61 | 0.61 |
| edge_first | 12 | -0.60 | 0.86 |
| prev_rule | 9 | -0.50 | 1.21 |
| h2h_ticket | 44 | -0.40 | 0.74 |
| lead_ticket_best | 42 | -0.34 | 0.52 |
| power_ticket | 47 | -0.30 | 0.69 |
| veto_ticket | 14 | -0.11 | 0.91 |
| market | 33 | -0.03 | 1.01 |
| value_single | 55 | -0.03 | 0.31 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| lead_ticket | 29 | +0.38 | 0.95 |
| value_ticket | 22 | +0.44 | 0.45 |
| momentum_tilt | 21 | +0.82 | 0.59 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

426 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0342, average of all books 0.0344; paired absolute-error gain of the average over Pinnacle -0.0011 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 101 | -0.0035 | 0.0282 |
| betonlineag | 393 | -0.0012 | 0.0321 |
| pinnacle | 426 | +0.0028 | 0.0342 |
| betsson | 381 | +0.0019 | 0.0352 |
| nordicbet | 377 | +0.0020 | 0.0353 |
| betclic_fr | 252 | +0.0068 | 0.0360 |
| winamax_de | 304 | +0.0014 | 0.0361 |
| coolbet | 293 | -0.0029 | 0.0361 |
| codere_it | 282 | -0.0018 | 0.0363 |
| matchbook | 285 | -0.0024 | 0.0367 |
| mybookieag | 186 | +0.0001 | 0.0368 |
| sport888 | 435 | -0.0006 | 0.0372 |
| gtbets | 286 | -0.0017 | 0.0374 |
| onexbet | 445 | -0.0032 | 0.0379 |
| unibet_nl | 430 | -0.0043 | 0.0380 |
| williamhill | 373 | -0.0018 | 0.0384 |
| everygame | 133 | +0.0084 | 0.0386 |
| unibet_se | 444 | -0.0026 | 0.0391 |
| leovegas_se | 465 | -0.0005 | 0.0392 |
| winamax_fr | 282 | +0.0087 | 0.0395 |
| marathonbet | 306 | -0.0008 | 0.0396 |
| betfair_ex_eu | 385 | -0.0015 | 0.0404 |
| unibet_fr | 287 | +0.0128 | 0.0410 |
| tipico_de | 232 | +0.0153 | 0.0413 |
| pmu_fr | 279 | +0.0102 | 0.0436 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 949 | 0.956 | ok |
| Football | 605 | 0.962 | ok |
| Handball | 34 | 0.960 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 5 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 5 | 1 | 1 | +4.2 | - | 1 | 1 | 1 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 10 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 7 | 7 | 6 | +3.7 | 0.7 | 6 | 6 | 6 |
| safe_cal | safe_no_tennis | 7 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 6 | 3 | 2 | -1.7 | 0.4 | 2 | 2 | 2 |
| momentum_tilt | max_chance | 12 | 5 | 5 | -0.6 | 1.7 | 5 | 1 | 2 |
| close_tilt | max_chance | 14 | 7 | 7 | -1.3 | 1.3 | 7 | 3 | 3 |
| league_tilt | max_chance | 14 | 3 | 3 | -2.3 | 1.9 | 3 | 2 | 1 |
| max_chance | actual | 20 | 13 | 10 | -55.5 | 3.5 | 12 | 6 | 9 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 13 | 11.3 | 79 | 9.9 | 38.5% |
