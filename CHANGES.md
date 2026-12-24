# Changes to the bot

Newest first. Each new entry is emailed automatically.

## 2026-12-24 (evening): a new side test skips days with only one safe bet

- A new "deep day" side test now runs beside your ticket. It picks the same safest bet, but only on days when at least 3 matches look 85% or better, and it skips the other days.
- Why: on 46 past days this rule won 45 times (98%) against 47 of 50 (94%) for your current rule. That is a lead, not proof, because the rule was found on the same days.
- Your ticket, stake, tax and paper mode are unchanged, and nothing here beats the 15% tax. Results show up in the scoreboard as they settle; I will recommend a change only after about 20 skipped days.

## 2026-12-17 (evening): the "weaker day" warning now starts at 90%

- Your email now warns you when the day's safest bet has under a 90% chance (before: under 85%). Your pick, stake and tax are unchanged.
- On three seasons of college basketball, picks of 90% or more won about 94 times in 100 and weaker ones about 88. Skipping warned days is the easiest way to raise your success rate; expect to skip roughly one day in five or more.
- The gain over betting every day is small (about 2 wins in 100), and it does not make the bets profitable after the 15% tax. Keep paper mode on.
- I also tested ESPN's own team-strength ratings as a second opinion on 9,700 games. They did not reliably improve the daily pick, so they are not used.
- If you want the bot to send no ticket at all on weak days, tell me and I will change it.

## 2026-12-17: every favourite is now scored, so new ideas can be tested at once

- Until now a result was recorded only for bets the bot or a side test had chosen. The bot now also collects, free, the result of every favourite it priced: 892 settled so far.
- It replays your daily bet over all past days with other ways of choosing. Your current rule would have won 40 of 43 days (93%); none of the other ways did better where they chose differently.
- The same data shows that favourites given 80-90% have so far won about 80%, so the chance printed in your email may be a few points too high in that range. Much larger past data disagrees, so nothing changes yet.
- Even at 93% the replay lost about 2% of the stake per bet after the 15% tax, so keep paper mode on. Your ticket, stake and tax are unchanged.

## 2026-12-16 (evening): your college basketball pick now also reads the point spread

- College basketball is where your daily single comes from most days (28 of the last 44). The bot now averages the win price with the chance implied by the point spread (the expected winning margin), a market that is often more accurate.
- On 15,397 past games, favourites with a large spread for their price won more often than the price said. Replaying the daily pick over three seasons, it won 404 of 437 days instead of 397 (92.4% instead of 90.8%), better or equal in every season.
- Expect less than that: the study used US bookmakers, and the bot's sharper source disagrees with itself much less. On your last 44 days it changes the pick only 3 times, and your own results are too few to confirm it.
- The previous rule keeps running beside it for comparison. It costs no extra odds credits.
- Stake, paper mode and tax are unchanged. Nothing beats the 15% tax yet.

## 2026-12-16: college basketball favourites were rated too low

- I checked 15,506 college basketball games from the last three seasons. Heavy favourites won about 2 points MORE often than the bot assumed (at 85% and up: 93% won, 91% assumed), in every season.
- From tomorrow your daily single uses a corrected chance for college basketball, so it will sometimes pick a college favourite instead of a football one. On 44 past days it would have changed the pick on 5.
- What to expect: a small gain, a fraction of a point in win rate overall. The old calculation keeps running beside it for comparison.
- Also tested and not used: eight other ways of choosing the favourite, and a "skip it, the price drifted" warning. None added as much as half a point.
- Stake, paper mode and tax are unchanged. Nothing beats the 15% tax yet.

## 2026-12-15 (evening): cup matches are now scored on 90 minutes

- I found that the bot counted goals from extra time. Bookmakers pay football bets on 90 minutes, so a favourite that drew and then won in extra time was recorded as a win when the bet had lost.
- It now takes the 90-minute score from ESPN's free scoreboard. A cup result may arrive a day later if ESPN cannot confirm it at once.
- Past damage is small: one logged pick and two side-test bets were graded wrongly. None of your tickets was. History stays as recorded; the statistics now correct for it.
- This matters for your daily single, which is often a heavy favourite in a cup match (today's Barcelona is one).
- Paper mode, stake and tax are unchanged. Nothing beats the 15% tax yet.

## 2026-12-15: a "worst-case" side test of the daily safe single

- A new side test, "safe_maximin", picks the day's safest favourite using the LOWEST chance any of our sources gives, so a favourite that only one way of calculating likes is passed over.
- Why: picking the maximum of several noisy estimates tends to pick the one that is too optimistic. This test checks whether being pessimistic wins more often.
- Your real ticket is unchanged; the test runs beside it and is compared on the same days (about 20 days where they differ).
- Nothing beats the 15% tax yet, so paper mode stays on. Stake and tax are unchanged.

## 2026-12-14 (evening): tennis is back, with a free results source

- Tennis was left off the ticket since 8 Dec because nothing could tell the bot who won. It now reads results from ESPN's free scoreboard. I checked it against 236 results already on record: all 236 agreed.
- So tennis favourites can be your daily single again. Big tournaments often have very heavy favourites, which is what a high win rate needs. Expect this to matter from the Australian Open in mid-January.
- The same source now also settles football and basketball bets that the odds feed misses.
- A side test keeps picking without tennis, so we will see whether tennis really wins more often.
- If a player retires after finishing at least one set, the bot counts the other player as the winner. Megawin's rule may differ, so check theirs. Paper mode, stake and tax are unchanged.

## 2026-12-14: your single can now be an even safer favourite (from 1.05)

- From tomorrow the daily bet may be any favourite paying at least 1.05 (before: 1.10). On 42 past days this raises the chance of winning from about 86% to about 90%, with about the same small loss after tax.
- The catch: each win pays less. At odds 1.07 a 100 MKD stake wins about 6 MKD after tax, so one loss wipes out about 17 wins. Megawin may pay less than the European average, or not offer such short prices.
- The old 1.10 rule keeps running as a side test. I will go back to it if the new floor does not win more often after 20 days on which the two differ.
- New: the email warns you when the day's safest bet is weaker than usual (below 85%, like today's 79%). Skipping those days is the simplest way to win more of the bets you place.
- Your stake, paper mode and tax setting are unchanged. Nothing beats the 15% tax yet, so keep paper mode on.

