# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 42 | 22 | -14.9% | 2.0 | 0% | 0.00 | loses after tax | - | -18% | 41 | 42% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 12 | 4 | -16.9% | 7.9 | 2% | 1.00 | undecided | -2.1 ± 3.8 (4 d) | +4% | 11 | 36% | -24.3 ± 14.1 (4 d) |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 6 | 4 | -16.9% | 7.9 | 2% | 1.00 | undecided | -2.1 ± 3.8 (4 d) | -8% | 5 | 36% | -24.3 ± 14.1 (4 d) |
| Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI) | 5 | 3 | -9.9% | 2.4 | 0% | 1.00 | undecided | -2.3 ± 1.3 (3 d) | -43% | 4 | 39% | -32.0 ± 16.0 (3 d) |
| Safe single, calibrated: the most likely match winner (70%+, 1.10+, average price), basketball chances de-margined proportionally (no AI) | 4 | 3 | -7.3% | 3.4 | 2% | 1.00 | undecided | +0.0 ± 0.0 (3 d) | -28% | 3 | 83% | +0.0 ± 0.0 (3 d) |
| Safe single, power chances: the 9 Dec morning rule, every sport de-margined by the power method (no AI) | 4 | 3 | -5.3% | 1.5 | 0% | 1.00 | undecided | +2.0 ± 2.0 (3 d) | +12% | 3 | 85% | +2.4 ± 2.4 (3 d) |
| Momentum safe single: the safe single after a bonus for football favourites whose price shortened before their previous match, more than the opponent's (no AI) | 3 | 2 | -3.9% | 1.2 | 0% | 1.00 | undecided | +0.0 ± 0.0 (2 d) | +8% | 2 | 89% | +0.0 ± 0.0 (2 d) |
| Safe single from the 1.20+ pool only (what the real ticket saw on 9-10 Dec by mistake): is the 1.10-1.20 band better? (no AI) | 3 | 2 | -7.5% | 0.5 | 0% | 1.00 | undecided | -3.5 ± 0.8 (2 d) | +20% | 2 | 77% | -11.1 ± 0.7 (2 d) |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 6 | 4 | -17.7% | 6.5 | 0% | 1.00 | undecided | -2.9 ± 1.7 (4 d) | -100% | 5 | 36% | -24.6 ± 14.2 (4 d) |
| Market only (most likely ticket, no AI) | 42 | 19 | -17.2% | 2.4 | 0% | 0.00 | undecided | -1.2 ± 2.2 (13 d) | -8% | 40 | 36% | -5.1 ± 4.6 (13 d) |
| The AI's own ticket | 30 | 15 | -18.7% | 1.8 | 0% | 0.00 | undecided | -2.1 ± 1.2 (13 d) | +8% | 30 | 33% | -1.8 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.9% | 2.0 | 0% | 0.00 | undecided | -2.9 ± 1.6 (13 d) | +27% | 29 | 32% | -4.1 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 31 | 21 | -6.0% | 1.0 | 0% | 0.00 | loses after tax | +10.7 ± 2.3 (15 d) | -1% | 30 | 34% | -9.5 ± 5.8 (15 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -7.6% | 0.7 | 0% | 0.00 | loses after tax | +7.9 ± 2.3 (14 d) | -9% | 136 | 36% | +1.9 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +7.2 ± 2.1 (14 d) | -7% | 67 | 37% | +1.4 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 20 | 20 | -2.1% | 0.7 | 0% | 0.26 | undecided | +13.6 ± 3.9 (10 d) | +14% | 20 | 77% | +26.7 ± 7.8 (10 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 61 | 61 | -2.8% | 0.2 | 0% | 0.00 | loses after tax | +13.8 ± 2.9 (12 d) | -6% | 61 | 84% | +35.8 ± 7.1 (12 d) |
| The real ticket at the best bookmaker price (price shopping) | 40 | 22 | -9.9% | 2.0 | 0% | 0.00 | loses after tax | +4.9 ± 0.5 (22 d) | -8% | 39 | 42% | +0.0 ± 0.0 (22 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.5% | 0.6 | 0% | 0.00 | undecided | +5.4 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 2.9 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -11.0% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 34% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 28 | 20 | -4.1% | 1.0 | 0% | 0.01 | loses after tax | +16.1 ± 2.5 (9 d) | +1% | 26 | 80% | +41.9 ± 5.2 (9 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 94 | 53 | -3.3% | 0.4 | 0% | 0.00 | loses after tax | +12.9 ± 2.8 (12 d) | -4% | 90 | 85% | +44.1 ± 5.1 (12 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 89 | 53 | -3.5% | 0.4 | 0% | 0.00 | loses after tax | +14.4 ± 3.1 (10 d) | +2% | 85 | 82% | +41.0 ± 6.1 (10 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.9% | 2.6 | 0% | 1.00 | undecided | -1.3 ± 2.5 (5 d) | +86% | 12 | 32% | -1.0 ± 1.9 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 20 | 12 | -7.3% | 1.4 | 0% | 0.00 | undecided | +9.2 ± 4.2 (8 d) | -2% | 19 | 61% | +9.5 ± 9.1 (8 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 26 | 16 | -4.0% | 0.5 | 0% | 0.03 | undecided | +13.3 ± 3.6 (10 d) | -5% | 25 | 89% | +44.3 ± 7.5 (10 d) |
| Banker double: the two most likely bets on different matches (best price) | 26 | 12 | -9.0% | 1.1 | 0% | 0.00 | undecided | +6.7 ± 3.3 (9 d) | -0% | 25 | 77% | +31.2 ± 8.3 (9 d) |
| Most likely ticket using power-method chances | 40 | 17 | -17.9% | 2.5 | 0% | 0.00 | undecided | -2.1 ± 2.2 (12 d) | -16% | 38 | 36% | -6.1 ± 5.0 (12 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -15.1% | 2.1 | 0% | 0.00 | undecided | -0.3 ± 1.0 (12 d) | +48% | 25 | 37% | +1.6 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -8.5% | 2.4 | 0% | 0.01 | undecided | +8.3 ± 1.7 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 37 | 14 | -17.2% | 3.3 | 0% | 0.00 | undecided | -0.7 ± 1.8 (12 d) | +20% | 36 | 35% | -10.8 ± 5.7 (12 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -16.0% | 2.6 | 0% | 1.00 | undecided | -1.0 ± 1.7 (7 d) | +52% | 15 | 35% | -0.7 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.9% | 2.6 | 0% | 0.00 | undecided | +7.1 ± 3.0 (8 d) | +43% | 15 | 35% | +1.3 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 32 | 14 | -13.4% | 2.5 | 0% | 0.00 | undecided | +3.5 ± 4.4 (11 d) | +29% | 31 | 37% | -10.2 ± 6.5 (11 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 32 | 8 | -9.4% | 3.7 | 1% | 1.00 | undecided | +7.1 ± 5.8 (7 d) | +31% | 31 | 38% | -15.5 ± 9.6 (7 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 17 | 9 | -15.0% | 2.8 | 0% | 1.00 | undecided | +3.3 ± 4.2 (6 d) | -28% | 16 | 37% | -19.9 ± 10.3 (6 d) |
| Lead-book ticket at the best bookmaker prices (no AI) | 17 | 8 | -6.2% | 3.8 | 5% | 1.00 | undecided | +12.1 ± 5.6 (6 d) | +5% | 16 | 38% | -18.9 ± 10.8 (6 d) |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.3 ± 2.4 (13 d) | -0% | 20 | 33% | -1.3 ± 1.6 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.6 ± 2.5 (13 d) | +15% | 20 | 35% | +0.4 ± 1.7 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 18 | 18 | -8.9% | 0.8 | 0% | 0.00 | undecided | +6.8 ± 3.8 (10 d) | +5% | 18 | 54% | +4.4 ± 9.2 (10 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -10.1% | 0.4 | 0% | 0.00 | loses after tax | +5.0 ± 1.6 (17 d) | -8% | 333 | 60% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.9% | 0.3 | 0% | 0.00 | loses after tax | +2.9 ± 2.2 (17 d) | -8% | 635 | 55% | +20.0 ± 1.5 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | +0.4 ± 2.1 (16 d) | -13% | 323 | 55% | +18.1 ± 1.5 (16 d) |
