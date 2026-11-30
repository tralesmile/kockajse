# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -0.3% after tax on 29 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 52 settled tickets (win rate 35%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 35, 89% of runs end below the start and 72% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 28 | 1.2 | 1.42 | 72% | -2.9% |
| 1.60-2.24 | average | 28 | 1.4 | 1.72 | 59% | -4.9% |
| 2.00-2.80 | average | 28 | 1.9 | 2.16 | 47% | -7.3% |
| 2.50-3.50 | average | 28 | 2.3 | 2.63 | 38% | -9.1% |
| 1.30-1.82 | best | 28 | 1.2 | 1.49 | 72% | +1.2% |
| 1.60-2.24 | best | 28 | 1.7 | 1.81 | 60% | +0.6% |
| 2.00-2.80 | best | 28 | 2.4 | 2.27 | 48% | -0.0% |
| 2.50-3.50 | best | 28 | 2.6 | 2.89 | 38% | -0.3% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 245 different legs won 158 times against 151.3 expected; 211 different fully settled tickets won 121 against 107.8 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 41 | 8 | 12.5 |
| 45-70% | 109 | 68 | 61.8 |
| 70-100% | 95 | 82 | 77.0 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 28 | 5 | +0.85 | +0.94 | 0.40 | +0.17 |
| all days | average | 2.65 | 28 | 6 | +0.93 | +1.02 | 0.42 | +0.01 |
| all days | best | 2.80 | 28 | 14 | +3.12 | +3.10 | 0.72 | -0.19 |
| all days | best | 2.65 | 28 | 18 | +3.78 | +3.78 | 0.76 | -0.53 |

## Which bet types pay after tax?

Settled picks at the average price, flat stake, after the tax. Handicaps and totals are coin flips that only cost margin and tax; moneyline favourites are the one group near break-even (a return of 0 would be break-even).

| Group | Picks | Won | Market chance | Return after tax | se |
|---|---|---|---|---|---|
| dc | 130 | 68.5% | 65.5% | -11.1% | 5.5 |
| h2h | 191 | 72.3% | 66.6% | -1.4% | 4.6 |
| h2h, odds < 1.30 | 70 | 82.9% | 77.2% | -0.6% | 5.5 |
| h2h, odds >= 1.30 | 121 | 66.1% | 60.4% | -1.9% | 6.5 |
| spreads | 354 | 50.6% | 50.1% | -11.4% | 4.7 |
| spreads, |line| <= 15 | 188 | 50.5% | 50.2% | -11.3% | 6.4 |
| spreads, |line| > 15 | 166 | 50.6% | 50.0% | -11.4% | 6.8 |
| totals | 532 | 53.6% | 52.1% | -10.1% | 3.6 |
| totals Over | 287 | 56.1% | 52.4% | -6.7% | 4.9 |
| totals Under | 245 | 50.6% | 51.7% | -14.1% | 5.5 |

## Favourite-longshot check: results by market-chance band

Settled picks at the average price, flat stake, after the tax. A calibration slope above 1 means favourites win more often than priced and longshots less often (now 1.30).

| Market chance | Picks | Won | Priced | Return after tax | se |
|---|---|---|---|---|---|
| 45-55% | 831 | 50.9% | 50.3% | -11.4% | 3.0 |
| 55-65% | 183 | 60.7% | 58.8% | -9.0% | 5.4 |
| 65-75% | 110 | 79.1% | 71.1% | -0.6% | 4.9 |
| 75-100% | 81 | 85.2% | 77.1% | +1.4% | 4.7 |

## Who leads? Win rate and return after tax by shadow strategy

Settled shadow legs, flat stake at the recorded odds, after the tax. Sorted by the lower bound of the 95% win-rate interval, so a small lucky sample does not top the table. Return leader: prev_rule (+36.8%, 24 legs); a return of 0 would be break-even.

