# Ideas backlog

Every idea the review task considers, with its status and result. Statuses: new, building,
live, measuring, dropped. Newest additions at the top of each section.
Scores: impact / confidence / effort, each 1 (low) to 5 (high).

## 1 Jan 2027 review (impact/confidence/effort)
- LIVE TEST RESULT: Sam Houston St (92%, 1.05) lost on 31 Dec: safe_sure bet and lost, safe_deep skipped (thin day): the first saved loss for the depth gate. Live since 27 Dec: safe_sure 3 of 4, safe_deep 2 of 2 with one saved loss and one missed win (Rangers). Real 85%+ picks 15 of 17 (88% v about 90% claimed): on the calibrated line.
- Considered, no build: NHL/NFL/MMA heavy favourites after the credit reset (3/2/2: cannot lift the win rate, favourites rarely pass 85%, NFL season ends 3 Jan, widens the credit budget), drawdown filter (6 losses in 21 is still noise), late re-check (about 43 rows), Kelly-style abstention, extremised pool, prediction-market third source (no free history), darts/snooker pool widening (no free results).
- Unconventional, new (quant finance; 2/3/2): treat the 85% gate as a fixed-width confidence band and re-test it by a sequential likelihood ratio on live picks only (claimed chance v result); needs about 40 live picks, at 17 now.

## 2 Jan review (impact/confidence/effort)
- LIVE: Sam Houston St (92%) lost: the 85% pick bar missed it, safe_deep skipped it (thin day). Live since 28 Dec: sure 4 of 5, deep 3 of 3 bets. Depth gate now the lead candidate for the real rule (4/3/1); keep measuring.
- Considered, no build: calibration-over-accuracy model selection (Walsh and Joshi 2024; already how the bot works), selective prediction papers (no new method), Brier blend (sources within 0.0007).

## 31 Dec review (impact/confidence/effort)
- BUILT in the replay, DROPPED (selection; 1/5/1): sure pick AND 2+ matches at 85%+ stacked. 49 of 50 (98.0%), identical to the plain 2+ depth gate (every sure pick on a 2-deep day is already the same bet); no added value. Do not repeat.
- LIVE: Rangers (86.5%, 1.12) WON on 30 Dec: safe_sure bet and won, safe_deep skipped (a missed win, not a saved loss). Live since 10 Dec by calibrated chance: below 85% 0 of 4 (Bournemouth, Tenn-Martin, Sydney, Celtic), 85%+ 15 of 16 (only loss Houston 87%), Sam Houston St (92%, 1.05) pending and passes both pick gates but safe_deep skips (thin day).
- Considered, no build: NHL/NFL heavy-favourite shadow (3/2/2): NHL favourites rarely pass 75%, below the 85% bar, so it cannot raise the win rate; kept only as a data question. Darts (PDC worlds to 3 Jan), snooker, volleyball heavy favourites (unconventional pool widening; 2/2/4: needs a free result source). Late re-check (about 43 rows), drawdown filter (40+ bets), Kelly-style abstention.
- Unconventional, new: pre-registration (freeze the 85% pick gate and judge only days after 27 Dec, a clinical-trial style hold-out; 3/4/1, running: 2 sure bets-and-skips settled out of sample so far).

## 30 Dec review (impact/confidence/effort)
- LIVE TEST: Rangers (87%, pending) is the first day safe_sure bets and safe_deep skips (thin day); the result separates them.
- Considered, no build: NHL heavy-favourite shadow (3/2/2; literature on a reverse favourite-longshot bias in the NHL supports it, start 1 Jan when odds credits reset), late re-check (about 43 rows), drawdown filter (40+ bets), rolling conformal bar, Kelly-style abstention.

## 29 Dec evening review (impact/confidence/effort)
- BUILT as a measurement (3/4/1): random-skipping null for abstention gates (fav_replay.abstention_null). Depth gate skips 7 days holding 5 of the real rule's 6 losses (p < 0.001; 0.000-0.019 after allowing for 6 gates; sure-pick gate 0.005); cross-sport gate 0.101 (dropped already). The abstention lead is not best-of-40 luck; live shadows still decide.
- Backlog unchanged: drawdown filter (40+ bets), late re-check (about 43 rows), NHL/NFL/MMA after 1 Jan.

## 29 Dec review (impact/confidence/effort)
- BUILT as a table, DROPPED (maths; 1/5/1): Brier-weighted blend of sources. 1,732 favourites: Brier 0.1812 to 0.1819 across calibrated, sharp, power, average, lead books; nothing to weight. New section in data/fav_replay.md keeps it measured. Do not repeat.
- NEW (measurement; 3/4/1): multiple-comparisons caveat. About 40 ranking and gate rules are scored on the same 56 days, so the best-of-40 lead is partly luck. Judge only live shadow days (safe_sure, safe_deep v safe_cal); consider a permutation null in a later review.
- NEW (unconventional, forecasting tournaments; 2/3/2): extremised pool of the five sources (Satopaa-style). Same blocker as the dropped extremised average: monotone change cannot alter a one-bet-a-day ranking, only the claimed chance.
- NEW (unconventional, quant finance; 2/2/3): regime check, skip when the previous 5 real singles lost 3+ (drawdown filter). Streaks on 18 bets are noise; wait for 40+.
- Considered, no change: sharp-book-only bets, late re-check (about 43 rows), NHL/NFL/MMA after 1 Jan, Kelly-style abstention, rolling conformal bar.

## 28 Dec evening review (impact/confidence/effort)
- DROPPED for now (maths; 2/2/2): rolling-window conformal bar for abstention. At 17 live bets it reproduces the fixed 85% bar; revisit with 50+ live abstention days.
- No new results (ESPN blocked); backlog unchanged: late re-check (about 43 rows), Brier-weighted blend, NHL/NFL/MMA after 1 Jan, Kelly-style abstention.

## 27 Dec evening review (impact/confidence/effort)
- BUILT in the replay, DROPPED (selection; 1/2/1): sport-specific bar, football and tennis favourites need 90%+ on top of the 85% pick gate. 55 days: 48/50 (96.0%) v 47/49 (95.9%) for the single 85% bar. No added value; do not repeat without 20+ differing days.
- Backlog unchanged: late re-check, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, Kelly-style abstention.

## 27 Dec review (impact/confidence/effort)
- BUILT, LIVE as shadow (selection; 3/4/1): safe_sure, the safe single only when the pick's own calibrated chance is 85%+. Live 12/12 at 85%+ v 0/4 below (out of sample); replay 47/49 at 85%. Replaces the depth gate as the lead abstention rule: the depth gate let Celtic (82%) through on 26 Dec.
- Backlog unchanged: late re-check, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, Kelly-style abstention.

## 25 Dec evening review (impact/confidence/effort)
- LIVE TEST (selection): safe_deep skipped 25 Dec; the real single (Sydney Kings 71%) lost 97-98. First skipped day avoided a loss; 1 day only.
- BUILT in the replay, DROPPED (diversification; 1/2/1): deep days across 2+ sports. 33/34 (97.1%) but bets 34 of 53 days v 46 for the plain gate at the same rate. Do not repeat.
- Backlog unchanged: late re-check, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, Kelly-style abstention.

## 25 Dec review (impact/confidence/effort)
- BUILT in the replay, STABLE (selection; 1/3/1): depth gate at a 90% floor, 2+ matches at 90%+. 53 days: 39/40 (97.5%, +2.7%), bets on 40 days. Agrees with the 85% thresholds, so the abstention lead is not one lucky cut-off. Still same-days evidence; live safe_deep decides.
- NEW (timing; 3/2/3): late re-check of the daily single from morning-to-close price moves (closing.csv favourites 70%+, n=43: shortened 18/18, drifted 10/14). Wait for ~100 rows before building a shadow.
- DROPPED (maths; 1/5/1): extremised source average; a monotone change cannot alter a one-bet-a-day ranking.
- Backlog unchanged: Brier-weighted blend, NHL/NFL/MMA after 1 Jan, Kelly-style abstention.

## 23 Dec review (impact/confidence/effort)
- BUILT in the replay, DROPPED on the result (data quality; 1/2/1): only matches priced by 12+ bookmakers. 49 days: 41/46 (89.1%) v real 46/49, differs on 28 days, wins 24 v 26. Thin markets are not the weak spot; it removes strong college basketball favourites. Do not repeat.
- Backlog unchanged: Shin de-vig (dropped earlier), Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner's stand-down under 90%, depth gate vs 90% gate (still leading).

## 22 Dec evening review (impact/confidence/effort)
- BUILT in the replay, NO SIGNAL (timing; 1/2/1): among favourites within 2 points of the top chance, take the earliest (price has had less time to drift) or the latest kick-off (more news priced in). 50 days: earliest 46/49 (93.9%) differs on 6 days, wins 6 v 6; latest 43/46 (93.5%) differs on 9 days, wins 9 v 9. Nothing to choose; do not repeat without 20+ differing days.
- Considered, not built: Shin de-vig (dropped earlier), Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner's stand-down under 90%, depth gate vs 90% gate (still leading), arbitrage (dropped 4 Nov), calibration-over-accuracy model selection (matches what the bot already does).

## 22 Dec review (impact/confidence/effort)
- BUILT in the replay, NO ADDED VALUE (selection; 1/3/1): stacked gates, deep day and unanimous sources. 49 days: 42/43 (97.7%), bets the same days as the depth gate alone. The gates overlap; do not stack.
- Backlog unchanged: Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner's stand-down under 90%.

## 21 Dec evening review (impact/confidence/effort)
- BUILT in the replay, DROPPED on the result (maths, empirical Bayes; 2/2/2): walk-forward per-sport recalibration as the ranking chance (chance x (wins+30)/(claimed+30) of earlier favourites in the sport group). 47 days: 42 won (89.4%, -5.5% after tax), differs on 11 days, wins there 9 v 11. Too few earlier favourites per group to learn a factor; re-reading only after 100+ days. This closes the 'per-sport isotonic fit' backlog item in its simple form.
- Backlog unchanged: Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner's stand-down under 90%.

