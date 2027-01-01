# Strategy scoreboard at closing prices

Each bet is scored when its closing price is captured: expected return per unit after the 15% tax if the margin-free closing chance is the true chance. Verdicts use an always-valid sequential test (mSPRT, alpha 0.05, at least 20 scored bets), so the table may be read every day. Win chance at close is the mean closing chance that a bet (all its legs) wins: the success rate to expect, known far sooner than from results. Built by scoreboard.py.

| Strategy | Bets | Scored at close | Expected return after tax | se (points) | Chance it beats the tax | Always-valid p | Verdict | vs real ticket, same days | Realised return | Settled | Win chance at close | Win chance vs real ticket (points) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The real paper ticket | 60 | 40 | -9.7% | 1.4 | 0% | 0.00 | loses after tax | - | -20% | 59 | 63% | - |
| Highest win chance ticket: any fetched match, total odds near the minimum (no AI) | 30 | 22 | -15.3% | 2.5 | 0% | 0.00 | loses after tax | -9.8 ± 2.6 (22 d) | +0% | 29 | 37% | -47.3 ± 4.0 (22 d) |
| League-tilted max_chance: favourites in leagues where history shows they beat the sharp price get a small chance bonus (no AI) | 24 | 22 | -16.4% | 2.4 | 0% | 0.00 | loses after tax | -11.0 ± 2.5 (22 d) | +7% | 23 | 37% | -47.9 ± 4.0 (22 d) |
| Momentum max_chance: favourites whose price shortened in their previous match (more than the opponent's) get a small chance bonus (no AI) | 19 | 17 | -13.7% | 1.7 | 0% | 0.00 | undecided | -9.8 ± 2.0 (17 d) | -2% | 18 | 38% | -49.1 ± 3.9 (17 d) |
| Safe single without the point spread (the 16 Dec morning rule): the control of the college basketball spread change. Its chance at close leaves the spread out, so judge the pair by results (no AI) | 15 | 14 | -3.8% | 0.6 | 0% | 0.10 | undecided | +0.0 ± 0.0 (14 d) | -25% | 14 | 90% | +0.0 ± 0.0 (14 d) |
| Safe single, college basketball chances as before 16 Dec (proportional): the control of the college basketball change (no AI) | 15 | 14 | -3.8% | 0.6 | 0% | 0.09 | undecided | -0.0 ± 0.0 (14 d) | -24% | 14 | 89% | -0.3 ± 0.2 (14 d) |
| Safe single, calibrated: the most likely match winner (70%+, price floor 1.05 since 14 Dec, 1.10 before; average price), basketball chances de-margined proportionally (college basketball: average of proportional and power since 16 Dec, then averaged with the point spread's chance) (no AI) | 22 | 21 | -4.0% | 0.7 | 0% | 0.01 | loses after tax | +0.0 ± 0.0 (21 d) | -24% | 21 | 89% | +0.0 ± 0.0 (21 d) |
| Safe single, power chances: the 9 Dec morning rule, every sport de-margined by the power method (no AI) | 7 | 7 | -3.8% | 1.2 | 0% | 1.00 | undecided | +0.6 ± 1.0 (7 d) | -7% | 7 | 88% | +1.0 ± 1.0 (7 d) |
| Momentum safe single: the safe single after a bonus for football favourites whose price shortened before their previous match, more than the opponent's (no AI) | 17 | 16 | -3.3% | 0.5 | 0% | 0.16 | undecided | +0.0 ± 0.0 (16 d) | -13% | 16 | 90% | +0.0 ± 0.0 (16 d) |
| Maximin safe single: the safe single ranked on the LOWEST chance any source gives (sharp, consensus, power, calibrated), so only favourites every source agrees on qualify (15 Dec, no AI) | 16 | 15 | -4.5% | 0.5 | 0% | 0.01 | undecided | -1.1 ± 0.5 (15 d) | -23% | 15 | 89% | -0.9 ± 0.4 (15 d) |
| Safe single with the old 1.10 price floor: does the 1.05 floor really win more often? (no AI) | 17 | 15 | -5.0% | 0.8 | 0% | 0.00 | undecided | -1.8 ± 0.8 (15 d) | -10% | 16 | 85% | -5.2 ± 1.4 (15 d) |
| Deep-day safe single: the safe single, bet only when 3+ different matches reach a calibrated 85% (24 Dec; replay 45 of 46 v 47 of 50 for the real rule; no bet on thin days; no AI) | 4 | 3 | -3.2% | 0.9 | 0% | 1.00 | undecided | +0.0 ± 0.0 (3 d) | -30% | 3 | 89% | +0.0 ± 0.0 (3 d) |
| Sure-only safe single: the safe single, bet only when its own calibrated chance is 85%+ (27 Dec; all 4 live losses since 10 Dec were below 85%, 12 of 12 at 85%+; replay 47 of 49 at 85%, 45 of 46 at 88%; no bet otherwise; no AI) | 5 | 4 | -3.4% | 0.9 | 0% | 1.00 | undecided | +0.0 ± 0.0 (4 d) | -20% | 4 | 91% | +0.0 ± 0.0 (4 d) |
| Safe single without tennis: does letting tennis favourites in (14 Dec, evening) win more often? (no AI) | 17 | 16 | -3.3% | 0.6 | 0% | 0.15 | undecided | +0.0 ± 0.0 (16 d) | -21% | 16 | 90% | +0.0 ± 0.0 (16 d) |
| RETIRED 14 Dec. Safe single from the 1.20+ pool only (what the real ticket saw on 9-10 Dec by mistake): is the 1.10-1.20 band better? (no AI) | 4 | 4 | -8.7% | 2.6 | 0% | 1.00 | undecided | -4.8 ± 1.7 (4 d) | +18% | 4 | 77% | -9.9 ± 1.4 (4 d) |
| Kick-off-adjusted max_chance: each sport's usual move of the favourite's chance from the morning to the start is added before choosing (no AI) | 24 | 22 | -16.1% | 2.4 | 0% | 0.00 | loses after tax | -10.7 ± 2.5 (22 d) | -12% | 23 | 37% | -47.8 ± 4.0 (22 d) |
| Market only (most likely ticket, no AI) | 60 | 36 | -16.8% | 1.4 | 0% | 0.00 | loses after tax | -7.8 ± 1.7 (30 d) | -6% | 59 | 37% | -31.6 ± 4.9 (30 d) |
| The AI's own ticket | 30 | 15 | -18.7% | 1.8 | 0% | 0.00 | undecided | -2.1 ± 1.2 (13 d) | +8% | 30 | 33% | -1.8 ± 0.9 (13 d) |
| Best expected return within the AI's verdicts | 29 | 14 | -16.9% | 2.0 | 0% | 0.00 | undecided | -2.9 ± 1.6 (13 d) | +27% | 29 | 32% | -4.1 ± 1.4 (13 d) |
| Value ticket at the best bookmaker price | 42 | 33 | -6.6% | 0.9 | 0% | 0.00 | loses after tax | +4.2 ± 2.0 (27 d) | +10% | 42 | 34% | -29.9 ± 5.5 (27 d) |
| RETIRED 7 Dec. Value singles at the best bookmaker price | 136 | 84 | -7.7% | 0.7 | 0% | 0.00 | loses after tax | +7.7 ± 2.3 (14 d) | -7% | 136 | 36% | +1.9 ± 2.4 (14 d) |
| Kaunitz singles (best price far above the average) | 5 | 4 | -3.7% | 1.7 | 1% | 1.00 | undecided | +8.0 ± 11.7 (3 d) | -33% | 5 | 54% | -19.7 ± 17.9 (3 d) |
| RETIRED 30 Nov. Late value singles (best price minutes before kick-off) | 67 | 67 | -6.8% | 0.3 | 0% | 0.00 | loses after tax | +7.2 ± 2.1 (14 d) | -7% | 67 | 37% | +1.4 ± 2.0 (14 d) |
| Late tax-proof singles, power chance (best price minutes before kick-off) | 23 | 23 | -1.7% | 0.6 | 0% | 0.26 | undecided | +11.2 ± 3.2 (13 d) | +14% | 23 | 79% | +20.1 ± 6.9 (13 d) |
| Late wide favourites: fav_wide rule minutes before kick-off (to 2.00, chance 60%+, best price) | 107 | 107 | -2.2% | 0.1 | 0% | 0.00 | loses after tax | +6.9 ± 1.9 (26 d) | -4% | 107 | 85% | +14.9 ± 5.1 (26 d) |
| The real ticket at the best bookmaker price (price shopping) | 57 | 39 | -6.3% | 1.3 | 0% | 0.00 | loses after tax | +3.5 ± 0.4 (39 d) | -13% | 56 | 63% | +0.0 ± 0.0 (39 d) |
| One single a day (best value pick the AI allows) | 28 | 18 | -8.5% | 0.6 | 0% | 0.00 | undecided | +5.4 ± 2.2 (13 d) | +13% | 28 | 60% | +23.0 ± 2.9 (13 d) |
| Value singles that still pay after the 15% tax | 5 | 4 | -10.9% | 1.5 | 0% | 1.00 | undecided | - | -48% | 5 | 34% | - |
| Tax-proof value singles, power-method fair chance (favourites from 1.05) | 35 | 28 | -3.9% | 0.8 | 0% | 0.00 | loses after tax | +10.5 ± 2.7 (14 d) | +6% | 35 | 82% | +25.3 ± 7.1 (14 d) |
| Favourite singles to 1.30, break-even after tax (power chance, best price) | 136 | 99 | -2.8% | 0.3 | 0% | 0.00 | loses after tax | +6.1 ± 2.0 (25 d) | +1% | 136 | 86% | +18.3 ± 5.7 (25 d) |
| Wide favourites: moneyline singles to 2.00, chance 60%+, taxed EV above -2% (power chance, best price) | 135 | 103 | -3.0% | 0.3 | 0% | 0.00 | loses after tax | +6.1 ± 2.0 (24 d) | +4% | 135 | 84% | +13.3 ± 5.5 (24 d) |
| RETIRED 26 Nov. Agreeing favourites: fav_wide legs where the sharp book is not below the soft bookmakers' average (power chance, best price) | 4 | 4 | -3.8% | 0.9 | 0% | 1.00 | undecided | - | +19% | 4 | 81% | - |
| The previous real-ticket rule (all bet types, best return after tax) | 12 | 5 | -19.9% | 2.6 | 0% | 1.00 | undecided | -1.3 ± 2.5 (5 d) | +86% | 12 | 32% | -1.0 ± 1.9 (5 d) |
| Low-floor ticket: one or two moneyline favourites, total odds 1.60-2.50, highest joint chance (best price) | 38 | 28 | -7.0% | 0.8 | 0% | 0.00 | loses after tax | +0.8 ± 2.0 (24 d) | -8% | 37 | 61% | -16.1 ± 4.9 (24 d) |
| Banker: the single most likely bet of the day (power chance, best price) | 44 | 34 | -3.6% | 0.5 | 0% | 0.00 | loses after tax | +4.7 ± 1.9 (28 d) | -6% | 43 | 88% | +14.3 ± 5.2 (28 d) |
| Banker double: the two most likely bets on different matches (best price) | 43 | 28 | -6.6% | 0.8 | 0% | 0.00 | loses after tax | +1.1 ± 1.6 (25 d) | -1% | 42 | 78% | +3.1 ± 5.4 (25 d) |
| Most likely ticket using power-method chances | 58 | 34 | -16.5% | 1.6 | 0% | 0.00 | loses after tax | -7.7 ± 1.9 (29 d) | +3% | 57 | 37% | -33.0 ± 4.9 (29 d) |
| The old ticket rule: most likely ticket within the AI's verdicts | 25 | 15 | -15.1% | 2.1 | 0% | 0.00 | undecided | -0.2 ± 1.0 (12 d) | +48% | 25 | 37% | +1.6 ± 0.7 (12 d) |
| The real ticket rule at the best bookmaker prices | 25 | 13 | -8.5% | 2.4 | 0% | 0.01 | undecided | +8.3 ± 1.7 (12 d) | +49% | 25 | 37% | +2.1 ± 1.2 (12 d) |
| Market only, best return after tax (no AI) | 55 | 26 | -16.4% | 2.0 | 0% | 0.00 | loses after tax | -6.8 ± 1.9 (24 d) | +14% | 54 | 37% | -32.0 ± 5.6 (24 d) |
| AI as veto only: market ticket (best return after tax) without the AVOID picks | 15 | 8 | -16.0% | 2.6 | 0% | 1.00 | undecided | -1.0 ± 1.7 (7 d) | +52% | 15 | 35% | -0.7 ± 1.3 (7 d) |
| AI as veto only, at the best bookmaker prices | 15 | 10 | -10.9% | 2.6 | 0% | 0.00 | undecided | +7.1 ± 3.0 (8 d) | +43% | 15 | 35% | +1.3 ± 1.2 (8 d) |
| Moneyline-only ticket, best return after tax (no handicaps or totals, no AI) | 50 | 32 | -15.2% | 1.9 | 0% | 0.00 | loses after tax | -7.0 ± 2.8 (29 d) | +35% | 49 | 36% | -38.0 ± 5.0 (29 d) |
| Moneyline-only ticket at the best bookmaker prices (no AI) | 50 | 26 | -9.5% | 1.6 | 0% | 0.00 | loses after tax | -2.5 ± 2.3 (25 d) | +35% | 49 | 38% | -41.3 ± 4.3 (25 d) |
| Tight ticket: the real rule with total odds 2.50-2.65 when the AI's verdicts allow it | 1 | 1 | -13.8% | - | - | - | undecided | - | -100% | 1 | 36% | - |
| Tight ticket at the best bookmaker prices (compare with the real rule at the best prices) | 1 | 1 | -15.6% | - | - | - | undecided | - | +128% | 1 | 37% | - |
| Moneyline-only ticket from the matches the AI would have rated before 27 Nov (no AI) | 3 | 2 | -23.1% | 0.5 | 0% | 1.00 | undecided | - | +67% | 3 | 30% | - |
| Lead-book ticket: the moneyline-only ticket, chances moved towards BetOnline and the exchanges (no AI) | 35 | 27 | -15.2% | 1.9 | 0% | 0.00 | loses after tax | -8.1 ± 2.7 (24 d) | -11% | 34 | 37% | -44.8 ± 4.2 (24 d) |
| Lead-book ticket at the best bookmaker prices (no AI) | 35 | 26 | -8.7% | 1.5 | 0% | 0.00 | loses after tax | -1.8 ± 2.3 (24 d) | -3% | 34 | 38% | -43.7 ± 4.1 (24 d) |
| Kick-off sweep: late tax-proof singles in other leagues' busiest slots | 4 | 4 | -1.9% | 1.7 | 14% | 1.00 | undecided | +4.7 ± 1.8 (2 d) | -33% | 4 | 74% | +14.1 ± 18.4 (2 d) |
| RETIRED 30 Nov. Late ticket: the ticket rule minutes before kick-off (no AI, average price) | 20 | 20 | -17.0% | 0.9 | 0% | 0.00 | loses after tax | -2.3 ± 2.4 (13 d) | -0% | 20 | 33% | -1.3 ± 1.6 (13 d) |
| RETIRED 30 Nov. Late ticket at the best bookmaker prices (no AI) | 20 | 20 | -11.6% | 1.0 | 0% | 0.00 | loses after tax | +3.6 ± 2.5 (13 d) | +15% | 20 | 35% | +0.4 ± 1.7 (13 d) |
| Late low-floor ticket: floor_ticket rule minutes before kick-off (1-2 moneyline favourites, total odds 1.60-2.50, best price) | 32 | 32 | -9.0% | 0.5 | 0% | 0.00 | loses after tax | -1.1 ± 2.1 (24 d) | -10% | 32 | 54% | -19.6 ± 5.8 (24 d) |
| Picks the AI rated AGREE (singles, average price) | 333 | 170 | -10.0% | 0.4 | 0% | 0.00 | loses after tax | +5.0 ± 1.6 (17 d) | -8% | 333 | 60% | +25.6 ± 1.3 (17 d) |
| Picks rated RISKY (singles, average price) | 635 | 286 | -11.8% | 0.3 | 0% | 0.00 | loses after tax | +2.9 ± 2.2 (17 d) | -8% | 635 | 56% | +20.0 ± 1.5 (17 d) |
| Picks rated AVOID (singles, average price) | 323 | 169 | -13.5% | 0.3 | 0% | 0.00 | loses after tax | +0.4 ± 2.1 (16 d) | -14% | 323 | 55% | +18.1 ± 1.5 (16 d) |
