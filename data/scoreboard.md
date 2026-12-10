# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 39 | 19 | -16.0% | 2.1 | 0% | 0.00 | undecided | - | -18% | 38 | 35% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 9 | 2 | -25.7% | 10.9 | 1% | 1.00 | undecided | +0.0 ± 0.0 (2 d) | -15% | 8 | 33% | +0.0 ± 0.0 (2 d) |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 3 | 2 | -25.7% | 10.9 | 1% | 1.00 | undecided | +0.0 ± 0.0 (2 d) | -100% | 2 | 33% | +0.0 ± 0.0 (2 d) |
| Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI) | 2 | 1 | -14.8% | - | - | - | undecided | - | -100% | 1 | 38% | - |
| Safe single, calibrated: the most likely match winner (70%+, 1.10+, average price), basketball chances de-margined proportionally (no AI) | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Safe single, power chances: the 9 Dec morning rule, every sport de-margined by the power method (no AI) | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 3 | 2 | -25.7% | 10.9 | 1% | 1.00 | undecided | +0.0 ± 0.0 (2 d) | -100% | 2 | 33% | +0.0 ± 0.0 (2 d) |
| Market only (most likely ticket, no AI) | 39 | 17 | -18.0% | 2.4 | 0% | 0.00 | undecided | -1.2 ± 2.5 (11 d) | -9% | 38 | 36% | +1.5 ± 1.4 (11 d) |
| The AI's own ticket | 30 | 15 | -18.7% | 1.8 | 0% | 0.00 | undecided | -2.1 ± 1.2 (13 d) | +8% | 30 | 33% | -1.8 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.9% | 2.0 | 0% | 0.00 | undecided | -2.9 ± 1.6 (13 d) | +27% | 29 | 32% | -4.1 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 28 | 18 | -5.8% | 1.1 | 0% | 0.00 | undecided | +13.5 ± 2.2 (12 d) | -0% | 27 | 35% | +1.0 ± 1.7 (12 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -7.6% | 0.7 | 0% | 0.00 | loses after tax | +7.9 ± 2.3 (14 d) | -9% | 136 | 36% | +1.9 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +7.2 ± 2.1 (14 d) | -7% | 67 | 37% | +1.4 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 16 | 16 | -2.5% | 0.8 | 0% | 0.26 | undecided | +16.6 ± 5.1 (7 d) | +10% | 16 | 77% | +40.5 ± 3.2 (7 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 48 | 48 | -3.0% | 0.2 | 0% | 0.00 | loses after tax | +16.8 ± 3.2 (9 d) | -8% | 48 | 84% | +48.4 ± 2.4 (9 d) |
| The real ticket at the best bookmaker price (price shopping) | 37 | 19 | -10.6% | 2.3 | 0% | 0.00 | undecided | +5.5 ± 0.4 (19 d) | -6% | 36 | 35% | +0.0 ± 0.0 (19 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.5% | 0.6 | 0% | 0.00 | undecided | +5.4 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 2.9 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -11.0% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 34% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 26 | 19 | -4.2% | 1.1 | 0% | 0.01 | undecided | +16.5 ± 2.8 (8 d) | +0% | 25 | 79% | +45.1 ± 4.6 (8 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 89 | 48 | -3.6% | 0.3 | 0% | 0.00 | loses after tax | +13.9 ± 3.1 (10 d) | -5% | 84 | 85% | +51.4 ± 1.3 (10 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 84 | 47 | -4.0% | 0.4 | 0% | 0.00 | loses after tax | +16.2 ± 3.3 (8 d) | +1% | 78 | 82% | +49.8 ± 1.9 (8 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.9% | 2.6 | 0% | 1.00 | undecided | -1.3 ± 2.5 (5 d) | +86% | 12 | 32% | -1.0 ± 1.9 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 17 | 9 | -8.1% | 1.4 | 0% | 1.00 | undecided | +13.4 ± 4.6 (5 d) | -2% | 16 | 60% | +27.1 ± 2.1 (5 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 23 | 14 | -3.8% | 0.6 | 0% | 0.09 | undecided | +17.1 ± 3.3 (8 d) | -6% | 22 | 89% | +55.5 ± 1.2 (8 d) |
| Banker double: the two most likely bets on different matches (best price) | 23 | 10 | -8.7% | 1.3 | 0% | 0.00 | undecided | +10.6 ± 2.7 (7 d) | -3% | 22 | 77% | +43.7 ± 1.2 (7 d) |
| Most likely ticket using power-method chances | 37 | 15 | -18.5% | 2.4 | 0% | 0.00 | undecided | -1.6 ± 2.3 (10 d) | -17% | 36 | 36% | +1.2 ± 1.3 (10 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -15.1% | 2.1 | 0% | 0.00 | undecided | -0.3 ± 1.0 (12 d) | +48% | 25 | 37% | +1.6 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -8.5% | 2.4 | 0% | 0.01 | undecided | +8.3 ± 1.7 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 34 | 11 | -19.9% | 3.6 | 0% | 0.00 | undecided | -1.0 ± 2.2 (9 d) | +16% | 33 | 34% | -0.2 ± 1.0 (9 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -16.0% | 2.6 | 0% | 1.00 | undecided | -1.0 ± 1.7 (7 d) | +52% | 15 | 35% | -0.7 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.9% | 2.6 | 0% | 0.00 | undecided | +7.1 ± 3.0 (8 d) | +43% | 15 | 35% | +1.3 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 29 | 11 | -15.5% | 2.8 | 0% | 0.00 | undecided | +4.1 ± 6.0 (8 d) | +18% | 28 | 36% | +1.8 ± 2.3 (8 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 29 | 5 | -11.3% | 4.0 | 0% | 1.00 | undecided | +11.5 ± 9.1 (4 d) | +36% | 28 | 37% | +3.9 ± 3.7 (4 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 14 | 6 | -19.4% | 1.8 | 0% | 1.00 | undecided | +5.4 ± 7.8 (3 d) | -47% | 13 | 35% | +2.2 ± 3.9 (3 d) |
| Lead-book ticket at the best bookmaker prices (no AI) | 14 | 5 | -9.6% | 2.9 | 0% | 1.00 | undecided | +17.4 ± 7.6 (3 d) | +9% | 13 | 36% | +4.3 ± 4.7 (3 d) |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.3 ± 2.4 (13 d) | -0% | 20 | 33% | -1.3 ± 1.6 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.6 ± 2.5 (13 d) | +15% | 20 | 35% | +0.4 ± 1.7 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 15 | 15 | -8.9% | 0.9 | 0% | 0.00 | undecided | +10.3 ± 4.8 (7 d) | -11% | 15 | 54% | +21.4 ± 3.5 (7 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -10.1% | 0.4 | 0% | 0.00 | loses after tax | +5.0 ± 1.6 (17 d) | -8% | 333 | 60% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.9% | 0.3 | 0% | 0.00 | loses after tax | +2.9 ± 2.2 (17 d) | -8% | 635 | 55% | +20.0 ± 1.5 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | +0.4 ± 2.1 (16 d) | -13% | 323 | 55% | +18.1 ± 1.5 (16 d) |
