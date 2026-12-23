# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 23 strategies with 20+ scored bets beats the tax; best is late_power at -1.7% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 75 settled tickets (win rate 43%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 36, 91% of runs end below the start and 71% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 51 | 1.1 | 1.38 | 72% | -4.6% |
| 1.60-2.24 | average | 51 | 1.2 | 1.71 | 58% | -6.7% |
| 2.00-2.80 | average | 51 | 1.9 | 2.12 | 46% | -9.7% |
| 2.50-3.50 | average | 51 | 2.1 | 2.60 | 38% | -11.6% |
| 1.30-1.82 | best | 51 | 1.1 | 1.44 | 73% | -0.7% |
| 1.60-2.24 | best | 51 | 1.6 | 1.78 | 59% | -1.6% |
| 2.00-2.80 | best | 51 | 2.3 | 2.25 | 48% | -2.5% |
| 2.50-3.50 | best | 51 | 2.6 | 2.77 | 39% | -3.0% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 542 different legs won 361 times against 345.4 expected; 464 different fully settled tickets won 272 against 246.5 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 76 | 23 | 24.2 |
| 45-70% | 248 | 146 | 144.5 |
| 70-100% | 218 | 192 | 176.7 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 51 | 4 | +0.41 | +0.41 | 0.21 | -0.00 |
| from 2026-12-01 | average | 2.80 | 23 | 2 | +0.54 | +0.54 | 0.40 | +0.02 |
| all days | average | 2.65 | 51 | 9 | +0.52 | +0.49 | 0.21 | -0.08 |
| from 2026-12-01 | average | 2.65 | 23 | 5 | +0.66 | +0.64 | 0.39 | -0.07 |
| all days | best | 2.80 | 51 | 17 | +1.80 | +1.82 | 0.42 | +0.01 |
| from 2026-12-01 | best | 2.80 | 23 | 5 | +0.76 | +0.79 | 0.34 | +0.02 |
| all days | best | 2.65 | 51 | 26 | +2.38 | +2.37 | 0.48 | -0.30 |
| from 2026-12-01 | best | 2.65 | 23 | 10 | +1.36 | +1.29 | 0.47 | -0.48 |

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
| banker_double | 70 | 65 | 93% | 84% | +1.4% | 3.4 | 35 | 86% |
| fav_wide | 134 | 120 | 90% | 83% | +3.7% | 3.1 | 29 | 69% |
| fav_flat | 135 | 120 | 89% | 82% | +0.8% | 3.1 | 33 | 70% |
| banker | 35 | 32 | 91% | 78% | -0.5% | 5.3 | 35 | 91% |
| late_wide | 98 | 82 | 84% | 75% | -3.9% | 4.4 | 30 | 57% |
| late_power | 23 | 21 | 91% | 73% | +13.9% | 8.3 | 14 | 86% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| floor_ticket | 56 | 45 | 80% | 68% | -0.8% | 6.7 | 29 | 62% |
| h2h_ticket_best | 106 | 81 | 76% | 67% | +6.8% | 6.0 | 40 | 50% |
| power_value | 35 | 29 | 83% | 67% | +0.7% | 8.9 | 23 | 83% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 89 | 65 | 73% | 63% | +6.5% | 7.2 | 40 | 50% |
| lead_ticket_best | 69 | 51 | 74% | 62% | -0.4% | 7.3 | 25 | 40% |
| safe_momentum | 11 | 10 | 91% | 62% | -3.3% | 9.7 | 11 | 91% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| power_ticket | 120 | 84 | 70% | 61% | -4.5% | 5.9 | 48 | 42% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| tax_market | 96 | 66 | 69% | 59% | +2.1% | 7.3 | 45 | 44% |
| actual_best | 98 | 67 | 68% | 59% | -5.4% | 6.8 | 48 | 48% |
| actual | 102 | 69 | 68% | 58% | -8.9% | 6.5 | 50 | 48% |
| safe_cal | 13 | 11 | 85% | 58% | -10.2% | 11.1 | 13 | 85% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| market | 107 | 68 | 64% | 54% | -7.7% | 6.9 | 49 | 39% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| league_tilt | 34 | 24 | 71% | 54% | -0.6% | 11.5 | 14 | 43% |
| max_chance | 46 | 31 | 67% | 53% | -5.6% | 10.1 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| late_floor | 49 | 32 | 65% | 51% | -13.3% | 9.2 | 26 | 54% |
| lead_ticket | 55 | 35 | 64% | 50% | -9.8% | 9.5 | 25 | 24% |
| close_tilt | 33 | 21 | 64% | 47% | -10.1% | 12.3 | 14 | 36% |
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
| 30-45% | 515 | 45% | 36% | 2.3 |
| 45-60% | 36 | 53% | 52% | 2.2 |
| 60-75% | 29 | 59% | 64% | 1.8 |
| 75-100% | 123 | 91% | 87% | 1.3 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 419 | +0.87 | 0.19 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 258 so far) | 258 | +0.89 | 0.24 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.57 +- 0.25 (108); lead books below Pinnacle -0.52 +- 0.20 (311).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -2.59 | 1.27 |
| tax_market | 39 | -1.16 | 0.86 |
| max_chance | 29 | -1.02 | 1.13 |
| league_tilt | 27 | -0.86 | 1.25 |
| close_tilt | 27 | -0.83 | 1.10 |
| banker | 22 | -0.83 | 0.50 |
| h2h_ticket_best | 52 | -0.73 | 0.52 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| floor_ticket | 40 | -0.65 | 0.42 |
| banker_double | 47 | -0.61 | 0.28 |
| edge_first | 12 | -0.60 | 0.86 |
| actual_best | 51 | -0.58 | 0.60 |
| fav_wide | 80 | -0.57 | 0.22 |
| actual | 52 | -0.55 | 0.59 |
| fav_flat | 79 | -0.50 | 0.22 |
| prev_rule | 9 | -0.50 | 1.21 |
| safe_cal | 9 | -0.43 | 1.00 |
| h2h_ticket | 46 | -0.34 | 0.72 |
| power_ticket | 49 | -0.25 | 0.67 |
| lead_ticket_best | 43 | -0.22 | 0.52 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 55 | -0.03 | 0.31 |
| safe_110 | 8 | +0.04 | 0.78 |
| market | 36 | +0.04 | 0.93 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 24 | +0.38 | 0.42 |
| lead_ticket | 30 | +0.52 | 0.92 |
| momentum_tilt | 23 | +0.93 | 0.57 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

