# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -2.0% after tax on 38 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 58 settled tickets (win rate 36%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 37, 87% of runs end below the start and 68% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 34 | 1.1 | 1.38 | 72% | -4.3% |
| 1.60-2.24 | average | 34 | 1.2 | 1.71 | 58% | -6.5% |
| 2.00-2.80 | average | 34 | 1.9 | 2.12 | 47% | -9.5% |
| 2.50-3.50 | average | 34 | 2.1 | 2.59 | 38% | -11.4% |
| 1.30-1.82 | best | 34 | 1.1 | 1.44 | 73% | -0.3% |
| 1.60-2.24 | best | 34 | 1.6 | 1.78 | 60% | -1.2% |
| 2.00-2.80 | best | 34 | 2.3 | 2.23 | 48% | -2.0% |
| 2.50-3.50 | best | 34 | 2.6 | 2.82 | 39% | -2.4% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 308 different legs won 201 times against 188.7 expected; 252 different fully settled tickets won 146 against 126.0 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 54 | 13 | 16.8 |
| 45-70% | 138 | 88 | 78.9 |
| 70-100% | 116 | 100 | 93.0 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 34 | 2 | +0.25 | +0.25 | 0.18 | -0.01 |
| from 2026-12-01 | average | 2.80 | 6 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 34 | 5 | +0.36 | +0.33 | 0.18 | -0.11 |
| from 2026-12-01 | average | 2.65 | 6 | 1 | +0.20 | +0.13 | 0.13 | -0.20 |
| all days | best | 2.80 | 34 | 13 | +2.34 | +2.33 | 0.59 | -0.04 |
| from 2026-12-01 | best | 2.80 | 6 | 1 | +0.89 | +0.80 | 0.80 | -0.23 |
| all days | best | 2.65 | 34 | 19 | +2.93 | +2.93 | 0.65 | -0.20 |
| from 2026-12-01 | best | 2.65 | 6 | 3 | +1.55 | +1.48 | 1.18 | -0.44 |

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
| fav_wide | 73 | 63 | 86% | 77% | +1.4% | 4.9 | 14 | 64% |
| banker_double | 38 | 34 | 89% | 76% | -2.3% | 5.5 | 19 | 79% |
| fav_flat | 79 | 66 | 84% | 74% | -4.9% | 4.8 | 19 | 58% |
| h2h_ticket_best | 63 | 52 | 83% | 71% | +16.9% | 7.2 | 24 | 62% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| floor_ticket | 24 | 21 | 88% | 69% | +8.7% | 8.7 | 12 | 75% |
| lead_ticket_best | 26 | 22 | 85% | 66% | +12.1% | 9.7 | 9 | 67% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| late_wide | 38 | 30 | 79% | 64% | -9.0% | 7.8 | 14 | 50% |
| banker | 19 | 16 | 84% | 62% | -8.7% | 9.4 | 19 | 84% |
| late_power | 15 | 13 | 87% | 62% | +5.3% | 11.4 | 7 | 71% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| h2h_ticket | 53 | 39 | 74% | 60% | +5.1% | 9.1 | 24 | 50% |
| power_ticket | 79 | 56 | 71% | 60% | -3.2% | 7.2 | 32 | 41% |
| max_chance | 10 | 9 | 90% | 60% | +22.2% | 14.6 | 4 | 75% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| actual_best | 78 | 54 | 69% | 58% | -0.1% | 7.9 | 32 | 41% |
| actual | 81 | 55 | 68% | 57% | -4.5% | 7.6 | 33 | 39% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| tax_market | 62 | 42 | 68% | 55% | -0.3% | 9.2 | 29 | 45% |
| power_value | 24 | 18 | 75% | 55% | -4.7% | 12.9 | 15 | 73% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| market | 72 | 47 | 65% | 54% | -5.0% | 8.4 | 33 | 39% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| late_floor | 22 | 15 | 68% | 47% | -10.1% | 13.5 | 12 | 58% |
| lead_ticket | 20 | 12 | 60% | 39% | -16.9% | 15.9 | 9 | 11% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 131 | 49 | 37% | 30% | -9.8% | 10.7 | 28 | 7% |
| value_ticket | 25 | 9 | 36% | 20% | -13.6% | 24.1 | 23 | 35% |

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
| 30-45% | 349 | 50% | 36% | 2.3 |
| 45-60% | 17 | 53% | 53% | 2.1 |
| 60-75% | 13 | 69% | 64% | 1.8 |
| 75-100% | 19 | 84% | 82% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 241 | +0.72 | 0.25 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 80 so far) | 80 | +0.58 | 0.39 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.63 +- 0.33 (75); lead books below Pinnacle -0.62 +- 0.24 (166).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| tax_market | 21 | -1.58 | 1.01 |
| floor_ticket | 12 | -1.54 | 0.57 |
| lead_ticket_best | 13 | -1.44 | 0.51 |
| h2h_ticket_best | 18 | -1.20 | 0.61 |
| fav_wide | 28 | -1.15 | 0.31 |
| h2h_ticket | 21 | -1.01 | 0.63 |
| power_ticket | 25 | -0.98 | 0.90 |
| fav_flat | 31 | -0.96 | 0.29 |
| market | 20 | -0.78 | 1.35 |
| banker_double | 23 | -0.74 | 0.36 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| edge_first | 12 | -0.60 | 0.86 |
| prev_rule | 9 | -0.50 | 1.21 |
| banker | 10 | -0.49 | 0.61 |
| actual | 38 | -0.19 | 0.58 |
| actual_best | 38 | -0.19 | 0.58 |
| veto_ticket | 14 | -0.11 | 0.91 |
| value_single | 47 | +0.02 | 0.36 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 10 | +1.16 | 0.60 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

257 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0321, average of all books 0.0323; paired absolute-error gain of the average over Pinnacle -0.0012 +- 0.0005.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 83 | -0.0055 | 0.0278 |
| betonlineag | 232 | +0.0007 | 0.0305 |
| pinnacle | 257 | +0.0032 | 0.0321 |
| matchbook | 176 | -0.0008 | 0.0333 |
| winamax_de | 203 | +0.0024 | 0.0337 |
| mybookieag | 108 | +0.0016 | 0.0340 |
| codere_it | 184 | -0.0009 | 0.0341 |
| betsson | 237 | +0.0037 | 0.0343 |
| nordicbet | 235 | +0.0039 | 0.0344 |
| betclic_fr | 158 | +0.0085 | 0.0345 |
| sport888 | 261 | +0.0007 | 0.0345 |
| williamhill | 233 | -0.0000 | 0.0346 |
| onexbet | 274 | -0.0015 | 0.0348 |
| coolbet | 179 | -0.0009 | 0.0348 |
| gtbets | 172 | -0.0001 | 0.0360 |
| marathonbet | 197 | +0.0010 | 0.0364 |
| unibet_nl | 252 | -0.0019 | 0.0367 |
| everygame | 92 | +0.0088 | 0.0370 |
| unibet_se | 275 | -0.0021 | 0.0371 |
| betfair_ex_eu | 237 | -0.0008 | 0.0371 |
| leovegas_se | 282 | +0.0008 | 0.0376 |
| winamax_fr | 183 | +0.0102 | 0.0378 |
| unibet_fr | 175 | +0.0166 | 0.0411 |
| pmu_fr | 179 | +0.0114 | 0.0421 |
| tipico_de | 153 | +0.0150 | 0.0426 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 656 | 0.956 | ok |
| Football | 402 | 0.962 | ok |
| Handball | 22 | 0.955 | ok |
| Tennis | 48 | 0.966 | ok |
