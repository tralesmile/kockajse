# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 37 | 17 | -14.5% | 2.1 | 0% | 0.00 | undecided | - | -13% | 36 | 36% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 7 | 0 | - | - | - | - | undecided | - | +14% | 6 | - | - |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Market only (most likely ticket, no AI) | 37 | 16 | -17.2% | 2.6 | 0% | 0.00 | undecided | -0.6 ± 2.9 (10 d) | -11% | 36 | 36% | +2.0 ± 1.6 (10 d) |
| The AI's own ticket | 30 | 15 | -18.2% | 1.7 | 0% | 0.00 | undecided | -1.9 ± 1.2 (13 d) | +8% | 30 | 33% | -1.7 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.5% | 2.2 | 0% | 0.00 | undecided | -3.1 ± 1.6 (13 d) | +27% | 29 | 32% | -4.2 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 26 | 16 | -6.7% | 1.3 | 0% | 0.00 | undecided | +11.3 ± 1.9 (10 d) | -3% | 25 | 35% | +0.6 ± 1.8 (10 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -8.2% | 0.8 | 0% | 0.00 | loses after tax | +7.0 ± 2.2 (14 d) | -9% | 136 | 36% | +1.6 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +6.8 ± 2.2 (14 d) | -7% | 67 | 37% | +1.2 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 15 | 15 | -3.0% | 0.7 | 0% | 0.26 | undecided | +12.0 ± 3.2 (6 d) | +5% | 15 | 79% | +42.0 ± 3.3 (6 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 39 | 39 | -2.0% | 0.3 | 0% | 0.33 | undecided | +15.1 ± 2.6 (7 d) | -8% | 39 | 85% | +48.7 ± 3.1 (7 d) |
| The real ticket at the best bookmaker price (price shopping) | 35 | 17 | -8.8% | 2.2 | 0% | 0.00 | undecided | +5.7 ± 0.4 (17 d) | -1% | 34 | 36% | +0.0 ± 0.0 (17 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.2% | 0.7 | 0% | 0.00 | undecided | +5.2 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 3.0 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -12.8% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 33% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 25 | 18 | -4.1% | 1.1 | 0% | 0.01 | undecided | +13.8 ± 2.1 (7 d) | -0% | 24 | 79% | +42.7 ± 4.7 (7 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 81 | 42 | -2.7% | 0.4 | 0% | 0.02 | loses after tax | +12.2 ± 2.8 (8 d) | -5% | 78 | 86% | +51.1 ± 1.4 (8 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 75 | 41 | -3.2% | 0.4 | 0% | 0.00 | loses after tax | +14.4 ± 3.1 (6 d) | +2% | 72 | 82% | +48.4 ± 2.2 (6 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.7% | 2.6 | 0% | 1.00 | undecided | -1.5 ± 2.3 (5 d) | +86% | 12 | 32% | -1.1 ± 1.8 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 15 | 7 | -6.2% | 1.8 | 0% | 1.00 | undecided | +12.4 ± 1.8 (3 d) | +12% | 14 | 62% | +28.0 ± 1.1 (3 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 21 | 12 | -1.8% | 0.7 | 0% | 1.00 | undecided | +16.8 ± 2.9 (6 d) | -8% | 20 | 91% | +56.2 ± 0.8 (6 d) |
| Banker double: the two most likely bets on different matches (best price) | 21 | 9 | -5.7% | 1.2 | 0% | 1.00 | undecided | +13.8 ± 2.6 (6 d) | -5% | 20 | 79% | +45.9 ± 1.3 (6 d) |
| Most likely ticket using power-method chances | 35 | 14 | -18.2% | 2.5 | 0% | 0.00 | undecided | -1.5 ± 2.4 (9 d) | -13% | 34 | 36% | +1.5 ± 1.5 (9 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -14.5% | 2.2 | 0% | 0.00 | undecided | -0.3 ± 1.0 (12 d) | +48% | 25 | 37% | +1.5 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -7.8% | 2.3 | 0% | 0.01 | undecided | +8.4 ± 1.6 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 32 | 9 | -17.5% | 4.0 | 0% | 1.00 | undecided | -0.8 ± 2.5 (7 d) | +17% | 31 | 35% | +0.2 ± 1.1 (7 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -15.9% | 2.6 | 0% | 1.00 | undecided | -1.1 ± 1.6 (7 d) | +52% | 15 | 35% | -0.8 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.8% | 2.6 | 0% | 0.00 | undecided | +6.9 ± 2.8 (8 d) | +43% | 15 | 35% | +1.2 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 27 | 9 | -16.6% | 2.1 | 0% | 1.00 | undecided | -0.4 ± 3.2 (6 d) | +27% | 26 | 36% | +0.5 ± 1.3 (6 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 27 | 3 | -10.2% | 3.6 | 0% | 1.00 | undecided | +9.6 ± 2.6 (2 d) | +47% | 26 | 37% | +4.9 ± 4.9 (2 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 12 | 4 | -19.1% | 2.7 | 0% | 1.00 | undecided | - | -58% | 11 | 35% | - |
| Lead-book ticket at the best bookmaker prices (no AI) | 12 | 3 | -12.5% | 2.5 | 0% | 1.00 | undecided | - | +29% | 11 | 35% | - |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.9 ± 2.5 (13 d) | -0% | 20 | 33% | -1.6 ± 1.7 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.0 ± 2.6 (13 d) | +15% | 20 | 35% | +0.2 ± 1.8 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 12 | 12 | -7.3% | 0.6 | 0% | 0.00 | undecided | +8.3 ± 2.8 (5 d) | -1% | 12 | 56% | +21.2 ± 3.4 (5 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -9.8% | 0.4 | 0% | 0.00 | loses after tax | +4.8 ± 1.6 (17 d) | -8% | 333 | 61% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.8% | 0.3 | 0% | 0.00 | loses after tax | +2.5 ± 2.3 (17 d) | -8% | 635 | 56% | +19.8 ± 1.6 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | -0.1 ± 2.1 (16 d) | -13% | 323 | 55% | +17.9 ± 1.5 (16 d) |
