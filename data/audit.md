# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 10 strategies with 20+ scored bets beats the tax; best is late_wide at -2.1% after tax on 30 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 54 settled tickets (win rate 35%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 37, 88% of runs end below the start and 70% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Success rate against the minimum total price

Each archived day replayed with the ticket rule on match-winner bets (no AI), for total odds in the range shown (your setting today is 2.50 to 3.50). Win chance is the morning sharp chance, so the real figure is likely a little lower. Return after tax is per ticket (below 0 loses money) and is flattered more than the win chance, most of all at the best price: prices that look good in the morning tend to look less good by kick-off (the scoreboard's figures at closing prices are the stricter ones).

| Total odds | Price | Days | Mean legs | Mean odds | Win chance | Return after tax |
|---|---|---|---|---|---|---|
| 1.30-1.82 | average | 30 | 1.1 | 1.39 | 72% | -4.1% |
| 1.60-2.24 | average | 30 | 1.2 | 1.72 | 58% | -6.2% |
| 2.00-2.80 | average | 30 | 1.9 | 2.13 | 47% | -9.2% |
| 2.50-3.50 | average | 30 | 2.1 | 2.58 | 38% | -11.1% |
| 1.30-1.82 | best | 30 | 1.2 | 1.45 | 73% | -0.1% |
| 1.60-2.24 | best | 30 | 1.6 | 1.79 | 60% | -1.0% |
| 2.00-2.80 | best | 30 | 2.3 | 2.24 | 48% | -1.8% |
| 2.50-3.50 | best | 30 | 2.5 | 2.83 | 38% | -2.2% |

## Do closing chances predict results? (the win-rate yardstick)

Bets with a price within an hour of kick-off, late strategies left out: 269 different legs won 174 times against 163.4 expected; 225 different fully settled tickets won 128 against 111.2 (tickets share legs, so they are not independent).

| Leg chance at close | Legs | Won | Expected |
|---|---|---|---|
| 0-45% | 48 | 11 | 14.8 |
| 45-70% | 124 | 79 | 70.5 |
| 70-100% | 97 | 84 | 78.1 |

## Does a lower ceiling on total odds win more often?

The ticket rule (match winners, no AI) with total odds from your minimum up to the ceiling, falling back to the full range when nothing fits, against the full range on the same days. Changes are in percentage points per ticket (plus is better). "Corrected" allows for price moves before kick-off. The side test "tight_ticket" applies the same cap after the AI's ratings.

| Period | Price | Ceiling | Days | Days differing | Win chance | Corrected win chance | se | Corrected return after tax |
|---|---|---|---|---|---|---|---|---|
| all days | average | 2.80 | 30 | 2 | +0.28 | +0.28 | 0.20 | -0.01 |
| from 2026-12-01 | average | 2.80 | 2 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | average | 2.65 | 30 | 4 | +0.37 | +0.35 | 0.20 | -0.09 |
| from 2026-12-01 | average | 2.65 | 2 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | best | 2.80 | 30 | 12 | +2.47 | +2.49 | 0.65 | +0.00 |
| from 2026-12-01 | best | 2.80 | 2 | 0 | +0.00 | +0.00 | 0.00 | +0.00 |
| all days | best | 2.65 | 30 | 17 | +3.08 | +3.11 | 0.70 | -0.13 |
| from 2026-12-01 | best | 2.65 | 2 | 1 | +1.03 | +1.20 | 1.20 | +0.16 |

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
| fav_wide | 50 | 47 | 94% | 84% | +10.5% | 4.2 | 10 | 70% |
| fav_flat | 59 | 53 | 90% | 80% | +2.3% | 4.6 | 15 | 60% |
| banker_double | 30 | 27 | 90% | 74% | -1.8% | 6.1 | 15 | 80% |
| floor_ticket | 16 | 15 | 94% | 72% | +16.4% | 8.1 | 8 | 88% |
| prev_rule | 26 | 23 | 88% | 71% | +33.0% | 10.5 | 12 | 75% |
| late_wide | 30 | 26 | 87% | 70% | +0.9% | 7.5 | 11 | 64% |
| tax_best | 62 | 50 | 81% | 69% | +15.0% | 7.7 | 25 | 60% |
| h2h_ticket_best | 52 | 42 | 81% | 68% | +15.4% | 8.2 | 20 | 60% |
| likely_ticket | 52 | 41 | 79% | 66% | +15.8% | 8.8 | 25 | 64% |
| veto_ticket | 33 | 27 | 82% | 66% | +22.9% | 10.8 | 15 | 60% |
| power_value | 20 | 17 | 85% | 64% | +8.5% | 12.7 | 13 | 77% |
| h2h_ticket | 45 | 35 | 78% | 64% | +10.8% | 9.4 | 20 | 55% |
| late_power | 15 | 13 | 87% | 62% | +5.3% | 11.4 | 7 | 71% |
| banker | 15 | 13 | 87% | 62% | -5.7% | 10.0 | 15 | 87% |
| veto_ticket_best | 36 | 28 | 78% | 62% | +16.1% | 11.0 | 15 | 53% |
| late_ticket_best | 45 | 34 | 76% | 61% | +11.7% | 10.1 | 20 | 45% |
| lead_ticket_best | 14 | 12 | 86% | 60% | +13.2% | 13.1 | 5 | 60% |
| ai_own | 69 | 49 | 71% | 59% | +3.5% | 8.3 | 30 | 43% |
| tax_market | 53 | 38 | 72% | 58% | +5.0% | 9.6 | 25 | 48% |
| actual_best | 67 | 47 | 70% | 58% | +2.3% | 8.5 | 28 | 39% |
| power_ticket | 67 | 47 | 70% | 58% | -3.4% | 8.0 | 28 | 39% |
| actual | 70 | 48 | 69% | 57% | -2.6% | 8.2 | 29 | 38% |
| edge_first | 58 | 40 | 69% | 56% | +11.0% | 10.1 | 29 | 48% |
| market | 63 | 42 | 67% | 54% | -3.4% | 8.8 | 29 | 41% |
| late_ticket | 42 | 29 | 69% | 54% | +4.8% | 11.3 | 20 | 40% |
| single | 28 | 20 | 71% | 53% | +12.7% | 14.3 | 28 | 71% |
| lead_ticket | 11 | 7 | 64% | 35% | -13.3% | 21.4 | 5 | 20% |
| late_floor | 12 | 7 | 58% | 32% | -21.3% | 20.2 | 7 | 57% |
| late_value | 67 | 28 | 42% | 31% | -7.2% | 14.1 | 19 | 26% |
| value_single | 99 | 35 | 35% | 27% | -15.8% | 12.1 | 24 | 8% |
| value_ticket | 22 | 8 | 36% | 20% | -12.6% | 25.9 | 20 | 35% |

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
| 0-30% | 37 | 35% | 28% | 2.6 |
| 30-45% | 313 | 50% | 36% | 2.3 |
| 45-60% | 12 | 50% | 51% | 2.1 |
| 60-75% | 9 | 78% | 64% | 1.8 |
| 75-100% | 15 | 87% | 83% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 207 | +0.81 | 0.26 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 46 so far) | 46 | +0.86 | 0.49 |
| AI chance minus sharp chance (logged picks, all bet types) | 399 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.61 +- 0.38 (64); lead books below Pinnacle -0.62 +- 0.26 (143).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| tax_market | 20 | -1.71 | 1.06 |
| h2h_ticket_best | 13 | -1.33 | 0.79 |
| power_ticket | 23 | -1.07 | 0.97 |
| h2h_ticket | 18 | -1.06 | 0.74 |
| fav_wide | 23 | -0.98 | 0.34 |
| fav_flat | 26 | -0.78 | 0.31 |
| banker_double | 18 | -0.70 | 0.35 |
| veto_ticket_best | 17 | -0.69 | 0.82 |
| ai_own | 23 | -0.68 | 0.92 |
| market | 18 | -0.63 | 1.41 |
| edge_first | 12 | -0.60 | 0.86 |
| prev_rule | 9 | -0.50 | 1.21 |
| value_single | 38 | -0.22 | 0.40 |
| veto_ticket | 14 | -0.11 | 0.91 |
| actual | 36 | -0.05 | 0.61 |
| actual_best | 36 | -0.05 | 0.61 |
| likely_ticket | 20 | +0.16 | 0.81 |
| tax_best | 38 | +0.26 | 0.52 |
| value_ticket | 10 | +1.16 | 0.60 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

