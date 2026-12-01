# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 30 | 16 | -14.5% | 2.2 | 0% | 0.00 | undecided | - | -8% | 29 | 36% | - |
| Market only (most likely ticket, no AI) | 30 | 14 | -17.3% | 2.9 | 0% | 0.00 | undecided | -0.6 ± 2.9 (10 d) | -5% | 29 | 36% | +2.0 ± 1.6 (10 d) |
| The AI's own ticket | 30 | 14 | -18.5% | 1.8 | 0% | 0.00 | undecided | -2.0 ± 1.3 (12 d) | +12% | 29 | 33% | -1.9 ± 1.0 (12 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.5% | 2.2 | 0% | 0.00 | undecided | -3.1 ± 1.6 (13 d) | +21% | 28 | 32% | -4.2 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 20 | 14 | -6.7% | 1.5 | 0% | 0.00 | undecided | +11.3 ± 1.9 (10 d) | -1% | 19 | 35% | +0.6 ± 1.8 (10 d) |
| Value singles at the best bookmaker price | 99 | 64 | -8.4% | 1.0 | 0% | 0.00 | loses after tax | +8.0 ± 2.2 (13 d) | -15% | 96 | 37% | +1.4 ± 2.6 (13 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +6.8 ± 2.2 (14 d) | -7% | 67 | 37% | +1.2 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 15 | 15 | -3.0% | 0.7 | 0% | 0.26 | undecided | +12.0 ± 3.2 (6 d) | +5% | 15 | 79% | +42.0 ± 3.3 (6 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 29 | 29 | -2.1% | 0.4 | 0% | 0.41 | undecided | +15.6 ± 3.0 (6 d) | +4% | 29 | 85% | +50.8 ± 2.7 (6 d) |
| The real ticket at the best bookmaker price (price shopping) | 28 | 16 | -8.7% | 2.3 | 0% | 0.00 | undecided | +5.8 ± 0.5 (16 d) | +7% | 27 | 36% | +0.0 ± 0.0 (16 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.2% | 0.7 | 0% | 0.00 | undecided | +5.2 ± 2.2 (13 d) | +10% | 27 | 60% | +23.0 ± 3.0 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -12.8% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 33% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 20 | 16 | -4.4% | 1.2 | 0% | 0.01 | undecided | +13.8 ± 2.1 (7 d) | +8% | 20 | 78% | +42.7 ± 4.7 (7 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 59 | 35 | -2.6% | 0.4 | 0% | 0.06 | undecided | +12.2 ± 2.8 (8 d) | +2% | 59 | 86% | +51.1 ± 1.4 (8 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 50 | 34 | -3.3% | 0.5 | 0% | 0.00 | loses after tax | +14.4 ± 3.1 (6 d) | +11% | 50 | 82% | +48.4 ± 2.2 (6 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.7% | 2.6 | 0% | 1.00 | undecided | -1.5 ± 2.3 (5 d) | +86% | 12 | 32% | -1.1 ± 1.8 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 8 | 4 | -8.0% | 2.0 | 0% | 1.00 | undecided | +12.4 ± 1.8 (3 d) | +30% | 7 | 60% | +28.0 ± 1.1 (3 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 15 | 8 | -2.2% | 0.9 | 1% | 1.00 | undecided | +16.8 ± 2.9 (6 d) | -7% | 14 | 91% | +56.2 ± 0.8 (6 d) |
| Banker double: the two most likely bets on different matches (best price) | 15 | 7 | -5.6% | 1.2 | 0% | 1.00 | undecided | +13.8 ± 2.6 (6 d) | -7% | 14 | 80% | +45.9 ± 1.3 (6 d) |
| Most likely ticket using power-method chances | 28 | 13 | -18.5% | 2.7 | 0% | 0.00 | undecided | -1.5 ± 2.4 (9 d) | -7% | 27 | 36% | +1.5 ± 1.5 (9 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -14.5% | 2.2 | 0% | 0.00 | undecided | -0.3 ± 1.0 (12 d) | +45% | 24 | 37% | +1.5 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 12 | -7.6% | 2.5 | 0% | 0.01 | undecided | +8.8 ± 1.7 (11 d) | +55% | 24 | 37% | +2.3 ± 1.2 (11 d) |
| Market only, best return after tax (no AI) | 25 | 9 | -17.5% | 4.0 | 0% | 1.00 | undecided | -0.8 ± 2.5 (7 d) | +20% | 24 | 35% | +0.2 ± 1.1 (7 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 7 | -16.2% | 3.0 | 0% | 1.00 | undecided | -1.3 ± 1.9 (6 d) | +63% | 14 | 34% | -0.9 ± 1.5 (6 d) |
| AI as veto only, at the best bookmaker prices | 15 | 9 | -11.0% | 2.9 | 0% | 1.00 | undecided | +7.2 ± 3.2 (7 d) | +53% | 14 | 35% | +1.4 ± 1.4 (7 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 20 | 7 | -17.1% | 2.6 | 0% | 1.00 | undecided | +0.3 ± 3.8 (5 d) | +25% | 19 | 35% | +0.7 ± 1.6 (5 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 20 | 2 | -11.1% | 6.0 | 3% | 1.00 | undecided | +9.6 ± 2.6 (2 d) | +51% | 19 | 37% | +4.9 ± 4.9 (2 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 5 | 3 | -21.7% | 0.6 | 0% | 1.00 | undecided | - | -42% | 4 | 34% | - |
| Lead-book ticket at the best bookmaker prices (no AI) | 5 | 1 | -17.1% | - | - | - | undecided | - | +72% | 4 | 32% | - |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.9 ± 2.5 (13 d) | -0% | 20 | 33% | -1.6 ± 1.7 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.0 ± 2.6 (13 d) | +15% | 20 | 35% | +0.2 ± 1.8 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 7 | 7 | -7.2% | 0.9 | 0% | 1.00 | undecided | +8.2 ± 3.6 (4 d) | -3% | 7 | 55% | +19.9 ± 4.0 (4 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 164 | -9.8% | 0.4 | 0% | 0.00 | loses after tax | +4.8 ± 1.7 (16 d) | -7% | 320 | 60% | +25.4 ± 1.4 (16 d) |
| Picks rated RISKY (singles, average price) | 635 | 281 | -11.8% | 0.3 | 0% | 0.00 | loses after tax | +2.5 ± 2.4 (16 d) | -8% | 613 | 55% | +19.4 ± 1.6 (16 d) |
| Picks rated AVOID (singles, average price) | 323 | 166 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | -0.1 ± 2.3 (15 d) | -13% | 320 | 55% | +17.6 ± 1.6 (15 d) |
