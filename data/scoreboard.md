# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 48 | 28 | -12.2% | 1.8 | 0% | 0.00 | loses after tax | - | -17% | 47 | 52% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 18 | 10 | -17.6% | 4.9 | 0% | 0.06 | undecided | -10.1 ± 5.1 (10 d) | +6% | 17 | 35% | -43.9 ± 8.1 (10 d) |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 12 | 10 | -19.6% | 4.5 | 0% | 0.01 | undecided | -12.1 ± 4.8 (10 d) | +23% | 11 | 34% | -44.9 ± 8.1 (10 d) |
| Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI) | 10 | 8 | -12.4% | 2.6 | 0% | 1.00 | undecided | -7.6 ± 3.1 (8 d) | -1% | 9 | 36% | -46.1 ± 7.5 (8 d) |
| Safe single without the point spread (the 16 Dec morning rule): the control of the college basketball spread change. Its chance at close leaves the spread out, so judge the pair by results (no AI) | 3 | 2 | -3.7% | 1.3 | 0% | 1.00 | undecided | +0.0 ± 0.0 (2 d) | +5% | 2 | 92% | +0.0 ± 0.0 (2 d) |
| Safe single, college basketball chances as before 16 Dec (proportional): the control of the college basketball change (no AI) | 3 | 2 | -3.9% | 1.4 | 0% | 1.00 | undecided | -0.1 ± 0.1 (2 d) | +7% | 2 | 90% | -1.5 ± 1.5 (2 d) |
| Safe single, calibrated: the most likely match winner (70%+, price floor 1.05 since 14 Dec, 1.10 before; average price), basketball chances de-margined proportionally (college basketball: average of proportional and power since 16 Dec, then averaged with the point spread's chance) (no AI) | 10 | 9 | -4.2% | 1.5 | 0% | 1.00 | undecided | +0.0 ± 0.0 (9 d) | -17% | 9 | 88% | +0.0 ± 0.0 (9 d) |
| Safe single, power chances: the 9 Dec morning rule, every sport de-margined by the power method (no AI) | 7 | 7 | -3.8% | 1.2 | 0% | 1.00 | undecided | +0.6 ± 1.0 (7 d) | -7% | 7 | 88% | +1.0 ± 1.0 (7 d) |
| Momentum safe single: the safe single after a bonus for football favourites whose price shortened before their previous match, more than the opponent's (no AI) | 8 | 7 | -3.5% | 0.8 | 0% | 1.00 | undecided | +0.0 ± 0.0 (7 d) | -8% | 7 | 89% | +0.0 ± 0.0 (7 d) |
| Maximin safe single: the safe single ranked on the LOWEST chance any source gives (sharp, consensus, power, calibrated), so only favourites every source agrees on qualify (15 Dec, no AI) | 4 | 3 | -3.3% | 0.9 | 0% | 1.00 | undecided | -1.0 ± 1.0 (3 d) | +5% | 3 | 92% | -1.2 ± 1.2 (3 d) |
| Safe single with the old 1.10 price floor: does the 1.05 floor really win more often? (no AI) | 5 | 4 | -3.3% | 1.6 | 2% | 1.00 | undecided | -1.2 ± 1.5 (4 d) | +9% | 4 | 89% | -4.0 ± 0.7 (4 d) |
| Safe single without tennis: does letting tennis favourites in (14 Dec, evening) win more often? (no AI) | 5 | 4 | -2.1% | 1.2 | 4% | 1.00 | undecided | +0.0 ± 0.0 (4 d) | +6% | 4 | 93% | +0.0 ± 0.0 (4 d) |
| RETIRED 14 Dec. Safe single from the 1.20+ pool only (what the real ticket saw on 9-10 Dec by mistake): is the 1.10-1.20 band better? (no AI) | 4 | 4 | -8.7% | 2.6 | 0% | 1.00 | undecided | -4.8 ± 1.7 (4 d) | +18% | 4 | 77% | -9.9 ± 1.4 (4 d) |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 12 | 10 | -18.0% | 4.6 | 0% | 0.02 | undecided | -10.5 ± 4.9 (10 d) | -37% | 11 | 34% | -44.4 ± 8.3 (10 d) |
| Market only (most likely ticket, no AI) | 48 | 25 | -17.2% | 1.9 | 0% | 0.00 | loses after tax | -5.5 ± 2.4 (19 d) | -7% | 47 | 36% | -20.6 ± 6.3 (19 d) |
| The AI's own ticket | 30 | 15 | -18.7% | 1.8 | 0% | 0.00 | undecided | -2.1 ± 1.2 (13 d) | +8% | 30 | 33% | -1.8 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.9% | 2.0 | 0% | 0.00 | undecided | -2.9 ± 1.6 (13 d) | +27% | 29 | 32% | -4.1 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 35 | 25 | -6.1% | 1.1 | 0% | 0.00 | loses after tax | +7.9 ± 2.3 (19 d) | +4% | 34 | 34% | -19.2 ± 6.4 (19 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -7.7% | 0.7 | 0% | 0.00 | loses after tax | +7.7 ± 2.3 (14 d) | -7% | 136 | 36% | +1.9 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 2 | 1 | +1.0% | - | - | - | undecided | - | -100% | 2 | 46% | - |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +7.2 ± 2.1 (14 d) | -7% | 67 | 37% | +1.4 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 21 | 21 | -1.9% | 0.7 | 0% | 0.26 | undecided | +12.5 ± 3.7 (11 d) | +14% | 21 | 78% | +24.1 ± 7.6 (11 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 79 | 79 | -2.2% | 0.2 | 0% | 0.01 | loses after tax | +10.0 ± 2.6 (17 d) | -4% | 79 | 85% | +24.0 ± 6.8 (17 d) |
| The real ticket at the best bookmaker price (price shopping) | 46 | 28 | -8.0% | 1.8 | 0% | 0.00 | loses after tax | +4.3 ± 0.4 (28 d) | -8% | 45 | 52% | +0.0 ± 0.0 (28 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.5% | 0.6 | 0% | 0.00 | undecided | +5.4 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 2.9 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -10.9% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 34% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 32 | 25 | -3.7% | 0.9 | 0% | 0.01 | loses after tax | +12.5 ± 2.7 (12 d) | +3% | 31 | 81% | +30.9 ± 7.0 (12 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 114 | 73 | -2.8% | 0.3 | 0% | 0.00 | loses after tax | +9.1 ± 2.6 (17 d) | -2% | 110 | 86% | +29.2 ± 6.9 (17 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 112 | 76 | -3.1% | 0.3 | 0% | 0.00 | loses after tax | +9.2 ± 2.7 (16 d) | +3% | 108 | 83% | +22.7 ± 7.3 (16 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.9% | 2.6 | 0% | 1.00 | undecided | -1.3 ± 2.5 (5 d) | +86% | 12 | 32% | -1.0 ± 1.9 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 26 | 18 | -6.8% | 1.2 | 0% | 0.00 | undecided | +3.9 ± 3.1 (14 d) | -7% | 25 | 61% | -6.8 ± 7.4 (14 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 32 | 22 | -3.3% | 0.7 | 0% | 0.03 | loses after tax | +8.5 ± 2.9 (16 d) | -2% | 31 | 89% | +27.5 ± 7.5 (16 d) |
| Banker double: the two most likely bets on different matches (best price) | 32 | 18 | -6.7% | 1.1 | 0% | 0.00 | undecided | +4.0 ± 2.4 (15 d) | -0% | 31 | 78% | +14.6 ± 7.7 (15 d) |
| Most likely ticket using power-method chances | 46 | 23 | -16.6% | 2.3 | 0% | 0.00 | loses after tax | -4.9 ± 2.5 (18 d) | -0% | 45 | 36% | -22.2 ± 6.6 (18 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -15.1% | 2.1 | 0% | 0.00 | undecided | -0.2 ± 1.0 (12 d) | +48% | 25 | 37% | +1.6 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -8.5% | 2.4 | 0% | 0.01 | undecided | +8.3 ± 1.7 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 43 | 17 | -15.7% | 2.9 | 0% | 0.00 | undecided | -2.2 ± 1.8 (15 d) | +17% | 42 | 38% | -17.0 ± 6.0 (15 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -16.0% | 2.6 | 0% | 1.00 | undecided | -1.0 ± 1.7 (7 d) | +52% | 15 | 35% | -0.7 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.9% | 2.6 | 0% | 0.00 | undecided | +7.1 ± 3.0 (8 d) | +43% | 15 | 35% | +1.3 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 38 | 20 | -14.7% | 2.7 | 0% | 0.00 | loses after tax | -3.2 ± 4.4 (17 d) | +33% | 37 | 35% | -27.3 ± 7.3 (17 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 38 | 14 | -8.9% | 2.4 | 0% | 0.00 | undecided | +1.2 ± 3.8 (13 d) | +22% | 37 | 38% | -33.2 ± 7.5 (13 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 23 | 15 | -14.2% | 3.1 | 0% | 0.00 | undecided | -3.5 ± 4.7 (12 d) | -37% | 22 | 37% | -36.4 ± 7.3 (12 d) |
| Lead-book ticket at the best bookmaker prices (no AI) | 23 | 14 | -7.1% | 2.4 | 0% | 0.04 | undecided | +3.1 ± 4.0 (12 d) | -1% | 22 | 38% | -36.0 ± 7.4 (12 d) |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.3 ± 2.4 (13 d) | -0% | 20 | 33% | -1.3 ± 1.6 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.6 ± 2.5 (13 d) | +15% | 20 | 35% | +0.4 ± 1.7 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 23 | 23 | -8.7% | 0.6 | 0% | 0.00 | loses after tax | +2.0 ± 3.1 (15 d) | -4% | 23 | 54% | -9.2 ± 8.0 (15 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -10.0% | 0.4 | 0% | 0.00 | loses after tax | +5.0 ± 1.6 (17 d) | -8% | 333 | 60% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.8% | 0.3 | 0% | 0.00 | loses after tax | +2.9 ± 2.2 (17 d) | -8% | 635 | 56% | +20.0 ± 1.5 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | +0.4 ± 2.1 (16 d) | -14% | 323 | 55% | +18.1 ± 1.5 (16 d) |