## 21 Dec review (impact/confidence/effort)
- BUILT in the replay (no live change): day-depth gate (winner's-curse view; 2/2/2): bet only when 3+ different matches reach 85% (else no bet). 47 days: depth 3 bets 43 days, 42 won (97.7%) v real 44/47; the 4 skipped days won 2 of 4. Depth 2 skips 2 days, both losses; depth 4 skips 7 (5 won), so the signal is only in the thinnest days. Lead, re-read at about 20 skipped days.
- NEW (unconventional, finance/bandit): none built; backlog unchanged: per-sport isotonic fit, Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner's stand-down under 90%.

## 20 Dec evening review (impact/confidence/effort)
- BUILT in the replay, DROPPED on the result (unconventional, measurement-error view; 1/2/1): precision gate, all four source chances within 3 points else no bet. 47 days: 37 won (78.7%), differs on 40 days, wins there 32 v 39: agreement on a level is not agreement on a high level. Do not repeat.
- Considered, not built: day-depth gate (bet only when 3+ candidates are 85%+; winner's-curse view; 2/2/2, needs a pool-level filter), per-sport isotonic fit, Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner's stand-down under 90%, two-leg safe double (about 87% by arithmetic, lower than the single; 1/5/1, dropped), draw-no-bet on football favourites (higher win rate, shorter price, tax kills it; 1/3/2).

## 20 Dec review (impact/confidence/effort)
- BUILT in the replay (no live change): unanimity gate (committee voting; unconventional; 2/2/1): bet only when every source gives 85%+. 45 days settled: 43 won (95.6%, +0.7% after tax) v real 43/46; skips 1 day, a loss. Same trade as the 90% gate; re-read at about 20 skipped days.
- Backlog unchanged: per-sport isotonic fit, Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner's stand-down under 90%.

## 19 Dec evening review (impact/confidence/effort)
- BUILT in the replay (no live change): lower confidence bound ranking (unconventional, finance/Kelly; 2/2/1): 13 differing days, 12 v 12, 93.5% v 93.3%. Re-read at about 20 differing days.
- BUILT in the replay: median of the sources' chances (maths; 1/2/1): 3 differing days, 3 v 3.
- Backlog unchanged: per-sport isotonic fit, Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner's stand-down under 90%.

## 19 Dec review (impact/confidence/effort)
- BUILT in the replay (no live change): chance minus half the disagreement between sources (unconventional, finance risk penalty; 2/2/1). 2 differing days, 2 v 2; re-read at about 20.
- DROPPED (tried): only matches priced by 12+ bookmakers (data; 1/2/1). 43 days: 88.4% v 93.3%, 23 v 25 on 27 differing days.
- Backlog unchanged: per-sport isotonic fit, lower-confidence-bound ranking, Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner's stand-down under 90%.

## 18 Dec evening review (impact/confidence/effort)
- BUILT in the replay (no live change): learned abstention, walk-forward (selective prediction / conformal-style; unconventional; 2/2/2). A day is skipped when 70%+ favourites of the pick's sport group on EARLIER days won clearly less than claimed (z cut 2, 1.5, 1). 44 days: never 41/44 (93.2%); cut 2: 25/27 (92.6%); cut 1.5: 22/23 (95.7%); cut 1: 21/22 (95.5%). It halves the betting days for about 2 points; no better than the plain 90% gate. LEAD only, re-read at about 100 days.
- NEW (maths): replace the sport-group split with a per-sport isotonic fit, walk-forward (2/2/3).
- NEW (unconventional, finance): Kelly-style "confidence x price" ranking: the pick with the best lower confidence bound of win rate in its price band, not the point chance (2/2/2).
- NEW (data): NHL/NFL/MMA heavy favourites after 1 Jan (unchanged).

## 18 Dec review (impact/confidence/effort)
- BUILT in the replay (no live change): football+tennis 3-point haircut (2/2/1), tennis left out (1/2/1), football left out (2/2/1), basketball only (2/2/1), no college basketball in November (2/2/1). Result on 46 days: all within noise of the real rule (7v7, 1v1, 10v9, 11v10); the November rule is worse (10 v 13), DROPPED. Judge the rest on the "Only days from 2026-12-17" table once about 20 differing days exist.
- NEW (maths): Shin de-vig as a replay rule; needs the opposing price in the candidate (2/2/3).
- NEW (unconventional, selective prediction): conformal-style abstention using per-sport calibration residuals instead of a fixed 90% gate (2/2/3).
- WATCH: Walsh and Joshi 2024 (calibration over accuracy for model selection) agrees with the current design.

## 17 Dec evening review (impact/confidence/effort)
- DROPPED (tested on 9,681 games): ESPN BPI as a second opinion (unconventional, ensemble; 3/3/2). bpi_study.py, data/study/bpi.md. College: BPI alone nearly matches the price (log loss 0.3907 v 0.3843) and favourites it rates 10+ points under an 85%+ price won 83% v 89% priced, but the gain appears only in 2024 (fixed blends -15 to +0 in 2025-26, fitted model -8.9 +- 7.8 x0.0001) and no rule moves the daily single (402 price only, 398-403 with BPI, 434 days). NBA: nothing. Do not repeat without a new season.
- BUILT, live: weak-day warning moved from 85% to 90% (selective betting; 3/4/1). College 2024-26: 90%+ days won 94.5% (309), weaker ones 88% (125). The pick itself is unchanged.
- BUILT, live: "betting only on strong days" table in data/fav_replay.md (measurement; 2/4/1).
- NEW (owner's choice): send no ticket under 90% instead of only warning (about 29% fewer betting days in the college replay).
- NEW: November college favourites of 80-90% won 2.4 points under the power chance over three seasons (every later month above it): before Nov 2027, test proportional-only for November (maths, seasonality; 2/3/1).
- NEW (unconventional, ensemble): BPI as a tie-break only among candidates within 0.5 point of the best chance (1/2/2); likely too small to measure.
- NEW: Bart Torvik's ratings as a rating source independent of ESPN (data; 2/2/3): needs a reachable history file.
- NEW (unconventional, prediction markets/tournaments): score each chance method with a running Brier "league table" on the replay and weight the blend by it (2/2/2); wait for 2,000 favourites.
- NEW: same BPI fetch for college football bowls and NFL before adding them to the pool (data; 1/2/2).

## 17 Dec review (impact/confidence/effort)
- BUILT, live: favourite replay (measurement; unconventional, from forecasting tournaments and quant research: score the whole universe, not only what you traded; 4/5/3). fav_replay.py + workflow "Favourite replay" (daily): every priced favourite settled free from ESPN (data/results_all.csv, 0 disagreements with 434 logged results), daily single replayed with 17 ranking rules (data/fav_replay.md). First read: real rule 40 of 43 days (93.0%); none of the other rules beats it on differing days (floor 1.02: 28 v 27).
- MEASURING in the replay (fair test from 17 Dec): home favourites only; prices 1.07 or shorter first; sharp-priced matches only; floor 1.02. Switch only after about 20 differing days with a clear lead.
- WATCH: live 80-90% favourites won 79.6% against 84.9% claimed (n=321, z about -2.4; power worst, z -2.6 on all 70%+). Not acted on: 9,000 historical football favourites at the same prices and 15,000 NCAA games say the chances are right, and December alone is -0.6 points. Re-check when the 80-90% band has 700 matches; then a shrink fitted on the replay (machine-learning recalibration, unconventional) is the candidate.
- DROPPED (history, 9,000 favourites): avoid prices 1.07-1.18 (live 80% v 85%; history won 86.6% v 85.8% priced); avoid away favourites in football (same calibration as home).
- NEW: show in the email how often favourites at the pick's price have won on the bot's own record (transparency; 2/3/1).
- NEW (unconventional, selective classification / conformal prediction): stand down when the lower confidence bound of the pick's group in the replay is under the owner's target (2/2/2).
- NEW (unconventional, bandit): let the real rule follow the replay's best rule automatically once one leads by 2 se (2/2/2); not before 40 differing days, to avoid chasing noise.
- NEW: add totals and handicaps to the replay (same scores settle them) to re-test which bet types hold up (data; 2/4/2).
- NEW: store each favourite's last pre-match price from ESPN beside the score, to see which mornings' favourites drift and lose (timing; 2/2/3).
- Open: NHL/NFL/MMA pool after 1 Jan; late safe single.

## 16 Dec review (impact/confidence/effort)
- BUILT, live: college basketball chance = average of proportional and power (maths; 3/4/2). 15,506 NCAA games 2023-26: proportional 2 points too low at the top, all three seasons; blend better by 21.4 +- 4.2 x0.0001. Control: shadow safe_prop (audit pair safe_cal v safe_prop). safe_power retired.
- BUILT: fav_study.py + workflow "Favourite study" (data; 3/4/3): ESPN's free closing moneylines of past games, run in Actions. Reusable for calibration of other sports.
- WATCH: NBA 2023-26 also favours the blend (+16 +- 8), NBA 2011-21 favours proportional; rerun the study after the 2026/27 season before changing NBA.
- DROPPED: "skip, price drifted" alert before kick-off (timing; 2/4/2). Football 2012-26, 7,150 favourites 70%+: fallers won clearly less, but skipping them adds under 0.5 points at the safe single's end.
- DROPPED: other ranking keys (selection; 2/4/1): lowest odds, average-book power, min/mean of sharp and average, sharp-average gap both ways, Shin, Portugal bonus. 3,665 days: none beats Pinnacle power by more than 1 net win.
- NEW (owner's choice): stand down when the best chance is under 88% (abstention; 3/3/1). Football replay: days at 88%+ won 91-92% on ~210 days per period.
- NEW (unconventional): "2 goals ahead" early-payout promotions raise the hit rate at the same price; ask whether Megawin offers one. The bot cannot score it without goal timelines.
- NEW (unconventional): ESPN odds as a free price source for US games the Odds API budget does not reach (data; 2/2/3).
- NEW: same study for women's college basketball and college football before adding them (data; 2/3/2).
- NEW: football power chance looks 1-2 points LOW for average odds 1.08-1.18 (80,000 matches); signal_lab's recalibration gains nothing overall, so watch only.

## 15 Dec evening review (impact/confidence/effort)
- BUILT, live: football settled on the 90-minute score (data integrity; 4/5/2). The Odds API includes extra time; ESPN goal minutes give the 90-minute score. 7 of 9 logged cup matches past 90 minutes had the wrong score, 3 rows graded wrongly (no real ticket). Reports re-grade them through regrade.py.
- DROPPED (measured): filter or penalty for domestic-cup favourites (selection; 2/1/1): 70%+ cup favourites won 8 of 9 against 77% priced.
- Watch: NCAAB favourites 80%+ won 64 of 76 against 89% priced (z -1.35); act only if z passes -2.5.
- New: ESPN BPI as a second opinion on NCAAB safe picks (unconventional, ensemble; 2/2/3): the GitHub check can reach ESPN, so first fetch the predictor for the settled games and see whether disagreement predicts losses.
- New: weekly two-source reconciliation of every recorded result, as finance does with trades (unconventional; 3/4/1): run "ESPN results check" and investigate each disagreement; extend it to totals and handicaps.
- New: abstention gate, bet only when the day's best chance is 90%+ (selection; 3/3/1): score it from safe_cal rows before adding a shadow.
- DROPPED: "to qualify" bets on cup ties (bet types; 1/2/3): not in the free feed and the price would be under the 1.05 floor for the heavy favourites it would help.

## 14 Dec evening review (impact/confidence/effort)
- BUILT, live: ESPN public scoreboard as a free results source (data; 4/4/2). Checked against 236 recorded results, 0 disagreements. Replaces the dead Gemini fallback for tennis, football, NBA, NCAAB.
- BUILT, measuring: tennis back in the safe single and side tests (bet pool; 3/3/1), with shadow "safe_no_tennis" as control. Judge by win rate and chance at close after the Australian Open; drop tennis if its picks win less often than their chance over 30 or more.
- DROPPED (tested): "predict the close" safe single (unconventional, market microstructure; 3/1/3): for 70%+ favourites morning features explain at most about 0.8 points of the move to kick-off.
- DROPPED: extremising the consensus of bookmakers (unconventional, forecasting tournaments; 1/2/1): the power de-margin already does it.
- New: ESPN's own match predictor (BPI) as an independent second opinion on NBA/NCAAB safe picks, collected beside the pick (unconventional, ensemble; 2/2/3); espn.py makes it cheap.
- New: more sports with heavy favourites (NFL, college football, MMA, boxing) in the safe single's pool (sports; 3/2/2): needs credits (renew 1 Jan) and results (ESPN covers NFL and college football).
- New: audit line "safe single on days at 85%+ v weaker days" (measurement; 2/4/1).
- Not built: e-mail alert when the chosen favourite's price drifts before kick-off (timing; 2/1/3): 70%+ drifters still won 90% (n=20).

## 14 Dec review (impact/confidence/effort)
- BUILT, live: safe single price floor 1.10 -> 1.05 (selection; 4/4/1). 42 archived days: chance of the day's pick 86.2% -> 89.7%, expected return after tax -5.0% -> -4.8% (average price), -3.1% -> -3.5% (best). NBA 2011-21 closing moneylines (13,885 games): proportional chance calibrated up to 95%+ (0.85-0.88 won 87.0 v 86.4 priced; 0.91-0.94 93.0 v 92.3; 0.94+ 96.6 v 94.9). Football 2012-26: very short prices are rare and the floor barely matters (81.3% -> 81.9% won). Old floor runs as shadow "safe_110"; audit pair safe_cal v safe_110. KILL RULE: after 20 settled days on which they differ, go back to 1.10 if safe_cal has not won more of them than safe_110. safe_120 stopped.
- BUILT: weak-day warning in the email when the single's chance is below 85% (unconventional, "abstention / selective classification" from machine learning; 3/4/1). Football 2012-26, floor 1.05: every day with a pick 81.9% won (-4.3% after tax), only days at 85%+ 88.3% (-3.2%). No separate shadow: 41 of 42 archived days are already 85%+ at the new floor.
- DROPPED (measured): price more leagues with match-winner-only requests (data; 2/3/2): 9-14 Dec already priced 77/77, 64/64, 37/47, 159/214, 79/117 and 33/34 of the day's matches.
- DROPPED: require a Pinnacle price for the single (data; 2/1/1): 28 favourites 70%+ without one won 82% against 77% priced, 266 with one 83% v 81%.
- DROPPED: prediction-market price as another sharp source (unconventional; 1/3/3): closing Brier of Kalshi and Polymarket equals the sportsbook consensus (github.com/dylanmryan/calibrating-the-crowd), and sports show no favourite-longshot bias there (arXiv 2609.12878).
- New: floor 1.01-1.03 (selection; 2/3/1): 91-93% chance at the same expected return, but the bet pays 2-5 MKD per 100 and a local book may not offer it. Only if the owner asks.
- New (unconventional, sports analytics): free college basketball power ratings as a veto on 85%+ NCAAB favourites that the ratings put much lower (2/2/3); needs a free history to test first.
- New: double chance or alternate lines near 1.05 for football (bet types; 2/2/3): needs quoted prices (per-event requests cost credits).
- Open from earlier: late safe single picked minutes before kick-off (timing; 3/3/3).

## 10 Dec evening review (impact/confidence/effort)
- BUILT, measuring: shadow "safe_momentum" = the safe single (safe_cal) after a momentum bonus (b 0.5, config momentum.safe_b) for football favourites whose price shortened before their previous match more than the opponent's (modelling; 3/2/1). History (mirror, 18 leagues, Bet365 early chance 70%+): best third won minus priced +1.0 / +5.8 / +3.6 points in 2019-22 / 2022-24 / 2024-26, worst third -1.9 / -0.5 / +0.6; best third after tax at the best closing price -0.5% / +4.2% / +1.3%. Daily safe-single replay (1,085 days): 80.6% won without, 81.4% with b 0.5 (differ on 107 days); a gate that drops negative-momentum favourites only +5 wins in 226 differing days (weaker). Fresh 2026/27 files: all favourites -1.0 (z -0.3), so a side test only. Audit pair safe_momentum v safe_cal; closing tier 1. KILL RULE: after 15 differing days, drop it unless its win rate and win chance at close are not below safe_cal's; re-check the 2627 row of data/backtest/momentum.md on 3 Jan.
- New: "momentum value singles": football favourites 70%+ in the best momentum third at the best price, the first subset with a positive realised return after tax in 2 of 3 history periods (selection; 3/2/2). Wait for safe_momentum and the 3 Jan re-test first; the closing-price expectation of the same bets is not better (-2.4 to -2.8%), so the gain is beyond closing prices (Moskowitz warning).
- New: late safe single, chosen from the closing captures minutes before kick-off (timing; 3/3/3): avoids the morning-to-kick-off fall of basketball favourites (-1.2 points) and rotation news (Oxford United, 8 Dec). Needs a late email; closing credits are the limit.
- New: pool breadth for the safe single, fetch first the leagues that most often produce 85%+ favourites at 1.10+ (leagues; 3/2/2): the safe single's chance is the day's maximum, so more heavy-favourite leagues raise it directly.
- New: NBA 2011-21 replay of the safe single and banker rules (data; 2/3/2), still open.
- New (unconventional, market microstructure): number of bookmakers quoting a favourite as a confidence gate, thin markets misprice more (2/1/1); low priority after the null dispersion tests.
- New (unconventional, machine learning): Thompson-sampling bandit over the safe-single variants, the real ticket follows the variant with the best posterior win rate (measurement; 2/2/2); only once two or more variants differ often.
- New: plain Gemini (no search, still works) as a rotation red-flag check on the single for cups known to rotate (EFL Trophy, Copa del Rey, early cup rounds) (AI workflow; 2/2/2).

## 10 Dec review (impact/confidence/effort)
- BUILT, live: the safe single now sees every fetched favourite from 1.10 (selection, bug fix; 4/5/1). The ticket list is cut at min_leg_odds 1.20 (average price), so on 10 Dec the "1.10+" rule took Bournemouth (79%) over Real Sociedad and Benfica (both 87.6%, average price about 1.13). bot.safe_pool joins the ticket list and the wide list (1.05+); safe_cal and safe_power use it too. Shadow "safe_120" keeps the 1.20+ pool; audit pair safe_cal v safe_120. KILL RULE: after 15 differing days, if safe_cal's win rate (or win chance at close) is not above safe_120's, raise real_ticket.min_odds to 1.20. Live shadow legs so far (h2h, chance 70%+, best price): 1.05-1.10 won 93% (27 of 29, chance 93%), 1.10-1.20 81% (48 of 59, chance 88%), 1.20-1.45 79% (126 of 159, chance 77%); the 1.10-1.20 shortfall is 1.4 se, so noise likely.
- New: double chance (1X) on football favourites as the safest bet type (bet types; 3/2/3): 90%+ chance at 1.08-1.15, but the bot's DC price is derived from 1X2, not a quoted price, so it cannot be checked at close; needs a feed that quotes DC.
- New: draw-no-bet on football favourites (bet types; 2/2/3): the feed carries no DNB market for most leagues.
- New (unconventional, forecasting): "minimum of two chances" ranking, pick the favourite whose lower of the Pinnacle and soft-consensus chances is highest (robust choice under model doubt; 2/2/1). Dispersion tests were null, so low priority.
- New (unconventional, reliability engineering): two independent safe singles on different matches as a "redundant" pair, success if at least one wins; not a bet the bookmaker sells, recorded for reporting only (1/2/1).
- New: kick-off re-check of the safe single (timing; 3/3/3): if the chosen favourite's chance fell 5+ points by the last capture (Oxford United, 8 Dec), flag it in a late email; the closing watcher already captures it.
- New: Asian-handicap -0.25/-0.5 lines are the best-calibrated market (CEPR 2023, 84k matches, no favourite-longshot bias) and could serve as the fair chance for football favourites (data; 2/3/3): the feed has no Asian lines on the free tier.
- New: min_chance 0.80 floor once the 70-80% band shows its after-tax return (maths; 2/3/1), still waiting for data.

## 9 Dec evening review (impact/confidence/effort)
- BUILT, live, measuring: sport-aware de-margining. Basketball match winners use the proportional sharp chance, everything else the power chance (maths/data; 4/4/1). Evidence: NBA 2011-21 closing moneylines (flancast90/sportsbookreview-scraper, 13,881 games): proportional beats power by 10.5 +- 3.6 x0.0001 log loss; favourites 70%+ won 79.5% v 79.9% proportional, 81.7% power. NHL (-0.9 +- 0.9), NFL (+1.1 +- 5.9): no gap. Our 143 basketball favourites 70%+ (Pinnacle): won 79.0% v 80.4% prop, 82.2% power. Real ticket (safe single) ranks on it (config real_ticket.chance "calibrated"); shadows safe_cal and safe_power (the morning rule) logged daily; audit pair safe_cal v safe_power. Replay on 37 archived days: they differ on 9; calibrated picks with known results 18 of 24 won (21 expected): small and unlucky, judge on the live pair. KILL RULE: after 15 differing days, go back to power if safe_cal's win chance at close is not above safe_power's.
- BUILT: scoreboard scores basketball match winners at the proportional closing chance (close_prop column from now on; older rows converted from the power chance with a 3.5% two-way margin). Banker -1.9% -> -3.7%, late_wide -1.9% -> -2.8% ("loses after tax"), fav_flat -2.7% -> -3.6%.
- DROPPED (tested): spread-implied win chance as a second opinion for basketball (unconventional, cross-market "parity" from options pricing; 2/3/2): adds 7.9 +- 3.3 over power moneylines but -1.2 +- 2.2 over proportional ones, so it only repeated the de-margining fix.
- DROPPED (tested, football 2019-26, 10,350 favourites): disagreement between bookmakers (dispersion, or the lowest book's chance) as a risk signal (unconventional, robust optimisation; 2/2/1): all terciles within 1 point of Pinnacle.
- New: same check for ice hockey and tennis two-way markets if they ever reach the safe single (NHL showed no gap) (1/3/1).
- New: football favourites 0.70-0.75 and 0.85+ beat the power chance by +2.5 and +1.0 points in 2019-26, 0.80-0.85 -1.7: a "sweet-spot" band rule for the safe single (2/1/1, noise likely).
- New: NBA history allows the first basketball backtest of the safe single and banker rules (data, 3/3/2).
- New: Pinnacle's own two-way margin per match instead of 3.5% in the scoreboard conversion for old rows (1/4/1).

## 9 Dec review (impact/confidence/effort)
- BUILT, live, measuring: real ticket = "safe_single", the one most likely moneyline of the day (power chance >= 70%, price >= 1.10, average price) instead of a 2-3 leg ticket at total odds 2.50-2.65 (selection/bet type; 5/4/1). Evidence: real ticket 35% win, -15.7% after tax at close; banker 86-91% win, -1.9%; same-day replay of the rule on shadow legs 24 days, 87.5% win, -1% at best price. Karl Whelan, "Why Bookmakers Love Multi-Leg Bets": margin compounds per leg. Old rule keeps running as shadow max_chance (control). Revert switch: config real_ticket.rule.
- New: safe double (two safe singles, total ~1.3) as a middle step if singles pay too little (3/2/1).
- New (unconventional, finance): barbell sizing, one safe single plus a tiny lottery leg, scored separately (2/1/2).
- New: AI as veto on the safe single only (drop it if team news says rotation), needs working search (2/1/3).
- New: raise min_chance from 0.70 to 0.80 if the 70-80% band loses after tax in the scoreboard (2/3/1).
- New: bet only when the best price is >= average + 1% (price discipline, 2/2/2).
- New: skip cups with rotation (EFL Trophy, early cups) for the safe single (2/2/1).
- New: exchange net-of-commission price for the safe single (2/2/2).

## 8 Dec evening review (impact/confidence/effort)
- BUILT, shadow momentum_tilt, measuring: price momentum from each team's previous league match (quant finance: time-series momentum; unconventional; 4/3/3). History: signal_lab.py "lmove"/"steam", data/backtest/momentum.md. NOT on the real ticket: 2026/27 results flat (gap -1.0, z -0.3) although moves agree. RULE: after the 3 Jan monthly run set momentum.real_ticket=true if the 2627 gap is above 0 and last_run.json shows signals on most covered fixtures; remove after the 3 Feb run if it is still at or below 0 and its legs gain nothing at close.
- DROPPED (tested 2013-26): wins minus closing chance over 5 matches (market-residual form, 1/4/1); last-result shock/overreaction (behavioural finance, 1/4/1).
- NOT SEPARATE: 5-match "steam" average works about as well as the last match alone and overlaps it (2/3/1).
- BUILT: tennis off the ticket and side tests while there is no AI results source (data integrity, 2/5/1). Replaces the "find a free tennis score source" item: TheSportsDB's free tier returns only 3 events a day, no other clean free feed found. The late/closing-job shadows are not filtered.
- New: momentum for NBA from our own previous-game captures (unconventional, 3/1/3: needs an early and closing price for every team's last game; the paper found US momentum reverses at the result).
- New: flag rotation-prone cups (EFL Trophy, early domestic cups) where lineups move prices hard (selection, 2/1/1; Oxford -18 points on 8 Dec; no average drift yet, so only watch).
- New: per-league morning-to-kick-off drift inside close_tilt (maths, 2/1/2: too few captures per league).
- Still open: exchange price net of commission as a second best-price ticket (2/2/2).

## 8 Dec review (impact/confidence/effort)
- BUILT, live, measuring: rank the leagues to price by fairly priced favourites to expect, learned from data/odds (new data use / explore-exploit budget allocation, unconventional; 3/3/2). Replaces alphabetical order. Judge: audit.md pool table, ~21 days; revert unless good matches per day rise.
- DROPPED (tested, football 2012-26): season phase, rest <=3 days, after a break, midweek, December, rest advantage (modelling, 1/4/1); tilts for Brazil, Denmark, Finland, Japan, Norway, Sweden, USA (leagues, 1/3/1).
- DROPPED: blend of Pinnacle with BetOnline/BetAnySports (maths, 1/3/1: tiny error gain; lead_ticket covers it); shrink toward the books' average (1/2/1: nothing out of sample).
- BLOCKED: tennis favourite calibration on tennis-data.co.uk (403 to GitHub's runners; needs the owner to supply files) (leagues, 2/2/2).
- CHECKED: league_tilt out of sample 2012-16: same direction (Turkey +1.4, Portugal +3.0 v -0.4 overall), weak support, keep.
- DONE 14 Dec (ESPN): tennis has no score source since Gemini search died (data, 3/3/2).
- New: Scottish Championship malus (-2) if the feed ever lists it (leagues, 1/3/1).
- New: h2h-only morning requests to buy twice the leagues (budget, 2/2/2: stops the totals/spread shadows, which the data already rejects; decide after the pool table).
- New: exchange price net of commission as a second best-price ticket (bet execution, 2/2/2; unconventional; depends on the owner having exchange access).
- New: shorten the daily chain's reliance on GitHub handovers if more links stick in "queued" (reliability, 2/2/2; 1 in 400 so far).

## New (added 7 Dec evening review; impact/confidence/effort)
- BUILT, measuring: close_tilt, choose on the chance expected at kick-off, using each sport's usual morning-to-start move from our own captures (modelling/timing, 3/2/1). Judge in audit.md "Experiments against their control".
- BUILT: closing credits go to the real ticket and ticket tests first (measurement, 3/3/2). Check coverage 8-10 Dec.
- BUILT: retire value_single (38% win rate, -8% after tax) (experiments, 2/3/1).
- DONE (finding): AI outage is structural (2.5-flash routed to 3.5-flash-lite from 1 Dec; no free search on Gemini 3). Retrying after the quota reset and searching only the final legs are DROPPED.
- New: free score source (for example a public scoreboard feed) for matches the odds feed does not score; the Gemini fallback is dead (data, 2/2/2).
- New: pick later in the day, after basketball injury reports, instead of 09:00 (timing, 3/2/3; changes when the email arrives, so the owner's call; late_wide/late_floor are the evidence).
- New: no-search second opinion from a plain Gemini model fed with free injury data we fetch ourselves (unconventional, 2/1/3; the AI never beat the sharp price, so low priority).
- New: tennis favourite calibration by round and best-of-5 before the Australian Open (leagues, 2/2/2; needs an odds history reachable from the review).
- New: prediction-market prices (Kalshi, Polymarket via the feed's US exchange region) as a drift predictor for basketball (unconventional, 2/1/2: costs extra credits, which are tight).
- New: football-only max_chance if the basketball drift holds on new matches (selection, 2/2/1).

## Live or measuring

- [BUILT 7 Dec, shadow league_tilt] max_chance with a chance bonus for Turkey (+2.4) and Portugal (+1.5) favourites (leagues/maths, 3/2/1). Evidence: 7 seasons, 2016-26: favourites beat power-devigged
  Pinnacle close by +4.8 (z 3.2, n 1,003) and +3.0 (z 2.2, n 1,026), overall +0.8, 17 other leagues within noise; Bonferroni p about 0.03 for Turkey. Judge by win chance at close and results v max_chance on
  differing days; drop if not higher after about 15 such days.
- [DROPPED 7 Dec] Elo (home-built, 56,598 matches) as an agreement filter or tilt on top of the sharp price (modelling, 1/3/2): where Elo dissents the favourite still beats the market by +3.1, where it agrees by
  +1.0, so no positive information. Home v away favourite bias: +0.7 v +1.1, no difference (dropped).
- Brainstorm 7 Dec, NOT BUILT: Gemini retry at 08:05Z after the quota reset when every call 429s (workflow, 2/2/2; AI has no proven value, but it has been down six days); search only the final legs (quota,
  2/2/2); Gemini grounding on a second Google project (unconventional, needs owner); Turkish/Portuguese-only banker (selection, 2/1/2, wait for league_tilt); steam gate at late kick-off (timing, covered).

- Brainstorm 3 Dec (impact/confidence/effort). NOT BUILT: AI retry after quota reset when all search calls 429 before 08:05Z (workflow, 2/2/2; the AI adds no measurable accuracy, so low value;
  revisit when the reset hour is confirmed); search only the ticket's final legs instead of 12 matches (workflow, 2/2/2; halves quota); morning model probe (reliability, 2/3/1);
  Trixie/system bet over three favourites (bet types, 1/3/2; margin on each sub-bet); exchange-commission execution (data, 1/2/3; best-price shadows already include exchanges).
  FACT: win chance of a ticket is about (1 - margin)/total odds, so the odds floor, not the legs, caps the success rate (ceiling about 38-40% at 2.50-2.65).

- [BUILT 2 Dec, live; unconventional: a "degraded mode" safe default from reliability engineering] AI-outage fallback = the no-AI max_chance ticket (workflow, 4/5/1). On 2 Dec all Gemini keys
  failed (429 on keys 1-2, 404 "gemini-2.5-flash no longer available" on keys 3-4) and the old fallback (best taxed return over ALL bet types) bought ticket 55: an NBA handicap plus a total,
  total odds 3.44, win chance 29% (vs about 38% for max_chance). Now `build_fallback_ticket` = max_chance legs (moneylines, total 2.50-2.65). Also added `gemini-3.5-flash-lite` as a second
  search model (the 404 text recommends it; if grounded search is not free it fails once per key and is skipped). Judge: the picked_by text "rules, AI unavailable" marks these days.

- [BUILT 1 Dec, BUG FIX, live] handball draw: Pinnacle's two-way handball price voids a draw and was read as the chance to win (about 6 points too high on favourites), creating false "value"
  that the ticket and the late singles chased (data/maths, 5/5/2). Fixed in candidates_from_event; old rows corrected on read (draw_void.py). It removed the apparent after-tax leaders
  (late_power -3.0%, kick-off sweep -2.7%). Lesson: a sport whose price x sharp chance is near or above 1 is a data error until proven otherwise.
- [BUILT 1 Dec, audit; unconventional: a reconciliation-break control, as in trading operations] price sanity table by sport in audit.md (measurement, 4/4/1).
- [BUILT 1 Dec, shadow max_chance] most likely moneyline ticket from every fetched match, total 2.50-2.65, no AI (selection, 3/3/2): the success-rate ceiling under the owner's floor.
  Judge by win chance at close against actual and h2h_ticket; if actual trails by over 2 points after about 15 days, side-test maths legs without the AI veto.
- Brainstorm 1 Dec (impact/confidence/effort). TESTED, NOT CHANGED: ai_weight 0 and/or dropping the verdict rules (AI workflow, 2/3/1; the ~800-pick trigger is passed at 1,253; replay shows no
  success-rate gain: -0.2 +- 0.3 points). DROPPED: Kalshi/Polymarket as a second fair price (data, 2/3/3; public tests show no better than Pinnacle). NOT BUILT: NHL/NFL as extra leagues to widen
  the board (leagues, 2/2/3; credits, margins unknown); quiet-day favourite filter (unconventional, 2/1/2; post hoc in the source, needs history); skip days with a low ticket chance (timing,
  2/2/1; ticket chances hardly differ between days); handball draw-no-bet as a bet type (2/1/2; no soft DNB prices in the feed); Shin de-vig (maths, 1/2/2; power already calibrated on football);
  unconventional: invariant tests across markets (double chance at least the win price, as data-engineering gates, 3/3/2) beyond the sanity table.
- [EVIDENCE REVISED 1 Dec] tight_ticket: no-AI ceiling gain +0.90 -> +0.38 points after the handball fix; with AI verdicts +0.9 (power). 27 Nov maths matches: still positive.

- [BUILT 30 Nov evening, shadows tight_ticket / tight_ticket_best; unconventional: the "optimizer's curse" from decision analysis (Smith and Winkler 2006)] cap the live
  rule's total odds at 2.65, full range when nothing allowed fits (selection, 3/3/2). Live replay with the AI's verdicts, 28 days, average price: differs 8 days; win chance +0.55 +- 0.27
  (morning power), +0.71 +- 0.34 (price-move corrected), +0.84 +- 0.35 (consensus); corrected return -0.22 +- 0.24; won 13 v 14 of 26 settled. Best price: +1.2..+1.4, return level.
  Moneyline replay without AI: +0.9..+1.0 (corrected return +0.0). Post hoc (several variants tried). SWITCH RULE: from 1 Dec, after about 10 days where tight_ticket differs from actual, make
  it live if its win chance at close is higher and its closing expected return is no more than 1 point per ticket worse (average over those days), once old_shortlist is decided; drop
  it if the win chance is not higher. audit.md "lower ceiling" table tracks the no-AI version, new days apart.
- Brainstorm 30 Nov evening (impact/confidence/effort). TESTED on the 28-day odds archive: one outright single at 2.50-3.50 instead of 2-3 legs (bet types, 3/2/1) DROPPED: average
  price win chance -4.1 +- 1.0 (best taxed single) or -1.7 +- 0.8 (likeliest single), return -3.8 / -4.6; the average price pays 0.93 of fair at 2.5-3.0 v 0.95-0.98 below 2.0.
  Two-leg cap (2/2/1) DROPPED: -0.2 chance, -0.4 return (average price). min_leg_odds 1.05-1.10 (2/2/1) NOT BUILT: average price +0.3..+0.4 by Pinnacle, -0.4 by consensus (alone, 1.10).
  max_leg_odds 2.5 (1/1/1) no effect. 4 legs (1/1/1) no effect at the average price.
  NOT BUILT: choose legs by a shrunk chance power - 0.32 x price premium (unconventional, Bayesian shrinkage, 3/2/1: the slope is only 2 se and judging it by itself is circular;
  revisit with more closing data); include the capped ticket's matches in math_matches so the cap fits on more days (workflow, 2/3/1, after the switch rule);
  goto_conversion de-vigging (maths, 2/2/2: the package page claims it beats power on 6,000 matches but shows the numbers only as images; needs results history);
  weighted multi-sharp blend as in mlb-kalshi-bot (Pinnacle/LowVig/BetOnline 0.55/0.30/0.15) (data, 2/1/2: lead_ticket covers it and its out-of-sample slope is -0.11 +- 0.47 on 35);
  tennis tournament-level calibration (leagues, 2/1/3: the search showed nothing measured to adapt).

- [BUILT 30 Nov, measurement; unconventional: a lower-variance estimator, as in quant finance and forecast scoring] win chance at close per strategy, paired with the real ticket (5/4/2).
  Result: calibrated (245 legs 158 won v 151.3 expected); every 2.50+ ticket rule 31-40%, floor_ticket 64%, banker_double 80%.
- [BUILT 30 Nov, audit] minimum-total-price menu replayed on the odds archive (4/4/2): 1.60-2.24 gives 59% v 38% at 2.50-3.50 (average price, morning chances, flattered a few points). Recommended to owner.
- [BUILT 30 Nov, workflow, measuring] one extra search when research says DATA QUALITY NONE, max 3 a day (2/3/1). Drop if under 1 in 3 retries recover after about 10.
- [DROPPED 30 Nov, retired] late_value, late_ticket, late_ticket_best (formal "loses after tax"; late tickets no higher win chance than the morning ticket). value_single kept only because it makes the
  watcher fetch the leagues that feed the late favourite shadows.
- Brainstorm 30 Nov, not built (impact/confidence/effort): decouple the late shadows' league choice from value_single, e.g. a plain "fetch list", then retire value_single (2/3/3);
  unconventional: "synthetic known-truth" simulation of the whole selection pipeline to measure its winner's curse directly (from guillemustafa-ux, 3/3/3); unconventional: Hedge /
  Thompson allocation over strategies fed by closing win chance and xROI (2/2/3: ticket rules differ by too little to matter); Gemini grounding-metadata check to detect replies without a search (2/2/2);
  NCAAB early-season softness filter (2/1/2: 8 of 11 v 7.2, wait); drop the max-1-RISKY cap when RISKY is only for missing data (2/2/2: wait for research_retries first);
  per-leg winner's-curse shrinkage in the menu (2/3/2).

- [BUILT 27 Nov, LIVE with shadow old_shortlist] maths matches on the AI shortlist (workflow x selection, 4/3/2): the matches of the 2 best taxed moneyline tickets (disjoint) are rated
  first; 12 matches as before, the AI still vetoes. Replay 20 days: ticket chance +2.2..+2.9 at morning Pinnacle power chance, +1.2..+1.4 after winner's-curse + lead correction,
  +1.1..+1.2 by consensus chance; legs 2.65 -> 2.3. Realised results on the few fully settled replay days favour the old list (0 better / 2 worse). KILL RULE: after about 20
  comparable days, if actual is not ahead of old_shortlist at closing prices on differing days, set ai_shortlist_math_tickets to 0.
- Brainstorm 27 Nov (impact/confidence/effort). Tested on 175 favourites against Pinnacle's move to the close, all NULL, so DROPPED unless new data: book dispersion ("analyst disagreement",
  unconventional, 2/1/1), Pinnacle margin as informativeness (2/1/1), hours-to-kickoff / home / favourite level (1/1/1), basketball spread-implied vs moneyline chance (cross-market
  consistency, 3/1/2, slope -0.17 +- 0.30), totals line level (1/1/1). Price momentum from the previous day's snapshot (unconventional, quant time-series momentum, 3/2/2): UNTESTABLE,
  no match is in two daily snapshots. Win-first tie-break within 1 point of the best taxed return (3/3/1): DROPPED, only about +0.5 points of ticket chance. Dropping AVOID only
  (variant replay): no measurable effect.
- [WATCHING] soft consensus minus Pinnacle / winner's curse (maths, 3/2/2): consensus gap slope +0.36 +- 0.23; price above Pinnacle fair -0.32 +- 0.16 (-0.21 +- 0.17 with the lead gap).
  Candidate next step: choose legs by a shrunk chance (power + lead gap - k x price premium) once the lead gap passes out of sample.
- [NEXT] drop the max-1-RISKY cap (AI workflow, 3/2/1): test when research math_added shows the cap blocking maths legs. LLM only as late-news checker with a structured yes/no
  "concrete adverse news" question instead of AGREE/RISKY/AVOID (prompts, 3/2/3). Unconventional, still waiting: "pre-mortem" second pass that must name a dated source before any veto (2/2/2).

- [BUILT 26 Nov evening, shadows] lead_ticket / lead_ticket_best (data x maths, 3/2/2): choose moneyline legs with Pinnacle's power chance moved 0.7 of the way to the
  mean of BetOnline, Betfair Exchange and Matchbook. Evidence (data/odds + closing.csv, 160 matches): slope of Pinnacle's move to the close on that gap +0.84 (se 0.30; same
  day-clustered; trimmed +0.90; rank corr 0.22, p 0.005; halves +0.61 and +0.93); RMSE to the close 0.03254 -> 0.03190. Books picked after looking at 22, so POST HOC until the
  audit's out-of-sample row (from 27 Nov) confirms. Results too few to judge (83 sides, Brier slightly worse with the shift, no information). Expected hit gain only about +0.3
  points per ticket. Rule: after about 150 new matches, keep if out-of-sample slope > 2 se above 0, else DROP. Differs from the dropped fav_agree (soft average) and steam veto
  (the past move, not a gap between books).
- [BUILT 26 Nov evening, measurement, unconventional: "markout analysis" from trading] audit.md "What predicts the sharp price's move?" (4/4/2): the move to the close is about
  15x less noisy than results, so a signal can be judged on hundreds of matches. First readings: lead-book gap +0.84 +- 0.30; AI disagreement +0.02 +- 0.03 (330 picks); match-winner
  legs of price-selecting shadows drift -0.5 to -1.9 points (fav_wide -0.88 +- 0.31, fav_flat -0.56 +- 0.27).
- [BUILT 26 Nov evening, bug] h2h_ticket(_best) legs were missing from the closing captures (since 11 Nov: 3 of 14 and 0 of 14 tickets fully captured near kick-off), 4/5/1.
- [WATCHING] winner's-curse shrinkage (maths, 3/2/2): of 105 match-winner picks, the quarter whose price most exceeded Pinnacle's chance moved -0.7 +- 0.8 points, the least +1.5 +- 0.7;
  nothing for totals or double chance. In the archive the edge effect shrinks from -0.31 to -0.14 (se 0.17) once the lead gap is in the regression. No separate rule yet.
- Brainstorm 26 Nov evening, not built (impact/confidence/effort): lead gap as a veto on fav_wide or the real ticket (3/2/1, waits for out-of-sample); unconventional "work the order":
  place lead-below-Pinnacle legs late and lead-above legs early (3/2/3, waits); Polymarket/Kalshi as another fair price (1/3/3: one public project found exchange mids within
  0.03-0.17 points of de-vigged Pinnacle on average, so little extra level information; their lead over Pinnacle is untested); NBA rest/back-to-back history (2/2/4, no free history
  within this session's repository access); move Gemini from rating picks to nothing but late-news veto (3/2/3, waits for ~800+ picks; the move test is a second null).

- [BUILT 26 Nov, measurement] signal_lab.py (modelling/measurement, 3/5/3): walk-forward test of 10 pre-match signals on top of Pinnacle's power chance, 11,646 favourites 1920-2526,
  replication 1314-1819. No signal and no combination improves log loss (all |z| < 1.6; all together -3.0 +- 4.8 x0.0001). Settles these backlog ideas, now DROPPED for football:
  Elo second opinion, rest / short-turnaround flag, home/away filter, form filter, cross-market Asian-handicap model as a win-rate pick (unconventional), all-signal meta-model
  (unconventional, machine learning), best-price premium. Tennis Elo and NBA rest are untested (no free history in reach).
- [DROPPED 26 Nov] fav_agree (retired, rows kept and scored): on history the rule won +0.6 +- 0.6 points over price (6,518) vs +1.0 +- 0.6 for sharp-below-soft (5,128); at 70%+
  +0.6 vs +0.8. The live 83% vs 60% was small-sample noise. The same applies to the "sharp above soft gap filter".
- [WAITING] shots-form timing signal (timing/data, 2/4/4): shots-on-target difference over the last 6 matches, minus the part the price implies (1.12 + 2.13 x logit p; thirds cut at
  -0.92 / +0.88). Top third: Pinnacle's chance rises by the close, bottom third falls, in 13 of 13 seasons (+0.4 / -0.5 points). Won minus priced +1.7 vs -1.1 in 1920-2526 (7/7 seasons)
  but +0.4 vs +1.3 in 1314-1819, so NO win-rate edge is claimed. Use if built: take high-shot favourites in the morning, leave low-shot ones to the late window. Needs current-season
  football-data CSVs fetched inside Actions plus team-name matching; worth about 0.5-1% of price, so not built yet. Related: Asian-handicap model gap also predicts the move (7/7).
- [NEW 26 Nov, not built] draw-chance/low-total favourite filter (1/2/1: 'low' predicts the move a little, not the result); shots-form as a late_floor tie-break (2/2/4); tennis
  surface-Elo (2/2/4); basketball back-to-back from the live schedule (2/2/3); Gemini late-news veto (3/2/3, waits); Thompson sampler (3/2/3, waits).

- [BUILT 25 Nov, shadow] fav_agree (selection, 3/2/1): fav_wide legs only when sharp >= soft consensus. 101 settled legs: 83% (86) vs 60% (15) when sharp was lower. Waiting: football-only
  favourite filter (2/2/1, basketball 72% vs football 85%); Gemini late-news veto (3/2/3); Thompson sampler (3/2/3); Elo (2/2/4); NBA rest flag (2/2/3); Brier-skill leaderboard (2/3/2).

- [DROPPED 24 Nov, second review] Draw-no-bet for soccer favourites (bet types, 2/4/3): 38,427 matches 1920-2526 at Pinnacle closing odds. DNB loses 10% of 60%+ favourites vs 27% as 1X2 but its derived
  price falls to 1.02-1.31, so a ticket of the same total odds pays about as often and returns -2 to -5% after tax even with a margin-free price. No new shadow. Also dropped: home/away favourite filter
  (78% vs 78% on 101 legs); AI-verdict filter (no signal). Waiting: sharp-above-soft gap filter (81% vs 70%, n 78/23, 2/1/1).

- [BUILT 24 Nov] Ticket joint-chance calibration (measurement, 3/4/1): audit.md table of whole-ticket win rate by product of leg sharp chances, pooled over ticket
  strategies. Result: 30-45% band won 46% vs 36% predicted (207 tickets, correlated), no sign a low-joint day is worse than priced, so a no-bet gate is not supported yet. Other ideas
  that day: per-sport favourite filter (2/1/1, DROPPED: basketball -2.9 pts, soccer +6.3, noise); draw-no-bet for 50-60% favourites (3/2/3); Gemini late-news veto (3/2/3, waits);
  Thompson sampler (3/2/3, waits); Elo (2/2/4); NBA rest flag (2/2/3); unconventional: post-hoc "bad beat" news tagging of lost favourites (2/2/3); unconventional: Brier-skill leaderboard (2/3/2).

- [BUILT 23 Nov evening, shadow] late_floor (timing x selection, 4/3/1): floor_ticket rule at kick-off prices, late twin of the morning shadow. Other ideas
  that day (impact/confidence/effort): draw-no-bet for 50-60% favourites (3/2/3, new market, extra credits); per-day no-bet gate (3/2/2, waits); Elo second opinion
  (2/2/4); NBA rest flag (2/2/3); Gemini late-news veto (3/2/3, waits); Thompson sampler (3/2/3, waits); unconventional: Brier-skill scoring per strategy (2/3/2);
  unconventional: fractional-survival sizing (2/2/3, owner's stake).

- [BUILT 23 Nov, shadow] floor_ticket (selection, 4/3/1): one or two moneyline favourites on different matches, best price,
  each at least 62% sharp power chance, total odds 1.60-2.50, chosen for the highest joint chance. Reason: the real ticket's
  2.5 minimum total price forces 2-3 legs; it has won 14 of 45 tickets (31%) while moneyline favourite legs win 75-90%.
  Compare on the same days with actual, h2h_ticket and banker_double; if it wins far more often at similar return after
  tax, recommend in CHANGES.md that the owner lowers min_total_odds (owner decision). Other ideas that day (impact/confidence/effort):
  per-day "no bet" gate when no favourite is above 70% (3/2/2, waits); odds-ladder staking by chance band (2/2/2, stake rules are
  owner's); Elo second opinion for tennis (2/2/4); NBA rest flag (2/2/3); Gemini late-news veto on favourites only (3/2/3, waits);
  Thompson-sampling strategy selector (3/2/3, needs ~30 bets per arm, fav_wide has 19); unconventional: Kelly-with-ruin-constraint
  / "fractional survival" sizing borrowed from finance (2/2/3, stake is owner's); unconventional: pre-registered forecast-tournament
  scoring (Brier skill vs Pinnacle per strategy) (2/3/2, partly covered by scoreboard); unconventional: exchange lay price as fair chance (2/2/3).

- [BUILT 18 Nov evening, shadow] late_wide: fav_wide rule at kick-off prices (timing x win rate, 4/3/1). Strategy-consensus selector
  tested on 213 settled legs: win rate 65/74/60/64/75% for 1/2/3-4/5-6/7+ strategies agreeing, no signal, dropped.

- [BUILT 18 Nov] fav_wide shadow (selection, 4/3/1): moneyline favourites to odds 2.00, power chance 60%+, taxed EV above -2%,
  best price. Backtest 1,951 bets, 80.5% won, +1.8% after tax (se 1.2) vs fav_flat 994 bets +0.6%: twice the sample at a high hit
  rate. Other ideas that day (impact/confidence/effort): one gated bet a day (3/2/1, 790 bets +3.3% se 1.8, covered by fav_wide
  for now); hit-rate ladder by odds floor (2/3/2, win rate is about 1/odds, answered by the 50-90% table in the learning log);
  lower min_total_odds or single-bet real ticket (4/3/1, owner decision, recommend if fav_wide leads); Elo second opinion
  (2/2/4); NBA rest flag (2/2/3); 2-of-3 system bet (2/2/3); Thompson-sampling selector (3/2/3, waits); drop AI ranking (waits
  for ~800 picks); exchange lay price as fair chance (2/2/3).

- [BUILT 17 Nov evening] Strategy leaderboard (experiments/measurement, 3/4/1): audit.py strategy_leaders writes "Who leads?"
  into data/audit.md: per shadow strategy leg win rate with 95% Wilson lower bound, flat taxed return, share of days on which
  every leg won. Gives each review the win-rate and return leader at a glance without reading code. Realised return of late_value
  (+38.6%) is luck: its closing-price expected return is -6.1% (scoreboard), so return is judged on the scoreboard, win rate here.
  Brainstorm that day (impact/confidence/effort): steam/line-move veto (2/1/2, DROPPED, below); 2-of-3 system bet "trixie" of the
  three likeliest legs (2/2/3: raises how often something pays, not profit, tax hits wins); calibration-based model choice (Walsh &
  Joshi, already how the bot works: Pinnacle power chance, calibrated); Elo second opinion for tennis (2/2/4); NBA back-to-back flag
  (2/2/3); late-news veto from Gemini on favourites (3/2/3, waits for ~800 picks); Thompson-sampling selector (3/2/3, waits for data);
  exchange lay price as fair chance (2/2/3); drop Under totals (2/2/1, now moot because tiers prefer moneyline).

- [DROPPED 17 Nov] Line-movement ("steam") veto (data, 2/1/2): on 341 settled picks with an opening and closing chance, the
  correlation of the move with (outcome - closing chance) is +0.04; wins by move bin are within 1-2 se of the closing chance
  (h2h bins are tiny). The close already holds the information, so movement from the morning predicts nothing beyond it.

- [BUILT 17 Nov] Market tiers for the real ticket (selection, 4/3/1): the real ticket is built from moneyline legs
  first, then moneyline + double chance, then anything ("ticket_market_tiers" in config.json). Evidence: on 14 days the
  real ticket won 29% of days (4), ai_own 57% on the same days, h2h_ticket 80% (4 of 5); legs of h2h_ticket won 91%
  (11) vs actual 59% (32); 700 picks: h2h won 72.7% (-1.1% after tax), spreads 49.5% (-13.1%), totals 52.0% (-12.7%).
  Old rule kept as shadow "prev_rule" for same-day comparison. Other ideas that day (impact/confidence/effort):
  Elo second opinion for tennis (2/2/4); NBA back-to-back flag (2/2/3); Thompson-sampling strategy selector (3/2/3, waits
  for data); two-leg cap in win-rate mode (3/2/1, test via banker_double); drop Under totals (2/2/1, Under -19.4% on 137
  picks, 1.8 se, watch); Gemini only for late-news veto on favourites (3/2/3, waits for ~800 picks); exchange lay price as
  fair chance (2/2/3); lineup-confirmation re-check 60 min before kick-off (3/2/4, extra quota).

- [BUILT 16 Nov late evening] Win-rate shadows banker / banker_double (selection, 3/3/1): the most likely bet of the day
  at the best price (power chance >= 70%, any market) and the two most likely on different matches. Settles the question
  "how high a hit rate, at what tax cost". Other ideas that day (impact/confidence/effort): Elo second opinion (2/2/4), NBA rest
  flag (2/2/3), Over-only shadow (2/1/1), Thompson-sampling strategy selector (3/2/3, waits), exchange lay prices (2/2/3).

- [BUILT 16 Nov evening] AI as veto only (prompts/workflow, 4/3/2): shadows veto_ticket and veto_ticket_best,
  market-chosen taxed ticket without the AVOID picks. Waits ~20 days for veto vs tax_market vs actual. Follow-up
  if the AI gain stays at zero: stop AI ranking, use Gemini only for late-news checks on favourites.

- [DROPPED 16 Nov] Extremising / recalibrating the sharp chance (modelling, 2/4/1): backtest on 38,426
  matches (7 seasons, Pinnacle close power chance, best close price): Brier is lowest at logit slope k=1.0
  (0.59333; k=1.1 0.59398, k=0.9 0.59445), so Pinnacle's power chance is already calibrated and stretching
  it (forecasting-tournament extremising) only hurts. Favourites (>=55%) with taxed EV > -2% at best price:
  +1.6% over 2,309 bets (se about 1.1), per season -3.1% to +16.1%, so still consistent with fav_flat but
  not proof. Tool: recal_check.py. 16 Nov brainstorm (impact/confidence/effort): Elo second opinion (2/2/4);
  NBA rest flag (2/2/3); Over-only totals shadow (2/1/1); Thompson-sampling strategy selector (3/2/3,
  waits for data); injury-news timing for NBA (3/2/4); exchange lay price as fair chance (2/2/3);
  Nations League goals-total filter, 2 of the last 3 lost legs were Unders in internationals (1/1/1, n too small);
  drop AI rules to free Gemini quota (waits for audit at ~800 picks).

- [BUILT 13 Nov evening] fav_flat shadow (selection, 3/2/1): moneyline favourites at best price to 1.30
  with taxed EV > -2% (power chance). Backtest 994 bets +0.6% (se 1.3) after tax, 4x the bets of the strict
  rule (222, +4.3%, se 2.3), edge only at best price (average price: 96 bets, -0.5%). Live test needs ~30
  scored bets. Brainstorm (impact/confidence/effort): tax-adjusted cross-book arb scan (2/1/2, DROPPED: tax
  on the winning leg only, needs >15% margin); Thompson-sampling strategy selector (3/2/3, waits for data);
  Elo second opinion (2/2/4); NBA rest flag (2/2/3); per-league h2h table (2/2/2); totals Over-only shadow
  (2/1/1); line staleness Pinnacle vs field (3/2/3); no-bet floor on weak days (owner decision).

- [BUILT 12 Nov evening] Bet-type breakdown in audit.md (measurement, 2/4/1): won vs market chance and
  flat return after tax by market, spread size, Over/Under and h2h odds. Result on 531 picks:
  spreads 141 at -12.9% (|line| > 15 is no worse than smaller lines, -12.5% vs -13.3%, so the
  "skip big spreads" filter is DROPPED), totals -13.0% (Over -5.1%, Under -22.5%, 108 vs 90, noise
  until ~300), h2h -2.2% (78), double chance -9.9%. Next: h2h_ticket vs tax_market on same days.
  Brainstorm: totals-Over-only shadow (2/1/1, small sample, likely noise), per-league h2h table
  (2/2/2), Brier-based shrink of Under (1/1/1), plus the standing unconventional ideas above.

- [BUILT 12 Nov] Bankroll ruin simulation in audit.md (measurement, 2/3/2): bootstrap the settled
  tickets at the live stake rule (25%, min 50, 400 start): 34 tickets, 29% won, median bank
  after 30 tickets 30, 83% fall below the minimum stake. Tells the owner what real betting
  would feel like. 12 Nov brainstorm (impact/confidence/effort): (1) NCAAB big-spread
  filter, skip handicaps beyond +-15 where the line is a coin flip with high variance (2/2/1,
  today's picks are -26.5; check leg win rate first); (2) Pinnacle-vs-field divergence as a
  rating of line staleness (3/2/3); (3) rest-days/back-to-back NBA flag from the schedule
  feed (2/2/3); (4) tennis-only favourites singles, the market is thin at ATP 250 (2/1/3);
  (5) unconventional: Kelly-style "fractional stake by edge" display, useless while no edge
  (1/3/1); (6) unconventional, forecasting-tournament extremising of the market chance
  (Satopaa et al.) tested in the AI audit as w<0 (shift AWAY from AI; Brier already shows
  w>0 hurts, so w=-0.1 is a free check) (2/2/1); (7) unconventional, market-maker view:
  lay prices from betting exchanges as the true chance without bookmaker margin (2/2/3,
  matchbook and betfair_ex_eu already near-best in lead-lag); (8) bet-type reallocation:
  moneyline-only is the one market near break-even (-0.6%), already shadowed as h2h_ticket
  on 11 Nov, waits for ~20 days; (9) drop the AI verdict rules to free Gemini quota (waits
  for audit at ~800 picks, now 485, gain -2.0 +- 3.4).

- [BUILT 11 Nov] Real-money go/no-go readout in audit.md (experiments/measurement, 3/4/1):
  from scoreboard stats, NO-GO unless a strategy with 20+ scored bets has an always-valid
  "beats the tax" verdict; also bets still needed to confirm the best positive edge. 11 Nov:
  NO-GO, best pick:AGREE -10.5% (41). 11 Nov brainstorm (impact/confidence/effort): fade
  spread legs on tickets, since handicaps are coin flips at 1.9 (3/2/2, check ticket
  leg-type win rate first); ticket of totals only (2/1/2); Brier-weighted Kelly-style
  stake display (1/2/2); lineup-news timing for NBA via injury report at 17:00 ET (3/2/4);
  closing-line model of Pinnacle drift from odds archive (3/2/4); prediction-market
  Kalshi sports price as a third fair price (2/1/3, re-checked, low); sequential
  betting-bank ruin simulation for the owner (2/3/2); drop AVOID/RISKY rules (waits for audit).
- [BUILT 10 Nov evening] Standing audits `audit.py` -> `data/audit.md` and one email line
  (experiments/measurement, 3/4/1). (a) AI value audit: Brier of the sharp power chance
  shifted toward the AI chance at weights 0-1 on settled picks, with a paired standard error
  and the correlation of the AI's disagreement with outcomes. 10 Nov reading, 392 picks:
  Brier 0.23024 at w=0, 0.23052 at the live w=0.2 (gain -2.9 +- 4.0 in 1e-4), correlation
  -0.02 +- 0.05; won minus sharp chance AGREE -3.9 points (96), RISKY +4.2 (200), AVOID +1.4
  (96). So the AI neither helps nor measurably hurts, and the rule "no AVOID, at most one
  RISKY" has no support; the no-AI twins (tax_market, market) settle it on tickets. If the
  gain stays under zero at ~800 picks, recommend ai_weight 0 and dropping the verdict rules
  (frees Gemini search quota). (b) Bookmaker lead-lag (Hasbrouck information share, above):
  first-seen h2h chance of each book vs the closing power chance, 38-44 match sides from the
  odds archive: RMSE Pinnacle 0.0455, mean of all books 0.0433 (paired gain of the mean
  -0.0001 +- 0.0014), best single books (betonlineag, betfair_ex_eu, coolbet 0.038-0.040) are
  within noise of the rest; no book beats Pinnacle reliably. Status: measuring; rerun daily
  as the archive grows (~150 sides for a real test).
- 10 Nov evening brainstorm (impact/confidence/effort): ensemble fair price as mean of all
  books (2/2/1, no gain yet, see audit); lay-price (h2h_lay) exchange spread as a
  confidence flag (2/2/3); drop the AI verdict rules (3/2/1, waits for the audit); weekly
  auto "go/no-go for real money" paragraph computed from the scoreboard (3/3/2); prompt
  contrarian pass (1/2/1, AI has no signal); bookmaker-specific favourite-longshot table
  from the archive (2/2/2); NBA/NCAAB totals model from pace (1/1/5); matched-betting
  sign-up bonuses (unconventional, the only reliably positive retail bet, 4/1/1 but
  depends on Megawin's offers and the owner's decision: noted only).

- Late ticket shadows "late_ticket" and "late_ticket_best" (timing/selection, bold, 4/3/2,
  built 9 Nov evening; merges the "late ticket shadow" and "late sweep ticket" ideas). The
  backtest says the tax-aware ticket rule loses 2-6 points less per ticket at closing
  prices than at morning prices, and the 2026 sources agree that late prices are the more
  accurate ones (Edge Lab line-shopping write-up: opening-line bettors about 0.5% EV worse;
  Burgi, Deng and Whelan 2026 on Kalshi: prices grow more accurate towards the close). Every
  closing pass and sweep already fetches whole leagues minutes before kick-off, so the same
  rule (power chances, 2.50-3.50, no AI) now runs there for free on matches starting within
  90 minutes, when at least 3 such matches are priced; the first valid ticket of the local
  day is logged (average price, twin of "tax_market") and at the best capped price (twin of
  "tax_best"). Scored at its own near-close chances like the other late_ shadows. Measure:
  late_ticket vs tax_market and late_ticket_best vs tax_best on the same days (xROI and
  realised); if the gap holds at ~30 days, build the "late ticket email" (tell the owner to
  place the ticket near kick-off). No extra Odds API or Gemini use.

- Row-by-row data merge driver and retried save (infrastructure, 5/5/2, built 9 Nov
  morning). Found: on 9 Nov the daily job made ticket 32 and sent its email, then
  `git pull --rebase` stopped on a conflict in data/actions_usage.json (the closing
  watcher had pushed a minute earlier), so nothing was saved; a second run at 07:36 picked
  ticket 32 again (2.90 then 2.93, two emails), spent ~30 more Odds API credits and the rest
  of key 1's search quota. The pacer then read 78 credits as the day's core use and cut all
  closing captures and the sweep to 0. Now `merge_data.py` is registered as a git merge
  driver for data/*.csv, data/*.json, data/scoreboard.md and the odds archive in both
  workflows: CSV rows matched by identity columns (changed rows from the replayed side,
  new rows from both, none dropped or duplicated), JSON merged per key, reports from the
  replayed side; the daily save retries 5 times and aborts a stuck rebase; the watcher's
  pulls abort a failed rebase instead of leaving the checkout stuck. Verified with a real
  two-clone rebase in tests/test_merge.py (in a rebase %B is the replayed commit). A shared
  concurrency group was rejected: GitHub keeps one pending run per group, so a watcher link
  would cancel a waiting daily run. Measuring: daily save failures (target 0), no day with
  two ticket emails.
- Re-run-aware credit pacer (infrastructure, 4/4/1, built 9 Nov morning): a second daily
  measurement on the same day stores what the re-run spent as `rerun_spent`, left out of
  the core estimate; config `odds_core_skip_days` leaves out known one-off days (9 Nov,
  whose first measurement was lost); `allowance` recomputes the core from the history, so
  extras return today (17 closing + 5 sweep instead of 0 + 0).
- Kick-off sweep fix (bug, built 9 Nov): `write_sweep_plan` unpacked two values from
  `closing_todo`, which returns three, so the plan failed on 8 and 9 Nov whenever a pick
  was pending ("Sweep plan failed: too many values to unpack") and late_sweep never ran.
  The 7 Nov test only covered `plan_sweep`; tests/test_sweep.py now runs the writer with a
  pending pick. Measuring as before (bets per day, xROI vs late_power).
- Honest ticket explanation (email, 2/5/1, built 9 Nov): when the rules replace the AI's
  combination, the email says so, gives both expected returns after tax and labels the
  AI's reasoning as its own suggestion (9 Nov explained a 2.60 ticket with Dallas while
  the real one was 2.93 without it).

- Odds API credit pacer and scores-call filter (infrastructure, 5/4/2, built 7 Nov
  evening). Found: key 1's balance in last_run.json fell 252 -> 194 -> 109 on 5-7 Nov (58
  and 85 credits a day) before the kick-off sweep's 6 a day began; four keys give 2,000 a
  month, 66 a day, so at ~85-90 a day the last key would run dry around 25 Nov and the bot
  would have no odds or feed scores until the reset (like the 6 Nov GitHub minutes stop).
  The Odds API docs say /sports "does not count against the usage quota" and still return
  x-requests-remaining, so the daily run now probes every key for free (`odds_budget.py`,
  `data/odds_credits.json`: balances, 14-day history, core use per day = drop between
  mornings minus what closing + sweep spent, median of 7), and the optional extras get
  D = (pool - 40 - (days left - 1) x core) / days left a day, shared 20:6 between closing
  captures and the sweep (full caps when D >= 26, or when no measurement under 36 h
  exists). Scores calls (2 credits each) now skip leagues whose pending bets have not
  started or are older than the feed's 3-day window (those go to the Gemini fallback).
  The email shows credits on all keys and the date they would run out at full use.
  Measuring: real burn per day from the history, core estimate, days the extras are cut,
  and that no key hits 0 before 1 Dec. Check on 1 Dec that all keys reset on the 1st
  (otherwise set `odds_cycle_day`).

- Kick-off sweep, shadow "late_sweep" (timing/experiments, 4/3/2, built 7 Nov morning). The
  only rule near break-even after tax is the late tax-proof single at the best price
  (backtest at closing prices: 802 bets, +0.2% realised, +1.5% expected; odds 1.05-1.30
  +5.1% +- 2.2), but live "late_power" logged 2 bets in 3 days: the watcher only fetches
  leagues that already hold a logged pick (~12 matches a day). Now the daily run plans up
  to 6 kick-off slots in other leagues (per league, matches within 60 minutes of the
  earliest; busiest slots first, one per league, at least 2 matches, skipped when the
  watcher already fetches that league nearby) in `data/sweep_plan.json`, and the watcher
  fetches each slot's match-winner prices 15 minutes before its first start (1 credit) and
  logs the late_power rule there as "late_sweep". The chain stays alive for planned slots.
  Separate credit count in `closing_budget.json` ("sweep"), skipped when the last Odds API
  key has under 60 credits. At the backtest's 1.9% hit rate, ~30 swept matches a day
  should add about 0.5 bets a day (3-5x late_power). Measuring: bets per day, closing xROI
  and realised return vs late_power (same rule, so they should agree), extra score credits.
  Config `late_sweep_credits_per_day` 0 switches it off.

- GitHub Actions minutes guard (infrastructure, 5/5/2, built 6 Nov evening). Found that
  GitHub stopped every job from 15:57 UTC on 6 Nov ("recent account payments have failed
  or your spending limit needs to be increased"): the private repository's ~2,000 free
  minutes (USD 12 a cycle) were used by 6 Nov, 1,994 of 2,243 by the closing watcher
  (1,199 on 5 Nov alone), and the 7 Nov daily ticket cannot run. The 4 Nov check that
  billing was 0 ms read the per-run "billable" field, which does not measure this. Late
  daily backup crons (14:19-15:24 UTC) each restarted the watcher too. Now
  `actions_budget.py` counts this cycle's minutes from the runs list
  (`data/actions_usage.json`), keeps 45 minutes a day for the ticket run, and gives the
  watcher only an even share of the rest (private: about 9 minutes a day in a fresh month,
  so no 36-minute links; public: no limit); the daily job starts the watcher only after a
  run that made the ticket; closing backup crons hourly; the email shows minutes used and
  warns at 75%. Ticket legs are looked up by the score fallback up to 40 days late, so an
  outage does not void them. Measuring: minutes per day, that the cycle never runs out,
  share of picks still captured near kick-off in private mode. Recommended to the owner:
  make the repository public (standard runners free), or the watcher must stay thin.

- Tax-aware ticket objective, live rule (selection/modelling, bold, 5/4/2, built 6 Nov
  morning). The real ticket no longer maximises the chance of winning; it maximises the
  expected return after the 15% tax, chance x (1 + 0.85 x (total odds - 1)) - 1, using
  power-method chances with the same 20% AI shift and the same verdict rules (no AVOID, at
  most one RISKY). Backtest 2019-2026, 1,534 days: expected -12.3% vs -14.5% (power
  measure) at closing prices and -13.3% vs -15.3% at opening prices; realised -10.0% vs
  -14.2% (close) and -12.9% vs -19.7% (open); it takes slightly higher total odds (2.72 vs
  2.54) and legs priced nearer fair. Supported by Whelan's "Parlay Puzzle" (expected
  return (1-m)^N, at most two legs at 1/3-1/2 chance). Side by side: "likely_ticket" (the
  old rule, same verdicts), "tax_market" (no AI, twin of "market"), "tax_best" (the new
  rule at the best listed prices: backtest -3.0% expected at close, -8.2% realised; vs
  -10.3% for the old rule at the best price). Fallback without AI uses the same objective.
  `ticket_objective` "most_likely" restores the old rule. Measuring: paired closing-price
  xROI actual vs likely_ticket in the scoreboard (expect +2 points; ~25 days for se 1).

- Closing-price scoreboard with an always-valid sequential test (experiments, bold,
  unconventional from online A/B testing and clinical trials, 5/4/2, built 5 Nov evening).
  `scoreboard.py` scores every shadow bet, and every logged pick by verdict, the moment
  its closing price is captured: expected return after the 15% tax if the margin-free
  closing chance (power method where recorded) is true. Per strategy: mean, se, P(beats
  the tax), mSPRT always-valid p (Johari, Pekelis, Walsh 2015; normal mixture tau 0.05,
  burn-in 10 bets: 2.5% false alarms in null simulations at alpha 5%, 17% without the
  burn-in), verdict after 20 bets, and a same-day paired difference against the real
  ticket. Written to `data/scoreboard.md` each daily run and shown in the email. Legs of
  the market, power, edge_first, single, ai_own and actual_best tickets are now captured
  near kick-off too (3 of 8 market legs and 2 of 5 power legs were not in the pick log),
  and captures record `close_power`. Fixed: late_power logged the proportional chance as
  its fair chance; it now logs the power chance it used. First reading (5 Nov, few
  captures): value singles CLV +6.6% before tax but -3.1% ± 2.2 after tax (6 bets);
  picks at average prices -11.5% to -12.5% after tax whatever the verdict. Measuring:
  first verdicts (~2-3 weeks), whether xROI tracks realised returns live; this is the
  input the Thompson-sampling chooser needs.

- Second results source with two-answer agreement (data/measurement, bold, 5/4/2, built
  5 Nov morning). The Odds API scores feed left the ATP Paris Masters (2 and 4 Nov) and the
  Copa del Rey (3 Nov) unsettled: 10 picks and 14 shadow legs, and 2 of the 3 legs of
  ticket 27, were still pending on 5 Nov. After 3 days such legs count as void, so ticket
  27 would have been booked as a win at 1.73 whatever the tennis did (survivorship bias in
  our own ledger). Now, before settling, every bet that started 6+ hours ago without a
  feed score is checked with Google-Search Gemini; two separate calls (second with the
  list reversed) must give the same final score, and the score must be plausible for the
  sport (tennis: sets 2-0/2-1/3-x), or it stays pending. Borrowed from blockchain oracles
  (UMA, Chainlink), which only accept a reported result when independent reporters agree.
  Football is the score after regular time, tennis is h2h only. Audit trail in
  `data/fallback_scores.csv`. Cost: 0-2 search calls a day. Measuring: share of overdue
  events settled (target 90%+), disagreements between the two answers, and any case
  where the feed later shows a different score (should be 0).

- Self-continuing closing watcher (timing/infrastructure, bold, 5/4/2, built 4 Nov evening).
  GitHub ran only 15 of about 160 planned closing runs from 31 Oct to 4 Nov, and on 4 Nov
  the 06:17-09:53 UTC daily crons ran at 14:52-17:36 (community threads #210625 and
  #210925 report the same: 4+ hour delays, missing slots, no staff answer). The GitHub docs
  say workflow_dispatch made with the job's own token always creates a run, so each
  closing run that still has bets to capture now starts its successor before ending (runs
  of up to `closing_run_minutes` = 36), and the daily run starts the chain after logging
  picks. Inside the chain every bet is captured 15-60 minutes before its start, with no
  3-hour fallback capture (saves credits). Stops when nothing is left, the next capture is
  over 14 hours away, the 20 closing credits are used, or after 60 links. Actions usage
  API shows billable 0 ms for these runs (IMPROVING.md: run time is free). Measuring: share
  of picks and value singles with a capture within 60 minutes (was about 30%, target 90%+),
  late_power bets per day (needs near-kick-off feeds, so it was nearly blind), credits per
  day, chain breaks. This replaces the "self-chaining closing job" and "external scheduler"
  ideas; the external scheduler stays a fallback if the chain breaks.

- Late tax-proof power singles, shadow "late_power", and Gemini model rotation (both built
  4 Nov morning):
  - "late_power" (timing, 4/3/1): the closing job, minutes before kick-off, logs every
    single whose best (outlier-capped) price pays after the 15% tax with the power-method
    Pinnacle chance, odds 1.05-4.00, no double chance, one per match. Backtest: the same
    rule found 802 bets at closing prices (+0.2% ± 2.5 realised, +1.5% expected) but only
    168 at opening prices (-3.4% ± 4.9); at closing prices odds 1.05-1.30 gave 238 bets,
    +5.1% ± 2.2 (expected +1.1%). The morning "power_value" shadow is its opening-time
    twin, so the pair measures the timing effect live. Measuring: bets per day, ROI after
    ~150 bets, and whether it beats power_value.
  - Gemini rotation: on 3 and 4 Nov the decision call failed 29 and 33 times (503 "high
    demand", timeouts) because every key of a busy model was tried 4 times. Now at most
    2 attempts per key and 3 busy failures per model per round, then the next model; two
    rounds (three for search, which has one model); a "per day" 429 drops that key at once.
    Measuring: failed calls per run in `last_run.json` (target under 8).

- Power-method de-margining, shadows "power_value" and "power_ticket" (3 Nov evening,
  modelling, 4/4/2). Every candidate now also carries a power-method chance (`power_prob`,
  `sharp_power`). Evidence: on 80,832 Pinnacle closing 1X2 prices (2012-2026) a logistic
  refit of the power chance has slope 1.013 (calibrated) vs 1.047 for proportional (which
  understates favourites); Goto et al. 2026 (arXiv 2604.17194, 90,014 matches) find power
  best or near best and proportional worst for all five books. Backtest 2019-2026: the live
  ticket rule with power chances realised -11.8% vs -14.2% at closing prices and -17.7% vs
  -19.7% at opening prices (paired difference +2.5 ± 2.1 and +2.0 ± 2.1 points; same ticket
  on 69% of days). Tax-proof singles at the best price with the power chance (from odds 1.05,
  where the tax costs least): 802 bets, +0.2% ± 2.5 realised after tax, hit 70.6% vs 70.9%
  expected (proportional rule: 248 bets, -2.7% ± 6.0); at opening prices 168 bets, -3.4% ±
  4.9. Replay of the 3 Nov odds archive: 0 bets (mostly even NCAAB lines). Measuring: count
  per day, ROI and CLV of power_value; power_ticket vs actual/market on the same days. If
  power_ticket keeps up with the market shadow for ~3 weeks, make power the ticket's chance.

- Historical backtest on football-data.co.uk (3 Nov morning, bold, experiments, 5/4/3).
  `backtest.py` replays the bot's rules (same build_ticket, same config, 15% tax) on 41,971
  matches in 17 European leagues, 2019-20 to 2025-26, average price vs Pinnacle fair chance.
  Report in `data/backtest/report.md` (closing prices) and `report_open.md`; monthly workflow
  refreshes it. Results (closing, Pinnacle-expected ROI after tax, which has far less noise
  than the realised one): live rule -16.4% (realised -14.2% over 1,534 days); at most 2 legs
  -16.1%; no double chance -15.7%; edge_first -14.4%; same ticket at the best price -10.3%;
  one single a day -8.2%; one single at the best price -4.6%; tax-proof value singles +2.0%
  expected but -2.7% realised (248 bets, se 6%). Nothing reachable beats the tax reliably.
  Without the 10% outlier cap on the best price, value rules look like +16% after tax:
  that is stale prices, not edge. Use the backtest before building any new selection idea.
- Price shopping shadow "actual_best" (3 Nov, selection, 4/4/1): the real ticket's legs at the
  best listed price. Measuring: average total-odds gain per day; backtest says about +6
  points of return (0.19 more total odds per ticket).
- One single a day, shadow "single" (3 Nov, bet types, 4/4/1): the allowed pick with the best
  chance x odds. The tax grows with total odds (about 15% x (1 - chance) of the stake at fair
  prices: 9.6% for a 36% ticket, 3.8% for a 75% single). Measuring: return vs "actual".
  If it keeps losing about half as much, recommend singles to the owner (his decision).
- Tax-proof value singles, shadow "taxed_value" (3 Nov, modelling, 3/2/1): best capped price
  with positive expected profit after the 15% tax (needs +4% value at 1.40, +10% at 2.70).
  Replaces the idea that 2% value is enough: after tax, the 2% value singles were -6.9% in
  the backtest. Measuring: count per day, ROI, CLV.

- Reliable closing capture + late value + CLV for value shadows (2 Nov evening, 5/4/2).
  Found that GitHub ran only 8 of ~70 planned closing jobs from 31 Oct to 2 Nov, so 11 of 116
  picks had a closing price and none of 2 Nov's. Each run now captures every bet starting in
  the next 3 hours as a fallback and again within 60 minutes of the start (waiting up to 15
  min when a start is close); value and Kaunitz singles are captured too (`source` column in
  `closing.csv`). The same fetch (all league matches in the window, same credit cost) logs
  shadow "late_value" singles at the best price vs the near-kick-off Pinnacle price.
  Measuring: share of picks with a near capture (target 80%+), CLV of value singles vs
  picks, late_value bets per day and their ROI, closing credits per day (cap 20).

- Wide value scan + Kaunitz rule + odds archive (2 Nov morning, bold, 5/3/2). Value shadows
  now search every priced match in the shortlisted leagues at odds up to 4.00 (the ticket list
  stops at 2.00; Kaunitz's bets averaged 2.30). New "kaunitz_single" shadow uses the paper's
  exact rule (best price > 1/(1/average − 0.05), no sharp book needed, outliers up to 25%
  allowed). Every fetched price is archived in `data/odds/<date>.json.gz` so later reviews can
  replay any rule offline. Measuring: value singles per day (was 0 on 2 Nov), Kaunitz singles
  per day, their ROI after ~150 bets, which bookmakers carry them.

- Shadow tickets, `data/shadow.csv` (1 Nov evening). Every day the real ticket, a market-only
  ticket, the AI's own ticket and an "edge first" ticket (best chance x odds within the AI's
  verdicts) are logged and settled side by side, plus the two value strategies below.
  Measuring: profit after tax and win rate against expected, per strategy, on the same days.
  Scores 4/5/3.
- Value betting at the best bookmaker price (Kaunitz, Zhong and Kreiner 2017) (1 Nov evening).
  Each bet now records the best non-exchange price in the feed and its bookmaker
  (`best_odds`, `best_book`, `best_edge` in `picks.csv`). Shadow "value singles" (up to 10 a
  day, sharp price needed, at least +2% value, one per match) and a "value ticket" (2.50 to
  3.50 at best prices, highest expected return). Measuring: is there any positive value in
  the feed at all; ROI and CLV of value singles after about 150 bets; which bookmakers carry
  it (the owner bets at Megawin, which is not in the feed, so a hit means opening an account
  where the value is). Scores 5/3/3.
- Sharp bookmaker (Pinnacle, Betfair, Matchbook) as the fair chance, with an edge figure per
  bet (31 Oct). Measuring: do positive-edge picks win more than negative-edge ones? (1 Nov:
  every one of 35 judged bets was below fair at the average price, mean −5.8%, best −0.4%.)
- Closing line value capture, `closing.yml` (31 Oct). Measuring: average move on AGREE vs
  AVOID picks once about 40 captures exist. (1 Nov: 7 captures, mean price vs close −4.5%,
  4 of 7 moved our way.)
- Code chooses the most likely allowed ticket, AI chance blended at 20% (1 Nov). Measuring:
  how often code overrides the AI; ticket hit rate against win_prob. The "ai_own" shadow now
  settles the AI's own choice next to it.

## New (added 2 Dec evening review)
- Ticket-level calibration table (measurement, done): win rate tracks product of leg chances; abstention below a floor adds no lift because tickets cluster at 30-38%. Status: measured, nothing to build.

## New (added 2 Dec morning review; impact/confidence/effort)
- BUILT: outage fallback (above; 4/5/1). Failure-mode audit as a standing check: any day whose ticket has a win chance under 33% or a non-moneyline leg is flagged (measurement, 2/3/1) - not built.
- Search-less research with a plain model when search quota is gone (AI workflow, 1/1/2): NOT BUILT; without search the notes say "NO CURRENT DATA" and the AI shift adds nothing anyway.
- Pre-flight model probe: one cheap 1-token call per key each morning, logged to data/ so a dead model is seen before the run (workflow, 2/3/2) - new.
- Unconventional, from forecasting tournaments: extremize-free aggregation, i.e. average Pinnacle power chance with the lead-book chance (modelling, 2/1/2) - dropped: lead_ticket slope -0.11 +- 0.47.
- Unconventional, from trading ("stop-loss on process"): skip the ticket when the only allowed one has chance under 30% (2/2/1) - needs owner's agreement, same as abstention.
- Two-leg floor ticket as the real ticket (bet types, 3/2/1): floor_ticket win chance 60% (4 scored) vs 36% real; needs the owner to lower the 2.50 minimum - recommended in CHANGES before, still open.
- Sources looked at 2 Dec (titles only, search returned no details): Scottguts/mlb-sharp, ercbk Domain-Knowledge-Notebook sports-betting, jiming-chen devigger, OddsShopper parlay strategy. Nothing new that raises hit rate.

## New (added 1 Dec evening review; impact/confidence/effort)
- [DROPPED 1 Dec] Busy-day congestion penalty for favourites (from Ypder12's same-day parlay finding; 3/1/2): settled h2h favourites (sharp chance 55%+) on days with 10 or fewer
  events won 116 of 154 (75.3%) v 69.9% expected; days with 11-20 events 6 of 9 (too few). No sign of a busy-day penalty; too few busy days to test further.
- Quiet-day favourites only (3/2/3, waits for history mirror, which this session cannot reach). Price-move-shrunk chance for leg choice (3/2/3, waits for closing data volume).
- Sport-calibration of favourites: football favourites 74.4% v 67.3% expected (78), basketball 72.1% v 71.1% (68), handball 8/8: nothing exploitable, noise at these sizes (2/1/1).
- Conformal-style abstention: skip a day when the best ticket's joint chance is below a threshold (unconventional, from selective prediction; 2/2/2): raises the win rate only by
  not betting, so it needs the owner's agreement; log as a shadow "abstain" when a day-level win-chance floor is chosen (new).
- Hedged double-chance legs for football favourites (3/2/3): the 24 Nov DNB drop and the double chance -9.9% table suggest the margin cancels the gain; not retried without new evidence.
- Ensembling 2 Gemini runs at temperature 0.7 (self-consistency; 2/2/3): Gemini quota (20 search requests a day per key) makes it costly; the AI shift already adds nothing (Brier -3.4 +- 1.8 x0.0001).
- Sources looked at: sports-betting toolbox (georgedouzas, https://georgedouzas.github.io/sports-betting), "ML for sports betting: accuracy or calibration?" (Machine Learning with Applications 2024,
  calibration-based selection beat accuracy-based selection), sabiscore and BetEdge repos (only titles read). Nothing there is a rule that raises hit rate out of sample beyond what we run.

## New

- [BUILT 13 Nov, audit] Calibration by chance band (modelling, 2/2/1): slope 1.31, 75%+ favourites +8.4
  points over price (41 picks, +1.8% after tax, se 6.7). Supports the moneyline-favourite shadows; if
  the slope holds at ~100 picks, extremise the power chances for favourites in the taxed objective.
  Also brainstormed, not built: logit-recalibration shadow (3/2/2), Elo second opinion (3/2/3),
  NBA rest flag (2/2/3), exchange lay price (2/2/3), Gemini ensemble disagreement as skip signal
  (2/2/3), handball favourites singles (2/1/2), no-bet floor (owner's call).

- [BUILT 11 Nov evening, shadow] Moneyline-only ticket (ticket selection, 3/3/1): by market on
  426 settled picks, h2h favourites won 73.2% vs 67.3% market (71, about -0.6% after tax at
  average prices), double chance +3.2 points (68, -9.9%), spreads +0.8 (116, -10.7%), totals
  +0.3 (176, -12.0%). Handicap/total legs are coin flips at ~1.88 and pay the margin plus
  tax; on tickets the 4 spread legs won 1 and the h2h legs 8 of 15. Shadows "h2h_ticket" and
  "h2h_ticket_best" use the tax rule on h2h legs only. Judge against tax_market on the same days.
- 11 Nov evening brainstorm (impact/confidence/effort): moneyline-only ticket (built, above);
  no-bet floor (3/2/2, owner's call); fractional-Kelly shadow staking (2/2/2, stake is the
  owner's); Elo second opinion (3/2/3); lay-price spread from betfair_ex_eu (2/2/3); ensemble
  of two Gemini decisions (2/2/3); NBA rest-day feature (2/2/3); handball/volleyball favourites
  singles (2/1/2).

- 10 Nov brainstorm (scored impact/confidence/effort, not built unless noted): break-even
  limit prices in the email (3/3/1, built); no-bet day rule as forecasting-tournament
  abstention, skip the ticket when its taxed EV is below a floor (3/2/2: every ticket is
  negative after tax, so it would skip every day; needs the owner's call); rest-day /
  schedule-congestion feature for NBA from the odds feed's commence times (2/2/3);
  ClubElo as a second opinion for football legs (3/2/3, Elo is already inside Pinnacle's
  price); ensemble of two Gemini decisions with disagreement as a skip signal (2/2/3, AI
  verdicts show no signal: AGREE +0.3, RISKY +2.2, AVOID +1.4 points); same-game
  correlation (negative: bookmakers ban it); CLV-weighted bookmaker trust (see information
  share below); tennis-only favourites singles (2/2/2, only 5 settled).

- [BUILT 10 Nov, live] Break-even price per leg in the email (bet types/real money, unconventional, from limit
  orders in trading, 3/3/1): print for each ticket leg the lowest price at which the
  ticket still has the expected return the bot computed, so the owner can check Megawin's
  own price before betting and skip a leg it prices worse ("limit price"). Useful the day
  real money is considered; cheap, no credits.
- Bookmaker information share (modelling, unconventional, from Hasbrouck's price-discovery
  "information share" in market microstructure, 3/2/3): from data/odds/ snapshots and
  closing.csv, measure which books' morning prices sit nearest the later close (Oikonomidis
  2013: "book-balancers" lead, "position-takers" lag); weight leaders more when predicting
  the close. The 6 Nov backtest found Pinnacle alone the best opening reference, so this
  needs a book that beats Pinnacle on our captures first; ~2 weeks of archives needed.
- Late favourite ticket (selection, 2/2/1): the late ticket with min_leg_odds 1.05 and 3-4
  legs; live picks at 1.15-1.30 won 82% vs 75% market (61), the backtest's best band, and
  the Kalshi study (Burgi et al. 2026) finds contracts above 50c earn small positive
  returns (favourite-longshot bias). Waits for the late_ticket's first weeks; max_legs is
  the owner's ticket format.
- Kalshi as a second sharp price (re-checked 9 Nov): Kalshi's own calibration study (Aug
  2026, 2.2 million points) leaves sports out of its quality sample and gives no sportsbook
  comparison; Burgi, Deng and Whelan (GWU 2026-001) find a favourite-longshot bias at every
  horizon and -20% average returns before fees. Still no case over Pinnacle; stays low.

- Idempotent daily ticket (infrastructure, unconventional, from payment-API idempotency
  keys and database write-ahead logs, 4/4/2): save today's ticket (state + picks) with a
  push before the email is sent, so any failure after that resends the same ticket
  instead of picking a new one; a re-run with an existing ticket for today only resends.
  The merge driver removes today's cause; build this if a save ever fails again.
- Ticket-leg adverse selection, update 9 Nov: ticket legs won 9 of 20 vs 12.8 expected
  (z about -1.7), but their price-vs-close is -4.5% (8 near captures) against -6.5% for
  other picks (107): the market does not move against our ticket legs, so the gap looks
  like bad luck so far. Keep measuring; check again at ~40 ticket-leg captures.
- FA Cup giant-killing check (leagues, 2/2/1): 2 of the last 6 lost ticket legs were FA
  Cup ties against non-league sides (Boreham Wood 0:3 Wigan at 1.71, Stafford 3:3 Grimsby
  at 1.36). Both were priced by the market; test on football-data cup history only if
  cups keep showing up on tickets.
- NBA back-to-back tag (new data, 2/2/2): today's research mentions back-to-backs for
  three of the six NBA favourites; record it as a field so its effect vs the closing
  price can be measured, rather than trusted in the AI's verdict.

- Value-of-information credit auction (experiments, unconventional, from Bayesian
  experimental design / VOI, 3/2/3): when the pacer cuts the extras, give the credits to
  the experiment whose scoreboard posterior is closest to the break-even line per credit
  (late_power/late_sweep now) instead of a fixed 20:6 split.
- Leaner morning markets (data/credits, 2/3/1): basketball spreads and totals cost 2 of
  each league's 3 credits but won 50.0% vs 50.1% market (62 spreads) and the taxed
  objective rarely needs near-even legs; dropping them would free ~4-6 credits a day.
- Later daily run (timing, 3/3/1): the backtest says the same ticket rule at closing
  prices loses 2-6 points less than at opening prices; moving the run from 08:00 to about
  11:00 local on weekends (most football starts 13:30-21:00) would price nearer the close.
  Needs the owner's agreement on the email time.
- Pre-mortem prompt (prompts, unconventional, from Klein's pre-mortem, 1/2/1): ask the AI
  to assume the ticket lost and name the likeliest cause per leg. Low: the AI's verdicts
  have shown no signal in 266 settled picks, so more AI text is unlikely to help.
- Prediction markets as a second sharp price (re-checked 7 Nov): the only measured study
  found (Edge Lab, Jun 2026, ~1,800 resolved Polymarket sports markets) gives no Brier or
  Pinnacle comparison, almost all markets were priced 75%+, and coverage is mostly NBA,
  NFL and UFC. Still no evidence it beats Pinnacle; stays low.

- Adverse-selection monitor for ticket legs (measurement, unconventional, from market
  microstructure "winner's curse", 3/3/1): ticket legs won 6 of 15 vs 9.5 expected (z about
  -1.9) while all picks won 2.1 points above the market; the taxed objective picks legs
  whose average price is nearest fair, which could be where soft books know something.
  Compare ticket legs' closing move with other picks' once ~40 ticket legs are captured.
- Bet-time advice per leg (timing, unconventional, from execution algorithms /
  implementation shortfall, 3/2/2): from captured drift of our legs by sport and market,
  tell the owner in the email which legs to bet now and which to bet near kick-off. Needs
  ~100 ticket-leg captures (the watcher now gets them).
- Random sweep slot (experiments, unconventional, from survey sampling / mark-recapture,
  2/3/1): make one of the sweep slots a random league instead of the busiest, so the share
  of matches with a tax-proof price can be estimated without bias across the whole feed.
- NFL and NHL in the ticket pool (leagues, 3/2/1): big US markets have low margins at EU
  books and Pinnacle prices; more near-fair legs widen the taxed objective's choice on thin
  weekdays (6 Nov: 27 priced events). Costs 2-3 credits a league in the morning.
- LLM exact-score harness on a Dixon-Coles base (modelling, 1/2/4): arXiv 2608.05030 (Aug
  2026, 150 EPL matches) raised exact-score top-1 from 10.0% to 14.7% but compared with no
  market price, and its 1X2 log loss (0.988) is no better than bookmaker level. Not worth
  building for a market-anchored bot.

- DONE 6 Nov 22:15 UTC by the owner: make the repository public (infrastructure, 5/5/1): standard GitHub
  runners are free in public repositories, which ends the minutes limit at once and lets
  the full closing watcher run. Secrets stay hidden; picks, research and the paper record
  become readable. Recommended in CHANGES.md on 6 Nov evening.
- External timer for closing captures (timing, 4/4/2): cron-job.org (free) calling
  workflow_dispatch with a fine-grained token at the exact capture times, one-pass runs of
  ~1 minute each, instead of a runner napping between bets. Cuts a private-mode day of
  captures to ~10-15 minutes. Needs the owner to create the token and the cron-job.org jobs.
- Cloudflare Worker as the closing watcher (infrastructure, unconventional, from
  serverless edge computing, 4/3/4): free cron triggers and 100k requests a day; the Worker
  fetches the Odds API at capture times and commits closing rows through the GitHub
  contents API, so GitHub Actions only runs the daily ticket. Bigger build, owner setup.
- Capture triage (timing, unconventional, from hospital triage, 3/3/2): with few minutes,
  capture only bets that move a decision (ticket legs, tax-proof and value singles) and
  group starts within 30 minutes into one pass; skip AVOID picks' captures.
- Hedged Gemini requests (AI workflow, unconventional, from Dean and Barroso "The Tail at
  Scale", 3/3/2): on 6 Nov 24 research calls failed with 503s; send the same research call
  to the second key after ~20 seconds and take the first answer, within the 20-a-day
  search quota per key (costs quota on days both answer).
- Batched research (AI workflow, 3/3/2): two or three matches per search call so the 12
  shortlisted matches fit in about 6 search calls and survive 503 storms.
- Outage-aware voiding (measurement, 2/4/1): count how many picks and shadow bets were
  voided only because no run happened, and report them apart from real voids.

- Tax break-even shortlist (selection, 2/3/1): give the AI only picks whose average price
  is within ~5% of the sharp fair price, since the taxed objective rarely uses the rest;
  frees research quota for matches that can matter.
- Two-account recommendation with numbers (bet types, 4/4/1): tax_best is the first
  strategy near break-even in the backtest (-3% expected at close). If its live closing
  xROI holds over ~3 weeks, recommend the owner opens one or two accounts at the books
  that most often carry the best price (from the best_book column).
- NHL and other heavy-favourite pools (leagues, 2/2/1): more legs priced near fair widen
  the taxed optimizer's choice; check The Odds API Pinnacle coverage first.

- Tax break-even curve in the email (selection/bet types, 3/4/1): value singles beat the
  close by +6.6% before tax but lose about 3% after it, because at odds O the tax costs
  about 15% x (O - 1) x chance. Show the owner the CLV needed at each odds band
  (about +7% at 2.0, +3% at 1.3) and restrict value shadows to bets above it.
- Thompson-sampling chooser (selection, unconventional, raised to 3/3/2): the scoreboard's
  "chance it beats the tax" is the posterior weight a bandit needs; once 3+ strategies
  have 20+ scored bets, a shadow "bandit" ticket can follow the best posterior.
- Totals drift test in European cups (timing, 2/2/2): on 5 Nov all three Over 3.5 value
  singles in UEFA games closed 6-14% shorter, and logged Overs drifted +1.1 ± 0.7 points
  (9 captures). Domestic leagues show no such drift (see Dropped); re-test on cup games
  once the archive has ~100 captured totals.
- Closing-price weighting of the AI (modelling, 2/3/2): replace the fixed ai_weight 0.2
  by how much the AI's verdict groups out-close each other in the scoreboard (AGREE vs
  AVOID xROI difference), which needs a fraction of the bets the Brier comparison does.

- ESPN scoreboard as a third results source (data, 3/2/2): free JSON
  (site.api.espn.com/apis/site/v2/sports/{sport}/{league}/scoreboard?dates=YYYYMMDD,
  sportsapis.dev, Nov 2026); blocked from the review sandbox and the tennis layout is
  unverified, so add it once fallback_scores.csv shows how often Gemini cannot answer.
- Void-bias audit (measurement, unconventional, from survivorship bias in fund returns,
  3/4/1): count how many settled tickets and shadows had a void leg and recompute their
  result without it; report the gap in the review so voids never flatter the record.
- Tennis retirement rule (bet types, 2/3/1): bookmakers differ (void vs. result stands
  after one set). The fallback leaves retirements pending, so they void; check Megawin's
  rule and settle accordingly.
- Thompson-sampling strategy chooser (selection, unconventional, from multi-armed bandits,
  3/2/2): once shadows have ~60 settled days each, let the real ticket follow the shadow
  with the best posterior taxed return, with a floor of exploration. Premature now (most
  shadows have 0-2 settled tickets).
- Tennis fatigue signal (new data, 2/2/3): minutes on court in the last 3 days from the
  research step as a feature; Paris Masters picks were 2 of the 3 legs of ticket 27.
- Settlement-aware shortlist (selection, 2/4/1): skip leagues whose scores the feed and
  the fallback both fail to settle; superseded unless the fallback misses often.

- Late ticket email (timing, unconventional, 4/3/3, raised from 3/2/3): the watcher now
  sees every logged bet 15-60 minutes before its start, so it can re-price the morning
  ticket and send a short "bet now" email with the late prices (or swap a leg whose price
  fell). Backtest: the same rule at closing prices loses 2-6 points less. Build once the
  chain has run cleanly for a few days and late_power vs power_value shows the gap live.
- Slow-book move follower (market microstructure, unconventional, 3/2/2): both value
  singles captured on 4 Nov opened at onexbet 1.92 and 1.97 and closed at 1.71 and 1.81
  (CLV +6.3% and +5.8%), i.e. the outlier book's price was the one that moved. If this
  holds over ~30 captures, the value scan is finding real lag, not errors; split CLV by
  book and by minutes since the sharp price last moved.
- Exchange spread as a confidence signal (market microstructure, unconventional, 2/2/2):
  The Odds API's betfair_ex_eu gives back and lay prices; a wide back-lay spread means a
  thin market where the sharp fair chance is less reliable. Down-weight or skip value
  bets there.
- Ice hockey (leagues, 2/2/1): NHL h2h with Pinnacle prices; adds evening-US favourites
  at 1.20-1.50 where the tax costs least, and diversifies away from NCAAB mismatches.
- Actions usage check (reliability, measured 4 Nov evening): WRONG. The per-run usage API
  reported billable 0 ms, but the minutes were counted: the account ran out on 6 Nov. See
  the minutes guard above.

- Fallback score source (data, 3/3/2): Copa del Rey picks of 3 Nov (incl. the ticket's
  Anaitasuna v Alavés leg) and a 2 Nov tennis pick were still unsettled on 4 Nov; The Odds
  API scores feed seems not to cover every league. After 3 days such legs count as void,
  which flatters a lost ticket into a smaller one. ESPN's free scoreboard JSON covers cups,
  NCAAB and tennis, but is blocked from the review sandbox, so it needs a preview to test.
- Verdict coherence check (prompts, 2/3/1): in 4 of 42 complementary pairs (same line,
  both sides) the AI said AGREE to both, e.g. Kansas St -10.5 and South Dakota St +11.5 on
  3 Nov. Downgrade the weaker side to RISKY in code, and tell the prompt.
- Heavy-favourite best-price singles (bet types, 3/3/1): at closing best prices all h2h
  favourites 1.05-1.20 return -0.2% ± 1.5 after tax (average price: -3.9%); the tax-proof
  subset 1.05-1.30 +5.1% ± 2.2. A "favourite at best price" shadow would measure it live;
  late_power covers the tax-proof part first.
- Late ticket email (timing, unconventional, 3/2/3): the backtest says the same rule at
  closing prices loses 2-6 points less than at opening prices. A second, short email an
  hour before the first leg with re-priced legs (or a late ticket) would let the owner bet
  later. Wait for late_power vs power_value to show the timing effect live first.
- Online AI weight (modelling, unconventional, from forecast aggregation, 2/3/2): set
  ai_weight by the running Brier of AI vs market (now 0.2359 vs 0.2330 on 149 picks),
  shrinking to 0 while the AI is worse. Read the market-vs-actual shadow first.

- Shortlist league cap (selection, 2/3/1): on 3 Nov 36 of 41 logged picks were NCAAB
  opening-week mismatches (spreads of 26-30 points) and the ticket took a Copa del Rey tie
  with a fifth-tier side; cap any one league at about half the shortlist so the AI's research
  covers markets it can inform.
- Paired comparison in backtest.py (experiments, 3/4/1): report the per-day paired
  difference and its standard error between any two strategies (done by hand on 3 Nov;
  far tighter than comparing two ROIs).
- Taxed Kelly ranking (modelling, unconventional, from portfolio theory, 2/2/1): rank value
  singles by the Kelly fraction after tax instead of raw value, so short-priced, high-chance
  value comes first; informs a staking recommendation only.

- League margin table (leagues, 3/3/2): the backtest can list the average-price margin per
  league and market; restrict the ticket to the cheapest ones (big leagues are usually
  2-3 points cheaper than second divisions).
- Portfolio staking (unconventional, from quantitative finance, 3/2/2): several small
  uncorrelated singles instead of one ticket give the same expected loss per unit with much
  lower variance, and far less tax. Only as a recommendation; stake rules are the owner's.
- AI forecasting tournament on past matches (unconventional, prompts, 2/1/3): score Gemini on
  backtest matches. Rejected for now: the model may know the results (leakage), so scores
  would be inflated.

- Slow-book value (market microstructure, unconventional, 3/2/2): OddsPapi (Sep 2026)
  measured 1xBet following Pinnacle moves in ~6-12 min but Bet365 in ~47-67 min (follows
  only 59-73% of moves). Value at slow books is more likely real lag than an error; split
  value-single results by bookmaker speed once ~100 exist.
- Sequential testing (experiments, unconventional, from clinical trials, 3/4/2): a SPRT or
  Bayesian A/B on shadow strategies' CLV, so a strategy can be declared better or dropped
  as soon as the evidence is enough, instead of a fixed ~150 bets.
- AI weight 0 shadow (modelling, 2/3/1): Brier on 68 picks is market 0.2278 vs AI 0.2358;
  a "market + 0% AI" ticket is the "market" shadow already, so read that comparison first.

- Second odds region (data, 3/2/2): adding "uk" (Betfred, Coral, Paddy Power, Sky Bet ...)
  to the value scan widens the best-price search; costs 1 credit per league. Try only if the
  archive shows near-misses (best_edge between 0 and 2%) are common.
- Bookmaker dispersion as a signal (modelling, unconventional, from market microstructure,
  2/2/2): high spread between books on one outcome means stale prices or news; test on the
  odds archive whether high-dispersion favourites win more or less than their chance.
- Gemini search quota guard (AI workflow, 3/4/2): on 2 Nov key 1 hit its daily limit of 20
  search calls at the start of the run and keys 3 and 4 cannot use gemini-2.5-flash; plan the
  research calls to fit one key's 20 and skip re-tries that burn quota on 503s.
- Offline backtest harness over `data/odds/` (experiments, 4/4/3): once a week of archives
  exists, a script that replays any rule against settled scores. Partly done on 3 Nov with
  football-data history (`backtest.py`); the archive replay is still useful for basketball,
  tennis and our real bookmaker list.
- Megawin prices (new data, 4/2/3): the owner's real odds are unknown; every figure assumes
  the European average. Find whether Megawin publishes odds in a readable form (site JSON or
  an aggregator such as OddsPortal listing it) and log them, so value and tax maths use real
  prices. Check terms of use first.
- Singles instead of accumulators (bet types, 4/4/2): every extra leg multiplies the margin
  (Whelan on parlays). Backtest 3 Nov supports it (-8% vs -16% after tax); now live as the
  "single" shadow (above). Once the value singles have ~100 settled bets, compare their return
  with the ticket strategies and recommend to the owner if singles win clearly (stake rules
  stay the owner's).
- Steam following / latency (timing, unconventional, from syndicate practice, 4/2/3): when
  the closing job sees the Pinnacle chance move by 3+ points since the morning, soft books
  often lag; log a shadow bet at the lagging soft price at that moment.
- Prediction markets as a second sharp reference (data, unconventional, 3/2/3): Polymarket
  and Kalshi list big football and NBA games with free APIs; average them with Pinnacle where
  both exist, and use them where Pinnacle is missing (soccer and handball totals).
- Poisson / Dixon-Coles totals model from free xG (modelling, 3/2/4): the totals with no sharp
  price average −8.6% edge; a model could give an independent fair chance there.
- Drop double chance (selection, 2/3/1): derived price is cut 3% and averages −10.7% edge;
  check its record in the shadows before dropping. Backtest (3 Nov): double chance legs cost
  8-9% at the bot's derived price vs 4-5% for match winners at the same odds, but removing
  them improves the ticket's expected return only 0.7 points (-15.7% vs -16.4%); realised
  +4.5 points is mostly luck. Low priority.
- Self-consistency: run the decision prompt twice and keep only verdicts both runs agree on
  (prompts, 2/2/2).
- Second-pass critic prompt that argues against each pick before the decision (2/2/2).
- Late news check: re-check lineups and injuries an hour before kick-off and flag picks
  whose situation changed (3/2/4).
- Free team ratings (ClubElo for football, basketball ratings) as an independent chance to
  compare with the market (2/3/3).

## Dropped

- One concurrency group for the daily run and the closing watcher (infrastructure,
  checked 9 Nov): GitHub keeps only one pending run per concurrency group and cancels the
  older pending one, so the next 36-minute watcher link would cancel a waiting daily run.
  The merge driver solves the push race without queuing.

- Soccer Asian handicap or draw-no-bet legs in place of the costly derived double chance
  (bet types, checked 7 Nov): The Odds API's market list says spreads and totals are
  "mainly available for US sports", and draw_no_bet is an additional market for US sports
  and selected books, fetched one event at a time. No affordable feed for it; the bot also
  could not check that Megawin prices them.

- Opening "bookmaker crowd" blend (modelling, unconventional, from forecast aggregation,
  tested 6 Nov on 38,279 football-data matches 2019-2026): a log-linear blend of the
  market-average and Pinnacle opening power chances, weight fitted on 2019-2023, picks
  weight 0.1 on the average; test log loss 0.99001 vs 0.98998 for Pinnacle alone, KL to the
  Pinnacle close 0.00313 vs 0.00314. Value singles chosen with the blend: +2.7% vs +2.5%
  closing xROI before tax, tax-proof ones -0.4% vs -0.3%. Pinnacle opening is already the
  best morning reference.
- Data-quality gate for ticket legs (prompts, tested 6 Nov on 217 settled picks joined to
  the research notes): GOOD +0.9 points won vs market (145), THIN -3.5 (19), NONE 0.0 (7).
  No signal yet; ticket 28's Penn +30.5 leg had THIN data but the sample says nothing.
- Gemini 3.8 flash with search on keys 3 and 4: third-party pricing pages (usagebox, Oct
  2026) and the Google forum say Grounding with Google Search is not available on the
  free tier for Gemini 3 models (paid only, 5,000 prompts a month). Keys 3/4 cannot add
  search quota without paying.

- Morning Over 2.5 drift (timing, unconventional, from momentum in finance, tested 5 Nov
  evening on 38,245 football-data matches 2019-2026, Pinnacle opening vs closing): the
  Over chance drifts -0.14 ± 0.02 points on average (league means -0.55 to +0.21), and
  Over/Under at the opening best price (capped) closes -2.2% / -1.5% before tax. No
  exploitable drift in domestic leagues.

- Arbitrage across bookmakers (unconventional, from arbitrage trading, checked 4 Nov by
  arithmetic): the 15% tax on the winning side's profit turns odds o into 1 + 0.85(o - 1),
  so a two-way 2.10/2.10 "sure bet" pays 1.935 either way and loses 3.3%; a tax-proof arb
  needs about 2.18/2.18 (an 8% gross arb), which the 10% outlier cap all but rules out, and
  it needs several accounts. Not worth a shadow.

- Extremizing / logistic recalibration of Pinnacle chances (unconventional, from forecasting
  tournaments, tested 3 Nov evening): fitted on 2012-2019, tested on 2019-2026; on top of the
  power method the slope is 1.013 and the test log loss does not improve (0.61739 both). The
  power method already removes the favourite-longshot bias; no extra tilt is justified.
- (The old "raise the value-bet odds cap" idea was built on 2 Nov as part of the wide value
  scan.)

## New (added 3 Dec evening review; impact/confidence/effort)
- Plain-model second opinion on the final 3 legs (AI workflow, 1/2/2): not built, AI shows no accuracy gain.
- Dead-rubber / motivation screen for late-season favourites (data, 2/1/2): new, needs history to test.
- Unconventional: prediction-market price (Polymarket/Kalshi) as a third sharp source (2/2/3): new, needs a free price history.
- Unconventional: forecasting-tournament extremising of the sharp chance (1/1/1): dropped, lead-book blend showed no gain.
- Cross-sport leg-correlation check (maths, 1/2/2): dropped, legs sit on different matches.

## Brainstorm 15 Dec 2026 review (impact/confidence/effort)
- BUILT, shadow safe_maximin: safe single ranked on the LOWEST chance any source gives (unconventional: robust optimisation / winner's curse; selection, 2/2/1). Judge: audit pair safe_maximin v safe_cal, win rate at close and results after about 20 differing days; drop if not higher.
- NEW: Kelly-style uncertainty haircut per sport (shrink chance by its calibration standard error) (maths, 2/2/2; own data: 90-95% band won 83% v 92% priced, n=53, but pooled 70%+ moneylines 84.1% v 84.7%, so noise: not built).
- NEW: skip-day rule: stand down when the day's best minimum-source chance is below 85% (timing, 2/2/1; weak_day warning exists, measure it first).
- NEW: double-chance/draw-no-bet football favourites at 1.05+ (bet types, 2/1/2; no soft DNB price in feed).
- NEW: second-opinion team ratings from ESPN BPI/NCAAB ratings for the safe single's basketball pick (data, 2/2/3; unconventional ensemble).
- NEW: forecasting-tournament extremising of the consensus (dropped earlier: power method already does it).
- NEW: ladder/stand-down staking after a loss (bet types, 1/1/1; owner's money rule, not for the bot).
- NEW: Polymarket/Kalshi price as third source inside the maximin (data, 2/1/3; credits tight).
- NEW: NHL/NFL/MMA heavy favourites as extra pool (leagues, 2/2/3; wait for credits on 1 Jan).

## Brainstorm 16 Dec 2026 evening review (impact/confidence/effort)
- BUILT, live, control safe_nospread: average the college basketball chance with the point spread's (data/maths, 3/3/2). Study: 404 v 397 of 437 days; live gain likely much smaller (Pinnacle gap sd 1.1 points). Drop if the 2027-season rows of data/study/ show "only price won" at or above "only spread won". Do not judge by chance at close (closing rows hold no spread).
- DROPPED (tested on 18,924 games): own margin-rating second opinion (unconventional, sports analytics; replaces the ESPN BPI idea, 2/1/3); rest/back-to-back (2/1/2); recent results v price (2/1/2); home/away/neutral tilt (1/1/1: NCAAB and NBA point opposite ways); early-season (1/1/1).
- DROPPED: spread sd scaled by the total (1/1/1); maximin of spread and price (unconventional, robust optimisation; 1/1/1).
- DROPPED: women's college basketball study (3 events in 44 price days).
- BLOCKED: tennis favourite calibration before the Australian Open (2/2/2): the odds history is in third-party repositories the scheduled task cannot read. The owner could add them in a new chat, or supply tennis-data.co.uk files.
- NEW: spread blend for NBA once a season with more ESPN lines exists (2/1/2); NFL spreads v moneyline for the January pool (2/2/2).


## Added 23 Dec 2026 evening review
- Basketball favourites only on deep days (3+ matches at 85%+): replay 44/44, +5.8% after tax, 13 days differ (13 v 12). Status: measuring in fav_replay (stack of two leading filters, overfit risk; impact 3, confidence 2, effort 1). Promote to a live shadow in mid-January if it still leads.

### 2026-12-24: depth-gate threshold check (built, replay only)
Impact 2, confidence 4, effort 1. Depth 2+/3+/5+ at 85% give 97.9%/97.8%/97.4% over 39-48 bets: the gate's lead does not hinge on the cut-off. Status: measuring; live shadow candidate mid-January.

## Brainstorm 24 Dec 2026 evening review (impact/confidence/effort)
- LIVE (built): safe_deep shadow, the safe single only on deep days (3+ matches at calibrated 85%+). Replay 45/46 (97.8%, +3.1%) v 47/50 real. 3/4/1. Out-of-sample results start now instead of mid-January.
- NEW: basketball-only-on-deep-days as a second live shadow once safe_deep has 10+ days (3/2/1; overfit risk).
- NEW: NHL/NFL/MMA heavy favourites after 1 Jan (2/2/2).
- NEW (unconventional, finance): Kelly-style abstention, skip when claimed chance minus 1 se is under the break-even chance (2/2/2). Close to the dropped lower-confidence-bound rule, test only with new days.
- NEW (unconventional, forecasting tournaments): extremising the average of the four sources' chances, as aggregators do (2/2/2).
- NEW (prediction markets): compare the exchange (Betfair/Matchbook) price with the sharp book as a gate (2/2/3).
- NEW: Brier-weighted source blend (2/2/2); Shin de-vig stays dropped.
- NEW: two-day rule, abstain after a lost banker day (1/1/1, probably noise).

## Brainstorm 26 Dec 2026 review (impact/confidence/effort)
- BUILT (replay): split table for the depth gate: halves and skipped days (measurement, 2/4/1). Result: second half 21/21 v 23/26 real; real rule 2 of 5 on skipped days. Status: measuring via live safe_deep.
- Unchanged backlog: late re-check shadow (wait for closing rows), NHL/NFL/MMA after 1 Jan (2/2/2), Brier-weighted blend, Kelly-style abstention, two-day rule.

## Brainstorm 26 Dec 2026 evening review (impact/confidence/effort)
- Late re-check of the safe single from closing moves (3/2/3): rechecked, 70%+ at close 36/39 v 86% at morning on 43; only 74 joined rows. Status: new, waiting for ~100 settled rows.
- Unchanged backlog: NHL/NFL/MMA heavy favourites after 1 Jan (2/2/2), Brier-weighted blend, Kelly-style abstention, two-day rule.

## Brainstorm 28 Dec 2026 review (impact/confidence/effort)
- BUILT (replay): rested favourite, no own match in the 30 h before kick-off (sports analytics: back-to-back fatigue; 2/1/1). Result: only 12 of 568 favourites at 80%+ are "tired" in the archive (8 won), 2 days differ (2 v 1): untestable, because the archive holds only matches the bot priced. Needs a schedule feed (ESPN, blocked here) before it can say anything. Status: dropped for now; revisit with an ESPN schedule pull.
- Late re-check from closing moves (3/2/3): rechecked, still the same 43 usable rows (18 of 18 won when the price shortened 1+ point, 10 of 14 when it drifted 1+). Waiting for ~100 rows; the closing log only holds bets the bot chose, so it grows about 1 row a day.
- Safe_sure (pick-level 85% gate): Houston 87% lost on 27 Dec, so the "12 of 12 at 85%+" is now 12 of 13 since 10 Dec; under 85%: 0 of 4. Still the best-supported abstention; live shadow measuring.
- Unchanged backlog: NHL/NFL/MMA heavy favourites after 1 Jan (2/2/2), Brier-weighted blend, Kelly-style abstention, exchange-v-sharp gate, two-day rule, cross-strategy agreement vote (new, 1/1/1: Houston was picked by nearly every strategy and lost, so agreement is not independent evidence; dropped).

## Brainstorm 30 Dec 2026 evening review (impact/confidence/effort)
- Prediction-market (Polymarket/Kalshi) price as a third sharp source (prediction markets, 2/2/3): web check shows prices track Pinnacle closely, no free joinable history; status blocked, revisit only if a free price API with history appears.
- Unchanged backlog: NHL/NFL/MMA heavy favourites from 1 Jan (2/2/2), late re-check from closing moves (3/2/3, about 43 rows), drawdown filter (wait for 40+ bets), Kelly-style abstention, exchange-v-sharp gate.

## Brainstorm 31 Dec 2026 evening review (impact/confidence/effort)
- Calibration-over-accuracy model selection (literature check, 1/3/1): already how the bot picks its chance (Brier table in fav_replay.md). Status: confirmed, nothing to build.
- Unchanged backlog: NHL/NFL/MMA heavy favourites from 1 Jan (2/2/2, odds credits reset), late re-check from closing moves (3/2/3, about 43 rows), drawdown filter (wait for 40+ bets), Kelly-style abstention, exchange-v-sharp gate, prediction-market third source (blocked).