223 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0329, average of all books 0.0328; paired absolute-error gain of the average over Pinnacle -0.0011 +- 0.0005.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 76 | -0.0055 | 0.0287 |
| betonlineag | 209 | +0.0002 | 0.0306 |
| pinnacle | 223 | +0.0033 | 0.0329 |
| matchbook | 157 | -0.0013 | 0.0342 |
| winamax_de | 179 | +0.0022 | 0.0342 |
| betsson | 210 | +0.0032 | 0.0347 |
| nordicbet | 209 | +0.0033 | 0.0347 |
| sport888 | 231 | +0.0005 | 0.0348 |
| betclic_fr | 141 | +0.0078 | 0.0349 |
| mybookieag | 97 | +0.0022 | 0.0349 |
| williamhill | 212 | +0.0004 | 0.0352 |
| codere_it | 161 | -0.0008 | 0.0352 |
| onexbet | 241 | -0.0014 | 0.0352 |
| coolbet | 158 | -0.0014 | 0.0357 |
| gtbets | 149 | -0.0002 | 0.0369 |
| marathonbet | 176 | +0.0008 | 0.0374 |
| unibet_nl | 219 | -0.0018 | 0.0374 |
| unibet_se | 241 | -0.0021 | 0.0378 |
| winamax_fr | 162 | +0.0095 | 0.0379 |
| leovegas_se | 247 | +0.0010 | 0.0382 |
| betfair_ex_eu | 211 | -0.0006 | 0.0383 |
| everygame | 76 | +0.0082 | 0.0387 |
| unibet_fr | 153 | +0.0160 | 0.0409 |
| pmu_fr | 157 | +0.0109 | 0.0427 |
| tipico_de | 132 | +0.0158 | 0.0436 |

## Price sanity check by sport

A favourite's average price times the sharp chance should be below 1 (the bookmakers' margin). A sport above 0.995 probably compares prices for different bets; look at the raw prices before trusting any "value" there.

| Sport | Matches | Average price x sharp chance | Check |
|---|---|---|---|
| Basketball | 536 | 0.956 | ok |
| Football | 352 | 0.962 | ok |
| Handball | 16 | 0.955 | ok |
| Tennis | 48 | 0.966 | ok |
