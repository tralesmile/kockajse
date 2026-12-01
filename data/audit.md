# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -2.1% after tax on 29 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 53 settled tickets (win rate 36%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 36, 87% of runs end below the start and 68% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 29 | 1.1 | 1.39 | 72% | -4.0% |
| 1.60-2.24 | average | 29 | 1.2 | 1.72 | 58% | -6.1% |
| 2.00-2.80 | average | 29 | 1.9 | 2.12 | 47% | -9.2% |
| 2.50-3.50 | average | 29 | 2.1 | 2.58 | 38% | -11.0% |
| 1.30-1.82 | best | 29 | 1.2 | 1.45 | 73% | -0.0% |
| 1.60-2.24 | best | 29 | 1.6 | 1.78 | 60% | -0.9% |
| 2.00-2.80 | best | 29 | 2.3 | 2.24 | 48% | -1.7% |
| 2.50-3.50 | best | 29 | 2.5 | 2.83 | 39% | -2.1% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 260 different legs won 167 times against 157.9 expected; 221 different fully settled tickets won 125 against 109.7 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 47 | 10 | 14.4 |
| 45-70% | 119 | 76 | 67.7 |
| 70-100% | 94 | 81 | 75.8 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 29 | 2 | +0.29 | +0.29 | 0.21 | -0.01 |
| from 2026-12-01 | average | 2.80 | 1 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 29 | 4 | +0.38 | +0.36 | 0.21 | -0.09 |
| from 2026-12-01 | average | 2.65 | 1 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | best | 2.80 | 29 | 12 | +2.55 | +2.57 | 0.67 | +0.00 |
| from 2026-12-01 | best | 2.80 | 1 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | best | 2.65 | 29 | 16 | +3.11 | +3.13 | 0.72 | -0.14 |
| from 2026-12-01 | best | 2.65 | 1 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |

## Which bet types pay after tax?

Settled picks at the average price, flat stake, after the tax. Handicaps and totals are coin flips that only cost margin and tax; moneyline favourites are the one group near break-even (a return of 0 would be break-even).

| Group | Picks | Won | Market chance | Return after tax | se |
|---|---|---|---|---|---|
| dc | 136 | 68.4% | 65.5% | -11.2% | 5.3 |
| h2h | 202 | 71.8% | 65.9% | -1.5% | 4.5 |
| h2h, odds < 1.30 | 72 | 83.3% | 76.5% | +0.1% | 5.3 |
| h2h, odds >= 1.30 | 130 | 65.4% | 60.0% | -2.4% | 6.4 |
| spreads | 363 | 50.7% | 50.1% | -11.1% | 4.6 |
| spreads, |line| <= 15 | 195 | 50.8% | 50.2% | -10.8% | 6.3 |
| spreads, |line| > 15 | 168 | 50.6% | 50.0% | -11.5% | 6.8 |
| totals | 552 | 53.4% | 52.1% | -10.3% | 3.6 |
| totals Over | 297 | 54.9% | 52.4% | -8.7% | 4.8 |
| totals Under | 255 | 51.8% | 51.7% | -12.1% | 5.3 |

## Favourite-longshot check: results by market-chance band

Settled picks at the average price, flat stake, after the tax. A calibration slope above 1 means favourites win more often than priced and longshots less often (now 1.30).

| Market chance | Picks | Won | Priced | Return after tax | se |
|---|---|---|---|---|---|
| 45-55% | 862 | 50.9% | 50.3% | -11.4% | 3.0 |
| 55-65% | 191 | 60.7% | 58.8% | -8.8% | 5.3 |
| 65-75% | 122 | 79.5% | 71.1% | -0.4% | 4.6 |
| 75-100% | 76 | 84.2% | 77.0% | +0.1% | 5.0 |

## Who leads? Win rate and return after tax by shadow strategy

Settled shadow legs, flat stake at the recorded odds, after the tax. Sorted by the lower bound of the 95% win-rate interval, so a small lucky sample does not top the table. Return leader: prev_rule (+33.0%, 26 legs); a return of 0 would be break-even.

