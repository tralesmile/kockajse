# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -2.0% after tax on 35 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 57 settled tickets (win rate 37%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 39, 85% of runs end below the start and 65% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 33 | 1.1 | 1.38 | 72% | -4.2% |
| 1.60-2.24 | average | 33 | 1.2 | 1.71 | 58% | -6.4% |
| 2.00-2.80 | average | 33 | 1.9 | 2.12 | 46% | -9.4% |
| 2.50-3.50 | average | 33 | 2.1 | 2.59 | 38% | -11.3% |
| 1.30-1.82 | best | 33 | 1.2 | 1.44 | 73% | -0.3% |
| 1.60-2.24 | best | 33 | 1.6 | 1.78 | 60% | -1.1% |
| 2.00-2.80 | best | 33 | 2.3 | 2.22 | 48% | -1.9% |
| 2.50-3.50 | best | 33 | 2.5 | 2.81 | 39% | -2.3% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 298 different legs won 198 times against 183.2 expected; 246 different fully settled tickets won 144 against 123.4 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 50 | 12 | 15.4 |
| 45-70% | 135 | 87 | 77.1 |
| 70-100% | 113 | 99 | 90.7 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 33 | 2 | +0.25 | +0.26 | 0.18 | -0.01 |
| from 2026-12-01 | average | 2.80 | 5 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 33 | 5 | +0.37 | +0.34 | 0.18 | -0.12 |
| from 2026-12-01 | average | 2.65 | 5 | 1 | +0.24 | +0.15 | 0.15 | -0.24 |
| all days | best | 2.80 | 33 | 12 | +2.24 | +2.26 | 0.61 | +0.00 |
| from 2026-12-01 | best | 2.80 | 5 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | best | 2.65 | 33 | 18 | +2.80 | +2.81 | 0.66 | -0.19 |
| from 2026-12-01 | best | 2.65 | 5 | 2 | +0.44 | +0.37 | 0.52 | -0.40 |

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
| fav_wide | 67 | 59 | 88% | 78% | +3.2% | 4.8 | 13 | 69% |
| fav_flat | 75 | 64 | 85% | 76% | -2.9% | 4.7 | 18 | 61% |
| banker_double | 36 | 32 | 89% | 75% | -2.9% | 5.8 | 18 | 78% |
| lead_ticket_best | 23 | 21 | 91% | 73% | +21.2% | 8.2 | 8 | 75% |
| floor_ticket | 22 | 20 | 91% | 72% | +12.8% | 8.0 | 11 | 82% |
| h2h_ticket_best | 60 | 50 | 83% | 72% | +18.5% | 7.2 | 23 | 65% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| late_wide | 35 | 29 | 83% | 67% | -4.3% | 7.6 | 13 | 54% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| h2h_ticket | 51 | 39 | 76% | 63% | +9.2% | 9.0 | 23 | 52% |
| late_power | 15 | 13 | 87% | 62% | +5.3% | 11.4 | 7 | 71% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| banker | 18 | 15 | 83% | 61% | -9.6% | 9.9 | 18 | 83% |
| power_ticket | 76 | 54 | 71% | 60% | -2.6% | 7.4 | 31 | 42% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| actual_best | 76 | 53 | 70% | 59% | +0.8% | 8.0 | 31 | 42% |
| actual | 79 | 54 | 68% | 57% | -3.7% | 7.7 | 32 | 41% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| tax_market | 60 | 41 | 68% | 56% | +1.0% | 9.3 | 28 | 46% |
| power_value | 24 | 18 | 75% | 55% | -4.7% | 12.9 | 15 | 73% |
| market | 70 | 46 | 66% | 54% | -4.5% | 8.5 | 32 | 41% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| late_floor | 18 | 12 | 67% | 44% | -12.2% | 15.2 | 10 | 60% |
| lead_ticket | 18 | 11 | 61% | 39% | -17.0% | 16.4 | 8 | 12% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 121 | 45 | 37% | 29% | -11.9% | 11.0 | 27 | 7% |
| value_ticket | 24 | 8 | 33% | 18% | -19.9% | 24.2 | 22 | 32% |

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
| 30-45% | 339 | 52% | 36% | 2.3 |
| 45-60% | 15 | 53% | 52% | 2.1 |
| 60-75% | 12 | 75% | 64% | 1.8 |
| 75-100% | 18 | 83% | 82% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 232 | +0.69 | 0.25 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 71 so far) | 71 | +0.44 | 0.40 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.63 +- 0.34 (73); lead books below Pinnacle -0.58 +- 0.24 (159).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| lead_ticket_best | 11 | -1.96 | 0.44 |
| tax_market | 21 | -1.58 | 1.01 |
| floor_ticket | 12 | -1.54 | 0.57 |
| h2h_ticket_best | 17 | -1.37 | 0.62 |
| fav_wide | 27 | -1.14 | 0.32 |
| power_ticket | 25 | -0.98 | 0.90 |
| h2h_ticket | 20 | -0.98 | 0.66 |
| fav_flat | 30 | -0.95 | 0.30 |
| banker_double | 23 | -0.74 | 0.36 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| edge_first | 12 | -0.60 | 0.86 |
| prev_rule | 9 | -0.50 | 1.21 |
| banker | 10 | -0.49 | 0.61 |
| market | 19 | -0.37 | 1.36 |
| actual | 38 | -0.19 | 0.58 |
| actual_best | 38 | -0.19 | 0.58 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 43 | +0.06 | 0.40 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 10 | +1.16 | 0.60 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

248 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0322, average of all books 0.0323; paired absolute-error gain of the average over Pinnacle -0.0014 +- 0.0005.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 80 | -0.0055 | 0.0282 |
| betonlineag | 223 | +0.0004 | 0.0305 |
| pinnacle | 248 | +0.0029 | 0.0322 |
| matchbook | 169 | -0.0013 | 0.0334 |
| winamax_de | 195 | +0.0018 | 0.0336 |
| betclic_fr | 150 | +0.0081 | 0.0342 |
| mybookieag | 106 | +0.0017 | 0.0342 |
| betsson | 229 | +0.0034 | 0.0343 |
| codere_it | 176 | -0.0012 | 0.0343 |
| nordicbet | 227 | +0.0036 | 0.0344 |
| sport888 | 254 | +0.0004 | 0.0344 |
| williamhill | 233 | -0.0000 | 0.0346 |
| onexbet | 266 | -0.0016 | 0.0348 |
| coolbet | 171 | -0.0013 | 0.0349 |
| gtbets | 165 | -0.0003 | 0.0361 |
| marathonbet | 189 | +0.0007 | 0.0366 |
| unibet_nl | 243 | -0.0020 | 0.0368 |
| unibet_se | 266 | -0.0021 | 0.0372 |
| everygame | 84 | +0.0084 | 0.0373 |
| betfair_ex_eu | 229 | -0.0011 | 0.0374 |
| winamax_fr | 175 | +0.0098 | 0.0375 |
| leovegas_se | 273 | +0.0008 | 0.0376 |
| unibet_fr | 167 | +0.0161 | 0.0407 |
| pmu_fr | 171 | +0.0116 | 0.0421 |
| tipico_de | 145 | +0.0148 | 0.0430 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 637 | 0.956 | ok |
| Football | 384 | 0.962 | ok |
| Handball | 19 | 0.958 | ok |
| Tennis | 48 | 0.966 | ok |
