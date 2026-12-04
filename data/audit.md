# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -2.1% after tax on 34 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 56 settled tickets (win rate 36%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 37, 87% of runs end below the start and 69% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 32 | 1.1 | 1.39 | 72% | -4.2% |
| 1.60-2.24 | average | 32 | 1.2 | 1.72 | 58% | -6.4% |
| 2.00-2.80 | average | 32 | 1.9 | 2.12 | 47% | -9.4% |
| 2.50-3.50 | average | 32 | 2.1 | 2.59 | 38% | -11.3% |
| 1.30-1.82 | best | 32 | 1.2 | 1.44 | 73% | -0.2% |
| 1.60-2.24 | best | 32 | 1.6 | 1.79 | 59% | -1.1% |
| 2.00-2.80 | best | 32 | 2.3 | 2.23 | 48% | -1.9% |
| 2.50-3.50 | best | 32 | 2.5 | 2.82 | 39% | -2.3% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 294 different legs won 194 times against 179.9 expected; 241 different fully settled tickets won 139 against 119.5 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 50 | 12 | 15.4 |
| 45-70% | 135 | 87 | 77.1 |
| 70-100% | 109 | 95 | 87.4 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 32 | 2 | +0.26 | +0.27 | 0.19 | -0.01 |
| from 2026-12-01 | average | 2.80 | 4 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 32 | 5 | +0.38 | +0.35 | 0.19 | -0.12 |
| from 2026-12-01 | average | 2.65 | 4 | 1 | +0.29 | +0.19 | 0.19 | -0.30 |
| all days | best | 2.80 | 32 | 12 | +2.31 | +2.33 | 0.62 | +0.00 |
| from 2026-12-01 | best | 2.80 | 4 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | best | 2.65 | 32 | 18 | +2.89 | +2.90 | 0.67 | -0.19 |
| from 2026-12-01 | best | 2.65 | 4 | 2 | +0.55 | +0.47 | 0.65 | -0.50 |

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
| fav_wide | 64 | 56 | 88% | 77% | +2.1% | 5.0 | 12 | 67% |
| fav_flat | 73 | 62 | 85% | 75% | -3.5% | 4.8 | 17 | 59% |
| banker_double | 34 | 30 | 88% | 73% | -3.8% | 6.2 | 17 | 76% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| h2h_ticket_best | 57 | 47 | 82% | 71% | +17.8% | 7.6 | 22 | 64% |
| floor_ticket | 20 | 18 | 90% | 70% | +11.8% | 8.8 | 10 | 80% |
| lead_ticket_best | 20 | 18 | 90% | 70% | +19.7% | 9.4 | 7 | 71% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| late_wide | 34 | 28 | 82% | 66% | -4.6% | 7.8 | 13 | 54% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 49 | 38 | 78% | 64% | +10.9% | 9.0 | 22 | 55% |
| late_power | 15 | 13 | 87% | 62% | +5.3% | 11.4 | 7 | 71% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| banker | 17 | 14 | 82% | 59% | -10.6% | 10.4 | 17 | 82% |
| power_ticket | 73 | 51 | 70% | 59% | -3.9% | 7.6 | 30 | 40% |
| actual_best | 73 | 50 | 68% | 57% | -0.5% | 8.3 | 30 | 40% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual | 76 | 51 | 67% | 56% | -5.1% | 7.9 | 31 | 39% |
| tax_market | 58 | 39 | 67% | 54% | -1.1% | 9.5 | 27 | 44% |
| market | 68 | 45 | 66% | 54% | -3.9% | 8.5 | 31 | 42% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| power_value | 23 | 17 | 74% | 54% | -5.7% | 13.5 | 14 | 71% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| late_floor | 18 | 12 | 67% | 44% | -12.2% | 15.2 | 10 | 60% |
| lead_ticket | 16 | 10 | 62% | 39% | -15.1% | 17.4 | 7 | 14% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 119 | 44 | 37% | 29% | -12.0% | 11.1 | 26 | 8% |
| value_ticket | 23 | 8 | 35% | 19% | -16.4% | 25.0 | 21 | 33% |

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
| 30-45% | 329 | 51% | 36% | 2.3 |
| 45-60% | 15 | 53% | 52% | 2.1 |
| 60-75% | 11 | 73% | 64% | 1.8 |
| 75-100% | 17 | 82% | 83% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 229 | +0.67 | 0.25 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 68 so far) | 68 | +0.38 | 0.39 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.61 +- 0.35 (71); lead books below Pinnacle -0.56 +- 0.25 (158).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| lead_ticket_best | 10 | -2.15 | 0.44 |
| tax_market | 21 | -1.58 | 1.01 |
| floor_ticket | 10 | -1.56 | 0.66 |
| h2h_ticket_best | 16 | -1.45 | 0.66 |
| fav_wide | 26 | -1.07 | 0.32 |
| power_ticket | 25 | -0.98 | 0.90 |
| h2h_ticket | 20 | -0.98 | 0.66 |
| fav_flat | 29 | -0.88 | 0.30 |
| banker | 9 | -0.84 | 0.56 |
| banker_double | 21 | -0.80 | 0.35 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| edge_first | 12 | -0.60 | 0.86 |
| prev_rule | 9 | -0.50 | 1.21 |
| market | 19 | -0.37 | 1.36 |
| actual | 38 | -0.19 | 0.58 |
| actual_best | 38 | -0.19 | 0.58 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 43 | +0.06 | 0.40 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 10 | +1.16 | 0.60 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

245 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0323, average of all books 0.0324; paired absolute-error gain of the average over Pinnacle -0.0014 +- 0.0005.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 80 | -0.0055 | 0.0282 |
| betonlineag | 221 | +0.0003 | 0.0306 |
| pinnacle | 245 | +0.0029 | 0.0323 |
| matchbook | 167 | -0.0013 | 0.0336 |
| winamax_de | 192 | +0.0017 | 0.0338 |
| betclic_fr | 148 | +0.0078 | 0.0343 |
| betsson | 226 | +0.0032 | 0.0344 |
| nordicbet | 224 | +0.0034 | 0.0345 |
| mybookieag | 104 | +0.0018 | 0.0345 |
| codere_it | 173 | -0.0013 | 0.0346 |
| sport888 | 251 | +0.0003 | 0.0346 |
| williamhill | 231 | -0.0001 | 0.0347 |
| coolbet | 169 | -0.0014 | 0.0350 |
| onexbet | 263 | -0.0017 | 0.0350 |
| gtbets | 163 | -0.0004 | 0.0363 |
| marathonbet | 186 | +0.0006 | 0.0368 |
| unibet_nl | 240 | -0.0019 | 0.0369 |
| unibet_se | 263 | -0.0021 | 0.0373 |
| everygame | 82 | +0.0080 | 0.0374 |
| betfair_ex_eu | 226 | -0.0011 | 0.0376 |
| winamax_fr | 172 | +0.0096 | 0.0377 |
| leovegas_se | 270 | +0.0008 | 0.0377 |
| unibet_fr | 164 | +0.0159 | 0.0408 |
| pmu_fr | 168 | +0.0112 | 0.0421 |
| tipico_de | 143 | +0.0147 | 0.0431 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 572 | 0.956 | ok |
| Football | 364 | 0.962 | ok |
| Handball | 17 | 0.956 | ok |
| Tennis | 48 | 0.966 | ok |