| Strategy | Legs | Won | Win rate | 95% lower | Return after tax | se | Days | Days all legs won |
|---|---|---|---|---|---|---|---|---|
| fav_wide | 50 | 47 | 94% | 84% | +10.5% | 4.2 | 10 | 70% |
| fav_flat | 59 | 53 | 90% | 80% | +2.3% | 4.6 | 15 | 60% |
| banker_double | 26 | 24 | 92% | 76% | +0.4% | 5.9 | 13 | 85% |
| floor_ticket | 12 | 12 | 100% | 76% | +23.4% | 3.1 | 6 | 100% |
| prev_rule | 24 | 22 | 92% | 74% | +36.8% | 9.7 | 11 | 82% |
| late_wide | 29 | 26 | 90% | 74% | +4.4% | 6.9 | 10 | 70% |
| veto_ticket | 29 | 25 | 86% | 69% | +28.2% | 10.4 | 13 | 69% |
| tax_best | 58 | 47 | 81% | 69% | +14.5% | 7.8 | 23 | 61% |
| banker | 13 | 12 | 92% | 67% | +0.4% | 8.5 | 13 | 92% |
| h2h_ticket_best | 47 | 37 | 79% | 65% | +12.8% | 9.0 | 18 | 56% |
| power_value | 20 | 17 | 85% | 64% | +8.5% | 12.7 | 13 | 77% |
| likely_ticket | 48 | 37 | 77% | 63% | +13.0% | 9.4 | 23 | 61% |
| h2h_ticket | 41 | 32 | 78% | 63% | +11.1% | 9.8 | 18 | 56% |
| late_power | 15 | 13 | 87% | 62% | +5.3% | 11.4 | 7 | 71% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| veto_ticket_best | 32 | 25 | 78% | 61% | +14.8% | 11.4 | 13 | 54% |
| ai_own | 65 | 47 | 72% | 60% | +4.6% | 8.4 | 28 | 46% |
| tax_market | 49 | 36 | 73% | 60% | +8.2% | 9.8 | 23 | 52% |
| power_ticket | 63 | 45 | 71% | 59% | -2.0% | 8.1 | 26 | 38% |
| actual_best | 63 | 44 | 70% | 58% | +1.0% | 8.8 | 26 | 38% |
| actual | 66 | 45 | 68% | 56% | -3.8% | 8.5 | 27 | 37% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| market | 59 | 39 | 66% | 53% | -4.6% | 9.1 | 27 | 41% |
| edge_first | 54 | 36 | 67% | 53% | +6.8% | 10.6 | 27 | 44% |
| single | 26 | 18 | 69% | 50% | +8.0% | 15.0 | 26 | 69% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| late_floor | 11 | 6 | 55% | 28% | -27.9% | 20.9 | 6 | 50% |
| value_single | 92 | 33 | 36% | 27% | -14.9% | 12.5 | 22 | 9% |
| value_ticket | 20 | 8 | 40% | 22% | -3.9% | 27.8 | 18 | 39% |

## Does the AI add anything to the sharp chance?

1207 settled picks. Brier score (lower is better) of the sharp chance shifted toward the AI's chance by weight w:

| w | Brier |
|---|---|
| 0.00 | 0.23272 |
| 0.10 | 0.23289 |
| 0.20 | 0.23308 |
| 0.35 | 0.23341 |
| 0.50 | 0.23378 |
| 1.00 | 0.23536 |

Live weight 0.20 vs 0: Brier gain -3.6 +- 1.8 (x0.0001; positive means the AI helps). Correlation of (AI chance - sharp chance) with (outcome - sharp chance): -0.044 +- 0.029. No measurable benefit from the AI shift yet.

Won minus sharp chance by verdict (picks, mean): AGREE +2.9 points (313), AVOID +0.0 points (309), RISKY +2.6 points (585)

## Does a ticket's joint chance predict its win rate? (no-bet gate test)

