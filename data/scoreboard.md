# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 46 | 26 | -12.9% | 1.9 | 0% | 0.00 | loses after tax | - | -18% | 45 | 49% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 16 | 8 | -20.2% | 5.5 | 0% | 1.00 | undecided | -11.8 ± 6.0 (8 d) | +20% | 15 | 33% | -42.2 ± 10.1 (8 d) |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 10 | 8 | -21.4% | 5.4 | 0% | 1.00 | undecided | -13.0 ± 5.9 (8 d) | +50% | 9 | 32% | -42.8 ± 10.1 (8 d) |
| Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI) | 8 | 6 | -12.5% | 3.3 | 0% | 1.00 | undecided | -7.3 ± 3.9 (6 d) | +28% | 7 | 36% | -43.7 ± 10.0 (6 d) |
| Safe single without the point spread (the 16 Dec morning rule): the control of the college basketball spread change. Its chance at close leaves the spread out, so judge the pair by results (no AI) | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Safe single, college basketball chances as before 16 Dec (proportional): the control of the college basketball change (no AI) | 1 | 0 | - | - | - | - | undecided | - | - | 0 | - | - |
| Safe single, calibrated: the most likely match winner (70%+, price floor 1.05 since 14 Dec, 1.10 before; average price), basketball chances de-margined proportionally (college basketball: average of proportional and power since 16 Dec, then averaged with the point spread's chance) (no AI) | 8 | 7 | -4.4% | 1.9 | 1% | 1.00 | undecided | +0.0 ± 0.0 (7 d) | -23% | 7 | 87% | +0.0 ± 0.0 (7 d) |
| Safe single, power chances: the 9 Dec morning rule, every sport de-margined by the power method (no AI) | 7 | 7 | -3.8% | 1.2 | 0% | 1.00 | undecided | +0.6 ± 1.0 (7 d) | -7% | 7 | 88% | +1.0 ± 1.0 (7 d) |
| Momentum safe single: the safe single after a bonus for football favourites whose price shortened before their previous match, more than the opponent's (no AI) | 6 | 5 | -3.4% | 1.1 | 0% | 1.00 | undecided | +0.0 ± 0.0 (5 d) | -13% | 5 | 88% | +0.0 ± 0.0 (5 d) |
| Maximin safe single: the safe single ranked on the LOWEST chance any source gives (sharp, consensus, power, calibrated), so only favourites every source agrees on qualify (15 Dec, no AI) | 2 | 1 | -2.4% | - | - | - | undecided | - | +5% | 1 | 93% | - |
| Safe single with the old 1.10 price floor: does the 1.05 floor really win more often? (no AI) | 3 | 2 | -3.6% | 3.1 | 12% | 1.00 | undecided | -3.2 ± 2.1 (2 d) | +8% | 2 | 89% | -5.2 ± 0.4 (2 d) |
| Safe single without tennis: does letting tennis favourites in (14 Dec, evening) win more often? (no AI) | 3 | 2 | -0.4% | 1.0 | 35% | 1.00 | undecided | +0.0 ± 0.0 (2 d) | +6% | 2 | 94% | +0.0 ± 0.0 (2 d) |
| RETIRED 14 Dec. Safe single from the 1.20+ pool only (what the real ticket saw on 9-10 Dec by mistake): is the 1.10-1.20 band better? (no AI) | 4 | 4 | -8.7% | 2.6 | 0% | 1.00 | undecided | -4.8 ± 1.7 (4 d) | +18% | 4 | 77% | -9.9 ± 1.4 (4 d) |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 10 | 8 | -20.8% | 5.3 | 0% | 1.00 | undecided | -12.3 ± 5.9 (8 d) | -49% | 9 | 32% | -42.8 ± 10.4 (8 d) |
| Market only (most likely ticket, no AI) | 46 | 23 | -17.4% | 2.1 | 0% | 0.00 | loses after tax | -4.8 ± 2.6 (17 d) | -3% | 45 | 36% | -16.6 ± 6.4 (17 d) |
| The AI's own ticket | 30 | 15 | -18.7% | 1.8 | 0% | 0.00 | undecided | -2.1 ± 1.2 (13 d) | +8% | 30 | 33% | -1.8 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.9% | 2.0 | 0% | 0.00 | undecided | -2.9 ± 1.6 (13 d) | +27% | 29 | 32% | -4.1 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 33 | 23 | -6.4% | 0.9 | 0% | 0.00 | loses after tax | +8.8 ± 2.3 (17 d) | +2% | 32 | 34% | -14.9 ± 6.3 (17 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -7.7% | 0.7 | 0% | 0.00 | loses after tax | +7.7 ± 2.3 (14 d) | -7% | 136 | 36% | +1.9 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +7.2 ± 2.1 (14 d) | -7% | 67 | 37% | +1.4 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 21 | 21 | -1.9% | 0.7 | 0% | 0.26 | undecided | +12.5 ± 3.7 (11 d) | +14% | 21 | 78% | +24.1 ± 7.6 (11 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 72 | 72 | -2.2% | 0.2 | 0% | 0.01 | loses after tax | +11.0 ± 2.8 (15 d) | -5% | 72 | 85% | +27.8 ± 7.2 (15 d) |
| The real ticket at the best bookmaker price (price shopping) | 44 | 26 | -8.4% | 1.9 | 0% | 0.00 | loses after tax | +4.5 ± 0.4 (26 d) | -9% | 43 | 49% | +0.0 ± 0.0 (26 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.5% | 0.6 | 0% | 0.00 | undecided | +5.4 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 2.9 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -10.9% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 34% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 29 | 22 | -3.7% | 0.9 | 0% | 0.01 | loses after tax | +14.9 ± 2.7 (10 d) | +2% | 28 | 81% | +37.8 ± 6.3 (10 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 107 | 64 | -2.7% | 0.3 | 0% | 0.00 | loses after tax | +10.4 ± 2.7 (15 d) | -3% | 101 | 86% | +34.2 ± 6.8 (15 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 104 | 66 | -3.1% | 0.3 | 0% | 0.00 | loses after tax | +10.5 ± 2.9 (14 d) | +2% | 98 | 83% | +27.1 ± 7.6 (14 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.9% | 2.6 | 0% | 1.00 | undecided | -1.3 ± 2.5 (5 d) | +86% | 12 | 32% | -1.0 ± 1.9 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 24 | 16 | -7.0% | 1.3 | 0% | 0.00 | undecided | +4.8 ± 3.5 (12 d) | -12% | 23 | 61% | -3.1 ± 8.2 (12 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 30 | 20 | -3.4% | 0.8 | 0% | 0.03 | loses after tax | +9.6 ± 3.3 (14 d) | -3% | 29 | 89% | +31.4 ± 8.0 (14 d) |
| Banker double: the two most likely bets on different matches (best price) | 30 | 16 | -7.2% | 1.2 | 0% | 0.00 | undecided | +4.5 ± 2.7 (13 d) | -2% | 29 | 77% | +18.4 ± 8.4 (13 d) |
| Most likely ticket using power-method chances | 44 | 21 | -17.9% | 2.3 | 0% | 0.00 | loses after tax | -5.5 ± 2.8 (16 d) | -6% | 43 | 35% | -18.7 ± 7.0 (16 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -15.1% | 2.1 | 0% | 0.00 | undecided | -0.2 ± 1.0 (12 d) | +48% | 25 | 37% | +1.6 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -8.5% | 2.4 | 0% | 0.01 | undecided | +8.3 ± 1.7 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 41 | 16 | -15.5% | 3.0 | 0% | 0.00 | undecided | -1.1 ± 1.5 (14 d) | +17% | 40 | 38% | -14.0 ± 5.6 (14 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -16.0% | 2.6 | 0% | 1.00 | undecided | -1.0 ± 1.7 (7 d) | +52% | 15 | 35% | -0.7 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.9% | 2.6 | 0% | 0.00 | undecided | +7.1 ± 3.0 (8 d) | +43% | 15 | 35% | +1.3 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 36 | 18 | -15.5% | 2.7 | 0% | 0.00 | undecided | -3.1 ± 4.8 (15 d) | +33% | 35 | 35% | -23.7 ± 7.9 (15 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 36 | 12 | -9.9% | 2.5 | 0% | 0.01 | undecided | +1.3 ± 4.4 (11 d) | +23% | 35 | 37% | -29.6 ± 8.4 (11 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 21 | 13 | -16.3% | 3.2 | 0% | 0.00 | undecided | -4.9 ± 5.5 (10 d) | -31% | 20 | 36% | -33.9 ± 8.6 (10 d) |
| Lead-book ticket at the best bookmaker prices (no AI) | 21 | 12 | -7.6% | 2.7 | 0% | 0.09 | undecided | +3.8 ± 4.7 (10 d) | -3% | 20 | 37% | -33.0 ± 8.5 (10 d) |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.3 ± 2.4 (13 d) | -0% | 20 | 33% | -1.3 ± 1.6 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.6 ± 2.5 (13 d) | +15% | 20 | 35% | +0.4 ± 1.7 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 21 | 21 | -8.4% | 0.6 | 0% | 0.00 | loses after tax | +3.3 ± 3.5 (13 d) | +6% | 21 | 55% | -4.8 ± 8.6 (13 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -10.0% | 0.4 | 0% | 0.00 | loses after tax | +5.0 ± 1.6 (17 d) | -8% | 333 | 60% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.8% | 0.3 | 0% | 0.00 | loses after tax | +2.9 ± 2.2 (17 d) | -8% | 635 | 56% | +20.0 ± 1.5 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | +0.4 ± 2.1 (16 d) | -14% | 323 | 55% | +18.1 ± 1.5 (16 d) |
