# Historical backtest (close prices)

41971 matches on 1812 match days, seasons 1920, 2021, 2122, 2223, 2324, 2425, 2526, leagues: 17. Data: football-data.co.uk (Joseph Buchdahl). Re-run: `python backtest.py --fetch`.
Price = market average; fair chance = Pinnacle without margin; tickets taxed 15% on winnings; stake 1 per ticket. ROI is profit per unit staked, se its standard error. exp_roi is what Pinnacle's chances predicted.

| strategy | bets | hit | expected hit | avg odds | ROI | se | expected ROI | ROI before tax |
|---|---|---|---|---|---|---|---|---|
| most_likely | 1534 | 37.3% | 36.3% | 2.54 | -14.1% | 2.9% | -16.4% | -5.5% |
| most_likely_2 | 1361 | 37.3% | 36.4% | 2.53 | -14.0% | 3.0% | -16.1% | -5.4% |
| most_likely_no_dc | 1532 | 39.0% | 36.4% | 2.55 | -9.6% | 2.9% | -15.7% | -0.5% |
| most_likely_h2h | 1315 | 36.3% | 35.3% | 2.64 | -13.8% | 3.2% | -16.1% | -5.0% |
| most_likely_totals | 1520 | 36.3% | 35.9% | 2.57 | -15.6% | 2.9% | -16.4% | -7.1% |
| edge_first | 1534 | 32.3% | 32.2% | 2.97 | -14.4% | 3.2% | -14.4% | -5.0% |
| best_single | 1683 | 57.1% | 57.9% | 1.71 | -9.7% | 1.9% | -8.2% | -3.8% |
| value_single | 19471 | 41.9% | 42.3% | 2.64 | -6.9% | 0.8% | -5.5% | +2.1% |
| most_likely_best | 1534 | 37.3% | 36.3% | 2.73 | -7.8% | 3.1% | -10.3% | +1.9% |
| best_single_best | 1683 | 57.2% | 57.9% | 1.79 | -5.9% | 2.0% | -4.6% | +0.7% |
| value_taxed | 248 | 55.6% | 58.9% | 2.03 | -2.7% | 6.0% | +2.0% | +4.7% |
| most_likely_power | 1534 | 38.3% | 37.3% | 2.54 | -11.6% | 2.9% | -14.0% | -2.8% |
| value_taxed_power | 802 | 70.6% | 70.9% | 1.60 | +0.2% | 2.5% | +1.5% | +5.5% |
| fav_flat | 994 | 86.5% | 85.5% | 1.19 | +0.6% | 1.3% | -0.6% | +3.1% |
| fav_wide | 1949 | 80.5% | 78.7% | 1.33 | +1.8% | 1.2% | -0.5% | +5.6% |
| tax_ticket | 1534 | 36.8% | 35.8% | 2.72 | -10.0% | 3.0% | -12.3% | -0.6% |
| tax_ticket_best | 1539 | 34.6% | 36.4% | 2.98 | -8.2% | 3.2% | -3.0% | +1.9% |
| value_single_4 | 6035 | 40.8% | 42.0% | 2.70 | -7.1% | 1.5% | -4.0% | +2.1% |

ROI after tax by season:

