# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 38 | 18 | -15.7% | 2.3 | 0% | 0.00 | undecided | - | -15% | 37 | 35% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 8 | 1 | -36.6% | - | - | - | undecided | - | -2% | 7 | 28% | - |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 2 | 1 | -36.6% | - | - | - | undecided | - | -100% | 1 | 28% | - |
| Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI) | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 2 | 1 | -36.6% | - | - | - | undecided | - | -100% | 1 | 28% | - |
| Market only (most likely ticket, no AI) | 38 | 16 | -17.2% | 2.6 | 0% | 0.00 | undecided | -0.6 ± 2.9 (10 d) | -13% | 37 | 36% | +2.0 ± 1.6 (10 d) |
| The AI's own ticket | 30 | 15 | -18.2% | 1.7 | 0% | 0.00 | undecided | -1.9 ± 1.2 (13 d) | +8% | 30 | 33% | -1.7 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.5% | 2.2 | 0% | 0.00 | undecided | -3.1 ± 1.6 (13 d) | +27% | 29 | 32% | -4.2 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 27 | 17 | -6.9% | 1.3 | 0% | 0.00 | undecided | +12.7 ± 2.2 (11 d) | +4% | 26 | 34% | +1.0 ± 1.7 (11 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -8.2% | 0.8 | 0% | 0.00 | loses after tax | +7.0 ± 2.2 (14 d) | -9% | 136 | 36% | +1.6 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +6.8 ± 2.2 (14 d) | -7% | 67 | 37% | +1.2 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 16 | 16 | -2.5% | 0.8 | 0% | 0.26 | undecided | +16.4 ± 5.1 (7 d) | +10% | 16 | 77% | +40.4 ± 3.2 (7 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 43 | 43 | -1.9% | 0.3 | 0% | 0.32 | undecided | +17.7 ± 3.4 (8 d) | -8% | 43 | 84% | +48.3 ± 2.7 (8 d) |
| The real ticket at the best bookmaker price (price shopping) | 36 | 18 | -10.1% | 2.5 | 0% | 0.00 | undecided | +5.5 ± 0.4 (18 d) | -3% | 35 | 35% | +0.0 ± 0.0 (18 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.2% | 0.7 | 0% | 0.00 | undecided | +5.2 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 3.0 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -12.8% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 33% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 25 | 19 | -4.0% | 1.1 | 0% | 0.01 | undecided | +16.4 ± 3.1 (8 d) | +0% | 25 | 80% | +45.2 ± 4.8 (8 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 84 | 45 | -2.7% | 0.3 | 0% | 0.01 | loses after tax | +14.7 ± 3.5 (9 d) | -4% | 81 | 86% | +51.9 ± 1.5 (9 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 78 | 44 | -3.2% | 0.4 | 0% | 0.00 | loses after tax | +17.2 ± 3.8 (7 d) | +2% | 75 | 82% | +49.9 ± 2.3 (7 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.7% | 2.6 | 0% | 1.00 | undecided | -1.5 ± 2.3 (5 d) | +86% | 12 | 32% | -1.1 ± 1.8 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 16 | 8 | -6.0% | 1.6 | 0% | 1.00 | undecided | +17.3 ± 5.1 (4 d) | +4% | 15 | 62% | +29.5 ± 1.7 (4 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 22 | 13 | -1.9% | 0.6 | 0% | 1.00 | undecided | +19.3 ± 3.5 (7 d) | -7% | 21 | 91% | +57.2 ± 1.2 (7 d) |
| Banker double: the two most likely bets on different matches (best price) | 22 | 9 | -5.7% | 1.2 | 0% | 1.00 | undecided | +13.8 ± 2.6 (6 d) | -3% | 21 | 79% | +45.9 ± 1.3 (6 d) |
| Most likely ticket using power-method chances | 36 | 14 | -18.2% | 2.5 | 0% | 0.00 | undecided | -1.5 ± 2.4 (9 d) | -15% | 35 | 36% | +1.5 ± 1.5 (9 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -14.5% | 2.2 | 0% | 0.00 | undecided | -0.3 ± 1.0 (12 d) | +48% | 25 | 37% | +1.5 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -7.8% | 2.3 | 0% | 0.01 | undecided | +8.4 ± 1.6 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 33 | 10 | -19.2% | 3.9 | 0% | 0.00 | undecided | -0.4 ± 2.2 (8 d) | +20% | 32 | 34% | +0.3 ± 0.9 (8 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -15.9% | 2.6 | 0% | 1.00 | undecided | -1.1 ± 1.6 (7 d) | +52% | 15 | 35% | -0.8 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.8% | 2.6 | 0% | 0.00 | undecided | +6.9 ± 2.8 (8 d) | +43% | 15 | 35% | +1.2 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 28 | 10 | -14.4% | 2.9 | 0% | 0.00 | undecided | +5.7 ± 6.7 (7 d) | +22% | 27 | 36% | +2.7 ± 2.5 (7 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 28 | 4 | -7.9% | 3.4 | 1% | 1.00 | undecided | +18.2 ± 8.7 (3 d) | +41% | 27 | 38% | +6.8 ± 3.4 (3 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 13 | 5 | -18.3% | 2.2 | 0% | 1.00 | undecided | +12.4 ± 9.0 (2 d) | -42% | 12 | 35% | +6.0 ± 3.4 (2 d) |
| Lead-book ticket at the best bookmaker prices (no AI) | 13 | 4 | -10.5% | 2.7 | 0% | 1.00 | undecided | +19.6 ± 12.6 (2 d) | +19% | 12 | 36% | +6.8 ± 6.8 (2 d) |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.9 ± 2.5 (13 d) | -0% | 20 | 33% | -1.6 ± 1.7 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.0 ± 2.6 (13 d) | +15% | 20 | 35% | +0.2 ± 1.8 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 14 | 14 | -7.0% | 0.7 | 0% | 0.00 | undecided | +12.9 ± 5.1 (6 d) | -4% | 14 | 56% | +23.6 ± 3.6 (6 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -9.8% | 0.4 | 0% | 0.00 | loses after tax | +4.8 ± 1.6 (17 d) | -8% | 333 | 61% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.8% | 0.3 | 0% | 0.00 | loses after tax | +2.5 ± 2.3 (17 d) | -8% | 635 | 56% | +19.8 ± 1.6 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | -0.1 ± 2.1 (16 d) | -13% | 323 | 55% | +17.9 ± 1.5 (16 d) |