444 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0338, average of all books 0.0339; paired absolute-error gain of the average over Pinnacle -0.0010 +- 0.0004.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 101 | -0.0035 | 0.0282 |
| betonlineag | 410 | -0.0011 | 0.0317 |
| pinnacle | 444 | +0.0028 | 0.0338 |
| betsson | 389 | +0.0020 | 0.0349 |
| nordicbet | 384 | +0.0021 | 0.0351 |
| betclic_fr | 256 | +0.0066 | 0.0357 |
| mybookieag | 201 | +0.0005 | 0.0357 |
| coolbet | 299 | -0.0029 | 0.0358 |
| winamax_de | 311 | +0.0011 | 0.0359 |
| codere_it | 285 | -0.0017 | 0.0361 |
| matchbook | 290 | -0.0024 | 0.0365 |
| sport888 | 454 | -0.0001 | 0.0367 |
| gtbets | 301 | -0.0015 | 0.0368 |
| onexbet | 459 | -0.0030 | 0.0376 |
| unibet_nl | 450 | -0.0041 | 0.0377 |
| williamhill | 380 | -0.0016 | 0.0381 |
| everygame | 134 | +0.0084 | 0.0385 |
| unibet_se | 464 | -0.0023 | 0.0389 |
| leovegas_se | 486 | -0.0002 | 0.0389 |
| winamax_fr | 289 | +0.0085 | 0.0392 |
| marathonbet | 312 | -0.0009 | 0.0394 |
| betfair_ex_eu | 392 | -0.0015 | 0.0401 |
| unibet_fr | 295 | +0.0127 | 0.0406 |
| tipico_de | 235 | +0.0152 | 0.0410 |
| pmu_fr | 286 | +0.0100 | 0.0434 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 993 | 0.956 | ok |
| Football | 609 | 0.961 | ok |
| Handball | 41 | 0.959 | ok |
| Tennis | 48 | 0.966 | ok |

## Experiments against their control (same days, only days where they differ)

Win chance at close is the quick judge (plus is better); wins are slow and noisy. An experiment replaces its control only after about 15 scored differing days with a gain of 2 standard errors or more.

| Experiment | Control | Days | Differ | Scored at close | Win chance gain (points) | se | Settled | Wins | Control wins |
|---|---|---|---|---|---|---|---|---|---|
| safe_cal | safe_nospread | 7 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_prop | 7 | 1 | 1 | +4.2 | - | 1 | 1 | 1 |
| safe_cal | safe_power | 7 | 2 | 2 | -4.9 | 4.0 | 2 | 1 | 2 |
| safe_momentum | safe_cal | 11 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_cal | safe_120 | 4 | 4 | 4 | +9.8 | 1.5 | 4 | 3 | 4 |
| safe_cal | safe_110 | 9 | 9 | 8 | +3.8 | 0.6 | 8 | 8 | 8 |
| safe_cal | safe_no_tennis | 9 | 0 | 0 | - | - | 0 | 0 | 0 |
| safe_maximin | safe_cal | 8 | 5 | 4 | -1.1 | 0.4 | 4 | 4 | 4 |
| momentum_tilt | max_chance | 13 | 5 | 5 | -0.6 | 1.7 | 5 | 1 | 2 |
| close_tilt | max_chance | 16 | 7 | 7 | -1.3 | 1.3 | 7 | 3 | 3 |
| league_tilt | max_chance | 16 | 3 | 3 | -2.3 | 1.9 | 3 | 2 | 1 |
| max_chance | actual | 22 | 15 | 12 | -55.3 | 2.9 | 13 | 6 | 10 |
| tight_ticket | actual | 1 | 0 | 0 | - | - | 0 | 0 | 0 |
| old_shortlist | actual | 3 | 3 | 0 | - | - | 3 | 2 | 2 |

## Is the priced pool better with leagues ranked by yield?

Daily means from the price archive. A "good match" has a favourite whose chance x price is at least 0.97. Days of the week differ a lot, so compare after about three weeks; undo the ranking if good matches per day are not higher by then.

| Period | Days | Leagues | Matches | Good matches | Ticket win chance |
|---|---|---|---|---|---|
| 28 days before 2026-12-09 | 28 | 10.2 | 77 | 9.7 | 38.6% |
| from 2026-12-09 | 15 | 10.7 | 77 | 9.7 | 38.4% |