| strategy | 1920 | 2021 | 2122 | 2223 | 2324 | 2425 | 2526 |
|---|---|---|---|---|---|---|---|
| most_likely | -8% | -15% | -20% | -14% | -7% | -15% | -25% |
| most_likely_2 | -7% | -11% | -20% | -13% | -8% | -17% | -26% |
| most_likely_no_dc | -3% | -17% | -15% | -5% | +5% | -16% | -20% |
| most_likely_h2h | -25% | -20% | -15% | -7% | +2% | -15% | -20% |
| most_likely_totals | -10% | -18% | -21% | -19% | -11% | -18% | -7% |
| edge_first | -4% | -20% | -13% | -8% | -16% | -21% | -21% |
| best_single | -10% | -8% | -16% | -9% | -15% | +2% | -16% |
| value_single | -5% | -8% | -7% | -10% | -3% | -6% | -10% |
| most_likely_best | -1% | -8% | -13% | -8% | -0% | -9% | -21% |
| best_single_best | -7% | -3% | -12% | -5% | -11% | +5% | -11% |
| value_taxed | -2% | +20% | -16% | -10% | -19% | +43% | +2% |
| most_likely_power | -5% | -23% | -15% | -7% | -3% | -18% | -8% |
| value_taxed_power | +1% | +5% | -2% | +2% | -2% | +5% | -4% |
| fav_flat | +4% | -6% | -1% | +1% | +2% | +1% | +9% |
| fav_wide | +4% | -1% | +0% | +5% | +2% | +0% | +7% |
| tax_ticket | -4% | -12% | -18% | -5% | -6% | -17% | -5% |
| tax_ticket_best | -14% | -9% | -14% | -1% | -1% | -7% | -15% |
| value_single_4 | -10% | -12% | -11% | -4% | -2% | +1% | -8% |

Strategies:

- most_likely: live rule: most likely allowed ticket (code, no AI)
- most_likely_2: same, at most 2 legs
- most_likely_no_dc: same, double chance not allowed
- most_likely_h2h: same, match winner only
- most_likely_totals: same, over/under 2.5 only
- edge_first: allowed ticket with the best chance x odds (edge_first shadow)
- best_single: one single a day: least negative edge at the average price, 1.20-2.00
- value_single: every single where the best price is 2%+ above Pinnacle fair (<= 4.00)
- most_likely_best: the live rule's ticket, each leg at the best price (price shopping)
- best_single_best: best_single at the best price
- value_taxed: singles at the best price with positive expected profit after tax
- most_likely_power: live rule with power-method chances (power_ticket shadow)
- value_taxed_power: tax-proof singles at the best price, power-method chance (power_value shadow)
- fav_flat: moneyline favourites to 1.30 at the best price, taxed EV above -2%, power chance (fav_flat shadow)
- fav_wide: moneyline favourites to 2.00 at the best price, chance 60%+, taxed EV above -2%, power chance (fav_wide shadow)
- tax_ticket: live rule since 6 Nov: allowed ticket with the best expected return after tax, power-method chances
- tax_ticket_best: same, every leg at the best listed price (tax_best shadow)
- value_single_4: same with 4%+ value

## Single legs at the average price (no tax)

| market, odds band | n | hit | ROI | Pinnacle edge |
|---|---|---|---|---|
| dc 1.20-1.40 | 51546 | 71.9% | -8.0% | -8.3% |
| dc 1.40-1.60 | 14621 | 61.0% | -9.3% | -8.5% |
| dc 1.60-1.80 | 8895 | 53.7% | -9.6% | -9.0% |
| dc 1.80-2.00 | 4893 | 48.1% | -9.3% | -9.3% |
| dc 2.00-3.00 | 8387 | 37.2% | -14.3% | -9.4% |
| dc 3.00-6.00 | 2964 | 21.3% | -20.3% | -11.0% |
| h2h 1.20-1.40 | 2819 | 76.6% | -0.3% | -4.1% |
| h2h 1.40-1.60 | 3891 | 66.1% | -0.9% | -4.5% |
| h2h 1.60-1.80 | 5184 | 57.5% | -2.5% | -4.5% |
| h2h 1.80-2.00 | 5660 | 50.5% | -4.2% | -4.5% |
| h2h 2.00-3.00 | 29920 | 38.7% | -4.7% | -5.4% |
| h2h 3.00-6.00 | 58859 | 25.0% | -7.9% | -6.3% |
| totals 1.20-1.40 | 1825 | 70.9% | -5.5% | -5.3% |
| totals 1.40-1.60 | 9963 | 63.6% | -3.9% | -5.0% |
| totals 1.60-1.80 | 17697 | 57.0% | -3.5% | -5.0% |
| totals 1.80-2.00 | 16763 | 50.2% | -5.0% | -5.2% |
| totals 2.00-3.00 | 28818 | 40.7% | -7.9% | -6.1% |
| totals 3.00-6.00 | 1561 | 27.1% | -10.1% | -6.0% |