## 2026-12-10 (evening): side test of a "momentum" safe single

- New side test "safe_momentum": the same one-favourite safe single as the real ticket, but football favourites whose price shortened before their previous match get a small bonus when choosing.
- Why: over seven seasons of European football, favourites of 70%+ with the best price momentum won 1 to 6 points more often than their price said in every period tested, and the daily safe single picked this way won 81.4% v 80.6%.
- The newest season's data does not confirm it yet, so the real ticket stays as it is; the side test is compared with it on the same days.
- What to expect: nothing changes in your email; the scoreboard and audit gain a "safe_momentum v safe_cal" line. It is dropped after about 15 differing days if it does not win at least as often.

## 2026-12-10: your single now really looks at every safe favourite

- Today's ticket was Bournemouth at 1.25 (79% chance), but Real Sociedad and Benfica were both about 88% at around 1.13-1.17. The bot missed them because an older setting hid every match priced under 1.20 from the ticket, so the "safest bet from 1.10" rule was not doing what it said.
- From tomorrow it chooses from all fetched matches from 1.10 up, so on busy days the single should be a stronger favourite (around 85-90% instead of about 80%), paying a little less per win.
- The old choice (1.20 and up only) keeps running as a side test, "safe_120", so we can see on the same days whether the shorter prices really win more often.
- Your stake, paper mode and tax setting are unchanged. Nothing beats the 15% tax yet, so keep paper mode on.

## 2026-12-09 (evening): fairer chances for basketball favourites

- I found that the bot overrated basketball favourites by about 2 points. Its way of removing the bookmaker's margin works for football, but on ten NBA seasons (13,881 games) favourites priced at 70%+ won 79.5% of the time while the bot's method said 81.7%. Our own basketball bets show the same (79% won against 82% expected). Hockey and American football did not show it.
- From tomorrow your single is chosen on the corrected chances. On some days it will now be a football or handball favourite instead of a college basketball one. This morning's version keeps running beside it as a side test, so the two can be compared on the same days.
- The scoreboard now uses the corrected chances too, so the "safest" strategies look a little worse than before. For example, the banker single now loses about 3.7% after tax at closing prices, up from 1.9%. Nothing beats the 15% tax yet, so keep paper mode on.
- Today's ticket (Palermo + BYU) was picked before this morning's change. Tomorrow's will be the first single-bet ticket.

## 2026-12-09: your ticket is now the single safest bet of the day

- You asked for the highest possible success rate. Your 2-3 match tickets (total odds about 2.5) won only about 35% of the time and lost about 16% after tax at closing prices. The single most likely match winner of the day won 86-91% in the side tests and lost far less after tax (about 2%).
- From today the ticket is that one bet: the match winner with the highest chance (at least 70%) paying at least 1.10, at the average bookmaker price. The old rule keeps running beside it as the side test "max_chance", so the two can be compared on the same days.
- What to expect: you win most days (about 85%), but each win pays only a few percent of the stake, and one loss wipes out several wins. After the 15% tax nothing beats break-even yet, so keep paper mode on.
- The AI is still down, so this rule is what picks the ticket. To go back, set the rule in config.json "real_ticket" to "max_chance".

## 2026-12-08 (evening): a new signal from last week's price movement, running as a side test

- I found the first promising football signal in many reviews. When bookmakers' prices moved in a team's favour before its last match, that team tended to win its next one more often than the odds suggested. On past seasons, replaying your ticket rule with it won about 40-41% of tickets instead of 37% in 2021-2026, but only 38.3% against 37.8% in 2013-2019.
- It is not choosing your ticket yet. This season (1,118 favourites so far) prices still moved as the signal predicted, but results did not follow. I had set the rule beforehand: both had to agree. It runs beside your ticket as "momentum_tilt", and I will decide after the history check in early January, which now re-tests it.
- It uses free results-and-odds files from football-data.co.uk, so it costs nothing and does not touch your price allowance.
- Tennis is now left off the ticket while the AI is down, because the bot cannot look up tennis results and a losing pick would be recorded as void.
- Tonight's ticket 61 is a warning about morning picks: Oxford United's chance fell from about 77% to 59% before kick-off, probably team news in a cup where teams rest players. Nothing beats the tax yet, so keep paper mode on.

## 2026-12-08: the bot now prices the leagues most likely to give a good bet

- Since the AI stopped, the bot chose which leagues to get prices for from a fixed list and then in alphabetical order. That could spend a request on two Australian matches and skip a full programme elsewhere.
- It now ranks leagues by how many fairly priced favourites to expect that day, learned from its own saved prices. This held up when tested: leagues that looked good in the first half of the data gave about 60% more such favourites per match in the second half.
- Your ticket rule, odds limits, stake and paper mode are unchanged. Expect a small gain on busy days (probably under 1 point of win chance) and none on quiet days, so about 38% stays the realistic figure. I will check after about three weeks and undo it if the pool is not better.
- Also tested, with nothing to use: season timing, rest days and seven more football leagues. A tennis test before January's Australian Open could not run because the data site refuses automated downloads.
- To note before mid-January: with the AI's web search gone, the bot has no way to get most tennis results, so a tennis pick on your ticket would be recorded as void. I plan to deal with that before the tournament.

## 2026-12-07 (evening): why the AI stopped, and your ticket's price checks are fixed

