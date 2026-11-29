# Standing audits

Built by audit.py from recorded data; nothing here changes a recorded result.

## Real-money go / no-go

NO-GO: none of 8 strategies with 20+ scored bets beats the tax; best is late_wide at -0.3% after tax on 23 bets (negative).

## If the owner bet this ticket rule for real

Resampling the 51 settled tickets (win rate 35%) at the live stake rule from a bankroll of 400: after 30 tickets the median bankroll is 36, 87% of runs end below the start and 69% fall under the minimum stake (cannot place another ticket). Small sample, so read it as a rough guide to the size of the swings, not a forecast.

## Which bet types pay after tax?

Settled picks at the average price, flat stake, after the tax. Handicaps and totals are coin flips that only cost margin and tax; moneyline favourites are the one group near break-even (a return of 0 would be break-even).

| Group | Picks | Won | Market chance | Return after tax | se |
|---|---|---|---|---|---|
| dc | 125 | 68.8% | 65.5% | -10.8% | 5.5 |
| h2h | 180 | 72.8% | 66.6% | -0.6% | 4.7 |
| h2h, odds < 1.30 | 67 | 82.1% | 77.1% | -1.5% | 5.7 |
| h2h, odds >= 1.30 | 113 | 67.3% | 60.4% | -0.1% | 6.7 |
| spreads | 349 | 50.7% | 50.1% | -11.1% | 4.7 |
| spreads, |line| <= 15 | 185 | 50.8% | 50.2% | -10.8% | 6.5 |
| spreads, |line| > 15 | 164 | 50.6% | 50.0% | -11.4% | 6.9 |
| totals | 513 | 53.6% | 52.0% | -9.9% | 3.7 |
| totals Over | 279 | 56.3% | 52.4% | -6.3% | 5.0 |
| totals Under | 234 | 50.4% | 51.6% | -14.2% | 5.6 |

## Favourite-longshot check: results by market-chance band

Settled picks at the average price, flat stake, after the tax. A calibration slope above 1 means favourites win more often than priced and longshots less often (now 1.30).

| Market chance | Picks | Won | Priced | Return after tax | se |
|---|---|---|---|---|---|
| 45-55% | 809 | 51.1% | 50.3% | -11.1% | 3.1 |
| 55-65% | 173 | 61.3% | 58.8% | -8.0% | 5.6 |
| 65-75% | 106 | 79.2% | 71.1% | -0.4% | 5.0 |
| 75-100% | 77 | 84.4% | 77.1% | +0.5% | 5.0 |

## Who leads? Win rate and return after tax by shadow strategy

Settled shadow legs, flat stake at the recorded odds, after the tax. Sorted by the lower bound of the 95% win-rate interval, so a small lucky sample does not top the table. Return leader: prev_rule (+43.6%, 22 legs); a return of 0 would be break-even.

