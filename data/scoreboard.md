# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 41 | 21 | -15.3% | 2.0 | 0% | 0.00 | loses after tax | - | -19% | 40 | 39% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 11 | 3 | -16.5% | 11.1 | 7% | 1.00 | undecided | +1.5 ± 1.5 (3 d) | -9% | 10 | 36% | -15.2 ± 15.2 (3 d) |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 5 | 3 | -16.5% | 11.1 | 7% | 1.00 | undecided | +1.5 ± 1.5 (3 d) | -42% | 4 | 36% | -15.2 ± 15.2 (3 d) |
| Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI) | 4 | 2 | -11.1% | 3.7 | 0% | 1.00 | undecided | -2.3 ± 2.3 (2 d) | -100% | 3 | 39% | -24.6 ± 24.6 (2 d) |
| Safe single, calibrated: the most likely match winner (70%+, 1.10+, average price), basketball chances de-margined proportionally (no AI) | 3 | 2 | -8.4% | 5.6 | 7% | 1.00 | undecided | +0.0 ± 0.0 (2 d) | -46% | 2 | 80% | +0.0 ± 0.0 (2 d) |
| Safe single, power chances: the 9 Dec morning rule, every sport de-margined by the power method (no AI) | 3 | 2 | -5.3% | 2.6 | 2% | 1.00 | undecided | +3.0 ± 3.0 (2 d) | +13% | 2 | 84% | +3.6 ± 3.6 (2 d) |
| Momentum safe single: the safe single after a bonus for football favourites whose price shortened before their previous match, more than the opponent's (no AI) | 2 | 1 | -2.7% | - | - | - | undecided | - | +8% | 1 | 90% | - |
| Safe single from the 1.20+ pool only (what the real ticket saw on 9-10 Dec by mistake): is the 1.10-1.20 band better? (no AI) | 2 | 1 | -7.0% | - | - | - | undecided | - | +20% | 1 | 78% | - |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 5 | 3 | -19.6% | 8.8 | 1% | 1.00 | undecided | -1.6 ± 1.6 (3 d) | -100% | 4 | 35% | -16.4 ± 16.4 (3 d) |
| Market only (most likely ticket, no AI) | 41 | 19 | -17.2% | 2.4 | 0% | 0.00 | undecided | -1.2 ± 2.2 (13 d) | -8% | 40 | 36% | -5.1 ± 4.6 (13 d) |
| The AI's own ticket | 30 | 15 | -18.7% | 1.8 | 0% | 0.00 | undecided | -2.1 ± 1.2 (13 d) | +8% | 30 | 33% | -1.8 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.9% | 2.0 | 0% | 0.00 | undecided | -2.9 ± 1.6 (13 d) | +27% | 29 | 32% | -4.1 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 30 | 20 | -6.0% | 1.0 | 0% | 0.00 | loses after tax | +11.6 ± 2.3 (14 d) | +3% | 29 | 34% | -6.1 ± 5.1 (14 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -7.6% | 0.7 | 0% | 0.00 | loses after tax | +7.9 ± 2.3 (14 d) | -9% | 136 | 36% | +1.9 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +7.2 ± 2.1 (14 d) | -7% | 67 | 37% | +1.4 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 18 | 18 | -2.2% | 0.8 | 0% | 0.26 | undecided | +14.7 ± 4.2 (9 d) | +12% | 18 | 78% | +31.3 ± 7.1 (9 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 55 | 55 | -2.8% | 0.2 | 0% | 0.00 | loses after tax | +14.9 ± 3.0 (11 d) | -7% | 55 | 84% | +39.7 ± 6.5 (11 d) |
| The real ticket at the best bookmaker price (price shopping) | 39 | 21 | -10.2% | 2.1 | 0% | 0.00 | loses after tax | +5.1 ± 0.4 (21 d) | -8% | 38 | 39% | +0.0 ± 0.0 (21 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.5% | 0.6 | 0% | 0.00 | undecided | +5.4 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 2.9 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -11.0% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 34% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 26 | 20 | -4.1% | 1.0 | 0% | 0.01 | loses after tax | +16.1 ± 2.5 (9 d) | +1% | 26 | 80% | +41.9 ± 5.2 (9 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 90 | 52 | -3.2% | 0.4 | 0% | 0.00 | loses after tax | +14.0 ± 2.8 (11 d) | -4% | 89 | 85% | +48.1 ± 3.5 (11 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 85 | 52 | -3.5% | 0.4 | 0% | 0.00 | loses after tax | +16.0 ± 2.9 (9 d) | +2% | 84 | 82% | +45.5 ± 4.6 (9 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.9% | 2.6 | 0% | 1.00 | undecided | -1.3 ± 2.5 (5 d) | +86% | 12 | 32% | -1.0 ± 1.9 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 19 | 11 | -7.1% | 1.5 | 0% | 0.00 | undecided | +11.2 ± 4.3 (7 d) | -5% | 18 | 61% | +14.8 ± 8.5 (7 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 25 | 15 | -3.9% | 0.6 | 0% | 0.05 | undecided | +14.9 ± 3.6 (9 d) | -5% | 24 | 89% | +49.2 ± 6.4 (9 d) |
| Banker double: the two most likely bets on different matches (best price) | 25 | 11 | -8.9% | 1.2 | 0% | 0.00 | undecided | +8.2 ± 3.4 (8 d) | -1% | 24 | 77% | +36.3 ± 7.4 (8 d) |
| Most likely ticket using power-method chances | 39 | 17 | -17.9% | 2.5 | 0% | 0.00 | undecided | -2.1 ± 2.2 (12 d) | -16% | 38 | 36% | -6.1 ± 5.0 (12 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -15.1% | 2.1 | 0% | 0.00 | undecided | -0.3 ± 1.0 (12 d) | +48% | 25 | 37% | +1.6 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -8.5% | 2.4 | 0% | 0.01 | undecided | +8.3 ± 1.7 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 36 | 13 | -17.6% | 3.5 | 0% | 0.00 | undecided | -0.2 ± 1.9 (11 d) | +16% | 35 | 35% | -7.3 ± 4.9 (11 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -16.0% | 2.6 | 0% | 1.00 | undecided | -1.0 ± 1.7 (7 d) | +52% | 15 | 35% | -0.7 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.9% | 2.6 | 0% | 0.00 | undecided | +7.1 ± 3.0 (8 d) | +43% | 15 | 35% | +1.3 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 31 | 13 | -13.5% | 2.7 | 0% | 0.00 | undecided | +4.5 ± 4.7 (10 d) | +25% | 30 | 37% | -6.2 ± 5.7 (10 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 31 | 7 | -8.7% | 4.2 | 2% | 1.00 | undecided | +9.8 ± 6.1 (6 d) | +35% | 30 | 38% | -9.9 ± 9.1 (6 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 16 | 8 | -15.2% | 3.2 | 0% | 1.00 | undecided | +5.6 ± 4.3 (5 d) | -23% | 15 | 37% | -14.0 ± 10.4 (5 d) |
| Lead-book ticket at the best bookmaker prices (no AI) | 16 | 7 | -5.0% | 4.2 | 12% | 1.00 | undecided | +16.3 ± 4.5 (5 d) | +12% | 15 | 38% | -12.8 ± 10.8 (5 d) |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.3 ± 2.4 (13 d) | -0% | 20 | 33% | -1.3 ± 1.6 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.6 ± 2.5 (13 d) | +15% | 20 | 35% | +0.4 ± 1.7 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 16 | 16 | -8.6% | 0.9 | 0% | 0.00 | undecided | +8.0 ± 3.9 (9 d) | -4% | 16 | 54% | +9.7 ± 8.3 (9 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -10.1% | 0.4 | 0% | 0.00 | loses after tax | +5.0 ± 1.6 (17 d) | -8% | 333 | 60% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.9% | 0.3 | 0% | 0.00 | loses after tax | +2.9 ± 2.2 (17 d) | -8% | 635 | 55% | +20.0 ± 1.5 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | +0.4 ± 2.1 (16 d) | -13% | 323 | 55% | +18.1 ± 1.5 (16 d) |