Settled shadow tickets of every ticket strategy pooled (one ticket = one strategy on one day); joint chance = product of the legs' sharp chances. A win rate that follows the joint chance means a gate on a high joint chance buys a higher hit rate for fewer bets.

| Joint chance | Tickets | Won | Mean joint chance | Mean legs |
|---|---|---|---|---|
| 0-30% | 22 | 41% | 28% | 2.3 |
| 30-45% | 296 | 50% | 36% | 2.3 |
| 45-60% | 10 | 50% | 49% | 2.1 |
| 60-75% | 7 | 86% | 64% | 1.9 |
| 75-100% | 14 | 86% | 83% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 196 | +0.67 | 0.26 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 35 so far) | 35 | -0.11 | 0.47 |
| AI chance minus sharp chance (logged picks, all bet types) | 392 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.46 +- 0.36 (62); lead books below Pinnacle -0.51 +- 0.27 (134).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 12 | -1.25 | 1.28 |
| tax_market | 24 | -1.22 | 0.88 |
| lead_ticket_best | 8 | -1.18 | 0.60 |
| banker | 8 | -0.96 | 0.62 |
| h2h_ticket_best | 19 | -0.81 | 0.55 |
| power_ticket | 29 | -0.80 | 0.77 |
| fav_wide | 32 | -0.77 | 0.25 |
| market | 22 | -0.74 | 1.03 |
| floor_ticket | 9 | -0.72 | 0.55 |
| veto_ticket_best | 20 | -0.69 | 0.67 |
| ai_own | 24 | -0.69 | 0.87 |
| banker_double | 19 | -0.67 | 0.33 |
| fav_flat | 34 | -0.64 | 0.24 |
| edge_first | 12 | -0.43 | 0.86 |
| prev_rule | 13 | -0.39 | 0.83 |
| h2h_ticket | 22 | -0.30 | 0.42 |
| veto_ticket | 17 | -0.22 | 0.71 |
| value_single | 38 | -0.15 | 0.33 |
| actual | 39 | -0.10 | 0.55 |
| actual_best | 39 | -0.10 | 0.55 |
| tax_best | 40 | +0.20 | 0.48 |
| likely_ticket | 22 | +0.24 | 0.73 |
| value_ticket | 9 | +0.78 | 0.52 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

225 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0306, average of all books 0.0321; paired absolute-error gain of the average over Pinnacle -0.0035 +- 0.0008.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 70 | -0.0060 | 0.0254 |
| betonlineag | 199 | -0.0002 | 0.0295 |
| pinnacle | 225 | +0.0027 | 0.0306 |
| matchbook | 147 | -0.0016 | 0.0327 |
| winamax_de | 185 | -0.0019 | 0.0339 |
| betsson | 215 | -0.0001 | 0.0341 |
| nordicbet | 214 | +0.0000 | 0.0342 |
| williamhill | 198 | -0.0001 | 0.0344 |
| sport888 | 233 | -0.0024 | 0.0344 |
| onexbet | 227 | -0.0020 | 0.0345 |
| codere_it | 161 | -0.0048 | 0.0346 |
| mybookieag | 95 | +0.0018 | 0.0349 |
| coolbet | 164 | -0.0056 | 0.0352 |
| gtbets | 143 | -0.0002 | 0.0353 |
| everygame | 70 | +0.0089 | 0.0354 |
| betclic_fr | 156 | +0.0030 | 0.0354 |
| marathonbet | 166 | +0.0004 | 0.0360 |
| winamax_fr | 171 | +0.0058 | 0.0365 |
| unibet_se | 227 | -0.0020 | 0.0372 |
| unibet_nl | 222 | -0.0046 | 0.0374 |
| leovegas_se | 233 | +0.0011 | 0.0376 |
| betfair_ex_eu | 197 | -0.0011 | 0.0378 |
| unibet_fr | 146 | +0.0163 | 0.0396 |
| pmu_fr | 150 | +0.0111 | 0.0410 |
| tipico_de | 134 | +0.0097 | 0.0415 |