| Strategy | Legs | Won | Win rate | 95% lower | Return after tax | se | Days | Days all legs won |
|---|---|---|---|---|---|---|---|---|
| fav_wide | 44 | 41 | 93% | 82% | +8.8% | 4.7 | 9 | 67% |
| fav_flat | 56 | 50 | 89% | 79% | +1.6% | 4.8 | 14 | 57% |
| prev_rule | 22 | 21 | 95% | 78% | +43.6% | 8.3 | 10 | 90% |
| banker_double | 24 | 22 | 92% | 74% | -0.1% | 6.3 | 12 | 83% |
| floor_ticket | 10 | 10 | 100% | 72% | +23.5% | 3.7 | 5 | 100% |
| late_wide | 23 | 20 | 87% | 68% | +0.6% | 8.5 | 9 | 67% |
| tax_best | 55 | 44 | 80% | 68% | +12.8% | 8.1 | 22 | 59% |
| veto_ticket | 26 | 22 | 85% | 66% | +26.5% | 11.5 | 12 | 67% |
| banker | 12 | 11 | 92% | 65% | -0.0% | 9.2 | 12 | 92% |
| likely_ticket | 46 | 36 | 78% | 64% | +15.2% | 9.5 | 22 | 64% |
| h2h_ticket | 38 | 30 | 79% | 64% | +13.2% | 10.1 | 17 | 59% |
| h2h_ticket_best | 44 | 34 | 77% | 63% | +11.6% | 9.6 | 17 | 53% |
| late_ticket_best | 43 | 33 | 77% | 62% | +13.5% | 10.2 | 19 | 47% |
| ai_own | 63 | 46 | 73% | 61% | +5.9% | 8.5 | 27 | 48% |
| power_value | 18 | 15 | 83% | 61% | +7.6% | 14.1 | 12 | 75% |
| power_ticket | 60 | 43 | 72% | 59% | -1.3% | 8.3 | 25 | 40% |
| veto_ticket_best | 29 | 22 | 76% | 58% | +12.4% | 12.5 | 12 | 50% |
| late_power | 13 | 11 | 85% | 58% | +3.5% | 13.1 | 6 | 67% |
| actual_best | 60 | 42 | 70% | 57% | +1.8% | 9.0 | 25 | 40% |
| tax_market | 46 | 33 | 72% | 57% | +6.0% | 10.4 | 22 | 50% |
| actual | 63 | 43 | 68% | 56% | -3.2% | 8.7 | 26 | 38% |
| late_ticket | 40 | 28 | 70% | 55% | +6.4% | 11.5 | 19 | 42% |
| edge_first | 52 | 35 | 67% | 54% | +8.5% | 10.8 | 26 | 46% |
| market | 56 | 37 | 66% | 53% | -3.9% | 9.4 | 26 | 42% |
| single | 25 | 17 | 68% | 48% | +7.3% | 15.6 | 25 | 68% |
| late_value | 62 | 26 | 42% | 30% | -4.7% | 14.9 | 18 | 28% |
| value_single | 84 | 30 | 36% | 26% | -15.5% | 13.1 | 21 | 10% |
| value_ticket | 19 | 7 | 37% | 19% | -13.1% | 27.6 | 17 | 35% |

## Does the AI add anything to the sharp chance?

1167 settled picks. Brier score (lower is better) of the sharp chance shifted toward the AI's chance by weight w:

| w | Brier |
|---|---|
| 0.00 | 0.23289 |
| 0.10 | 0.23306 |
| 0.20 | 0.23325 |
| 0.35 | 0.23358 |
| 0.50 | 0.23396 |
| 1.00 | 0.23556 |

Live weight 0.20 vs 0: Brier gain -3.6 +- 1.9 (x0.0001; positive means the AI helps). Correlation of (AI chance - sharp chance) with (outcome - sharp chance): -0.043 +- 0.029. No measurable benefit from the AI shift yet.

Won minus sharp chance by verdict (picks, mean): AGREE +3.0 points (300), AVOID +0.8 points (295), RISKY +2.5 points (572)

## Does a ticket's joint chance predict its win rate? (no-bet gate test)

Settled shadow tickets of every ticket strategy pooled (one ticket = one strategy on one day); joint chance = product of the legs' sharp chances. A win rate that follows the joint chance means a gate on a high joint chance buys a higher hit rate for fewer bets.

| Joint chance | Tickets | Won | Mean joint chance | Mean legs |
|---|---|---|---|---|
| 0-30% | 22 | 41% | 28% | 2.3 |
| 30-45% | 278 | 51% | 36% | 2.3 |
| 45-60% | 9 | 56% | 49% | 2.1 |
| 60-75% | 6 | 83% | 63% | 1.8 |
| 75-100% | 13 | 85% | 83% | 2.0 |

## What predicts the sharp price's move before kick-off?

A slope of 1 means Pinnacle moves all the way to the signal by the close, 0 that the signal says nothing. Match-winner prices; the move is far less noisy than results, so this settles questions much sooner. The lead books (BetOnline, Betfair Exchange, Matchbook) were chosen after comparing 22 books on matches up to 26 Nov, so only the later row is a fair test.