| Strategy | Legs | Won | Win rate | 95% lower | Return after tax | se | Days | Days all legs won |
|---|---|---|---|---|---|---|---|---|
| fav_wide | 50 | 47 | 94% | 84% | +10.5% | 4.2 | 10 | 70% |
| fav_flat | 59 | 53 | 90% | 80% | +2.3% | 4.6 | 15 | 60% |
| late_wide | 29 | 26 | 90% | 74% | +4.4% | 6.9 | 10 | 70% |
| banker_double | 28 | 25 | 89% | 73% | -2.6% | 6.5 | 14 | 79% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 60 | 49 | 82% | 70% | +16.0% | 7.6 | 24 | 62% |
| floor_ticket | 14 | 13 | 93% | 69% | +15.5% | 9.3 | 7 | 86% |
| veto_ticket | 31 | 26 | 84% | 67% | +25.5% | 10.7 | 14 | 64% |
| h2h_ticket_best | 49 | 39 | 80% | 66% | +14.4% | 8.7 | 19 | 58% |
| likely_ticket | 50 | 39 | 78% | 65% | +14.4% | 9.1 | 24 | 62% |
| power_value | 20 | 17 | 85% | 64% | +8.5% | 12.7 | 13 | 77% |
| veto_ticket_best | 34 | 27 | 79% | 63% | +18.1% | 11.0 | 14 | 57% |
| lead_ticket_best | 11 | 10 | 91% | 62% | +21.0% | 12.6 | 4 | 75% |
| h2h_ticket | 43 | 33 | 77% | 62% | +8.8% | 9.7 | 19 | 53% |
| late_power | 15 | 13 | 87% | 62% | +5.3% | 11.4 | 7 | 71% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| power_ticket | 65 | 47 | 72% | 60% | -0.4% | 7.9 | 27 | 41% |
| banker | 14 | 12 | 86% | 60% | -6.8% | 10.6 | 14 | 86% |
| ai_own | 67 | 48 | 72% | 60% | +4.1% | 8.4 | 29 | 45% |
| tax_market | 51 | 37 | 73% | 59% | +6.6% | 9.7 | 24 | 50% |
| actual_best | 65 | 46 | 71% | 59% | +2.8% | 8.6 | 27 | 41% |
| actual | 68 | 47 | 69% | 57% | -2.1% | 8.3 | 28 | 39% |
| edge_first | 56 | 38 | 68% | 55% | +8.9% | 10.3 | 28 | 46% |
| market | 61 | 41 | 67% | 55% | -2.7% | 8.9 | 28 | 43% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 27 | 19 | 70% | 52% | +10.4% | 14.7 | 27 | 70% |
| late_floor | 12 | 7 | 58% | 32% | -21.3% | 20.2 | 7 | 57% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 96 | 34 | 35% | 27% | -15.3% | 12.3 | 23 | 9% |
| value_ticket | 21 | 8 | 38% | 21% | -8.5% | 26.8 | 19 | 37% |

## Does the AI add anything to the sharp chance?

1253 settled picks. Brier score (lower is better) of the sharp chance shifted toward the AI's chance by weight w:

| w | Brier |
|---|---|
| 0.00 | 0.23302 |
| 0.10 | 0.23318 |
| 0.20 | 0.23336 |
| 0.35 | 0.23367 |
| 0.50 | 0.23402 |
| 1.00 | 0.23554 |

Live weight 0.20 vs 0: Brier gain -3.4 +- 1.8 (x0.0001; positive means the AI helps). Correlation of (AI chance - sharp chance) with (outcome - sharp chance): -0.042 +- 0.028. No measurable benefit from the AI shift yet.

Won minus sharp chance by verdict (picks, mean): AGREE +3.1 points (320), AVOID +0.2 points (320), RISKY +2.4 points (613)

## Does a ticket's joint chance predict its win rate? (no-bet gate test)

