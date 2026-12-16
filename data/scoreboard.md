# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 45 | 25 | -13.6% | 1.9 | 0% | 0.00 | loses after tax | - | -19% | 44 | 47% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 15 | 7 | -16.7% | 4.8 | 0% | 1.00 | undecided | -6.4 ± 3.9 (7 d) | +29% | 14 | 34% | -37.3 ± 10.5 (7 d) |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 9 | 7 | -18.1% | 4.8 | 0% | 1.00 | undecided | -7.7 ± 4.1 (7 d) | +69% | 8 | 34% | -38.0 ± 10.5 (7 d) |
| Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI) | 7 | 6 | -12.8% | 3.2 | 0% | 1.00 | undecided | -6.8 ± 4.0 (6 d) | +28% | 7 | 36% | -43.3 ± 9.9 (6 d) |
| Safe single, calibrated: the most likely match winner (70%+, price floor 1.05 since 14 Dec, 1.10 before; average price), basketball chances de-margined proportionally (no AI) | 7 | 6 | -5.8% | 1.9 | 0% | 1.00 | undecided | +0.0 ± 0.0 (6 d) | -28% | 6 | 84% | +0.0 ± 0.0 (6 d) |
| Safe single, power chances: the 9 Dec morning rule, every sport de-margined by the power method (no AI) | 7 | 6 | -5.4% | 1.0 | 0% | 1.00 | undecided | +0.4 ± 1.3 (6 d) | -8% | 6 | 85% | +0.9 ± 1.3 (6 d) |
| Momentum safe single: the safe single after a bonus for football favourites whose price shortened before their previous match, more than the opponent's (no AI) | 5 | 5 | -4.2% | 1.2 | 0% | 1.00 | undecided | +0.0 ± 0.0 (5 d) | -13% | 5 | 87% | +0.0 ± 0.0 (5 d) |
| Maximin safe single: the safe single ranked on the LOWEST chance any source gives (sharp, consensus, power, calibrated), so only favourites every source agrees on qualify (15 Dec, no AI) | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Safe single with the old 1.10 price floor: does the 1.05 floor really win more often? (no AI) | 2 | 1 | -6.7% | - | - | - | undecided | - | +8% | 1 | 86% | - |
| Safe single without tennis: does letting tennis favourites in (14 Dec, evening) win more often? (no AI) | 2 | 1 | -1.4% | - | - | - | undecided | - | +8% | 1 | 92% | - |
| RETIRED 14 Dec. Safe single from the 1.20+ pool only (what the real ticket saw on 9-10 Dec by mistake): is the 1.10-1.20 band better? (no AI) | 4 | 4 | -9.3% | 2.4 | 0% | 1.00 | undecided | -4.4 ± 1.3 (4 d) | +18% | 4 | 77% | -9.5 ± 1.0 (4 d) |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 9 | 7 | -17.4% | 4.5 | 0% | 1.00 | undecided | -7.1 ± 4.1 (7 d) | -42% | 8 | 34% | -38.0 ± 10.9 (7 d) |
| Market only (most likely ticket, no AI) | 45 | 22 | -17.0% | 2.1 | 0% | 0.00 | loses after tax | -3.2 ± 2.3 (16 d) | -1% | 44 | 36% | -13.5 ± 5.9 (16 d) |
| The AI's own ticket | 30 | 15 | -18.7% | 1.8 | 0% | 0.00 | undecided | -2.1 ± 1.2 (13 d) | +8% | 30 | 33% | -1.8 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.9% | 2.0 | 0% | 0.00 | undecided | -2.9 ± 1.6 (13 d) | +27% | 29 | 32% | -4.1 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 32 | 23 | -6.2% | 0.9 | 0% | 0.00 | loses after tax | +9.2 ± 2.3 (17 d) | +2% | 32 | 34% | -14.6 ± 6.2 (17 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -7.6% | 0.7 | 0% | 0.00 | loses after tax | +7.9 ± 2.3 (14 d) | -7% | 136 | 36% | +1.9 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +7.2 ± 2.1 (14 d) | -7% | 67 | 37% | +1.4 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 21 | 21 | -2.0% | 0.7 | 0% | 0.26 | undecided | +12.7 ± 3.6 (11 d) | +14% | 21 | 78% | +24.3 ± 7.5 (11 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 68 | 68 | -2.7% | 0.2 | 0% | 0.00 | loses after tax | +11.9 ± 2.8 (14 d) | -6% | 68 | 84% | +30.2 ± 7.1 (14 d) |
| The real ticket at the best bookmaker price (price shopping) | 43 | 25 | -9.0% | 1.9 | 0% | 0.00 | loses after tax | +4.6 ± 0.5 (25 d) | -9% | 42 | 47% | +0.0 ± 0.0 (25 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.5% | 0.6 | 0% | 0.00 | undecided | +5.4 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 2.9 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -11.0% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 34% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 28 | 22 | -3.8% | 0.9 | 0% | 0.01 | loses after tax | +14.7 ± 2.6 (10 d) | +2% | 28 | 81% | +37.6 ± 6.3 (10 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 101 | 60 | -3.2% | 0.3 | 0% | 0.00 | loses after tax | +10.9 ± 2.8 (14 d) | -2% | 97 | 85% | +36.9 ± 6.6 (14 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 98 | 62 | -3.5% | 0.4 | 0% | 0.00 | loses after tax | +11.3 ± 2.9 (13 d) | +2% | 94 | 82% | +29.7 ± 7.6 (13 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.9% | 2.6 | 0% | 1.00 | undecided | -1.3 ± 2.5 (5 d) | +86% | 12 | 32% | -1.0 ± 1.9 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 23 | 15 | -7.5% | 1.4 | 0% | 0.00 | undecided | +5.7 ± 3.5 (11 d) | -15% | 22 | 61% | -0.2 ± 8.2 (11 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 29 | 19 | -4.5% | 0.7 | 0% | 0.00 | undecided | +9.6 ± 3.4 (13 d) | -3% | 28 | 88% | +33.3 ± 8.1 (13 d) |
| Banker double: the two most likely bets on different matches (best price) | 29 | 15 | -9.0% | 1.1 | 0% | 0.00 | undecided | +3.9 ± 2.9 (12 d) | -2% | 28 | 76% | +19.7 ± 8.7 (12 d) |
| Most likely ticket using power-method chances | 43 | 20 | -17.6% | 2.3 | 0% | 0.00 | loses after tax | -4.0 ± 2.5 (15 d) | -4% | 42 | 35% | -15.6 ± 6.7 (15 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -15.1% | 2.1 | 0% | 0.00 | undecided | -0.3 ± 1.0 (12 d) | +48% | 25 | 37% | +1.6 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -8.5% | 2.4 | 0% | 0.01 | undecided | +8.3 ± 1.7 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 40 | 16 | -15.7% | 3.0 | 0% | 0.00 | undecided | -1.0 ± 1.5 (14 d) | +20% | 39 | 38% | -13.9 ± 5.5 (14 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -16.0% | 2.6 | 0% | 1.00 | undecided | -1.0 ± 1.7 (7 d) | +52% | 15 | 35% | -0.7 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.9% | 2.6 | 0% | 0.00 | undecided | +7.1 ± 3.0 (8 d) | +43% | 15 | 35% | +1.3 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 35 | 17 | -13.9% | 2.3 | 0% | 0.00 | undecided | +0.1 ± 4.1 (14 d) | +37% | 34 | 36% | -20.0 ± 7.5 (14 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 35 | 11 | -9.6% | 2.7 | 0% | 0.02 | undecided | +3.3 ± 4.4 (10 d) | +26% | 34 | 38% | -26.0 ± 8.5 (10 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 20 | 12 | -14.0% | 2.2 | 0% | 0.00 | undecided | -0.0 ± 3.2 (9 d) | -27% | 19 | 37% | -29.3 ± 8.2 (9 d) |
| Lead-book ticket at the best bookmaker prices (no AI) | 20 | 11 | -7.3% | 2.9 | 1% | 0.18 | undecided | +6.1 ± 4.7 (9 d) | +2% | 19 | 37% | -29.4 ± 8.8 (9 d) |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.3 ± 2.4 (13 d) | -0% | 20 | 33% | -1.3 ± 1.6 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.6 ± 2.5 (13 d) | +15% | 20 | 35% | +0.4 ± 1.7 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 20 | 20 | -9.1% | 0.8 | 0% | 0.00 | loses after tax | +4.1 ± 3.6 (12 d) | +3% | 20 | 54% | -2.2 ± 8.8 (12 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -10.1% | 0.4 | 0% | 0.00 | loses after tax | +5.0 ± 1.6 (17 d) | -8% | 333 | 60% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.9% | 0.3 | 0% | 0.00 | loses after tax | +2.9 ± 2.2 (17 d) | -8% | 635 | 55% | +20.0 ± 1.5 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | +0.4 ± 2.1 (16 d) | -14% | 323 | 55% | +18.1 ± 1.5 (16 d) |