- The AI outage is not a temporary quota problem. On 1 December Google moved the bot's search model (gemini-2.5-flash) to a newer one, and its newer models offer no free web search. This corrects my guess this morning that someone else was using your quota (the exposed key in nbabettingapp should still be replaced). Your ticket keeps coming from the no-AI "highest win chance" rule.
- Your choice: turning on billing for one Gemini key would likely bring the research back for very little money (Google's price list shows 5,000 free searches a month once billing is on, plus small text charges). I do not recommend it, because the research never measurably improved the picks. One side effect: matches that the odds service gives no score for can no longer be looked up, so such a bet may be voided.
- Fixed: only 1 of the 7 picks on your 4-6 December tickets had its price checked again before the start, because side tests used up the daily allowance first. Your ticket now goes first and credits are kept back for its later matches. I also stopped one losing side test ("value singles").
- New side test "close_tilt": basketball favourites tend to look about 1 point weaker at tip-off than in the morning (75 matches so far), while football ones barely move. The test chooses with that correction; on 7 of the last 10 days it would have picked differently.
- Your real ticket is chosen as before. The expected gain from the new test is small (around a point of win chance) and unproven. Paper mode should stay on.

## 2026-12-07: a new side test for leagues where favourites win more than the prices say

- The AI (Gemini) has not answered for six days (every key is out of quota or points at a model that no longer exists), so tickets since 3 Dec came from the no-AI fallback rule. Two of the four settled (56 and 57 won, 58 and 59 lost). Past tests showed the AI added no accuracy, so little is lost, but I could not fix the quota from here. If the key in your other project (nbabettingapp) is public, rotate it: someone else may be using the quota.
- I tested whether a home-built team rating (Elo) adds anything to the sharp bookmaker's price on 56,598 football matches. It does not, so that idea is dropped.
- The same data showed Turkish and Portuguese favourites win a few points more often than the prices imply (Turkey 4.8 points, a fairly strong signal; Portugal 3 points). New side test "league_tilt": the highest-win-chance ticket with a small bonus for those two leagues. It only runs beside your ticket and does not change it.
- Expect no change in your ticket. Paper mode should stay on; nothing beats the tax yet.

## 2026-12-02: safer ticket when the AI cannot answer

- This morning every Gemini key failed (two ran out of quota, two report that the model they were set to no longer exists), so the bot picked its ticket with no research. The old fallback rule then chose two NBA coin-flip bets (a handicap and a total) at total odds 3.44, only about a 29% chance to win.
- From now on, when the AI cannot answer, the ticket is the "max_chance" ticket: match-winner favourites only, total odds 2.50-2.65. On past days this wins about 38% of the time, and the AI adds no measurable accuracy anyway, so little is lost.
- I also added a second web-search model (gemini-3.5-flash-lite) so research can still run when the main one is out of quota. If it is not free for search, it is skipped automatically.
- Today's ticket 55 is already placed and is not changed. Paper mode should stay on; nothing beats the tax yet.

## 2026-12-01: fixed a handball pricing mistake that made weak bets look like good value

- The sharp bookmaker (Pinnacle) priced handball without a draw, and under its rules you get your stake back on a draw. All other bookmakers in the price data price the draw. The bot read Pinnacle's figure as the chance to win, so on 23 matches it rated favourites about 5 points too high on average (76% instead of about 70%).
- Because of this, normal handball prices looked like unusually good value. Five such picks were on your tickets on 22, 27 and 29 November. All five won (those three tickets lost on other picks), but they were rated 6 to 7 points too high. From the next run handball is judged like other sports, so expect fewer handball picks. Other sports are not affected.
- This also removes the best news so far. The late favourite singles that seemed to beat the tax (+1.5%) now show -3.0%, and the extra kick-off checks go from +4.4% to -2.7%. No strategy beats the tax, so paper mode should stay on. Your recorded results are unchanged; only the reports correct the old figures.
- Your ticket's expected win rate is still about 36%. The 27 November change still looks helpful on corrected prices. The benefit of keeping total odds near 2.50 looks smaller without AI ratings (about 0.4 points instead of 0.9); with them it is still about 0.9.
- New side test "max_chance": the most likely ticket from every match the bot fetched, without AI, to show how much win rate the AI's list and rejections cost. It uses a few more price requests. I also added a standing check that flags a sport whose prices look too good to be true.

## 2026-11-30 (evening): a new test with total odds kept close to 2.50

- You want the ticket to win as often as possible. Your ticket may have total odds from 2.50 to 3.50, and when it goes higher than needed, it mostly wins less often without a reliably better return: the extra value seen in the morning tends to fade by kick-off.
- New side test "tight_ticket": the same rules and the same AI ratings, but total odds 2.50-2.65 whenever a ticket the rules allow fits there; otherwise it is the usual ticket. A second version uses the best bookmaker prices.
- Replaying 28 past days with the AI's ratings, it differed on 8 days and raised the win chance by about 0.5 to 1 point per ticket (averaged over all days, from about 35%), with about the same expected return. Past results do not show it: the capped ticket won 13 of 26 settled days against 14. I chose the cap after trying several variants, so it must prove itself on new days.
- Your real ticket is unchanged. I will switch it only if the test does better on about 10 new days where the two differ, and after the 27 November shortlist test is decided, so the two are not mixed up.
- I also tested a single pick at total odds 2.50 or more instead of 2-3 picks: on saved prices it was worse (lower win chance and return, at the average price), so I dropped it. Paper mode should stay on; the ticket is still expected to lose after tax. No extra Gemini use.

## 2026-11-30: how often each strategy should win, and what your 2.50 minimum costs

- The scoreboard now shows each strategy's "win chance at close": how often its bets should win, judged by the prices just before kick-off. It tells strategies apart much sooner than results do. On 245 past bets it expected 151 wins and 158 happened.
- Your current kind of ticket should win about 36% of the time (it has won 10 of the 28 days tracked in the side-by-side log). Other ways of choosing a ticket at 2.50 or more mostly land between 31% and 40%, so better picking alone will not change this much.
- Recommendation, your decision: if winning more often matters most, lower the ticket's total price range from 2.50-3.50 to about 1.60-2.24. A replay of 28 days gives a 59% win chance against 38% (in practice probably a few points lower for both). You would win more often but less each time, and it still loses on average after tax (about -5% a ticket against -9% at average prices, probably worse in practice), so paper mode should stay on. The full table is in data/audit.md. I have not changed the setting.
- If the AI's research on a match comes back completely empty, the bot now searches once more (at most 3 extra searches a day). Today 3 of 12 matches came back empty, including one on your ticket.
- Three side tests that start just before kick-off and did not help are stopped (late value singles and the two late tickets). Their recorded results are kept. The late favourite tests continue.

## 2026-11-27: the maths now picks some of the matches the AI checks

- The AI chooses which matches get checked, and it looks for the "safest" ones. These are mostly very short favourites, so the ticket often needed three legs to reach your minimum odds of 2.5, and each leg adds the bookmaker's margin.
- From the next daily run, the matches from the two best "to win" tickets by price maths go on the checked list first. The AI still researches each one and can reject it. The list stays at 12 matches, so the AI's own matches get a few places fewer.
- On 20 past days this gave tickets about 1 to 3 points more chance to win and about 2 points better expected return after tax (after allowing for later price moves), mostly with fewer legs. About 1 to 1.5 points of extra win chance is the realistic figure, and it is an estimate from prices with no AI rating of the new matches, so not yet proof.
- Actual results do not settle it: in a replay, the few past days that could be checked favoured the old list, while a similar no-AI test ticket won 9 of 15 days against 7 for your real one. Both samples are far too small.
- A new side experiment, "old_shortlist", records a no-AI ticket from the old list of matches. If the real ticket does not beat it at closing prices after about 20 comparable days, the change will be undone.
- Your stake, odds limits and paper mode are unchanged, and paper mode should stay on: the ticket is still expected to lose after tax. No extra Gemini use; the experiment may use a few more price requests within the daily limit.

## 2026-11-26 (evening): a new test using BetOnline and the betting exchanges, and a scoring bug fixed

- In 160 recent matches, when BetOnline and the betting exchanges rated a team differently from the sharp bookmaker (Pinnacle) at pick time, Pinnacle usually moved most of the way towards them before kick-off. The effect is small (about 1 point of win chance) and I chose these three after comparing 22 bookmakers, so it still has to prove itself on new matches.
- New side experiment "lead_ticket" (average and best price): the same moneyline-only ticket as an existing side test, but picking with chances adjusted towards those three. It differs on about 7 days in 10 at average prices (half the days at best prices). Expect only a tiny change in win rate, about half a point at most.
- Fixed: since 11 Nov the moneyline-only side test often got no closing prices (at average prices only 3 of 14 tickets could be scored, at best prices none). It now asks for them. The missed ones cannot be recovered, and it may use a few more price requests within the existing daily limit.
- Another check on the daily AI: its opinion also does not predict which way the sharp price will move (330 picks).
- Your real ticket is chosen exactly as before; paper mode should stay on. No extra Gemini use.

## 2026-11-26: tested ten ways to pick better favourites; "fav_agree" is stopped

- I tested ten extra signals on 11,646 past football matches (form, shots, rest days, home or away, team ratings, handicap prices and others). None reliably picked more winning favourites than the sharp bookmaker's price already does.
- Yesterday's "fav_agree" experiment rested on 101 bets. On the big history it made no difference (it won 0.6 points above its price, the rest 1.0), so no new fav_agree bets are recorded. The ones already recorded are still settled.
- One real finding: teams that recently had more shots on target tend to see the sharp price move in their favour before kick-off, in all 13 seasons tested. It is small, and the extra wins did not repeat in the older seasons, so it is not used to pick bets yet.
- The daily AI now has a note not to downgrade a favourite just because of form, home or away, tiredness or ratings. Your ticket rules are unchanged. Expect no jump in win rate: shorter odds and fewer picks per ticket remain the main way to win more often (the minimum total odds is your setting). Keep paper mode on.

## 2026-11-25: favourite bets filtered by whether the sharp bookmaker agrees

- New side experiment "fav_agree": the same single "to win" favourite bets as "fav_wide", but only when the sharp bookmaker rates the team at least as likely as the average of the other bookmakers. Recorded as paper bets.
- Why: you want the highest success rate. On 101 past favourite bets the ones where the sharp price was lower won 60% (15 bets) against 83% for the rest (86 bets). That is a small sample, so it is only a test for now.
- It appears in the scoreboard next to fav_wide on the same days. Your real ticket is unchanged; paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-23 (evening): the low-floor ticket also tested at kick-off prices

- New side experiment "late_floor": the same one or two "to win" favourites as "floor_ticket" (each at least 62% likely, total odds 1.60-2.50), but picked minutes before kick-off at the best bookmaker price, as a paper bet.
- Why: you want the highest success rate; late prices have been better than morning ones, and fewer legs win more often.
- It appears in the scoreboard next to floor_ticket and your real ticket. Your real ticket is unchanged; paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-23: a low-floor ticket tested beside your real one

- New side experiment "floor_ticket": each day the bot also records a ticket of one or two "to win" favourites (best bookmaker price, each at least 62% likely) with total odds between 1.60 and 2.50, as a paper bet.
- Why: your real ticket must reach total odds 2.5, which forces 2-3 legs; it has won 14 of 45 tickets (31%) even though single "to win" favourites win 75-90% of the time. Fewer legs means a higher hit rate.
- It is scored in the scoreboard next to the real ticket on the same days. If it wins much more often at a similar return after tax, a later review will recommend lowering the minimum total odds, which would be your decision.
- Your real ticket is unchanged; paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-18 (evening): favourite bets tested at kick-off prices too

- New side experiment "late_wide": the same single "to win" favourite bets as "fav_wide" (price up to 2.00, at least 60% likely), but picked minutes before kick-off at the best bookmaker price, recorded as paper bets.
- Why: you want the highest success rate; late prices were clearly better than morning prices in past data, and late tickets have won far more legs than the morning ticket.
- It shows up in the scoreboard next to fav_wide, so we can compare morning and late on the same days. Your real ticket is unchanged; paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-18: a wider test of high-hit-rate favourite bets

- New side experiment "fav_wide": single bets on "to win" favourites up to price 2.00 that are at least 60% likely and lose little to the 15% tax, at the best bookmaker price, recorded as paper bets.
- Why: you want the highest success rate. Over seven seasons of past matches this kind of bet won about 80% of the time and came out around +1.8% after tax (uncertain, plus or minus 1.2), with twice as many bets as the earlier "fav_flat" test, so it can be judged sooner.
- Note: your daily ticket needs a total price of at least 2.5, which forces 2 to 3 legs and caps the ticket hit rate near 30-40%. If fav_wide keeps winning, a later review may recommend a lower minimum, which would be your decision.
- Your real ticket is unchanged; paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-17: the real ticket now prefers "to win" bets

- Your daily paper ticket is now built from plain "to win" bets first, then "to win or draw" bets, and only uses handicaps or over/under when nothing else fits.
- Why: handicaps and over/under legs win only about half the time, while "to win" favourites won about 73% of 700 finished picks; in the last two weeks the old tickets won only 4 of 14 days. You asked for the highest success rate.
- The old rule keeps running beside it as a paper experiment ("prev_rule"), so we can compare the two on the same days and switch back if the old one wins.
- Stake, tax and paper mode are unchanged; paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-16 (late evening): testing the highest win-rate bets

- New side experiments "banker" (the single most likely bet of the day) and "banker_double" (the two most likely, on different matches), both at the best bookmaker price and recorded as paper bets.
- Why: you want the success rate of the picks as high as possible. These show how high it can go and what the 15% tax costs at those short prices.
- They are settled and compared at closing prices in the scoreboard next to the real ticket. Your real ticket is unchanged; paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-16 (evening): testing the AI as a veto only

- New side experiment "veto ticket": each day the bot also records a ticket chosen by the bookmakers' prices alone (best return after the 15% tax), skipping only the picks the AI marked AVOID. One version at the average price, one at the best bookmaker price.
- Why: on 664 finished picks the AI's chances were no more accurate than the sharp bookmaker's, and its AGREE/RISKY/AVOID labels barely separated winners from losers. So the AI should not choose or rank bets; at most it should warn about concrete bad news.
- It is settled like a paper ticket and appears in the scoreboard next to the real ticket and the no-AI ticket, so in a few weeks we can see on the same days whether the veto helps at all.
- Your real ticket is chosen exactly as before; paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-13 (evening): testing favourite bets that almost escape the tax

- New side experiment "fav_flat": each day the bot also records single bets on clear favourites (price up to 1.30, to win) that break even after the 15% tax, at the best bookmaker price. Win-sized profits at those prices lose very little to tax.
- Why: over seven seasons of past matches this kind of bet came out at about +0.6% after tax, close to break-even and far better than tickets (-10%), but only when the best price across many bookmakers is used. One bookmaker alone (such as Megawin) would not give those prices.
- It is settled like a paper bet and shown in the scoreboard and closing-price table. Your real ticket is chosen exactly as before; paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-12 (evening): which kinds of bets pay after tax

- data/audit.md now has a table of results by bet type: handicaps, over/under, plain winners and double chance, each with win rate, the market's chance and the return after the 15% tax.
- On 531 finished picks, handicaps lose about 13% and over/under about 13% (they are coin flips), while plain "to win" bets lose only about 2%. Big handicaps (more than 15 points) are no worse than small ones, so no filter for them.
- Your ticket is chosen exactly as before; the moneyline-only experiment keeps running and a later review will suggest switching if it wins. No extra Odds API or Gemini use.

## 2026-11-12: a "what if you bet for real" check

- data/audit.md now shows a simulation: if you had bet the bot's tickets with real money at the current stake rule (25% of the bank, at least 50), what would typically happen over the next 30 tickets.
- On the 34 paper tickets so far (10 won) the typical outcome is a bank of about 30, and most runs drop below the minimum stake. It is a rough guide to how big the swings are, not a forecast.
- Your ticket is chosen exactly as before. Paper mode should stay on. No extra Odds API or Gemini use.

## 2026-11-11 (evening): testing a moneyline-only ticket

- On all finished picks, bets on a plain winner (favourites) hit about 6 points more often than the bookmakers' prices imply and nearly break even after tax. Handicap and over/under bets are coin flips that lose about 11% after tax.
- New side experiment: each day the bot also records a ticket made only of "to win" bets (at the average price and at the best bookmaker price). It is settled like a paper ticket and shown in the scoreboard next to the existing market-only ticket.
- Your real ticket is chosen exactly as before. If the new ticket does better over a few weeks, a later review will suggest switching. No extra Odds API or Gemini use.

## 2026-11-11: a daily "real money: go or no-go" line

- data/audit.md now starts with a plain verdict on whether any strategy has proved it beats the 15% tax. Today: NO-GO. None of the three strategies with 20 or more scored bets beats it; the best is the AI's AGREE singles at -10.5% after tax.
- When a strategy does pass the always-valid test, the line will say "GO candidate" and how many more bets would confirm its edge. Paper mode stays on either way; real money remains your decision.
- Ticket 33 (Miami -9) lost; that leg was a coin-flip handicap at 1.91 and the research gave no warning. Your ticket is chosen exactly as before. No extra Odds API or Gemini use.

## 2026-11-10 (evening): a standing check on whether the AI helps

- New daily check in the email and in data/audit.md: does the AI's opinion make the chances more accurate than the bookmakers' own sharp price? On the 392 finished picks so far it does not (no gain, no harm beyond noise), and the AI's "agree" picks won less often than expected while its "risky" ones won more.
- A second check looks at which bookmaker's morning price best predicts the final price before kick-off. So far none beats Pinnacle, the sharp bookmaker the bot already uses.
- Why: the bot spends scarce Gemini searches on the AI. If the check stays at "no gain" for a few more weeks, a later review will recommend relying on the market alone, which also removes the failures when Gemini is busy.
- Your ticket is chosen exactly as before. No extra Odds API or Gemini use.

## 2026-11-10: the ticket email now shows break-even prices

- The email for each ticket now adds one line: the total odds at which the ticket would break even after the 15% tax, and the lowest price per leg that alone would get it there.
- Why: Megawin's prices differ from the European average the bot uses. If you ever bet for real, you can check each leg against this line and skip a leg priced lower.
- Your ticket is chosen exactly as before; nothing else changed. The ticket still loses on average after tax, so paper mode should stay on; ticket 32 won, 9 of the last 10 lost.

## 2026-11-09 (evening): testing whether your ticket is better placed just before kick-off

- History says the same ticket rule loses about 2 to 6 points less per ticket when it uses the prices just before kick-off instead of the morning prices, because late prices are more accurate. This was never tested live.
- New experiment, "late ticket": when the price watcher checks matches minutes before they start, it now also builds a ticket with the same rule (2.50-3.50, best return after the tax, no AI) from the matches starting in the next 90 minutes, once a day. One version at the average price, one at the best bookmaker price.
- Both are settled like paper tickets and shown in the scoreboard next to their morning twins, so within a few weeks we can see on the same days whether betting later pays. If it does, a later review would suggest sending you the ticket closer to kick-off.
- Your ticket and email time are unchanged. No extra Odds API or Gemini use: it reuses prices the watcher already fetches.
- Ticket 32 is still running; the last nine tickets lost, which the research notes show no warning of.

## 2026-11-09: fixed the double ticket email and a silent experiment bug

- This morning you may have had two emails for ticket 32 (odds 2.90, then 2.93). The first run picked the ticket and sent it, but then could not save, because the price watcher saved its own data a minute earlier and the two clashed. The second run did not know about the first and picked again. The ticket that counts is the second one (2.93).
- Fixed: the two kinds of runs now merge their data row by row instead of clashing, and the save is retried. No recorded result can be lost or doubled by this.
- The clash also made the bot think it needs 78 price requests a day, so it switched off today's price checks before kick-off. That day is now left out of the estimate, and a repeated run is no longer counted as normal use, so the checks are back today.
- The kick-off sweep added on 7 November never ran because of a small coding error. Fixed and tested; it starts with tomorrow's run.
- When the rules choose a different ticket than the AI suggested, the email now says so and labels the AI's text as its own suggestion, instead of explaining legs that are not on your ticket.
- Your ticket is chosen exactly as before. No extra Odds API or Gemini use.

## 2026-11-07 (evening): the price data will now last the whole month

- The bot has four free Odds API keys, 2,000 requests a month in all (about 66 a day). With the price watcher and this morning's kick-off sweep it was using about 85-90 a day, so the requests would have run out around 25 November: no ticket, no results and no experiments until the monthly reset.
- Each morning the bot now reads how many requests are left on all four keys (this check is free) and keeps a short history, so the real daily use is measured instead of guessed.
- The ticket always gets what it needs. The optional extras (price checks before kick-off and the kick-off sweep) get only what is left after keeping enough for every remaining day of the month. When there is plenty, nothing changes.
- Results are no longer fetched for leagues whose bets are too old for the results feed (it only reaches back three days) or have not started yet; this saves a few requests a day.
- The email now shows the requests left on all keys and, if they would not last, the date they would run out and how the extras were cut.
- Your daily ticket is chosen exactly as before. No extra Gemini use.

## 2026-11-07: more chances to test the one rule that nearly beats the tax

- In seven seasons of history only one rule came close to paying after the 15% tax: a single on a strong favourite, taken minutes before kick-off at the best bookmaker price, when that price still pays after the tax (about break-even overall, +5% on odds 1.05-1.30). Live it has found only 2 bets in 3 days, because the bot only re-checks prices in leagues where it already has a pick.
- New experiment, "kick-off sweep": each morning the bot plans up to 6 busy kick-off times in other leagues (for example a Saturday 15:00 round), and the price watcher checks those matches 15 minutes before the start for the same kind of single. It starts with tomorrow morning's run. Expect about one extra paper bet every day or two, shown in the email's experiment table and scoreboard.
- Costs at most 6 Odds API credits a day, counted apart from the other price checks, and it stops itself when the last key runs low. No extra Gemini use.
- Your daily ticket is chosen exactly as before. The last seven paper tickets all lost; the research notes show no mistake that could have been seen in advance (seven losses in a row happen about 4% of the time at these odds).

## 2026-11-06 (evening): GitHub has stopped running the bot; your action needed

- Since 15:57 UTC today GitHub refuses to start any of the bot's jobs: the repository is private, and GitHub's free plan includes only about 2,000 minutes a month for private repositories. The price watcher added on 4 November kept a runner busy almost all day and used about 2,000 minutes in two days. An earlier check wrongly said this time was free; that was my mistake.
- Unless you act, there is no daily ticket or email until the minutes reset, very likely on 1 December. This email may itself arrive only then.
- Recommended (your decision): make the repository public (Settings, General, Danger Zone, Change visibility). GitHub's run time is free for public repositories, so the bot works again at once with the full price watcher. Your API keys and email settings are secrets and stay hidden; the code, picks, research notes and paper results become readable by anyone. The other way is a payment method with a small spending limit (about USD 0.006 a minute).
- New safeguard: the bot now counts the minutes it has used. In a private repository it keeps enough for the daily ticket every day and gives the price watcher only what is left (a few short checks a day). A public repository keeps the full watcher. The email shows the minutes used and warns at 75%.
- Also fixed: late backup runs restarted the watcher, and a long stop could have voided ticket 29's legs; ticket legs are now looked up even weeks later.
- Ticket choice unchanged. No extra Odds API or Gemini use.

## 2026-11-06: your ticket now aims to lose least after the tax, not to be the safest

- Until today the bot chose the most likely ticket. That is not the ticket that loses least: the 15% tax takes a share of the winnings, so it grows with the total odds, and every leg carries the bookmaker's margin. The bot now picks the allowed ticket with the best expected return after the tax, using the more accurate "power" chances. The AI's verdicts and limits (2.50-3.50, no AVOID picks) are unchanged.
- In seven seasons of history (1,534 match days) this rule lost about 4 points less per ticket than the old one (-10% instead of -14% at kick-off prices, -13% instead of -20% at morning prices). Expect slightly higher total odds (about 2.7 instead of 2.5) and legs whose price is closer to fair. It still does not beat the bookmaker plus the tax.
- The old rule keeps running beside it as an experiment ("old ticket rule"), so the scoreboard can show the difference on the same days within a few weeks.
- Also new: the same ticket at the best price any bookmaker offers. In history it came close to breaking even (-3% expected after tax). If it holds live, a later review will recommend which one or two extra bookmaker accounts would be worth having; that stays your decision.
- No extra Odds API or Gemini use.

## 2026-11-05: every strategy is now scored at the kick-off price

- Win/loss results need hundreds of bets before one strategy can be called better than another. The price just before kick-off is a far quicker judge: it is the most accurate estimate of each bet's real chance.
- The email now has a "Scoreboard at closing prices": for your ticket, each experiment and the AI's AGREE / RISKY / AVOID picks, what they would return on average after the 15% tax if the kick-off price is right. A verdict ("beats the tax" or "loses after tax") appears only once the evidence is strong, using a test that is safe to read every day.
- First reading, still very small: the "value" singles do get better prices than the kick-off price (about +7%), but the 15% tax eats all of that and more (about -3% after tax). Picks at the average price lose about 12% after tax whatever the AI's verdict.
- The price watcher now also checks the legs of the experimental tickets, within the same 20 Odds API credits a day. A recording mistake in the "late tax-proof singles" experiment is fixed.
- Your daily ticket is chosen exactly as before. No extra Gemini use.

## 2026-11-05: results for matches the scores feed misses

- The results feed skipped some competitions: the Paris Masters tennis and the Copa del Rey. Two of the three legs of ticket 27 (Paul and de Minaur) and 24 other tracked bets were still waiting for a result.
- After three days such bets are counted as void, which would have booked ticket 27 as a win at odds 1.73 whatever happened in the tennis. That makes the record look better than it is.
- Now, when a match finished hours ago and the feed has no score, the bot looks the result up with Google Search through the AI, twice, and uses it only if both answers give the same score. Otherwise the bet keeps waiting as before. Every lookup is saved so it can be checked.
- Costs at most two extra AI searches a day, and none when the feed has everything. Your daily ticket is chosen exactly as before.

## 2026-11-04: the price check before kick-off now keeps itself running

- The bot is meant to re-check prices shortly before each match starts (the best early sign of a real edge, and the basis of the most promising experiment, betting late). It almost never could: GitHub ran only 15 of about 160 planned checks in five days, and some jobs started 8 hours late.
- Now the morning run starts a "watcher" that, before it finishes, starts the next one itself. GitHub starts these within seconds, so one watcher stays on duty from the morning ticket until the last bet of the day has started, and stops by itself after that.
- Expect almost every bet to get a price 15-60 minutes before the start, and the late experiments to start logging bets. The Odds API use stays within the same 20 credits a day.
- GitHub reports these runs as free for your repository (0 billable minutes). To switch the watcher off, set "closing_chain" to false in config.json.
- Your daily ticket is chosen exactly as before. No extra Gemini use.

## 2026-11-04: late tax-proof singles, and less waiting on a busy AI

- New paper experiment: a few minutes before kick-off, when prices are most accurate, the bot now logs any single whose best bookmaker price still pays after the 15% tax. In seven seasons of history this rule roughly broke even after tax at kick-off prices (802 bets), and did best on strong favourites (odds 1.05-1.30: +5% over 238 bets), while the same rule in the morning lost about 3%. It runs next to the morning version, so we will see live whether betting later is better.
- The AI's decision step wasted 10+ minutes on 3 and 4 November retrying an overloaded Gemini model 30 times. It now moves to the next model after three busy replies, so the email should arrive sooner and the run is less likely to time out.
- Checked: the 15% tax is on net winnings per ticket with no tax-free amount, exactly as the bot counts it.
- Your daily ticket is chosen exactly as before. No extra Odds API or Gemini use.

## 2026-11-03: a more accurate way to read the fair chance from prices

- Bookmakers hide more of their margin in the prices of outsiders than of favourites. The bot removed the margin evenly, which slightly understates how often favourites win. A better method (the "power" method) was checked on 80,000 past matches and in a 2026 study of 90,000; it matches real results more closely.
- In the seven-season history, your ticket rule using the new chances would have lost about 2 points less per ticket (-12% instead of -14% after tax). That is promising but not yet proven, so it starts as a side-by-side experiment.
- Two new paper experiments in the email table: the ticket picked with the new chances, and singles that pay even after the 15% tax using the new chances, now also looking at heavy favourites from odds 1.05 (the tax costs least there). In history these singles roughly broke even after tax (+0.2% over 802 bets), the best of anything tested, but they are rare.
- Your daily ticket is chosen exactly as before. No extra Odds API or Gemini use.
- If the new ticket keeps up over the next few weeks, a later review will switch your ticket to the new chances.

## 2026-11-03: seven seasons of history tested, and what it says about the tax

- New: the bot's ticket rules were replayed on 42,000 past European league matches (2019-2026). Picking the most likely ticket at average prices would have lost about 14-16% of every stake after the 15% tax, almost exactly what the market's own chances predict. Nothing in the picking beat that.
- The biggest costs are the ticket format and the tax, not the choice of matches. One single a day lost about half as much (about -8%) because the tax grows with the total odds, and taking each bet at the best bookmaker price instead of the average saved another 4-6 points.
- Three new side-by-side experiments (paper only): your real ticket at the best listed price, one single a day, and "value" singles strong enough to pay the tax too. The email table will show how they compare with your ticket.
- Your daily ticket is chosen as before. The AI gets two short lessons: trust the market's chances unless there is concrete news, and short-priced favourites win slightly more often than their price suggests.
- Recommendations (your decision; nothing changed): consider singles (or tickets with lower total odds; 2 legs instead of 3 at the same total odds did not help), and having two or three bookmaker accounts to take the best price. Also, the price check before kick-off still misses almost every match because GitHub runs it only every few hours; a free cron-job.org timer with a GitHub token would fix it.
- The history check reruns monthly by itself, with no Odds API or Gemini use.

## 2026-11-02: closing prices are now caught for most bets

- The check of prices just before kick-off (the best early sign of a real edge) had caught only 11 of 116 bets: GitHub ran just 8 of about 70 planned checks over two days.
- Each check that does run now records every bet starting in the next 3 hours, and again within the last hour before kick-off, waiting a few minutes when a start is close.
- The "value" bets are now checked against the closing price too, so within a couple of weeks we can see whether they really beat the market.
- New experiment: shortly before kick-off, when the sharp price is most accurate, the bot logs any bookmaker still paying at least 2% above it ("late value"). Paper only.
- Your ticket is chosen exactly as before. Up to 20 Odds API credits a day for these checks (was 16), well inside the quota.
- Worth a look: the repository is private, so GitHub's free plan allows 2,000 Actions minutes a month; you can see usage under Settings, Billing.

## 2026-11-02: a wider hunt for prices above fair, and every price is now kept

- On today's bets no bookmaker paid more than the fair chance on anything, so the "value" bets added yesterday found nothing. They only looked at odds up to 2.00; the published method they copy found most of its value around 2.30.
- The value experiment now looks at every match in the leagues the bot priced, at odds up to 4.00. A second version follows the 2017 paper's rule exactly, which also works where no sharp bookmaker prices the bet (many football totals).
- Every price the bot downloads is now saved each day, so future reviews can test new ideas on past prices straight away instead of waiting weeks.
- Your daily paper ticket is chosen exactly as before. No extra Odds API or Gemini use.
- Both paper tickets so far lost on one leg each (the Young Boys loss on 1 November was a 76% favourite with sound research behind it, just bad luck).

## 2026-11-01: strategies compared side by side, and the best price is now checked

- Every day the bot now also records five other ways it could have bet, on the same matches, and settles them like paper tickets: the most likely ticket without the AI, the AI's own ticket, the ticket with the best expected return, and "value" bets at the best price any bookmaker offers. A new table in the email compares them.
- Why: on today's 35 bets every price was below the fair chance (by 5.8% on average). With all choices below fair, no way of picking among them can win in the long run; only a price above fair can. Until now the bot only looked at average prices.
- The value bets follow a published method (Kaunitz and others, 2017) that made 6 to 10% over thousands of bets by betting only where one bookmaker paid more than the fair price.
- Your real paper ticket is chosen exactly as before. The value bets may be at bookmakers other than Megawin; if they keep winning, the email will show which ones, and opening an account there would be your decision.
- No extra Odds API or Gemini use.

## 2026-11-01: the most likely ticket is now chosen by code

- The AI still researches every match and says AGREE, RISKY or AVOID for each bet, but the final ticket is now worked out in code: every allowed combination is checked and the one most likely to win is taken.
- Why: on both recent days the AI's own ticket was not the safest one its rules allowed (28% vs 36% chance on 31 Oct, 33% vs 37% on 1 Nov). That is about one winning ticket in five left on the table.
- The chance used is mostly the sharp bookmaker's (80%) with a little of the AI's estimate (20%). So far the AI's own estimates were less accurate than the market's, and research on AI forecasting finds the same.
- Same limits as before: no AVOID picks, at most one RISKY pick, total odds 2.50 to 3.50. If the AI picks the best ticket itself, its choice is kept.
- Expect slightly more 2-pick tickets. Each day's research file records the AI's choice next to the code's, so the next reviews can check this helped.

## 2026-10-31: checking prices again just before kick-off

- A new small job checks the odds of every judged bet again in the last 45 minutes before it starts (the "closing price").
- It records whether the price we were offered was better than the final sharp price, and whether the market moved towards our pick.
- Why: beating the closing price is the standard early sign of a real edge. It needs about 50 to 100 bets to judge, while win rate needs hundreds.
- The daily email gets a "Closing line" table once the first prices are recorded. Tickets are picked exactly as before.
- It uses at most 16 Odds API credits a day, well inside the monthly quota.

## 2026-10-31: chances now come from the sharpest bookmaker

- Each bet's chance is now taken from Pinnacle (or Betfair Exchange) when they price it, instead of the average of ordinary bookmakers. Their prices are known to predict results best.
- Every bet now carries a "value" figure: how much the odds pay above that fair chance. The AI is told to prefer value and to skip bets priced more than 6% below fair.
- Why: over 75 ticket picks so far the bot won 71% against 73% the odds implied. It has matched the bookmakers, not beaten them, which loses money after margins and tax.
- Expect much the same kind of tickets, sometimes with different picks where the sharp price disagrees with the rest. The pick log now records both chances, so future reviews can check whether value picks really win more.

## 2026-10-31: paper mode, 2-pick tickets, scorecard and daily self-improvement

- Paper mode is on: tickets are tracked with a virtual 100 MKD and never touch your real bankroll. Ticket #22 still settles as real.
- Tickets now use 2 or 3 picks with total odds 2.50 to 3.50, preferring 2 picks, because every extra pick adds the bookmaker's margin.
- Every bet the AI judges is logged with the market's chance, the AI's verdict and the result; the daily email shows a scorecard of AI verdicts against results.
- Each day's research and AI decision are saved so losses can be traced.
- A Claude review task runs at 10:20 and 21:20 Skopje time, researches better methods, improves the bot, and sends an email like this one after each change.