Settled shadow tickets of every ticket strategy pooled (one ticket = one strategy on one day); joint chance = product of the legs' sharp chances. A win rate that follows the joint chance means a gate on a high joint chance buys a higher hit rate for fewer bets.

| Joint chance | Tickets | Won | Mean joint chance | Mean legs |
|---|---|---|---|---|
| 0-30% | 37 | 35% | 28% | 2.6 |
| 30-45% | 297 | 52% | 36% | 2.3 |
| 45-60% | 12 | 50% | 51% | 2.1 |
| 60-75% | 8 | 75% | 64% | 1.8 |
| 75-100% | 14 | 86% | 83% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 199 | +0.74 | 0.26 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 38 so far) | 38 | +0.39 | 0.51 |
| AI chance minus sharp chance (logged picks, all bet types) | 388 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.61 +- 0.38 (64); lead books below Pinnacle -0.54 +- 0.27 (135).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| tax_market | 19 | -1.71 | 1.11 |
| h2h_ticket_best | 12 | -1.23 | 0.85 |
| power_ticket | 22 | -1.03 | 1.01 |
| h2h_ticket | 16 | -0.98 | 0.83 |
| fav_wide | 23 | -0.98 | 0.34 |
| veto_ticket_best | 15 | -0.85 | 0.90 |
| ai_own | 21 | -0.80 | 0.99 |
| fav_flat | 26 | -0.78 | 0.31 |
| banker_double | 18 | -0.70 | 0.35 |
| market | 18 | -0.63 | 1.41 |
| prev_rule | 9 | -0.50 | 1.21 |
| edge_first | 11 | -0.48 | 0.94 |
| veto_ticket | 12 | -0.21 | 1.02 |
| actual | 34 | -0.09 | 0.64 |
| actual_best | 34 | -0.09 | 0.64 |
| value_single | 37 | -0.04 | 0.36 |
| tax_best | 36 | +0.24 | 0.54 |
| likely_ticket | 19 | +0.27 | 0.85 |
| value_ticket | 10 | +1.16 | 0.60 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

215 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0330, average of all books 0.0330; paired absolute-error gain of the average over Pinnacle -0.0014 +- 0.0006.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 76 | -0.0055 | 0.0287 |
| betonlineag | 205 | -0.0002 | 0.0305 |
| pinnacle | 215 | +0.0028 | 0.0330 |
| matchbook | 153 | -0.0016 | 0.0343 |
| winamax_de | 175 | +0.0016 | 0.0344 |
| betsson | 206 | +0.0030 | 0.0346 |
| nordicbet | 205 | +0.0031 | 0.0347 |
| betclic_fr | 140 | +0.0075 | 0.0348 |
| mybookieag | 95 | +0.0018 | 0.0349 |
| sport888 | 223 | +0.0001 | 0.0351 |
| williamhill | 204 | -0.0001 | 0.0354 |
| onexbet | 233 | -0.0019 | 0.0355 |
| codere_it | 153 | -0.0016 | 0.0355 |
| coolbet | 154 | -0.0016 | 0.0358 |
| gtbets | 149 | -0.0002 | 0.0369 |
| marathonbet | 172 | +0.0004 | 0.0375 |
| unibet_nl | 212 | -0.0016 | 0.0378 |
| winamax_fr | 161 | +0.0094 | 0.0379 |
| unibet_se | 233 | -0.0019 | 0.0383 |
| leovegas_se | 239 | +0.0011 | 0.0387 |
| everygame | 76 | +0.0082 | 0.0387 |
| betfair_ex_eu | 203 | -0.0010 | 0.0387 |
| unibet_fr | 152 | +0.0157 | 0.0407 |
| pmu_fr | 156 | +0.0107 | 0.0427 |
| tipico_de | 124 | +0.0144 | 0.0438 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 513 | 0.956 | ok |
| Football | 330 | 0.962 | ok |
| Handball | 16 | 0.955 | ok |
| Tennis | 48 | 0.966 | ok |