| Signal | Matches or picks | Slope | se |
|---|---|---|---|
| Lead books minus Pinnacle, all matches | 176 | +0.78 | 0.28 |
| Lead books minus Pinnacle, first priced from 2026-11-27 (out of sample, 15 so far) | 15 | +0.10 | 0.63 |
| AI chance minus sharp chance (logged picks, all bet types) | 360 | +0.02 | 0.03 |

Mean move of the favourite's chance (points): lead books at or above Pinnacle +0.77 +- 0.41 (52); lead books below Pinnacle -0.49 +- 0.29 (124).

Which strategies' match-winner legs lose sharp support after they are picked (closing minus that morning's Pinnacle power chance; negative = the chance used to choose them was too high):

| Strategy | Legs | Move (points) | se |
|---|---|---|---|
| power_value | 10 | -1.51 | 1.54 |
| tax_market | 22 | -1.32 | 0.95 |
| power_ticket | 26 | -0.94 | 0.85 |
| fav_wide | 26 | -0.84 | 0.28 |
| banker_double | 16 | -0.81 | 0.38 |
| market | 20 | -0.80 | 1.13 |
| ai_own | 22 | -0.71 | 0.95 |
| h2h_ticket_best | 16 | -0.64 | 0.59 |
| fav_flat | 31 | -0.58 | 0.25 |
| veto_ticket_best | 17 | -0.51 | 0.75 |
| edge_first | 11 | -0.48 | 0.94 |
| prev_rule | 11 | -0.37 | 0.98 |
| h2h_ticket | 19 | -0.24 | 0.48 |
| value_single | 32 | -0.23 | 0.39 |
| veto_ticket | 14 | -0.16 | 0.87 |
| actual | 36 | +0.03 | 0.58 |
| actual_best | 36 | +0.03 | 0.58 |
| tax_best | 37 | +0.36 | 0.50 |
| likely_ticket | 20 | +0.50 | 0.76 |
| value_ticket | 9 | +0.78 | 0.52 |

## Which bookmaker's first price best predicts Pinnacle's closing chance?

199 match sides. RMSE of the first-seen chance against the closing power chance: Pinnacle 0.0320, average of all books 0.0330; paired absolute-error gain of the average over Pinnacle -0.0029 +- 0.0008.

| Bookmaker | Matches | Bias | RMSE |
|---|---|---|---|
| betanysports | 59 | -0.0086 | 0.0264 |
| betonlineag | 176 | -0.0011 | 0.0306 |
| pinnacle | 199 | +0.0022 | 0.0320 |
| matchbook | 125 | -0.0028 | 0.0345 |
| winamax_de | 161 | -0.0025 | 0.0347 |
| betsson | 190 | -0.0005 | 0.0350 |
| nordicbet | 189 | -0.0005 | 0.0351 |
| sport888 | 212 | -0.0022 | 0.0354 |
| williamhill | 181 | -0.0007 | 0.0354 |
| onexbet | 206 | -0.0023 | 0.0356 |
| codere_it | 140 | -0.0058 | 0.0361 |
| mybookieag | 87 | +0.0017 | 0.0363 |
| betclic_fr | 132 | +0.0024 | 0.0364 |
| gtbets | 128 | +0.0004 | 0.0366 |
| coolbet | 139 | -0.0065 | 0.0370 |
| winamax_fr | 147 | +0.0054 | 0.0374 |
| marathonbet | 144 | -0.0004 | 0.0375 |
| everygame | 59 | +0.0089 | 0.0376 |
| unibet_se | 204 | -0.0031 | 0.0382 |
| unibet_nl | 197 | -0.0053 | 0.0382 |
| leovegas_se | 210 | -0.0000 | 0.0384 |
| betfair_ex_eu | 175 | -0.0019 | 0.0395 |
| unibet_fr | 124 | +0.0152 | 0.0396 |
| pmu_fr | 128 | +0.0100 | 0.0416 |
| tipico_de | 109 | +0.0084 | 0.0432 |
