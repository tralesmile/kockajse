# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled |
|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 28 | 16 | -13.5% | 2.1 | 0% | 0.00 | undecided | - | -10% | 27 |
| Market only (most likely ticket, no AI) | 28 | 13 | -16.1% | 3.0 | 0% | 0.00 | undecided | +0.7 ± 2.5 (10 d) | -7% | 27 |
| The AI's own ticket | 28 | 13 | -17.7% | 1.9 | 0% | 0.00 | undecided | -2.5 ± 1.4 (12 d) | +20% | 27 |
| Best expected return within the AI's verdicts | 27 | 14 | -16.5% | 2.2 | 0% | 0.00 | undecided | -4.4 ± 1.6 (13 d) | +19% | 26 |
| Value ticket at the best bookmaker price | 18 | 13 | -7.5% | 1.4 | 0% | 0.00 | undecided | +9.7 ± 2.1 (10 d) | -5% | 17 |
| Value singles at the best bookmaker price | 92 | 55 | -8.3% | 1.1 | 0% | 0.00 | loses after tax | +7.1 ± 1.9 (13 d) | -15% | 84 |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 |
| Late value singles (best price minutes before kick-off) | 62 | 62 | -6.1% | 0.3 | 0% | 0.00 | loses after tax | +7.1 ± 2.1 (14 d) | -5% | 62 |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 13 | 13 | +1.4% | 0.6 | 99% | 1.00 | undecided | +13.2 ± 1.8 (6 d) | +4% | 13 |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 23 | 23 | -0.3% | 0.3 | 14% | 1.00 | undecided | +14.7 ± 2.7 (6 d) | +1% | 23 |
| The real ticket at the best bookmaker price (price shopping) | 26 | 16 | -7.6% | 2.2 | 0% | 0.01 | undecided | +5.9 ± 0.5 (16 d) | +5% | 25 |
| One single a day (best value pick the AI allows) | 26 | 17 | -7.9% | 0.9 | 0% | 0.00 | undecided | +4.4 ± 2.1 (13 d) | +7% | 25 |
| Value singles that still pay after the 15% tax | 5 | 4 | -11.0% | 1.8 | 0% | 1.00 | undecided | - | -48% | 5 |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 20 | 14 | -1.9% | 1.5 | 11% | 1.00 | undecided | +14.1 ± 1.4 (7 d) | +8% | 18 |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 59 | 32 | -1.3% | 0.3 | 0% | 1.00 | undecided | +11.6 ± 2.4 (8 d) | +2% | 56 |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 50 | 28 | -1.9% | 0.5 | 0% | 0.73 | undecided | +13.2 ± 2.7 (6 d) | +9% | 44 |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 |
| The previous real-ticket rule (all bet types, best return after tax) | 11 | 5 | -16.4% | 2.2 | 0% | 1.00 | undecided | -1.6 ± 2.4 (5 d) | +124% | 10 |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 6 | 3 | -3.1% | 2.7 | 13% | 1.00 | undecided | +13.0 ± 1.9 (3 d) | +52% | 5 |
| Banker: the single most likely bet of the day (power chance, best price) | 13 | 7 | -2.5% | 1.0 | 1% | 1.00 | undecided | +14.9 ± 2.9 (6 d) | -0% | 12 |
| Banker double: the two most likely bets on different matches (best price) | 13 | 6 | -6.0% | 1.4 | 0% | 1.00 | undecided | +11.9 ± 2.9 (6 d) | -1% | 12 |
| Most likely ticket using power-method chances | 26 | 13 | -16.6% | 2.7 | 0% | 0.00 | undecided | -0.0 ± 1.9 (9 d) | -8% | 25 |
| The old ticket rule: most likely ticket within the AI's verdicts | 23 | 14 | -13.0% | 2.1 | 0% | 0.00 | undecided | -0.7 ± 1.2 (12 d) | +47% | 22 |
| The real ticket rule at the best bookmaker prices | 23 | 12 | -6.1% | 2.4 | 1% | 0.06 | undecided | +8.9 ± 1.7 (11 d) | +43% | 22 |
| Market only, best return after tax (no AI) | 23 | 9 | -15.0% | 4.3 | 0% | 1.00 | undecided | +0.9 ± 2.8 (7 d) | +18% | 22 |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 13 | 7 | -13.8% | 2.4 | 0% | 1.00 | undecided | -1.3 ± 2.0 (6 d) | +66% | 12 |
| AI as veto only, at the best bookmaker prices | 13 | 7 | -6.2% | 3.2 | 3% | 1.00 | undecided | +7.5 ± 3.2 (7 d) | +32% | 12 |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 18 | 6 | -11.2% | 2.4 | 0% | 1.00 | undecided | +4.0 ± 1.9 (5 d) | +39% | 17 |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 18 | 2 | -5.0% | 0.1 | 0% | 1.00 | undecided | +10.1 ± 2.1 (2 d) | +41% | 17 |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 2 | 0 | - | - | - | - | undecided | - | +132% | 1 |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 3 | 1 | -4.6% | - | - | - | undecided | - | +16% | 2 |
| Lead-book ticket at the best bookmaker prices (no AI) | 3 | 1 | -4.9% | - | - | - | undecided | - | +14% | 2 |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | +4.4% | 1.4 | 100% | 1.00 | undecided | - | -49% | 3 |
| Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 19 | 19 | -16.2% | 0.5 | 0% | 0.00 | undecided | -3.3 ± 2.2 (13 d) | +5% | 19 |
| Late ticket at the best bookmaker prices (no AI) | 19 | 19 | -10.6% | 0.7 | 0% | 0.00 | undecided | +2.7 ± 2.4 (13 d) | +21% | 19 |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 5 | 5 | -7.8% | 1.2 | 0% | 1.00 | undecided | +5.5 ± 2.6 (4 d) | +6% | 5 |
| Picks the AI rated AGREE (singles, average price) | 313 | 152 | -9.6% | 0.4 | 0% | 0.00 | loses after tax | +3.9 ± 1.6 (16 d) | -7% | 300 |
| Picks rated RISKY (singles, average price) | 585 | 256 | -11.7% | 0.3 | 0% | 0.00 | loses after tax | +1.6 ± 2.2 (16 d) | -8% | 572 |
| Picks rated AVOID (singles, average price) | 309 | 152 | -13.5% | 0.4 | 0% | 0.00 | loses after tax | -0.5 ± 2.2 (15 d) | -12% | 295 |
