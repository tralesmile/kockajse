# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -2.1% after tax on 33 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 55 settled tickets (win rate 35%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 34, 89% of runs end below the start and 72% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 31 | 1.1 | 1.39 | 72% | -4.2% |
| 1.60-2.24 | average | 31 | 1.2 | 1.72 | 58% | -6.3% |
| 2.00-2.80 | average | 31 | 1.9 | 2.12 | 47% | -9.3% |
| 2.50-3.50 | average | 31 | 2.1 | 2.58 | 38% | -11.2% |
| 1.30-1.82 | best | 31 | 1.2 | 1.44 | 73% | -0.2% |
| 1.60-2.24 | best | 31 | 1.6 | 1.78 | 60% | -1.0% |
| 2.00-2.80 | best | 31 | 2.3 | 2.24 | 48% | -1.9% |
| 2.50-3.50 | best | 31 | 2.5 | 2.83 | 39% | -2.2% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 280 different legs won 184 times against 170.5 expected; 228 different fully settled tickets won 131 against 112.6 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 49 | 12 | 15.1 |
| 45-70% | 130 | 84 | 74.2 |
| 70-100% | 101 | 88 | 81.2 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 31 | 2 | +0.27 | +0.27 | 0.19 | -0.01 |
| from 2026-12-01 | average | 2.80 | 3 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 31 | 4 | +0.36 | +0.34 | 0.20 | -0.09 |
| from 2026-12-01 | average | 2.65 | 3 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | best | 2.80 | 31 | 12 | +2.39 | +2.41 | 0.64 | +0.00 |
| from 2026-12-01 | best | 2.80 | 3 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | best | 2.65 | 31 | 18 | +2.98 | +2.99 | 0.69 | -0.20 |
| from 2026-12-01 | best | 2.65 | 3 | 2 | +0.73 | +0.62 | 0.90 | -0.67 |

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
| fav_wide | 62 | 54 | 87% | 77% | +1.4% | 5.1 | 11 | 64% |
| banker_double | 32 | 29 | 91% | 76% | -1.3% | 5.7 | 16 | 81% |
| fav_flat | 71 | 60 | 85% | 74% | -4.3% | 4.9 | 16 | 56% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| h2h_ticket_best | 54 | 44 | 81% | 69% | +17.0% | 8.0 | 21 | 62% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| late_wide | 33 | 28 | 85% | 69% | -1.7% | 7.5 | 12 | 58% |
| floor_ticket | 18 | 16 | 89% | 67% | +10.6% | 9.7 | 9 | 78% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| lead_ticket_best | 17 | 15 | 88% | 66% | +16.8% | 10.9 | 6 | 67% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 47 | 37 | 79% | 65% | +12.5% | 9.1 | 21 | 57% |
| banker | 16 | 14 | 88% | 64% | -5.0% | 9.3 | 16 | 88% |
| late_power | 15 | 13 | 87% | 62% | +5.3% | 11.4 | 7 | 71% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| power_ticket | 70 | 48 | 69% | 57% | -5.4% | 7.9 | 29 | 38% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| actual_best | 70 | 47 | 67% | 56% | -2.1% | 8.5 | 29 | 38% |
| tax_market | 56 | 38 | 68% | 55% | -0.6% | 9.6 | 26 | 46% |
| actual | 73 | 48 | 66% | 54% | -6.6% | 8.2 | 30 | 37% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| power_value | 23 | 17 | 74% | 54% | -5.7% | 13.5 | 14 | 71% |
| market | 66 | 43 | 65% | 53% | -5.6% | 8.7 | 30 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| late_floor | 16 | 11 | 69% | 44% | -9.5% | 15.9 | 9 | 67% |
| lead_ticket | 14 | 9 | 64% | 39% | -13.4% | 18.4 | 6 | 17% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 117 | 43 | 37% | 29% | -12.2% | 11.3 | 25 | 8% |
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
| 30-45% | 319 | 51% | 36% | 2.3 |
| 45-60% | 14 | 57% | 52% | 2.1 |
| 60-75% | 10 | 70% | 64% | 1.8 |
| 75-100% | 16 | 88% | 83% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 216 | +0.67 | 0.26 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 55 so far) | 55 | +0.40 | 0.43 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.55 +- 0.36 (68); lead books below Pinnacle -0.61 +- 0.25 (148).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| lead_ticket_best | 8 | -2.07 | 0.48 |
| tax_market | 20 | -1.71 | 1.06 |
| floor_ticket | 8 | -1.38 | 0.76 |
| h2h_ticket_best | 14 | -1.28 | 0.73 |
| power_ticket | 23 | -1.07 | 0.97 |
| h2h_ticket | 19 | -1.03 | 0.70 |
| banker | 8 | -0.95 | 0.62 |
| fav_wide | 24 | -0.94 | 0.33 |
| fav_flat | 27 | -0.75 | 0.30 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| banker_double | 19 | -0.66 | 0.33 |
| market | 18 | -0.63 | 1.41 |
| edge_first | 12 | -0.60 | 0.86 |
| prev_rule | 9 | -0.50 | 1.21 |
| value_single | 41 | -0.19 | 0.37 |
| veto_ticket | 14 | -0.11 | 0.91 |
| actual | 36 | -0.05 | 0.61 |
| actual_best | 36 | -0.05 | 0.61 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 10 | +1.16 | 0.60 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

232 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0324, average of all books 0.0324; paired absolute-error gain of the average over Pinnacle -0.0014 +- 0.0005.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 79 | -0.0055 | 0.0284 |
| betonlineag | 212 | +0.0005 | 0.0306 |
| pinnacle | 232 | +0.0034 | 0.0324 |
| matchbook | 163 | -0.0012 | 0.0336 |
| winamax_de | 185 | +0.0022 | 0.0338 |
| betsson | 217 | +0.0035 | 0.0344 |
| nordicbet | 216 | +0.0036 | 0.0344 |
| sport888 | 239 | +0.0006 | 0.0345 |
| mybookieag | 100 | +0.0019 | 0.0345 |
| betclic_fr | 146 | +0.0079 | 0.0345 |
| codere_it | 168 | -0.0008 | 0.0346 |
| williamhill | 222 | +0.0005 | 0.0346 |
| onexbet | 251 | -0.0011 | 0.0348 |
| coolbet | 164 | -0.0012 | 0.0352 |
| gtbets | 155 | +0.0003 | 0.0364 |
| marathonbet | 182 | +0.0007 | 0.0368 |
| unibet_nl | 229 | -0.0015 | 0.0370 |
| unibet_se | 251 | -0.0018 | 0.0374 |
| everygame | 81 | +0.0081 | 0.0376 |
| winamax_fr | 167 | +0.0098 | 0.0377 |
| betfair_ex_eu | 218 | -0.0006 | 0.0377 |
| leovegas_se | 257 | +0.0013 | 0.0378 |
| unibet_fr | 158 | +0.0164 | 0.0408 |
| pmu_fr | 163 | +0.0110 | 0.0422 |
| tipico_de | 139 | +0.0154 | 0.0429 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 558 | 0.956 | ok |
| Football | 360 | 0.962 | ok |
| Handball | 17 | 0.956 | ok |
| Tennis | 48 | 0.966 | ok |
