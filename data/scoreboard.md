# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 50 | 30 | -11.7% | 1.8 | 0% | 0.00 | loses after tax | - | -17% | 49 | 55% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 20 | 12 | -17.8% | 4.1 | 0% | 0.01 | undecided | -10.9 ± 4.4 (12 d) | +7% | 19 | 35% | -46.1 ± 6.9 (12 d) |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 14 | 12 | -19.2% | 3.8 | 0% | 0.00 | undecided | -12.3 ± 4.1 (12 d) | +22% | 13 | 34% | -46.7 ± 6.9 (12 d) |
| Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI) | 12 | 10 | -13.8% | 2.4 | 0% | 0.00 | undecided | -9.1 ± 3.0 (10 d) | +2% | 11 | 36% | -48.3 ± 6.1 (10 d) |
| Safe single without the point spread (the 16 Dec morning rule): the control of the college basketball spread change. Its chance at close leaves the spread out, so judge the pair by results (no AI) | 5 | 4 | -3.8% | 1.2 | 0% | 1.00 | undecided | +0.0 ± 0.0 (4 d) | +5% | 4 | 92% | +0.0 ± 0.0 (4 d) |
| Safe single, college basketball chances as before 16 Dec (proportional): the control of the college basketball change (no AI) | 5 | 4 | -3.8% | 1.2 | 0% | 1.00 | undecided | -0.1 ± 0.1 (4 d) | +6% | 4 | 91% | -0.8 ± 0.8 (4 d) |
| Safe single, calibrated: the most likely match winner (70%+, price floor 1.05 since 14 Dec, 1.10 before; average price), basketball chances de-margined proportionally (college basketball: average of proportional and power since 16 Dec, then averaged with the point spread's chance) (no AI) | 12 | 11 | -4.1% | 1.2 | 0% | 0.09 | undecided | +0.0 ± 0.0 (11 d) | -13% | 11 | 89% | +0.0 ± 0.0 (11 d) |
| Safe single, power chances: the 9 Dec morning rule, every sport de-margined by the power method (no AI) | 7 | 7 | -3.8% | 1.2 | 0% | 1.00 | undecided | +0.6 ± 1.0 (7 d) | -7% | 7 | 88% | +1.0 ± 1.0 (7 d) |
| Momentum safe single: the safe single after a bonus for football favourites whose price shortened before their previous match, more than the opponent's (no AI) | 10 | 9 | -3.6% | 0.8 | 0% | 1.00 | undecided | +0.0 ± 0.0 (9 d) | -5% | 9 | 90% | +0.0 ± 0.0 (9 d) |
| Maximin safe single: the safe single ranked on the LOWEST chance any source gives (sharp, consensus, power, calibrated), so only favourites every source agrees on qualify (15 Dec, no AI) | 6 | 5 | -4.0% | 0.8 | 0% | 1.00 | undecided | -1.1 ± 0.7 (5 d) | +5% | 5 | 92% | -1.2 ± 0.8 (5 d) |
| Safe single with the old 1.10 price floor: does the 1.05 floor really win more often? (no AI) | 7 | 6 | -3.0% | 1.1 | 0% | 1.00 | undecided | -0.4 ± 1.1 (6 d) | +9% | 6 | 89% | -3.5 ± 0.7 (6 d) |
| Safe single without tennis: does letting tennis favourites in (14 Dec, evening) win more often? (no AI) | 7 | 6 | -2.7% | 1.1 | 1% | 1.00 | undecided | +0.0 ± 0.0 (6 d) | +5% | 6 | 93% | +0.0 ± 0.0 (6 d) |
| RETIRED 14 Dec. Safe single from the 1.20+ pool only (what the real ticket saw on 9-10 Dec by mistake): is the 1.10-1.20 band better? (no AI) | 4 | 4 | -8.7% | 2.6 | 0% | 1.00 | undecided | -4.8 ± 1.7 (4 d) | +18% | 4 | 77% | -9.9 ± 1.4 (4 d) |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 14 | 12 | -18.6% | 3.8 | 0% | 0.00 | undecided | -11.7 ± 4.2 (12 d) | -12% | 13 | 34% | -46.7 ± 7.0 (12 d) |
| Market only (most likely ticket, no AI) | 50 | 27 | -16.9% | 1.8 | 0% | 0.00 | loses after tax | -5.9 ± 2.2 (21 d) | -11% | 49 | 36% | -23.9 ± 6.1 (21 d) |
| The AI's own ticket | 30 | 15 | -18.7% | 1.8 | 0% | 0.00 | undecided | -2.1 ± 1.2 (13 d) | +8% | 30 | 33% | -1.8 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.9% | 2.0 | 0% | 0.00 | undecided | -2.9 ± 1.6 (13 d) | +27% | 29 | 32% | -4.1 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 37 | 27 | -6.4% | 1.1 | 0% | 0.00 | loses after tax | +6.5 ± 2.3 (21 d) | +6% | 36 | 34% | -23.1 ± 6.3 (21 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -7.7% | 0.7 | 0% | 0.00 | loses after tax | +7.7 ± 2.3 (14 d) | -7% | 136 | 36% | +1.9 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 4 | 3 | -2.9% | 2.1 | 8% | 1.00 | undecided | +13.9 ± 17.6 (2 d) | -100% | 2 | 53% | -10.9 ± 27.0 (2 d) |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +7.2 ± 2.1 (14 d) | -7% | 67 | 37% | +1.4 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 23 | 23 | -1.7% | 0.6 | 0% | 0.26 | undecided | +11.2 ± 3.2 (13 d) | +14% | 23 | 79% | +20.1 ± 6.9 (13 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 91 | 91 | -2.1% | 0.2 | 0% | 0.00 | loses after tax | +9.2 ± 2.4 (19 d) | -4% | 91 | 85% | +20.9 ± 6.5 (19 d) |
| The real ticket at the best bookmaker price (price shopping) | 48 | 30 | -7.6% | 1.7 | 0% | 0.00 | loses after tax | +4.1 ± 0.4 (30 d) | -7% | 47 | 55% | +0.0 ± 0.0 (30 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.5% | 0.6 | 0% | 0.00 | undecided | +5.4 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 2.9 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -10.9% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 34% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 34 | 28 | -3.9% | 0.8 | 0% | 0.00 | loses after tax | +10.5 ± 2.7 (14 d) | +4% | 34 | 82% | +25.3 ± 7.1 (14 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 125 | 85 | -2.8% | 0.3 | 0% | 0.00 | loses after tax | +8.3 ± 2.4 (19 d) | -0% | 122 | 86% | +25.4 ± 6.7 (19 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 124 | 89 | -3.1% | 0.3 | 0% | 0.00 | loses after tax | +8.3 ± 2.5 (18 d) | +3% | 121 | 83% | +19.3 ± 6.9 (18 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.9% | 2.6 | 0% | 1.00 | undecided | -1.3 ± 2.5 (5 d) | +86% | 12 | 32% | -1.0 ± 1.9 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 28 | 20 | -6.8% | 1.1 | 0% | 0.00 | loses after tax | +3.0 ± 2.8 (16 d) | -8% | 27 | 61% | -9.9 ± 6.8 (16 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 34 | 24 | -3.7% | 0.7 | 0% | 0.01 | loses after tax | +7.1 ± 2.8 (18 d) | -1% | 33 | 88% | +22.9 ± 7.4 (18 d) |
| Banker double: the two most likely bets on different matches (best price) | 34 | 20 | -7.0% | 1.0 | 0% | 0.00 | loses after tax | +2.9 ± 2.3 (17 d) | +1% | 33 | 77% | +10.5 ± 7.3 (17 d) |
| Most likely ticket using power-method chances | 48 | 25 | -16.8% | 2.1 | 0% | 0.00 | loses after tax | -5.8 ± 2.5 (20 d) | +0% | 47 | 36% | -25.6 ± 6.4 (20 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -15.1% | 2.1 | 0% | 0.00 | undecided | -0.2 ± 1.0 (12 d) | +48% | 25 | 37% | +1.6 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -8.5% | 2.4 | 0% | 0.01 | undecided | +8.3 ± 1.7 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 45 | 19 | -15.9% | 2.6 | 0% | 0.00 | undecided | -3.6 ± 1.9 (17 d) | +11% | 44 | 37% | -22.0 ± 6.4 (17 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -16.0% | 2.6 | 0% | 1.00 | undecided | -1.0 ± 1.7 (7 d) | +52% | 15 | 35% | -0.7 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.9% | 2.6 | 0% | 0.00 | undecided | +7.1 ± 3.0 (8 d) | +43% | 15 | 35% | +1.3 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 40 | 22 | -15.0% | 2.4 | 0% | 0.00 | loses after tax | -4.3 ± 4.0 (19 d) | +26% | 39 | 35% | -30.7 ± 7.0 (19 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 40 | 16 | -8.9% | 2.1 | 0% | 0.00 | undecided | +0.3 ± 3.4 (15 d) | +23% | 39 | 37% | -36.1 ± 6.7 (15 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 25 | 17 | -14.5% | 2.8 | 0% | 0.00 | undecided | -4.9 ± 4.2 (14 d) | -42% | 24 | 37% | -39.7 ± 6.7 (14 d) |
| Lead-book ticket at the best bookmaker prices (no AI) | 25 | 16 | -7.4% | 2.1 | 0% | 0.02 | undecided | +1.9 ± 3.6 (14 d) | +1% | 24 | 37% | -38.8 ± 6.6 (14 d) |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 3 | 3 | -2.7% | 2.2 | 11% | 1.00 | undecided | - | -49% | 3 | 70% | - |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.3 ± 2.4 (13 d) | -0% | 20 | 33% | -1.3 ± 1.6 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.6 ± 2.5 (13 d) | +15% | 20 | 35% | +0.4 ± 1.7 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 24 | 24 | -8.8% | 0.6 | 0% | 0.00 | loses after tax | +0.9 ± 2.9 (17 d) | -0% | 24 | 54% | -12.9 ± 7.5 (17 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -10.0% | 0.4 | 0% | 0.00 | loses after tax | +5.0 ± 1.6 (17 d) | -8% | 333 | 60% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.8% | 0.3 | 0% | 0.00 | loses after tax | +2.9 ± 2.2 (17 d) | -8% | 635 | 56% | +20.0 ± 1.5 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | +0.4 ± 2.1 (16 d) | -14% | 323 | 55% | +18.1 ± 1.5 (16 d) |
