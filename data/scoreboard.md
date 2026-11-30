# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 29 | 16 | -13.5% | 2.1 | 0% | 0.00 | undecided | - | -13% | 28 | 36% | - |
| Market only (most likely ticket, no AI) | 29 | 13 | -16.1% | 3.0 | 0% | 0.00 | undecided | +0.7 ± 2.5 (10 d) | -10% | 28 | 37% | +2.6 ± 1.4 (10 d) |
| The AI's own ticket | 29 | 13 | -17.7% | 1.9 | 0% | 0.00 | undecided | -2.5 ± 1.4 (12 d) | +16% | 28 | 33% | -2.1 ± 0.9 (12 d) |
| Best expected return within the AI's verdicts | 28 | 14 | -16.5% | 2.2 | 0% | 0.00 | undecided | -4.4 ± 1.6 (13 d) | +15% | 27 | 32% | -4.7 ± 1.5 (13 d) |
| Value ticket at the best bookmaker price | 19 | 13 | -7.5% | 1.4 | 0% | 0.00 | undecided | +9.7 ± 2.1 (10 d) | +4% | 18 | 35% | -0.0 ± 2.0 (10 d) |
| Value singles at the best bookmaker price | 96 | 60 | -8.2% | 1.0 | 0% | 0.00 | loses after tax | +7.1 ± 1.9 (13 d) | -15% | 92 | 37% | +1.1 ± 2.5 (13 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.1% | 0.3 | 0% | 0.00 | loses after tax | +7.1 ± 2.1 (14 d) | -7% | 67 | 38% | +1.5 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 15 | 15 | +1.5% | 0.5 | 100% | 1.00 | undecided | +13.2 ± 1.8 (6 d) | +5% | 15 | 82% | +44.0 ± 3.0 (6 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 29 | 29 | -0.3% | 0.3 | 13% | 1.00 | undecided | +14.7 ± 2.7 (6 d) | +4% | 29 | 87% | +51.1 ± 2.6 (6 d) |
| The real ticket at the best bookmaker price (price shopping) | 27 | 16 | -7.6% | 2.2 | 0% | 0.01 | undecided | +5.9 ± 0.5 (16 d) | +1% | 26 | 36% | +0.0 ± 0.0 (16 d) |
| One single a day (best value pick the AI allows) | 27 | 18 | -7.5% | 0.9 | 0% | 0.00 | undecided | +4.4 ± 2.1 (13 d) | +8% | 26 | 61% | +22.9 ± 3.1 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -11.0% | 1.8 | 0% | 1.00 | undecided | - | -48% | 5 | 34% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 20 | 16 | -1.4% | 1.4 | 16% | 1.00 | undecided | +14.1 ± 1.4 (7 d) | +8% | 20 | 81% | +43.8 ± 4.5 (7 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 59 | 35 | -1.4% | 0.3 | 0% | 1.00 | undecided | +11.6 ± 2.4 (8 d) | +2% | 59 | 87% | +51.4 ± 1.3 (8 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 50 | 34 | -1.7% | 0.5 | 0% | 0.73 | undecided | +13.2 ± 2.7 (6 d) | +11% | 50 | 83% | +48.5 ± 2.0 (6 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -16.4% | 2.2 | 0% | 1.00 | undecided | -1.6 ± 2.4 (5 d) | +103% | 11 | 34% | -1.1 ± 1.9 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 7 | 4 | -2.9% | 1.9 | 6% | 1.00 | undecided | +13.0 ± 1.9 (3 d) | +52% | 6 | 64% | +29.2 ± 0.8 (3 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 14 | 8 | -2.0% | 1.0 | 3% | 1.00 | undecided | +14.9 ± 2.9 (6 d) | +0% | 13 | 91% | +55.4 ± 1.0 (6 d) |
| Banker double: the two most likely bets on different matches (best price) | 14 | 7 | -5.3% | 1.4 | 0% | 1.00 | undecided | +11.9 ± 2.9 (6 d) | +0% | 13 | 80% | +45.1 ± 1.7 (6 d) |
| Most likely ticket using power-method chances | 27 | 13 | -16.6% | 2.7 | 0% | 0.00 | undecided | -0.0 ± 1.9 (9 d) | -12% | 26 | 36% | +2.2 ± 1.3 (9 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 24 | 14 | -13.0% | 2.1 | 0% | 0.00 | undecided | -0.7 ± 1.2 (12 d) | +41% | 23 | 37% | +1.4 ± 0.8 (12 d) |
| The real ticket rule at the best bookmaker prices | 24 | 12 | -6.1% | 2.4 | 1% | 0.06 | undecided | +8.9 ± 1.7 (11 d) | +50% | 23 | 38% | +2.4 ± 1.3 (11 d) |
| Market only, best return after tax (no AI) | 24 | 9 | -15.0% | 4.3 | 0% | 1.00 | undecided | +0.9 ± 2.8 (7 d) | +25% | 23 | 36% | +0.9 ± 1.1 (7 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 14 | 7 | -13.8% | 2.4 | 0% | 1.00 | undecided | -1.3 ± 2.0 (6 d) | +76% | 13 | 35% | -0.9 ± 1.6 (6 d) |
| AI as veto only, at the best bookmaker prices | 14 | 8 | -5.8% | 2.8 | 2% | 1.00 | undecided | +7.5 ± 3.2 (7 d) | +42% | 13 | 37% | +1.5 ± 1.4 (7 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 19 | 7 | -11.1% | 2.1 | 0% | 1.00 | undecided | +4.0 ± 1.9 (5 d) | +32% | 18 | 38% | +2.4 ± 1.0 (5 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 19 | 2 | -5.0% | 0.1 | 0% | 1.00 | undecided | +10.1 ± 2.1 (2 d) | +46% | 18 | 39% | +4.9 ± 4.9 (2 d) |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 1 | -16.4% | - | - | - | undecided | - | +150% | 2 | 31% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 4 | 2 | -7.5% | 2.9 | 0% | 1.00 | undecided | - | -23% | 3 | 40% | - |
| Lead-book ticket at the best bookmaker prices (no AI) | 4 | 1 | -4.9% | - | - | - | undecided | - | +53% | 3 | 37% | - |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | +4.4% | 1.4 | 100% | 1.00 | undecided | - | -49% | 3 | 74% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -16.5% | 0.6 | 0% | 0.00 | loses after tax | -3.3 ± 2.2 (13 d) | -0% | 20 | 33% | -1.8 ± 1.6 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.0% | 0.8 | 0% | 0.00 | loses after tax | +2.7 ± 2.4 (13 d) | +15% | 20 | 35% | +0.0 ± 1.7 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 6 | 6 | -7.5% | 1.0 | 0% | 1.00 | undecided | +5.5 ± 2.6 (4 d) | -12% | 6 | 54% | +18.7 ± 4.3 (4 d) |
| Picks the AI rated AGREE (singles, average price) | 320 | 158 | -9.6% | 0.4 | 0% | 0.00 | loses after tax | +3.9 ± 1.6 (16 d) | -7% | 313 | 61% | +25.1 ± 1.4 (16 d) |
| Picks rated RISKY (singles, average price) | 613 | 260 | -11.7% | 0.3 | 0% | 0.00 | loses after tax | +1.6 ± 2.2 (16 d) | -8% | 585 | 55% | +19.0 ± 1.6 (16 d) |
| Picks rated AVOID (singles, average price) | 320 | 162 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | -0.5 ± 2.2 (15 d) | -13% | 309 | 55% | +17.5 ± 1.5 (15 d) |
