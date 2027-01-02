# Learning log

Each review adds an entry here: what was analysed, what was found, and what changed.

## 2026-10-31: starting point

- 21 real tickets settled: 7 won, 14 lost (33%), −274.11 MKD after tax.
- 72 picks on those tickets: 50 won (69%), close to what the odds implied.
- By bet type (ticket picks only, small samples): to win 25/32, over 6/7, double chance
  17/26, under 2/7.
- Changes made by hand: 2-pick tickets allowed (total odds 2.50 to 3.50, picks up to 2.00),
  paper mode on (virtual 100 MKD per ticket), every judged pick now logged to
  `data/picks.csv` with the AI's verdict, and the research saved to `data/research/`.
- Reviews from here on follow `IMPROVING.md`.

## 2026-10-31 (morning review): sharp fair price

Measured (22 settled tickets in the ledger, legs parsed from the ticket text; `picks.csv` has
no settled rows yet):
- Legs: 53 of 75 won (71%) against 73% implied by the odds (margin included), so the picks
  have matched the market, not beaten it. Tickets 8 won of 22; with 3 to 4 legs and a 15% tax
  on winnings, a market-level hit rate loses money.
- By bet type: to win 26/33 (79%, implied 74%), over 7/8 (implied 64%), double chance 18/27
  (67%, implied 75%), under 2/7 (29%, implied 61%). By odds: under 1.35 25/35 (71%, implied
  79%), 1.35 to 1.55 18/21, 1.55 and up 10/19 (53%, implied 61%). Samples are far too small
  for lessons; double chance and unders are the ones to watch.
- No loss review: none of the lost tickets has saved research yet (research starts today).

Researched: sharp bookmakers as the fair price. The Odds API's eu region (already used) carries
Pinnacle, Betfair Exchange and Matchbook. Pinnacle's margin-free price is the industry
benchmark for the true chance and for closing line value; the bot was using the average of
soft books, whose margins and slow lines it was copying.

Changed: each bet's chance now comes from Pinnacle (then Betfair Exchange, then Matchbook)
when it prices the bet, otherwise the old soft average; a sharp price more than 10 points from
the average is ignored as stale. Each bet gets an "edge" (fair chance x average odds - 1),
shown to the AI with an instruction to prefer value and skip picks over 6% below fair.
`picks.csv` gains consensus_chance, sharp_chance, sharp_book and edge columns.

To measure next: share of candidates with a sharp price; win rate of picks with edge >= 0
against edge < 0; whether sharp_chance is better calibrated than consensus_chance (Brier
score) once about 100 picks are settled. Next topic idea: closing line value (record the
Pinnacle price again near kick-off with a small extra workflow; about 5 Odds API requests a
day fits the quota).

Preview run (same morning): worked end to end. Ticket Levante v Atlético Under 3.5 @1.61 +
Leicester v Stevenage Over 2.5 @1.64, both with a sharp price from Matchbook, edge −5.2% and
−5.5%. Because "odds" is the average soft price, a typical edge sits near −5% (the soft
margin), so the "more than 6% below fair" rule is close to the normal range: next review should
check the edge spread across all candidates in `picks.csv` and loosen or tighten it. Gemini key
1 hit its 20 search requests in the preview, as expected after the daily run.

## 2026-10-31 (evening review): closing line value

Measured: nothing new is settled. `picks.csv` has 33 judged picks from today, all pending, and
all logged before the sharp-price change, so they have no sharp_chance or edge yet; the
edge-spread check asked for by the morning review must wait for tomorrow's rows. Ticket 23
(Man City to win @1.67 + Hornets v 76ers Under 215.5 @1.88) is still open. No lost ticket
has saved research yet, so there was no loss review. Odds API key 1 had 181 credits left
after the preview.

Researched: closing line value (CLV). The standard test is whether the price taken beats the
margin-free sharp closing price (Pinnacle as benchmark); it separates skill from luck in
roughly 50 to 100 bets, where win rate needs many hundreds. The Odds API charges markets x
regions per request and accepts an eventIds filter, so one request per league covers every
due pick in it.

Changed: new workflow `closing.yml` runs every 30 minutes (10:11 to 03:41 UTC). It looks at
pending picks in `picks.csv` that start within 45 minutes and, only then, fetches their
league's odds once (ticket legs first, at most 16 credits a day) and writes
`data/closing.csv`: closing average odds, consensus and sharp chance, `clv` (logged odds x
closing fair chance − 1) and `move` (fair chance at close − at pick, sharp to sharp when
both exist). A totals or handicap line that moved away is recorded with blank closing
fields. The daily email gains a "Closing line" table. Tonight's Hornets v 76ers and Bucks v
Cavaliers picks should be the first captures.

To measure next: average `move` and share of picks moved our way, for AGREE vs AVOID and for
ticket legs, once about 40 captures exist (a positive move on AGREE picks is the first real
sign the AI research adds value); how often lines are missing at the close; whether 45
minutes is close enough or GitHub delays cause misses (check minutes_before). Then the
edge spread. Next research topic idea: free injury/lineup sources or a second-pass prompt
that argues against each pick.

## 2026-11-01 (morning review): code picks the most likely ticket, AI chance blended lightly

Measured (`picks.csv`, 33 settled judged picks from 31 Oct, 35 pending from 1 Nov):
- By verdict: AGREE 6/11 (55%, market 54%), RISKY 10/16 (63%, market 56%), AVOID 4/6 (67%,
  market 57%). No sign yet that the verdicts separate winners from losers.
- Brier score: market 0.2235, AI adjusted chance 0.2365 (worse). Blends: 30% AI 0.2270, 50% AI
  0.2295. The AI raises AGREE picks by about 2 points and lowers the rest by 2 to 4.
- Edge spread on 1 Nov (35 candidates): mean −5.8%, range −12.2% to −0.4%; 86% have a sharp
  price. Without a sharp price (soccer/handball totals) the edge averages −8.6%; double chance
  −10.7% (includes the 3% cut). So the "more than 6% below fair" rule removes about half the
  list and is mostly measuring the soft margin, not value.
- Ticket choice: the AI's ticket was not the most likely one its own rules allowed. 31 Oct:
  AI ticket (Man City + Under 215.5) had 28.5% market chance; the best allowed (Cavaliers to
  win + PSV v Willem II Under 4.5) had 35.6%. 1 Nov: AI 3-pick ticket 32.8% against 37.0% for a
  2-pick (Santander v Real Madrid Under 4.5 + Lakers). About 20% fewer winning tickets than
  available, caused by the prompt's "AGREE only" preference plus LLM arithmetic.
- Loss review, ticket 23: Man City to win @1.67 lost (market 57%). Research was good (City
  rested starters midweek, Brighton injuries); a 43% outcome, not foreseeable. The AI added 2
  points for public news that was already priced in.

Researched: combining LLM forecasts with market prices. "Forecasting Future Language" (arXiv
2602.21229, Kalshi mention markets, 856 questions): an LLM told to start from the market price
and adjust it scored worse than the market (Brier 0.147 vs 0.140); only a blend of 70% market
+ 30% LLM beat the market, and by a hair (0.139). Same pattern as our own 33 picks.

Changed: after the AI's verdicts, code now searches every allowed ticket (no AVOID, at most one
RISKY, 1 to 3 picks, total odds in range) and takes the one with the highest product of
"blend" = 80% market chance + 20% AI chance (`ai_weight` 0.2 in config; lower than the paper's
0.3 because our own data favours the market). The AI's own ticket is kept when it is within 0.5
points of the best. RISKY is no longer second-class in code (still max one per ticket). The
decide prompt now matches this. `data/research/<date>.json` gains "ai_ticket" with the AI's
choice, its chance and the code's best, so reviews can see how often code overrode it.

To measure next: how often code overrides the AI; the hit rate of tickets against their
win_prob; AGREE vs RISKY win rate against market once about 100 picks are settled (if RISKY
keeps matching AGREE, verdicts may only be useful as an AVOID filter); first CLV `move` values
for ticket legs. Next research topic idea: a second-pass critic prompt, or free injury/lineup
feeds for late news after the morning research.

## 2026-11-01 (evening review): shadow tickets and value bets at the best price

Measured: nothing new settled since the morning (33 settled picks, ticket 24 still open, its
legs play tonight). On the 35 bets judged today every one was below fair at the average
price: mean edge −5.8%, best −0.4%; 30 of 35 had a sharp price. A two-leg ticket therefore
starts near −11% expected return, and the 15% tax on winnings takes roughly another 5 to 8
points. Closing line: 7 captures so far, mean price vs close −4.5% (that is the soft margin
again), chance moved our way on 4 of 7, mean move about 0. No lost ticket today to review.

Ideas considered (scored in IDEAS.md): shadow tickets; value betting at the best price in the
feed; Megawin odds; singles vs accumulators; steam following after sharp moves; prediction
markets as a second sharp price; Poisson/xG totals model; wider odds for value bets; dropping
double chance; self-consistency and critic prompts; late news; Elo ratings.

Researched: Kaunitz, Zhong and Kreiner, "Beating the bookies with their own numbers" (arXiv
1710.02824): bet when the best price across bookmakers beats the consensus fair chance by a
margin; 56,435 historical bets returned +3.5% at closing odds and +9.9% on earlier odds; 672
paper and real bets returned +6.2% before the bookmakers limited the accounts. OddsPapi's
practitioner write-up uses Pinnacle de-vigged (proportional) as fair, EV = price x fair − 1,
a 1% threshold, and treats prices 5%+ above consensus as suspect. The Odds API eu region has
27 books (onexbet, marathonbet, betsson, unibet, williamhill, pinnacle, betfair_ex_eu,
matchbook, ...). Karl Whelan and others on parlays: each leg compounds the margin.

Concluded: the AI and the ticket rules choose among bets that are all priced below fair, so
no selection rule can make the current ticket profitable; the only measurable route to an
edge is a price above fair. We had never looked at the best price, only the average.

Changed: each candidate now carries the best non-exchange price in the feed (outliers more
than 10% above the average ignored), its bookmaker and its value against the sharp fair
chance; `picks.csv` gains best_odds, best_book, best_edge. New `data/shadow.csv` logs and
settles each day: actual, market, ai_own, edge_first, value_ticket and up to 10
value_single bets, all at the virtual paper stake and taxed like real tickets. Shadows only
use leagues on the AI's shortlist, so settling them costs no extra Odds API credits. The
email gains a strategy comparison table. The real ticket is chosen exactly as before.

To measure next: how many value singles appear per day and from which bookmakers (if almost
none, raise the odds cap or add a wider value candidate list); their ROI and their CLV once
~100 are settled (CLV capture does not yet cover shadows; adding it is a cheap next step);
ai_own vs actual (does the code override help?); edge_first vs actual.

## 2026-11-02 (morning review): wide value scan, the Kaunitz rule as published, odds archive

Measured (`picks.csv`, 68 settled judged picks, 48 pending from 2 Nov):
- By verdict: AGREE 9/16 (56%, market 58%), RISKY 26/42 (62%, market 55%), AVOID 8/10 (80%,
  market 61%). Still no sign the verdicts sort winners from losers; AVOID won most.
- By market: h2h 14/19 (74% vs 65%), totals 21/35 (60% vs 54%), spreads 5/10 (50% vs 50%),
  double chance 3/4. Brier: market 0.2278, AI 0.2358 (AI still worse).
- Paper tickets: 23 and 24 both lost (24: Young Boys @1.24 lost, a 76% favourite). Research for
  YB v Zurich was thorough and correct (6-0 at home, 5 straight H2H wins); not foreseeable.
- Value: of the 16 bets judged on 2 Nov with a sharp price, the best price beat fair on none
  (best −0.5%, mean −3.3%). So the value shadows logged zero bets today. Cause: the value
  search only saw the ticket candidates, which stop at odds 2.00, and short favourites carry
  the bookmaker margin most evenly, leaving little room for one book to be above fair.
- Shadows: 2 Nov logged actual, market, ai_own and edge_first only; nothing settled yet.
- Reliability: Gemini key 1 hit its 20/day search limit on the first research call (likely
  used by an earlier run), keys 3 and 4 cannot use gemini-2.5-flash, many 503s; the decision
  call took 9 tries. The ticket still went out.

Researched: Kaunitz, Zhong and Kreiner (arXiv 1710.02824) in detail: consensus = 1/mean
price, bet when max price > 1/(consensus − 0.05); bets averaged odds 2.30 (SD 0.99), 60% home,
38% away, 2% draws; 5h–1h before kick-off. SharpAPI EV docs: Pinnacle proportional devig,
EV under 2% historically negative after line movement, 2–4% about break-even, 4%+ the real
tier. Data Golf on favourite-longshot bias: longer prices carry more margin even at Pinnacle,
so value at long prices needs a bigger threshold, not a looser one.

Ideas considered (scored in IDEAS.md): wide value scan; Kaunitz rule as published; odds
archive for offline backtests; late value scan in the 5h–1h window; second odds region;
CLV for value shadows; bookmaker dispersion signal; Gemini quota guard; backtest harness.

Changed: value shadows now use every priced match in the shortlisted leagues at odds up to
4.00 (no extra credits; settled from the same score feeds). New "kaunitz_single" shadow uses
the paper's rule exactly (needs no sharp price, so it also covers soccer totals; outliers
allowed to 25% above the average, the strict best price still caps at 10%). Every price the
run fetches is saved to `data/odds/<date>.json.gz` (a few hundred KB) so reviews can backtest
new rules offline. The real ticket is unchanged, so no preview run was started (also saves
the scarce Gemini search quota).

To measure next: value and Kaunitz singles per day and their sports/books; settle results
over ~2 weeks; build the offline backtest script once 5+ archive days exist; check archive
size per day.

## 2026-11-02 (evening review): the closing job was missing most kick-offs

Measured: nothing new settled since the morning (68 settled judged picks; ticket 25 open,
both legs play tonight), so no new lost ticket pick to review. Odds bands of settled picks:
1.00-1.35 6/7 (market 76%), 1.35-1.60 9/12 (64%), 1.60-1.80 12/20 (56%), 1.80-2.10 16/29
(50%); all slightly above the market, well inside noise at this sample size.
Closing line: only 11 captures in total, none for the 48 picks of 2 Nov. Cause: GitHub ran
only 8 of the ~70 scheduled closing jobs from 31 Oct 23:39 to 2 Nov 20:16 (gaps of 3 to 11
hours), and each run only looked 45 minutes ahead. So the earliest-edge metric (CLV) was
starving. The repository is private (2,000 free Actions minutes a month on GitHub's free
plan), so a job that stays awake all day is not an option.

Researched: GitHub docs on GITHUB_TOKEN (workflow_dispatch always creates runs; other
events do not); Runhooks on scheduled-run delays and silent drops, with external
schedulers calling workflow_dispatch as the fix; OddsPapi "Soft book lag" (Sep 2026, 28
fixtures, 1,234 Pinnacle moves): 1xBet follows Pinnacle moves in a median 6-12 minutes,
Bet365 in 47-67 minutes and only 59-73% of the time; Pinnacle reprices 60-73 times in the
last 24 hours; their advice is to grade against the closing line.

Ideas considered (scored in IDEAS.md): reliable closing capture with an early fallback;
late value scan at the near-kick-off sharp price; CLV for value shadows; an external
scheduler; an Actions-minutes guard; slow-book value; sequential testing of strategies;
Gemini 3.8 flash with search on keys 3/4; an AI-weight-0 comparison.

Changed: every closing run now captures each bet starting in the next 3 hours once (a
fallback) and again within 60 minutes of the start, waiting up to 15 minutes in the run when
a start is close (40 minutes per run at most). Value and Kaunitz singles from the shadow
log are captured too (`source` column). Each league request now covers all its matches in
the window (same credit cost), and those prices log new shadow "late_value" singles: best
soft price at least 2% above the Pinnacle fair chance shortly before kick-off. Closing budget
16 -> 20 credits a day. The email's closing table shows each bet once (latest capture) and
adds value- and Kaunitz-single rows. The real ticket is unchanged, so no preview run.

To measure next: share of picks with a capture within 60 minutes (and within 180); CLV of
value singles vs ordinary picks; late_value count per day and which books; closing credits
used per day; whether the 3-hour fallback CLV agrees in sign with the near capture.

## 2026-11-03 (morning review): seven seasons of history say the tax, not the picks, decides

Measured (`picks.csv`, 115 settled judged picks): AGREE 12/20 (60%, market 60%), RISKY
40/68 (59%, 57%), AVOID 18/27 (67%, 60%); h2h 71% vs 67%, totals 58% vs 54%, spreads 47% vs
50%, dc 68% vs 66%. Edge at the average price: 124 picks, mean −6.6%, none positive; best
price positive on none of 29 with a sharp price. Paper tickets: 23, 24, 25 all lost on one
leg. Ticket 25's lost leg (Osasuna or draw @1.64, 56%, RISKY) had research marked THIN with
"no current data" on every point: a coin flip the research could not inform, not
foreseeable. Shadows settled: market ticket won 2 Nov (+128), actual and edge_first lost.
Effect of the 2 Nov evening closing change: GitHub started only 2 closing runs since (02:37
and 06:40 UTC), none near a kick-off, so still 11 captures in total. The fix needs an
external scheduler (owner).
Daily run 3 Nov: key 1 hit the 20 search limit after 5 calls, key 2 did the rest; the
decision call failed 29 times on 503s/timeouts before gemini-3.6-flash on key 3 answered.

Built and ran a historical backtest (`backtest.py`) on football-data.co.uk (via a public
GitHub mirror, the site is blocked here): 41,971 matches, 17 leagues, 2019-20 to 2025-26,
1,812 match days; bot's own build_ticket and config, average price, Pinnacle fair chance,
15% tax. Pinnacle-expected ROI after tax (closing prices): live rule −16.4% (realised
−14.2% ± 2.8), 2 legs −16.1%, no double chance −15.7%, h2h only −16.1%, totals only
−16.4%, edge_first −14.4%, ticket at best price −10.3% (realised −8.0%), one single a day
−8.2% (−9.7%), single at best price −4.6% (−5.9%), 2% value singles −5.5% (−6.9%, +2.1%
before tax), tax-proof value +2.0% (−2.7% ± 6.0, 248 bets). Opening prices are 1-3 points
worse. Without the 10% outlier cap on the best price, tax-proof value shows +16% after
tax in every season: stale or wrong maximum prices, not edge (Kaunitz's accounts were also
limited on such prices). Single legs at the average price: h2h 1.20-1.40 realised +1.1%
(Pinnacle said −4.1%), dc −8% to −10%, totals −3.5% to −5.8%.
De-margining check (26,791 Pinnacle closing 1X2): proportional (what the bot uses)
understates favourites (bucket 70-80%: 74.5% predicted, 78.4% won); power and additive
methods are better (74.4% → 77.4%, log loss 0.98851 vs 0.98899).

Researched: Whelan, "The Parlay Puzzle" (2026): expected return r^N − 1, parlays hold 17-19%
for books vs 3-5% for singles in New Jersey, at most 2 legs is optimal even with an edge
unless legs are above ~53%; Moshrefi (arXiv 2607.14430): parlay prices on Kalshi add about
3% per leg; Hegarty and Whelan on loss rates: longshots carry more margin than the overround
implies. Data Golf (favourite-longshot bias at sharp books). football-data.co.uk notes on
Max/Avg columns.

Ideas considered (scored in IDEAS.md): historical backtest; price-shopping shadow; one
single a day; tax-proof value; power/Shin de-margining; league margin table; self-chaining
closing job; portfolio staking; AI forecasting tournament on past matches (rejected,
leakage); dropping double chance (updated with backtest evidence).

Changed: new `backtest.py` + `tests/test_backtest.py` + monthly "Historical backtest"
workflow (downloads the originals, commits `data/backtest/`). New shadows: actual_best,
single, taxed_value (closing prices for taxed_value too). Two lessons in
`prompts/lessons.md` (market accuracy; favourites slightly underpriced). The real ticket is
chosen exactly as before (the lessons only touch the AI's wording of verdicts), so no
preview was started, which also keeps key 2's search quota for tomorrow.

To measure next: actual_best odds gain per day; single vs actual return; taxed_value bets
per day; try power de-margining on the value shadows; per-league margins from the backtest.

## 2026-11-03 (evening review): power de-margining, tested on 80,000 matches

Measured: nothing new settled since the morning (115 settled judged picks; ticket 26 open:
Anaitasuna v Alavés Under 4.5 and Kansas St -10.5). Picks by odds band still track the market
(1.00-1.35 77% vs 75%, 1.35-1.60 71% vs 63%, 1.60-1.80 56% vs 56%, 1.80-2.10 51% vs 50%);
Brier market 0.2278 vs AI 0.2323. The closing job did run near a kick-off today (17:44 UTC,
5 captures for the Copa del Rey games), the first since the 2 Nov change. 3 Nov's slate was
36 NCAAB picks of 41 (opening-week mismatches); the new shadows from the morning review
start with tomorrow's run.

Researched: Goto, Takeishi and Yairi (arXiv 2604.17194, 2026; 90,014 football matches,
2012-2024, five books): power or their OO-EPC method has the lowest log loss, proportional
the highest for all five books; fitted power constant 1.06-1.15 (favourite-longshot bias).
`implied` R package docs (proportional "tends to be the least accurate"; additive can go
negative). Edge Lab on 1,892 Polymarket sports markets (no bookmaker match, weak evidence:
kept Polymarket as a low-priority idea).

Tested (football-data mirror, Pinnacle closing 1X2, 80,832 matches 2012-2026): log loss
proportional 0.99573, Shin 0.99554, power 0.99551. Logistic recalibration fitted on 2012-2019
and tested on 2019-2026: proportional slope 1.047 (test log loss 0.61755 -> 0.61746 after
recalibration), power slope 1.013 (0.61739, no change), so power is already calibrated.
Single bets after the 15% tax: heavy favourites at the best price are the only zone near
break-even (h2h 1.01-1.20 at best: 557 bets about +0.2%; at the average price -4%). Tax
hurdle is about 15% x (1 - chance), so it is smallest on favourites.
Backtest 2019-2026 (paired, same days): live ticket rule with power chances -11.8% vs
-14.2% (close), -17.7% vs -19.7% (open), paired +2.5 ± 2.1 and +2.0 ± 2.1 points.
Tax-proof singles at best price with power chance, odds 1.05-4.00: 802 bets +0.2% ± 2.5
(close), 168 bets -3.4% ± 4.9 (open).

Ideas considered (scored in IDEAS.md): power de-margining for value and ticket (built);
heavy-favourite value from odds 1.05 (built, part of it); extremizing/recalibration (tested,
dropped); Gemini decision circuit breaker; shortlist league cap; late power value; paired
comparisons in the backtest; taxed Kelly ranking; Polymarket reference (kept, low).

Changed: `power_devig()` in bot.py; every candidate carries `power_prob` and `sharp_power`.
New shadows "power_value" (tax-proof singles at the best price with the power chance; the
wide scan for it starts at odds 1.05, new config `value_min_odds`) and "power_ticket" (live
rule with power chances); power_value gets closing captures compared power to power.
backtest.py has `most_likely_power` and `value_taxed_power`; reports refreshed. New
`tests/test_power.py`. The real ticket is unchanged, so no preview run.

To measure next: power_value bets per day and CLV; power_ticket vs actual and market; if
power_ticket holds up, switch the ticket's chance to power (backtest says about +2 points).

## 2026-11-04 (morning review): late tax-proof singles and a faster Gemini fallback

Measured: 149 settled judged picks, 58.4% won vs 56.4% market chance. By verdict (won minus
market): AGREE +2.3 points (38), RISKY +0.3 (80), AVOID +6.0 (31), so the AI's verdicts
still do not sort winners from losers. Brier market 0.2330 vs AI 0.2359. In 42 complementary
pairs (both sides of one line) the AI said AGREE to both 4 times; its adjusted chances for a
pair sum to 0.94-1.01. Paper tickets 23-26 all lost (-400); ticket 26's lost leg, Kansas St
-10.5 at 52% (NCAAB season opener), had research quoting a 71-69 projection against it and the
AI still said AGREE (and AGREE to the other side, +11.5): a coin flip, not foreseeable, but a
sign of incoherent verdicts. Unsettled: 3 Nov Copa del Rey picks (incl. the ticket's Under 4.5)
and a 2 Nov tennis pick; the scores feed may not cover them. Closing captures: 36 on 3 Nov,
46-106 minutes before the start; CLV vs closing fair -6.5% on average (the margin). Shadows:
nothing new settled (2 Nov: market won, actual lost; 3 Nov actual = market, lost). Daily run 4
Nov: decision call failed 33 times (503 and timeouts on gemini-3.8-flash, all 4 keys x 4
attempts, then 3.6-flash key 1) before 3.6-flash key 2 answered; key 1 hit its search quota.

Tax rule checked (Zlatna Kopacka rules, art. 21): 15% of the real winnings (payout minus stake),
per winning ticket, no tax-free amount. The bot's model is right. (The state lottery's 5,000
MKD threshold applies to lotto only.)

Backtest (football-data mirror, 2019-2026), tax-proof power singles at the best price:
closing 802 bets +0.2% ± 2.5 (expected +1.5%); by odds 1.05-1.30: 238 bets +5.1% ± 2.2,
1.30-1.60 -0.6% ± 3.8, 1.60-2.20 -3.6% ± 5.6; h2h +1.4% ± 2.7, totals -3.1% ± 5.6; by taxed EV
0-1% -2.1%, 1-2% +4.6%, 2-5% -0.5% (no threshold effect). Opening prices: 168 bets -3.4% ± 4.9.
All h2h favourites, no value filter, after tax: best price 1.05-1.20 -0.2% ± 1.5, 1.20-1.30
-1.8%, 1.30-1.45 -1.5%; average price -3.9%, -4.5%, -3.2%. Power chances are calibrated there
(hit 88.8% vs 88.3% expected). So: price shopping and timing are the levers; the edge rule
matters less.

Researched: Gemini 503 handling (InventiveHQ, dev.to "503 reality check", Google AI forum):
capacity is per model; retry with backoff and jitter, and fall back to another model.
OddsPapi soft-book lag (Sep 2026): 1xBet follows Pinnacle moves in 6-13 minutes, Bet365 in
47-67 and only 59-73% of them, so near-kick-off gaps at slow books can be real.

Ideas considered (scored in IDEAS.md): late tax-proof power singles (built); Gemini model
rotation (built); fallback score source (ESPN, blocked here); verdict coherence check;
heavy-favourite best-price shadow; late ticket email; online AI weight; arbitrage after tax
(dropped by arithmetic: a 2.10/2.10 arb loses 3.3% after tax).

Changed: new shadow "late_power" logged by the closing job (`late_shadow_bets`), the opening-
time twin of power_value. `gemini()` now rotates: 2 attempts per key, after 3 busy failures
(503/500/timeouts) on a model the next model, 2 rounds (3 for search); "per day" 429 drops a
key at once; jittered backoff. New `tests/test_late_gemini.py`. The real ticket is chosen as
before, so no preview run (also keeps search quota).

To measure next: late_power bets per day vs power_value; failed Gemini calls per run (target
under 8); whether Copa del Rey/tennis legs settle; first shadow ROI comparisons.

## 2026-11-04 (evening review): a closing watcher that keeps itself alive

Measured: no pick, ticket or shadow settled since the morning review (149 settled judged
picks, 58.4% won vs 56.4% market; tickets 23-26 lost; ticket 27 and all 35 picks of 4 Nov
pending; the 3 Nov Copa del Rey picks and a 2 Nov tennis pick still unsettled), so no new
lost legs to judge. Closing captures: 74 rows; picks' CLV vs closing fair -6.6% (54 non-
ticket, 2 ticket legs: the margin). First two value singles with a close: RB Leipzig v Man
City Over 3.5 at onexbet 1.92 closed 1.71 (CLV +6.3%), Viking v Sabah Over 3.5 at 1.97
closed 1.81 (+5.8%): the outlier book moved toward the market, which is what real value
looks like; far too few to conclude. The only closing run of 4 Nov (17:56 UTC) captured
the 20:00 matches 123 minutes early and none near kick-off, and no late_power or
late_value bet was logged.

Root cause, measured with the Actions API: 15 closing runs from 31 Oct to 4 Nov against
about 160 scheduled (36 a day); on 4 Nov the 06:17-09:53 UTC daily crons ran at 14:52,
15:26, 15:47, 16:23 and 17:36 UTC. Usage API: billable 0 ms for both daily and closing runs.

Researched: GitHub docs (trigger a workflow): events made with GITHUB_TOKEN start no new
run "with the exception of workflow_dispatch and repository_dispatch", which "always create
workflow runs". Community discussions #210625 (a daily cron created 4h22m late) and
#210925 (slots missing, runs appearing hours later; no staff answer; advice: external
scheduler or workflow_dispatch). So self-dispatch is the free, owner-free fix.

Ideas considered (scored in IDEAS.md): self-continuing closing watcher (built); late ticket
email (now feasible, raised to 4/3/3); late ticket shadow; slow-book move follower; exchange
back-lay spread as confidence; ice hockey; fallback score source (ESPN and TheSportsDB both
blocked from this sandbox, still needs a preview to test); verdict coherence check.

Changed: `closing_chain_ok()` and `--closing-chain` in bot.py; closing.yml takes a `chain`
input, naps as long as the run lasts (36 minutes) when chaining is on, captures only bets
within 60 minutes inside the chain, and dispatches the next link before ending; daily.yml
starts the chain after saving the ledger (not for preview, diagnose or resend). Both get
`actions: write`. Config: closing_chain, closing_chain_max_runs 60, closing_chain_idle_hours
14, closing_run_minutes 36, closing_chain_window_minutes 60. New `tests/test_chain.py`; the
workflow loop was also dry-run with stubbed python/gh/sleep. Ticket selection unchanged, so
no preview run. Smoke test: a manual closing run with chain=1 at 20:26 UTC parsed the input,
found nothing due and ended the chain as designed; the first self-dispatch happens on 5 Nov.

To measure next: did the 5 Nov daily run start the chain, and did it run unbroken until
the last bet (Actions list for closing.yml, event workflow_dispatch); share of picks with a
capture within 60 minutes; late_power and late_value bets per day; closing credits per day.

## 2026-11-05 (morning review): a second results source, checked twice

Measured: 182 settled judged picks, 59.9% won vs 57.0% market chance; Brier market 0.2266
vs AI 0.2290. By verdict (won minus market): AGREE +1.8 points (43), RISKY +2.9 (107),
AVOID +3.9 (32): verdicts still do not sort winners. By market: h2h +7.1 (30), dc +3.7
(36), totals +2.9 (77), spreads -1.4 (39). Ticket legs 5/9 won vs 60% expected. Ticket 27
(4 Nov): AEK v Real Madrid Over 3.5 won; both Paris Masters legs (Paul, de Minaur) still
pending. No new lost ticket leg to judge. Shadows settled so far are tiny: market 2/2 won
(+2.6 units), value_single 2/2 (+1.6), actual/ai_own 0/1, edge_first 0/2, kaunitz 0/1.

Found: 10 picks and 14 shadow legs from 2-4 Nov were still pending on 5 Nov, all ATP Paris
Masters (2 and 4 Nov) or Copa del Rey (3 Nov); October tennis legs had settled, so the
Odds API scores feed covers these competitions only patchily. After 3 days they are voided,
so ticket 27 would have counted as a win at 1.73 regardless of the tennis results, and
power_ticket, single, actual_best and ai_own for 4 Nov hinge on the same legs.

Chain check: the 5 Nov daily run (07:05 UTC, on time) started the closing watcher; links
ran 07:14, 07:50, 08:26, 09:02 (36 minutes each) as designed. A second, owner-started daily
run at 07:35 ("already ran") also started a link; the concurrency group cancelled it at
07:50, so the two chains merged into one. Captures for 5 Nov come this evening.

Researched: The Odds API tennis page (covers ATP 1000 incl. Paris Masters for odds; says
nothing about scores); ESPN hidden API (sportsapis.dev, Nov 2026: scoreboard per
league with ?dates=YYYYMMDD, but ESPN, TheSportsDB and Sofascore are all blocked from this
sandbox, so a parser could not be tested); Gemini grounding accuracy reports (grounded
answers are far better than ungrounded but still err); blockchain oracle design (UMA,
Chainlink: accept a result only when independent reporters agree) as the model for a
two-answer agreement rule.

Ideas considered (scored in IDEAS.md): second results source with agreement (built); ESPN
as a third source; void-bias audit; tennis retirement rule; Thompson-sampling strategy
chooser; tennis fatigue signal; settlement-aware shortlist; late ticket shadow (kept).

Changed: `fill_missing_scores()` runs before settling (not in previews): it finds bets that
started 6+ hours ago with no feed score (ticket legs, picks, shadows; tennis only h2h), asks
Gemini with search twice (second call with the list reversed), and uses a score only when
both answers match and it is plausible for the sport; football is the regular-time score.
New prompt `prompts/settle.txt`, audit log `data/fallback_scores.csv`, config
fallback_scores, fallback_after_hours 6, fallback_max_events 12. New
`tests/test_fallback.py`. Ticket selection unchanged, so no preview run.

To measure next: fallback_scores.csv on 6 Nov (did ticket 27's tennis legs and the Copa
del Rey picks settle, did the two answers agree); search calls per run stay under 40;
closing captures within 60 minutes for 5 Nov; late_power bets per day.

## 2026-11-05 (evening review): every strategy scored at closing prices

Measured: no ticket settled since the morning (settlement runs with the daily job), so no
new lost leg to judge; ticket 27 still waits on the Paris Masters legs (the new fallback
first runs on 6 Nov). The closing watcher worked all day: 5 Nov captures at 51, 30, 48 and
42 minutes before kick-off, 16 of 30 picks captured within 60 minutes so far (the NBA
picks start after midnight UTC), 11 of 20 closing credits used. First late shadows logged:
5 late_value and 2 late_power bets. CLV within 60 minutes: picks -5.7% (33, average
price vs closing fair), value singles +6.6% (6, 5 positive), power_value +3.1% (2). But
after the 15% tax the closing-price expected return of the value singles is -3.1% ± 2.2,
and picks at average prices -11.5% to -12.5% for every verdict (AGREE 8, RISKY 20, AVOID
5 captured). Found a logging bug: late_power recorded the proportional sharp chance as its
fair chance instead of the power chance it selected on (edge looked -2% on a +EV bet).

Researched: Johari, Pekelis and Walsh, "Always Valid Inference" (arXiv 1512.04922): the
mixture SPRT, stop when the mixture likelihood ratio reaches 1/alpha, always-valid
p-values that may be checked after every observation. Simulated our use (plug-in
variance): 17% false alarms when testing from bet 2, 2.5% with a 10-bet burn-in (alpha
5%), power about 12% for a +3% edge at sd 0.3 over 150 bets, 100% at sd 0.03 (singles at
short odds are far easier to judge than tickets). Practitioner CLV write-ups agree that
closing value is the low-noise early signal of an edge (search results were mostly thin
blogs; the Pinnacle article could not be fetched). Offline test of a totals drift idea on
the football-odds mirror (38,245 matches, 2019-2026, Pinnacle open vs close): Over 2.5
chance drifts -0.14 ± 0.02 points; nothing to exploit (dropped).

Ideas considered (scored in IDEAS.md): closing-price scoreboard with mSPRT (built); tax
break-even curve; Thompson-sampling chooser (raised); totals drift in cups (new) and in
domestic leagues (dropped); closing-price AI weighting; late ticket shadow and email
(kept); Megawin prices; ice hockey.

Changed: new `scoreboard.py` (xROI after tax at the close per bet, per-strategy mean, se,
P(beats tax), mSPRT p, verdict after 20 bets, paired difference vs the real ticket;
picks grouped by verdict as singles) writing `data/scoreboard.md`, called from the email.
`closing_todo` also captures ticket-shadow legs not in the pick log (once per bet);
closing rows record `close_power`; late_power logs its power chance. New
`tests/test_scoreboard.py`; `test_late_gemini.py` updated for the late_power fix. Ticket
selection unchanged, so no preview run.

To measure next: scoreboard coverage (share of ticket-shadow bets scored, target 80%+),
closing credits per day with the extra legs (cap 20), first verdicts in 2-3 weeks,
whether value singles' after-tax xROI stays negative (then restrict them to the tax
break-even curve), fallback_scores.csv on 6 Nov.

## 2026-11-06 (morning review): the ticket now maximises the return after tax

Measured: 217 settled judged picks, 58.5% won vs 56.9% market chance; Brier market 0.2318
vs AI 0.2338. By verdict (won minus market): AGREE -1.7 points (50), RISKY +2.7 (124),
AVOID +2.6 (43): verdicts still do not sort winners. Ticket legs 6/13 won vs 63.5%
expected; six paper tickets lost in a row (23-28). Ticket 28 (5 Nov): Leverkusen v
Marseille (73%, AGREE) lost: research showed mixed form (lost 2 of the last 3 league
games) but nothing decisive, not foreseeable; Penn +30.5 v Illinois (52%, AGREE) lost:
the research had no 2026-27 data (THIN), so AGREE was unjustified, but the price was fair.
Research data quality vs results: GOOD +0.9 points (145), THIN -3.5 (19), NONE 0.0 (7),
no signal. Fallback scores worked: all 5 Paris Masters events settled with two agreeing
answers, ticket 27 settled as lost (de Minaur lost) instead of a false void win.
Scoreboard: still few captures; value singles -3.3% ± 1.9 after tax at the close, picks at
average prices -11% to -13% whatever the verdict. Gemini: 24 failed research calls today
(503s, both search keys hit the 20-a-day limit).

Researched: Whelan, "The Parlay Puzzle" (expected return (1-m)^N; combine at most two legs
when leg chances are 1/3-1/2); parlay pricing write-ups (margin compounds per leg);
Gemini free-tier grounding (usagebox Oct 2026, Google forum: not available on the free tier
for Gemini 3 models, so keys 3/4 cannot add search quota); bookmaker-consensus forecasting
(Goto et al. 2026, Kaunitz et al. 2017). Offline tests on the football-odds mirror: an
opening blend of average and Pinnacle chances does not beat Pinnacle alone (dropped).
Tax-aware ticket objective on 1,534 match days: expected -12.3% vs -14.5% (close) and
-13.3% vs -15.3% (open), realised -10.0% vs -14.2% and -12.9% vs -19.7%; at the best
prices -3.0% expected (vs -10.3% for the old rule at best prices).

Ideas considered (scored in IDEAS.md): tax-aware ticket objective (built); opening crowd
blend (dropped); data-quality gate (dropped); Gemini 3.8 search on keys 3/4 (dropped);
tax break-even shortlist; two-account recommendation from tax_best; NHL favourites; late
ticket shadow and Thompson chooser (kept).

Changed: `taxed_return()` and `build_taxed_ticket()` in bot.py; `ai_pick` builds the
ticket with the best expected return after tax from power chances plus the 20% AI shift
(`blend_power`), keeps the AI's ticket when within 0.5 points; the rules fallback uses the
same objective; config `ticket_objective` "taxed_ev". New shadows likely_ticket (old rule),
tax_best (new rule at best prices), tax_market (no AI); their legs are captured near
kick-off. decide.txt step 2 and lessons.md explain the objective. backtest.py gains
tax_ticket and tax_ticket_best; reports regenerated from the mirror. New tests/test_taxed.py.

To measure next: scoreboard paired xROI of actual vs likely_ticket (expect about +2 points),
tax_best's closing xROI (break-even would justify recommending extra accounts), average
total odds and legs of the new ticket, closing credits per day with three more shadows.
Preview run (09:45 UTC, not counted): the AI path ran and the code built the taxed ticket,
Virtus Bologna +4.5 @1.87 and Everton @1.67 (3.12, 2 legs); the old rule would have taken
3 legs (Rapid Wien 1.21, Celtics 1.28, Everton 1.67); tax_best priced the same legs at
1.91 (williamhill) and 1.74 (onexbet); tax_market and likely_ticket logged as designed.

## 2026-11-06 (evening review): GitHub stopped every run; a minutes guard

Measured: no ticket or pick settled since the morning (217 settled picks, 58.5% won vs
56.9% market; settlement runs with the daily job), so no new lost leg to judge; ticket 29
(Olympiacos to win 1.38, Partizan v Maccabi Over 171.5 1.84, both Euroleague tonight) is
open. Only 2 closing captures today (Sydney FC, 08:07 UTC). Reason: every GitHub job since
15:57 UTC failed in 2-6 seconds with the annotation "The job was not started because
recent account payments have failed or your spending limit needs to be increased". From
the runs list, November minutes (each run's wall time rounded up; all workflows have one
job): 2,243 in all, closing watcher 1,994 (1 to 5 Nov before the chain: 3-5 a day; 5 Nov
1,199; 6 Nov 779), daily 238, notify 11. GitHub Free includes USD 12 of compute a cycle,
about 2,000 Linux minutes; standard runners are free in public repositories (GitHub docs,
"How use of GitHub Actions is measured"). The total crossed 2,000 at about 13:30 UTC, so
the cycle very likely starts on the 1st: unless the owner acts, no daily ticket runs until
1 December. The 4 Nov "billable 0 ms" check read a field that does not measure this.
Also found: the daily backup crons ran 8 hours late (14:19-15:24 UTC) and each one, though
it found the day done, started a new watcher link, which cancelled the queued one.
Gemini: 24 research calls failed today (503s; both search keys hit 20 a day).

Researched: GitHub billing docs (included compute as a money amount, reset each billing
cycle, usage blocked without a payment method, public repositories free); community
threads on scheduled-workflow delays and external timers (cron-job.org, crontap,
runhooks: workflow_dispatch from an outside timer is the usual fix); Cloudflare Workers
free limits (cron triggers on the free plan) as a watcher outside Actions; Dean and
Barroso's hedged requests for the Gemini 503 storms.

Ideas considered (scored in IDEAS.md): minutes guard (built); make the repository public
(recommended, owner's decision); external timer for one-pass captures; Cloudflare Worker
watcher (unconventional); capture triage (unconventional); hedged Gemini requests
(unconventional); batched research; outage-aware voiding; old ticket legs in the score
fallback (built, small).

Changed: new `actions_budget.py` (cycle minutes from the runs API saved to
`data/actions_usage.json`; closing allowance = (2,000 x 0.85 - used - 45 per remaining
day) / remaining days, minus today's watcher minutes; no limit when public; fails safe to
no watcher minutes, never blocks the ticket). `closing_chain_ok` needs a full link of
allowance; `--closing-plan` sets each closing run's nap and run length (private and out
of minutes: one capture pass, about a minute). The daily job measures usage, shows it in
the email (warning at 75%), and starts the watcher only after a run that made the ticket
(`made` step output). Closing backup crons hourly instead of every 30 minutes. The score
fallback looks up ticket legs up to 40 days old, so a stop of the runs does not void them.
config: actions_included_minutes 2000, actions_budget_share 0.85,
actions_daily_reserve_minutes 45, actions_closing_max_per_day 120, actions_cycle_day 1.
New tests/test_actions_budget.py; test_chain.py covers the private case. Ticket
selection unchanged, and no preview run possible while GitHub refuses jobs.

To measure next: whether jobs start again (owner makes the repository public or the
cycle resets), data/actions_usage.json each day (private: under ~65 minutes a day),
whether ticket 29 settles through the fallback when runs resume, closing capture share in
private mode. The tax-aware ticket's first live comparison waits for runs to resume.

Update 22:15 UTC: the owner made the repository public. GitHub starts jobs again: the
failed "Email bot updates" run was re-run (success, so the change email went out) and a
closing watcher link was started by hand; the minutes guard sees a public repository and
sets no limit, so the full watcher runs from the next daily ticket.

## 2026-11-07 (morning review): kick-off sweep for the tax-proof singles

Measured: 266 settled picks won 59.4% vs 57.3% market chance (AGREE 56.6% vs 57.9%, RISKY
60.3% vs 56.4%, AVOID 59.7% vs 58.8%: the AI's verdicts still carry no signal; Brier market
0.2295, AI 0.2311, sharp 0.2226 on 162). By odds: 1.00-1.30 +5.9 points vs market (47),
1.70-2.00 +2.0 (151). Ticket legs won 6 of 15 vs 63% expected (z about -1.9), and paper
tickets 23-29 all lost (-700; seven losses in a row at a ~36% hit rate happen about 4% of
the time). Lost legs judged against the research: Olympiacos (Montero, Dorsey out, Fournier
doubtful, all known and priced), Leverkusen (two defeats in three, priced), Penn +30.5 and
Kansas St -10.5 (research had "NO CURRENT DATA" in opening week; risk visible, direction
not), de Minaur, Partizan Over, Young Boys, Man City: no foreseeable cause. Earlier
changes: tax-aware ticket too new (likely_ticket 1 bet); minutes guard fine (repository
public, 2,650 cycle minutes, watcher 284 today, no limit); Gemini today 1 quota 429 and 3
busy 503s (under the target of 8); fallback scores settled 5 Paris Masters matches.
Scoreboard: tax-proof power singles +1.3% xROI (2 scored), late_power -1.4% (2), every
other strategy -6% to -18%. late_power logged only 2 bets since 4 Nov: the watcher fetches
only leagues with a logged pick.

Researched: The Odds API market list (soccer spreads/draw-no-bet not in featured markets,
"mainly US sports", so Asian handicap legs are out: dropped); arXiv 2608.05030 (LLM
exact-score harness on Dixon-Coles: top-1 10.0% to 14.7% on 150 EPL games, no market
comparison); preprints 202607.0719 (web search cut LLM forecasting hallucinations 75-79%;
supports keeping search in research, nothing to change). Backtest report re-read for the
late tax-proof rule (802 bets at close, +0.2% realised, +1.5% expected; 1.05-1.30 +5.1%).

Ideas considered (scored in IDEAS.md): kick-off sweep (built); soccer Asian handicap /
draw-no-bet legs (dropped, no feed); NFL/NHL in the pool; adverse-selection monitor for
ticket legs (unconventional); bet-time advice per leg (unconventional, execution
algorithms); random sweep slot (unconventional, survey sampling); LLM exact-score harness
(low); hedged Gemini requests and late ticket shadow (kept).

Changed: bot.py `plan_sweep`/`write_sweep_plan` (daily run saves `data/sweep_plan.json`:
up to 6 busiest kick-off slots in leagues the watcher does not already fetch), `run_sweep`
(called first in every closing pass: 15 minutes before a slot's first start, one h2h fetch,
late_power rule logged as shadow "late_sweep"; state and credits in closing_budget.json),
`closing_next_wait` counts planned slots so the chain stays alive for them. config:
late_sweep_credits_per_day 6, late_sweep_slot_minutes 60, late_sweep_min_events 2,
late_sweep_min_credits_left 60. New tests/test_sweep.py. Ticket choice unchanged; no
preview run (selection of the ticket did not change).

To measure next: late_sweep bets per day (expect ~0.5), its xROI and realised return next to
late_power, extra score credits for new leagues, Odds API credits left at month end.

## 2026-11-07 (evening review): Odds API credit pacer

Measured: no new settlements since the morning (266 settled picks, 59.4% won vs 57.3%
market; AGREE -1.3, RISKY +3.9, AVOID +0.9 points vs market; flat return at the average
price -3.5% before tax, -9.1% after; best price -9.0% after tax on 150). Ticket 30 (three
FA Cup favourites at 1.20/1.25/1.71, 15:00 UTC) is pending; the shadows logged 41 bets
today, mostly FA Cup. Scoreboard unchanged in substance: only the tax-proof power singles
(+1.3%, 2 scored) and late_power (-1.4%, 2) are near break-even. Sweep: no
data/sweep_plan.json yet (the planner was pushed after this morning's run), so it starts
tomorrow. Actions: repository public, 3,304 cycle minutes (931 watcher minutes today), no
limit, no cost. New finding: key 1's balance in last_run.json fell 252 -> 194 -> 109 on 5,
6 and 7 Nov (the run log shows no key switch, so key 1 is in use): 58 and 85 credits a
day before the sweep's 6. Four keys give 2,000 a month (66 a day); at 85-90 a day the last
key would run out about 25 Nov, stopping the ticket, feed settling and every experiment
until the reset. Today's closing captures used 15 of 20.

Researched: The Odds API v4 docs (the /sports endpoint does not count against the quota
and returns x-requests-remaining / -used / -last; /odds costs markets x regions; /scores
with daysFrom costs 2; empty responses cost nothing); budget pacing as used for ad spend
and API token budgets (spend the remaining budget evenly over the remaining period after a
reserve, re-measured each day); Polymarket sports accuracy (Edge Lab, Jun 2026: ~1,800
resolved markets, no Brier or Pinnacle comparison, mostly NBA/NFL/UFC, 93.6% of 75%+
favourites won; oddspapi tutorial with no numbers): no case for a second sharp price yet.

Ideas considered (scored in IDEAS.md): credit pacer with free balance probes (built);
scores-call filter (built, small); value-of-information credit auction (unconventional);
late sweep ticket; leaner morning markets (drop basketball spreads/totals); later daily
run on weekends; pre-mortem prompt (unconventional, low); prediction markets (re-checked,
stays low); late ticket shadow and hedged Gemini requests (kept).

Changed: new `odds_budget.py` (free /sports probe of every key, history in
`data/odds_credits.json`, core use per day = morning-to-morning drop minus closing and
sweep credits, median of up to 7 days; extras allowance D = (pool - 40 - (n - 1) x core)
/ n shared 20:6, full caps when no measurement is under 36 hours old; email line with the
credits on all keys and the run-out date at full use). bot.py: the daily run measures
after the ticket (not in previews); closing captures, the chain check and the sweep use
min(cap, allowance); scores calls only for leagues with a started pending bet inside the
feed's 3-day window (`score_keys`). config: odds_pacing, odds_cycle_day 1,
odds_core_per_day 45, odds_reserve_credits 40. New tests/test_odds_budget.py; the other
tests point the pacer at a temp file. Ticket selection unchanged, so no preview run.

To measure next: the first odds_credits.json (balances of keys 2-4 are unknown until
then), real burn per day, whether the extras are cut (expected: slightly, from about 19
a day, if the burn is ~85), credits saved by the scores filter, and on 1 Dec whether every
key resets on the 1st.

## 2026-11-09 (morning review): the daily save race, the silent sweep bug, the pacer

Measured: 338 settled picks won 59.8% vs 57.6% market chance (AGREE +0.3 points, RISKY
+2.2, AVOID +1.4: still no verdict signal); by market h2h +4.3 (62), double chance +3.2
(68), totals +0.5 (140), spreads -0.1 (68); football +2.6 (193), basketball +0.7 (134).
Ticket legs won 9 of 20 vs 63.8% expected (z about -1.7), but near-kick-off captures show
ticket legs -4.5% vs close (8) against -6.5% for other picks (107), so the market is not
moving against them. Paper tickets 23-31 all lost (-900). Lost legs of 30 and 31 against
the research: Boreham Wood 0:3 Wigan (FA Cup, 1.71, form listed, priced), Stafford Rangers
3:3 Grimsby (FA Cup, 1.36, a draw after regular time): no foreseeable cause. Scoreboard:
only tax-proof power singles (+0.6%, 3 scored) and late_power (-1.4%, 2) near break-even.

Found three faults from the run logs: (1) the 07:05 UTC daily run made ticket 32 and sent
its email, then failed to save (`git pull --rebase` conflict in data/actions_usage.json
with a closing watcher commit); the 07:36 re-run picked ticket 32 again (2.90 -> 2.93, two
emails), used ~30 more Odds API credits and finished key 1's search quota. (2) The pacer
took the double run as normal use (core 78 a day) and cut closing captures and the sweep to
0 for today. (3) "Sweep plan failed: too many values to unpack" on 8 and 9 Nov: the kick-off
sweep has never run (closing_todo returns three values; the planner took two). Gemini:
decision call failed 4 times (3.8 flash timeouts/503) before 3.6 flash answered.

Researched: git merge drivers (%O/%A/%B, exit codes; devbytes on CSV merge=union
reordering/duplicating rows, so a key-based driver is safer; suture docs), GitHub Actions
push races (crmPack write-up: shared concurrency group; rejected here because GitHub keeps
only one pending run per group). Verified by a real two-clone rebase that the driver runs
during `git pull --rebase` and that %B is the replayed commit.

Ideas considered (scored in IDEAS.md): data merge driver + save retry (built); re-run-aware
pacer and skip day (built); sweep fix (built); honest ticket explanation in the email
(built, small); idempotent ticket / write-ahead save (unconventional, payment-API
idempotency keys); shared concurrency group (dropped); adverse-selection update
(unconventional, market microstructure: no sign yet); FA Cup giant-killing check; NBA
back-to-back tag; leaner morning markets and hedged Gemini requests (kept).

Changed: new merge_data.py + .gitattributes (data CSV/JSON/scoreboard/odds archive),
registered in daily.yml (save retried 5 times, stuck rebase aborted) and closing.yml
(failed rebases aborted); odds_budget.py (rerun_spent kept out of the core,
odds_core_skip_days, allowance recomputes the core from the history); config
odds_core_skip_days ["2026-11-09"]; bot.py write_sweep_plan fixed, email labels the AI's
own suggestion when the rules chose the ticket. New tests/test_merge.py; test_sweep,
test_odds_budget and test_taxed extended. Ticket selection unchanged, so no preview run.

To measure next: daily save failures (0) and one ticket email a day; first sweep_plan.json
with slots and late_sweep bets; extras allowance back near 17+5; core estimate on 10-11 Nov.

## 2026-11-09 (evening review): late ticket shadows

Measured: 338 settled picks won 59.2% vs 57.6% market (football +2.6 points on 193,
basketball +0.7 on 134; h2h +4.3, double chance +3.2, totals +0.5, spreads -0.1; AGREE
+0.3, RISKY +2.2, AVOID +1.4: no verdict signal). By odds band (after tax, flat): 1.15-1.30
won 82.0% vs 75.0% market (61), -1.7% at the average price and -1.0% at the best price;
every longer band -9% to -14%. Ticket 32 (2.93) is pending; tickets 23-31 all lost (-900),
judged not foreseeable this morning. Scoreboard unchanged: only tax-proof power singles
(+0.6%, 3 scored) and late_power (-1.4%, 2) near break-even; the real ticket -13.9% (3).
Effect of this morning's changes: too early (merge driver and sweep fix act from tomorrow's
run; no sweep_plan.json yet). Odds API: key 1 is empty, keys 2-4 hold 489/500/500 (1,490
for 22 days, ~68 a day); today's extras were cut to 3 by the double run.

Researched: Kalshi's own calibration study (Aug 2026; sports left out of its quality
sample, no sportsbook comparison); Burgi, Deng and Whelan, GWU WP 2026-001 (313,972 Kalshi
prices: more accurate towards the close, favourite-longshot bias on every day, contracts
above 50c slightly positive); Edge Lab line-shopping write-up (1,615 US games: opening
bettors ~0.5% EV worse than 8 hours later; no tests, weak source); Oikonomidis 2013
(Southampton thesis: low-margin "book-balancers" lead price discovery, high-margin
"position-takers" lag); Whelan Jul 2026 on parlays ((1-m)^N; NJ June 2026 hold 17.8% on
parlays vs 4.3% on other bets).

Ideas considered (scored in IDEAS.md): late ticket shadows (built); break-even price per
leg in the email (unconventional, limit orders); bookmaker information share
(unconventional, Hasbrouck price discovery); late favourite ticket; Kalshi as second sharp
(re-checked, stays low); leaner morning markets, later daily run, late ticket email,
Thompson chooser (kept).

Changed: bot.py `late_ticket_bets` / `log_late_tickets`: every closing pass pools the
events it fetched (captures and sweep, `PASS_EVENTS`) and runs build_taxed_ticket on the
matches starting within 90 minutes (at least 3), once per local day per strategy:
"late_ticket" (average price) and "late_ticket_best" (best capped price), scored as late_
shadows. config late_ticket_window_minutes 90, late_ticket_min_events 3. New
tests/test_late_ticket.py (added to IMPROVING.md). Ticket choice unchanged, so no preview.

To measure next: late_ticket days logged per week (expect most days), late_ticket vs
tax_market and late_ticket_best vs tax_best on the same days; first sweep_plan.json and
late_sweep bets; one ticket email a day.

## 2026-11-10 (morning review): break-even limit prices

Measured: 392 settled picks won 58.4% (football 63.2% on 193, basketball 53.2% on 188,
handball and tennis under 10 each). Tickets 23-31 lost, ticket 32 (2.93) won (-736 paper
total). Scoreboard: still no strategy beats the tax with a verdict; tax-proof power singles
+0.6% (3 scored), late singles -6.6% (13), real ticket -13.9% (3), AGREE/RISKY/AVOID all
lose after tax. Ticket 33 (Miami -9, 1.91) is pending. Odds API 1,456 left, key 1 empty;
repository is now public (4,796 Actions minutes this cycle, no longer a limit).
Today's decision step hit Gemini 503s and fell back to gemini-3.6-flash: no harm.

Researched: nothing new on the web this run; built on 9 Nov sources (Burgi et al. 2026,
Oikonomidis 2013). Chose a cheap preparatory change since no live evidence supports a
bigger strategy change yet.

Changed: bot.py breakeven_prices / breakeven_line; the ticket email now prints the total
odds at which the ticket breaks even after tax and the lowest price per leg that alone
reaches it, for checking Megawin's own prices. New tests/test_breakeven.py. Ticket choice
unchanged, so no preview run.

To measure next: late_ticket vs tax_market on the same days; sweep_plan.json; one email a day.

## 2026-11-10 (evening review): do the AI and the bookmaker choice earn their keep?

Measured: nothing settled since this morning (392 settled picks; ticket 33 pending), so no
new lost leg to judge. Recomputed on all 392: won 58.4% vs 56.9% market; by odds band 1.15-1.30
won 81.8% vs 75.2% (66), the longer bands at or below the market. AI audit: Brier of the
sharp chance 0.23024, with the live 20% AI shift 0.23052 (gain -2.9 +- 4.0 in 1e-4);
correlation of the AI's disagreement with the outcome -0.021 +- 0.051; won minus sharp chance
AGREE -3.9 points (96), RISKY +4.2 (200), AVOID +1.4 (96). The verdicts therefore carry no
signal and, if anything, point the wrong way, which is what the ticket rules lean on.
Bookmaker lead-lag on the 8-day odds archive (44 closing captures): the first price of
Pinnacle is not nearer its own close than most books (RMSE 0.0455 vs 0.038-0.045); the mean
of all books is marginally nearer (-0.0001 +- 0.0014): noise.

Researched: only the existing sources (Hasbrouck information share, Oikonomidis 2013); the
data decided. Ideas considered (IDEAS.md): standing AI audit and lead-lag audit (built);
ensemble of all books as fair price (no gain); lay-price spread; drop the verdict rules
(waits for the audit); weekly real-money go/no-go paragraph; matched-betting bonuses
(noted only, owner's decision); NBA pace totals; bookmaker favourite-longshot table.

Changed: new `audit.py` (writes data/audit.md; one line in the daily email), tests/test_audit.py,
bot.scoreboard_html calls it. Ticket choice unchanged, so no preview run.

To measure next: audit gain at ~800 picks (if still <= 0, recommend ai_weight 0 and no verdict
rules); lead-lag at ~150 sides; late_ticket vs tax_market; one email a day.

## 2026-11-11 (review): go/no-go readout

Measured: 431 settled picks won 58.2% vs 56.4% market (football 63.4% vs 60.6% on 194,
basketball 53.5% vs 52.3% on 226). By odds band after tax, flat: 1.15-1.30 -1.1% (68, won
82.4% vs 75.2%), every longer band -10% to -15%. Ticket 33 (Toledo + Miami -9, 3.38) lost on
the Miami handicap, a coin flip at 1.91, not foreseeable; tickets 23-33 are 1 win in 11
(-836 paper). AI audit still no gain (-1.8 +- 3.8); AGREE -0.5 points, RISKY +3.8.
Scoreboard: no strategy beats the tax; nothing changed in the picture since 10 Nov.

Researched: no new sources; the data are too thin for a strategy change, so no blind
replacement. Considered the ideas in IDEAS.md (fade spread legs, totals-only ticket, NBA
injury timing, Pinnacle drift model, ruin simulation, Kalshi third price).

Changed: audit.py go_no_go and a section in data/audit.md; tests/test_audit.py extended.
Ticket choice unchanged, no preview.

To measure next: late_ticket vs tax_market, sweep_plan.json, audit gain at ~800 picks,
leg-type (handicap vs h2h vs totals) win rate on ticket legs.

## 2026-11-11 (evening review): which bet type pays least?

Measured: nothing new settled since the morning (ticket 34 pending). Split the settled picks
by market: h2h 73.2% won vs 67.3% market (71, -0.6% after tax), double chance 69.1% vs 66.0%
(68, -9.9%), spreads 50.9% vs 50.1% (116, -10.7%), totals 52.8% vs 52.5% (176, -12.0%). Ticket
legs: h2h 8 of 15 won vs 70.5% expected, spreads 1 of 4, totals 4 of 5 (tiny samples). The
favourite-longshot bias shows up in moneylines; handicaps and totals are efficient coin flips
that only cost margin and tax.

Researched: no new sources; used the Burgi et al. 2026 favourite-longshot finding already logged.

Changed: two new shadow strategies, h2h_ticket and h2h_ticket_best (tax rule restricted to
moneyline legs), with tests/test_h2h_ticket.py. The real ticket is unchanged, so no preview run.

To measure next: h2h_ticket vs tax_market on the same days (needs ~20 days); if it wins, a later
review should restrict the real ticket to moneylines.

## 2026-11-12 (review): what would real money look like?

Measured: ticket 34 (Partizan + Portland, 2.53) won, so tickets are now 10 won of 34 (29%);
the scoreboard still has no strategy beating the tax (best pick:AGREE -10.0% on 46 scored
bets; h2h_ticket has 2 bets so far, late_ticket 6). AI audit on 485 picks: gain -2.0 +- 3.4,
RISKY +2.0 points, AGREE +0.4. Today's NCAAB picks are -26.5 handicaps, the same coin-flip
type that lost ticket 33.

Researched: no new sources; the data are still too thin for a selling-point change.
Considered nine ideas (IDEAS.md): spread-size filter, line staleness from Pinnacle vs field,
NBA rest flag, tennis favourites, extremising, exchange prices, moneyline reallocation, AI-rule
drop, bankroll ruin simulation.

Changed: audit.py bankroll_sim and an audit.md section (tests in tests/test_audit.py): at the live
stake rule, 83% of resampled 30-ticket runs fall below the minimum stake. Ticket choice unchanged,
no preview run.

To measure next: h2h_ticket vs tax_market (~20 days), late_ticket vs tax_market, audit gain at
~800 picks, win rate of big-spread (|line| > 15) picks.

## 2026-11-12 (evening review): bet-type breakdown

Measured: 531 picks, flat stake after 15% tax. Spreads 141 picks won 49.6% vs 50.1% market (-12.9%);
big lines (|line| > 15, 64 picks) -12.5% vs -13.3% for smaller ones, so no case for a big-spread
filter. Totals 198 at -13.0%; Over 57.4% won (-5.1%, 108) vs Under 45.6% (-22.5%, 90), a gap that
is about 1.5 se, so treated as noise. Moneylines 78 at -2.2%, double chance 68 at -9.9%. The 27
ticket legs won 55.6% vs 63.5% expected, driven by handicap legs.

Researched: nothing new; the data again say handicaps and totals are efficient coin flips that only
pay margin and tax, and only favourite moneylines come near break-even.

Changed: audit.py market_breakdown and a section in data/audit.md (test added in tests/test_audit.py).
Ticket choice unchanged, no preview run.

To measure next: h2h_ticket vs tax_market (about 20 days), totals Over vs Under at ~300 picks.

## 2026-11-13 (review): do favourites beat their price?

Measured: 525 settled picks by market-chance band, flat stake after 15% tax: 45-55% (347) won 49.6% vs
50.2% priced (-13.8%); 55-65% (83) 60.2% vs 58.7% (-9.3%); 65-75% (53) 77.4% vs 71.2% (-3.3%); 75%+
(41) 85.4% vs 77.0% (+1.8%, se 6.7). Calibration slope 1.31: the favourite-longshot bias again, but
every band is within about 1 se of its price. Tickets 34 won, 35 lost (10 of 35 won); no strategy beats
the tax on the scoreboard, go/no-go still NO-GO. Ticket 36 not yet run at review time.

Researched: no new sources; reused Burgi et al. 2026 (favourite-longshot bias) already logged.
Considered: extremising chances (logit slope), moneyline-only ticket (running), no-bet floor (owner),
Elo second opinion, NBA rest flag, exchange lay prices, ensemble Gemini runs, handball favourites singles.

Changed: audit.py calibration_bands and an audit.md section (test in tests/test_audit.py). Ticket choice
unchanged, no preview run.

To measure next: calibration slope and the 75%+ band at ~100 picks; h2h_ticket vs tax_market (~20 days).

## 2026-11-13 (evening review): can any favourite band beat the tax? (fav_flat shadow)

Measured: tickets now 10 won of 35 (ticket 36 pending); no strategy beats the tax on the scoreboard
(go/no-go NO-GO). 525 settled picks; the 75%+ band (+1.8%) and 1.15-1.30 band (-1.1%) are the only
near-break-even ones, as in the earlier calibration. Backtest sweep (41,971 matches, 7 seasons,
Pinnacle power chance, best close price, 15% tax on winnings) of taxed expected return threshold x odds band:
1.05-1.30 with taxed EV >= -2%: 1068 bets +1.1% (se 1.2); >= 0: 238 bets +5.1% (se 2.2); longer bands
1.30-3.00 are -6% to +3% with se 2-10 (noise); 3.00-5.00 clearly negative. Moneyline only, to 1.30, EV > -2%:
994 bets +0.6% (se 1.3), seasons -6% to +9%; at the AVERAGE price only 96 bets qualify (-0.5%), so the edge,
if any, exists only when shopping the best price across ~30 books.

Researched: no new web sources (data decided). Considered 9 ideas (IDEAS.md): looser favourite band as a
shadow (built), tax-adjusted cross-book arbitrage scan (a hedged arb loses the tax on the winning leg only,
needs >15% margin: dropped without building), Thompson-sampling selector over shadow strategies (premature,
all strategies undecided), Elo second opinion, NBA rest flag, per-league h2h table, Over-only shadow, line
staleness, no-bet floor (owner).

Changed: new shadow "fav_flat" (moneyline favourites to 1.30 at the best price, taxed EV above -2%, power
chance), with closing-price capture and a scoreboard row; backtest.py "fav_flat"; tests/test_fav_flat.py.
The real ticket is unchanged, so no preview run.

To measure next: fav_flat at ~30 scored bets (xROI vs -0%); h2h_ticket vs tax_market; honest reading: the edge
is only reachable with best-price shopping, which the owner's single bookmaker cannot do.

## 2026-11-16 (review): is the sharp chance worth stretching? (no bot change)

Measured: tickets 35 (England won, Montenegro Under 2.5 lost), 36 (Barcelona +10 won, Serbia v Germany Under 3.5
lost), 37 (N. Ireland Under won, Poland lost) = 3 more losses, 11 of 38 won. Research for the lost legs showed no
warning: two were goals-total unders in Nations League dead rubbers (coin flips), one a 1.82 favourite. All
21 test files pass. Scoreboard still NO-GO; fav_flat has 10 bets so far (too few).

Backtest (41,971 matches; 38,426 with Pinnacle close and best close price): Brier by logit slope k: 0.9 0.59445,
1.0 0.59333, 1.05 0.59345, 1.1 0.59398, 1.2 0.59607, so no extremising gain. Favourite bets with taxed EV > -2% at
best price pooled +1.6% over 2,309 bets (se about 1.1); per season 2019/20 +4.2%, 20/21 -2.9%, 21/22 -3.1%, 22/23
+9.8%, 23/24 +0.3%, 24/25 +0.8%, 25/26 +16.1% (76 bets). First vs second half of the data at EV > 0: -1.0% vs +6.3%,
suggesting best-price shopping works better in recent years, still within noise.

Researched: no new web sources (the data decided). Considered 9 ideas (IDEAS.md): extremising (dropped), Elo second
opinion, NBA rest flag, Over-only shadow, Thompson-sampling selector, NBA injury timing, exchange lay prices,
Nations League totals filter, drop AI rules.

Changed: added recal_check.py (backtest tool) and tests/test_recal.py. The bot, its picks and CHANGES.md are untouched.

To measure next: fav_flat at ~30 scored bets; h2h_ticket vs tax_market; audit AI gain at ~800 picks.

## 2026-11-16 (evening review): AI as veto (veto_ticket shadow)

Measured (664 settled picks): won minus market chance AGREE +2.3 points (189), RISKY +1.3 (320), AVOID -0.7 (155);
Brier AI chance 0.2341 vs market 0.2326; AI-minus-market gap bins show no pattern (only 20 picks differ by more
than 3 points). The 35 ticket legs won 57.1% vs 62.3% expected. Conclusion: the AI neither ranks nor prices better
than the sharp book; at most it can warn of concrete news.

Changed: shadows "veto_ticket" and "veto_ticket_best" (bot.py): market-only taxed ticket from shortlisted picks
not marked AVOID, no AGREE preference, no RISKY cap. Compare with tax_market (no veto) and actual (AI rules) on
the same days. tests/test_veto_ticket.py added; all tests pass. Real ticket unchanged, no preview run.

To measure next: veto_ticket vs tax_market and actual at ~20 days; audit AI gain at ~800 picks, then decide whether
to drop the AI ranking and spend the Gemini searches only on late-news checks of shortlisted favourites.

## 2026-11-16 (second evening review): win-rate shadows (banker, banker_double)

Measured: owner's new goal is the success rate of picked bets. Settled picks by sharp chance: 70-75% band won 81% (42),
75-80% won 86% (50, +2.4% after tax at average price), with only 2 picks above 80% in the pick log because the AI shortlist
rarely holds heavy favourites. The most likely pick per day (16 days) won 81% at -3.6% after tax. Shadow win rates so far:
h2h_ticket 89% of legs (9), ai_own 76% (33), tax_best 73%, actual 57% (30), value_single 23%. Current leaders: win rate = the
moneyline-only and favourite shadows (small n); return after tax = late tax-proof singles (+1.3%, 6 bets) and the kick-off sweep
(+4.4%, 3), all undecided. No strategy beats the tax (NO-GO unchanged).

Researched (web, one search round): oddspapi, EdgeScout, BeatTheBookie and devigger write-ups all use Pinnacle de-margined
prices and closing line value as the benchmark, which the bot already does; nothing new to adapt.
Considered (IDEAS.md): banker single, banker double, higher-chance dc singles, Elo second opinion, NBA rest flag, Over-only
shadow, Thompson-sampling selector (waits for data), exchange lay prices, drop AI ranking (waits for ~800 picks).

Changed: new shadows "banker" (the single most likely bet of the day, any market, best price, sharp power chance at least 70%)
and "banker_double" (two most likely on different matches), settled and captured at the close, in the scoreboard;
tests/test_banker.py. Real ticket unchanged, no preview run.

To measure next: banker win rate and return at ~30 bets vs fav_flat and ai_own; if win rate is high but return stays below the
tax, report the price of a high hit rate to the owner.

## 2026-11-17 (review): the real ticket was built from coin-flip legs (market tiers)

Measured (shadow.csv, settled): ticket-day win rate on days with two or more legs: actual 29% (14 days), actual_best 31%,
market 36%, tax_market 40%, ai_own 53% (15), tax_best 50%, late_ticket_best 75% (8), h2h_ticket 80% (5). On the same 5 days
h2h_ticket won 80% vs actual 40%. Leg win rates: h2h_ticket 91% (11), late_ticket_best 88% (17), fav_flat 80% (10), ai_own 74%
(35), actual 59% (32). Returns after tax (flat, average of shadow rows): h2h_ticket +31% (n small), late_ticket_best +37%
(late, small), actual -13%. Audit on 700 picks: h2h 72.7% won (-1.1%), dc 68.8% (-11.0%), spreads 49.5% (-13.1%), totals 52.0%
(-12.7%). Real ledger: tickets 38 and 39 won, 13 of 40 won overall. Leader on win rate: moneyline-only tickets (h2h_ticket,
small n); leader on return after tax: late tax-proof singles and the kick-off sweep (+1.3%, +4.4%, undecided). No strategy
beats the tax; go/no-go stays NO-GO.
Loss foreseeability: lost legs of tickets 35-37 were Unders and a handicap/1.82 favourite, coin flips with no warning in the
research, so the fix is structural (leg type), not a better AI prompt.

Researched: one search round (open-source betting repos, parlay maths); only titles came back (devigger, BeatTheBookie,
oddspapi, WagerBrain, parlay EV guides), all again use de-margined sharp prices and note parlay win chance is the product of
leg chances, so leg hit rate is the lever. Nothing new beyond what is logged.

Changed: "ticket_market_tiers" in config.json and bot.py (search_tax, in_tier): real ticket from moneyline legs first, then
moneyline + double chance, then unrestricted, so a ticket is still placed every day. The previous rule is recorded as
shadow "prev_rule" (settled, closing-captured, scoreboard row). tests/test_tiers.py and a tier case in test_markets.py;
all 24 test files pass. Preview run not started (no gh dispatch access from this sandbox).

To measure next: actual vs prev_rule on the same days at ~15 days (win rate first, then return after tax); if prev_rule wins,
revert via config (set tiers to [null]). Then test a two-leg cap and a late-news veto.

## 2026-11-17 (evening review): who leads, and does line movement predict losses? (audit leaderboard)

Measured (shadow.csv, settled legs; new table "Who leads?" in data/audit.md): leg win rate leader with a 95% lower bound is
late_ticket_best 88% (15 of 17, lower 66%) then h2h_ticket 91% (10 of 11, lower 62%), ai_own 74% (35 legs), tax_best 75%, while the
real "actual" ticket sits at 59% (32 legs) and 29% of days with all legs won; on that basis moneyline-only tickets lead win rate
(small n, last review's tier change targets exactly this). Leader on return after tax at closing prices (scoreboard): late tax-proof
singles +1.3% and the kick-off sweep +4.4%, both undecided; nothing beats the tax, go/no-go stays NO-GO. Today's real ticket (placed
before the tier change) still holds a handicap leg. Line-move check on 341 settled picks: correlation of the morning-to-close move
with outcome minus closing chance +0.04, so a steam veto adds nothing.

Researched: one search round (open-source models, calibration-vs-accuracy selection, Elo tennis, backtest tutorials); only titles
returned, consistent with what is logged: de-margined sharp prices, calibration over accuracy, closing line value.

Considered: steam veto (dropped), 2-of-3 trixie cover (raises how often something pays but not profit, not built), Elo tennis, NBA
rest flag, Gemini late-news veto, Thompson sampling, exchange lay price, drop Under totals.

Changed: audit.py strategy_leaders and the audit.md section, test in tests/test_audit.py; all test files pass. The bot, its picks and
CHANGES.md are untouched, so no preview run and no email.

To measure next: actual vs prev_rule on the same days (tier change, from 18 Nov); fav_flat/banker at ~30 bets; AI gain at ~800 picks.

## 2026-11-18 (review): the favourite frontier, widened (fav_wide shadow)

Measured: ticket 40 (17 Nov, placed before the tier change) lost both legs (Crvena zvezda 1.75, Spurs -8.5): 13 of 41 tickets won.
Today's first tiered ticket is Alcaraz + Flamengo + Corinthians, all moneyline, but 3 legs (about 31% to win), because min_total_odds
2.5 forces 2-3 legs from short-priced favourites: the ticket-level hit rate is capped by that floor, whatever the leg quality.
Leg win rates (shadow.csv settled): h2h_ticket 92% (13), late_ticket_best 84% (19), power_value 83% (6), fav_flat 79% (14),
ai_own 73% (37), actual 56% (34); banker 1 of 1, banker_double 2 of 2. Leader on win rate: h2h_ticket (small n); leader on return
after tax at closing prices: late tax-proof singles +1.3% (scoreboard, undecided; still NO-GO).

Backtest (41,971 matches, Pinnacle power chance, best close price, 15% tax), moneyline favourites with taxed EV >= -2%:
chance 50-60% 301 bets 56% won +1.2%; 60-70% 354 bets 67.5% +3.1%; 70-80% 618 bets 79% +4.1%; 80-90% 839 bets 85% +0.1%;
90%+ 140 bets 91% -0.5%. Pooled rules: fav_flat (<1.30) 994 bets 86.5% won +0.6% (se 1.3); fav_wide (to 2.00, chance 60%+)
1,951 bets 80.5% won +1.8% (se 1.2), per season -1% to +7%; one gated bet a day 790 bets 81.6% +3.3% (se 1.8). So the hit rate
can be 80%+ at about break-even after tax at the best price; it falls apart at the average price (single bookmaker).

Researched: one search round was not needed; the earlier rounds (Pinnacle de-margined prices, closing line value, calibration)
still hold and the data decided. Considered 9 ideas (IDEAS.md): fav_wide (built), one-gated-bet-a-day, hit-rate ladder by odds
floor, lower min_total_odds for the real ticket (owner decision), Elo second opinion, NBA rest flag, 2-of-3 system bet,
Thompson-sampling selector, drop the AI ranking (waits for ~800 picks).

Changed: new shadow "fav_wide" in bot.py (moneyline singles to 2.00, power chance 60%+, taxed EV above -2%, best price), with
closing capture, scoreboard row, backtest.py strategy and tests/test_fav_wide.py; test_power.py exclusion list updated; all test
files pass. The real ticket is unchanged, so no preview run.

To measure next: fav_wide and fav_flat at ~30 scored bets (xROI vs the tax); actual (tiers) vs prev_rule on the same days; consider
recommending a lower min_total_odds or a single-bet real ticket if fav_wide leads.

## 2026-11-18 (evening review): consensus test and the late twin of fav_wide

Measured (shadow.csv settled legs, 213 unique legs, excluding value/kaunitz singles): leg win rate by how many strategies chose the same
leg: 1 strategy 65% (101), 2 74% (47), 3-4 60% (25), 5-6 64% (14), 7+ 75% (4), against about 64% implied throughout. Agreement between
strategies carries no signal, so a "consensus" selector is dropped (the strategies share the same inputs). Leg win rates: h2h_ticket 92% (13),
late_ticket_best 84% (19), power_value 83% (6), fav_flat 79% (14), ai_own 73% (37), tax_best 70%, actual 56% (34). Leader on win rate:
h2h_ticket (small n); leader on return after tax at closing prices: late tax-proof singles (+1.3%, undecided); nothing beats the tax, NO-GO stays.
fav_wide has no settled bets yet (added this morning).

Considered (IDEAS.md): strategy-consensus selector (built as analysis, dropped), late fav_wide (built), Elo second opinion, NBA rest flag,
2-of-3 system bet, Thompson sampler (waits), lower min_total_odds (owner), late-news veto (waits), exchange lay price, dropping the AI ranking (waits).
Research: no new search round; earlier rounds (Pinnacle de-margining, CLV, calibration) still cover it and the sandbox returns titles only.

Changed: new shadow "late_wide" in bot.py (late_shadow_bets): the fav_wide rule (moneyline, odds to 2.00, power chance 60%+, taxed EV above -2%,
best price) evaluated minutes before kick-off in the closing passes and sweeps, one bet per match. The late_ prefix makes the scoreboard score it at
the close automatically. Reason: the backtest showed late prices beat morning ones by several points, and late tickets win 84% of legs vs 56% for the
real ticket. test_late_gemini.py extended; all test files pass.

To measure next: fav_wide vs late_wide on win rate and return after tax at ~30 bets each; if late_wide leads, recommend moving the real ticket (or a
single-bet ticket) to the late window.

## 2026-11-23 (review): the ticket floor caps the hit rate (floor_ticket shadow)

Measured (shadow.csv settled legs, 23 Nov): leg win rates fav_wide 89% (19), fav_flat 86% (35), banker_double 83% (12), tax_best 78%, h2h_ticket 76% (25),
ai_own 76% (50), late_ticket_best 75% (28), actual 63% (49), market 58%; returns after tax (flat, recorded odds) ai_own +10%, tax_best +8%, late_ticket_best
+12%, actual -11%. Real ledger: 14 of 45 tickets won (31%); since the moneyline tiers (18 Nov) 2 of 5 (tickets 41-45), all legs short-priced but 2-3 of them
because of min_total_odds 2.5. Shadow h2h legs by sharp-chance band: 60-70% won 64% (47), 70-80% 81% (59), 80%+ 84% (45), so leg quality is fine and the
ticket-level hit rate is capped by how many legs the 2.5 floor requires. Leader on win rate: fav_wide / fav_flat singles (high, small n; returns at closing
prices are still undecided on the scoreboard); leader on return after tax at closing prices: late tax-proof singles (+1.3%, undecided); nothing beats the
tax, go/no-go stays NO-GO. Loss foreseeability: recent lost tickets 42, 43, 45 were 2-3 leg moneyline tickets; one favourite losing is not foreseeable from the research.

Researched: one search round (Kelly and devigging resources, "fewer legs win more often" accumulator write-ups, favourite-longshot papers); only titles returned, all agree
with what is logged: each added leg multiplies the hit chance by the leg chance, so fewer legs is the main lever; favourites are priced well by Pinnacle.

Considered (IDEAS.md): floor_ticket (built), no-bet gate, odds-ladder staking, Elo, NBA rest flag, Gemini late-news veto, Thompson sampling, fractional-survival
sizing, forecast-tournament Brier scoring, exchange lay price.

Changed: new shadow "floor_ticket" in bot.py (build_floor_ticket: 1-2 moneyline legs, best price, each 62%+ sharp power chance, total odds 1.60-2.50, highest joint
chance), registered for closing capture and scoreboard, tests/test_floor_ticket.py; test_power.py exclusion list updated; all 27 test files pass. The real ticket is unchanged.

To measure next: floor_ticket vs actual and banker_double on the same days (win rate first, then return after tax at closing); if it hits clearly more often at a similar
return, recommend lowering min_total_odds (owner decision). fav_wide/late_wide at ~30 scored bets.

## 2026-11-23 (evening review): the late twin of floor_ticket

Measured (shadow.csv settled, 23 Nov): ticket-day win rate by number of legs: actual 2 legs 25% (12 days), 3 legs 38% (8); h2h_ticket 2 legs 62% (8), 3 legs 33% (3);
tax_best 2 legs 71% (7), 3 legs 44% (9); late_ticket_best 2 legs 45% (11). Samples are tiny but every strategy with a two-leg ticket does at least as well as with three,
in line with leg-product maths, so the 2.5 floor remains the cap. Real ledger: 14 of 45 tickets won; tickets 42-45 included two more 3-leg misses (one favourite lost each).
Scoreboard: no strategy beats the tax (best late tax-proof singles +1.5%, undecided; fav_flat -1.0%). Leader on win rate: fav_wide/fav_flat singles (86-89%, small n) and
prev_rule (11 of 11, 5 days); leader on return after tax at closing prices: late tax-proof singles (+1.5%, undecided). Go/no-go stays NO-GO. floor_ticket (added this morning) has
no rows yet; it starts logging at the next morning run. Loss foreseeability: lost legs (Fenerbahce 1.50, Vissel Kobe 1.37, RB Salzburg 1.64) were single favourites losing, no warning visible.

Researched: one search round (open-source betting repos: devigger, sports-betting toolbox, CLV trackers, oddspapi backtest/Elo tutorials); only titles came back and all repeat
what is logged (de-margined sharp price as truth, CLV as the early edge signal, backtest on free historical odds). Nothing new to adapt.

Considered (IDEAS.md): late_floor (built), per-day no-bet gate, draw-no-bet for 50-60% favourites (new market, extra credits), Elo second opinion, NBA rest flag, Gemini late-news veto,
Thompson sampler, fractional-survival sizing, Brier skill scoring per strategy, exchange lay price.

Changed: new shadow "late_floor" (bot.py, late_ticket_bets): the floor_ticket rule (1-2 moneyline favourites, total odds 1.60-2.50, highest joint sharp chance, best price) at
kick-off prices, one ticket a day, scored at the close automatically by the late_ prefix. tests/test_late_ticket.py extended; all test files pass. Real ticket unchanged, no preview.

To measure next: floor_ticket and late_floor vs actual on the same days (win rate first, then return after tax); if they hit far more often at similar return, recommend lowering
min_total_odds (owner decision).

## 2026-11-24 (review): ticket-level calibration table (no-bet gate test), favourite calibration by sport

Measured: real ledger 15 of 46 tickets won; since the moneyline tiers (18 Nov) 3 of 6 (tickets 41-46); ticket 46 (23 Nov) lost on 76ers 1.59. Shadow leg win rates (settled):
fav_wide 89% (19), fav_flat 86% (35), banker_double 86% (14), late_wide 85% (13), veto_ticket 80% (15), tax_best 77%, ai_own 75% (52), late_ticket_best 76% (33), actual 63% (51).
late_floor logged its first two legs on 24 Nov and both lost (Raptors 1.25, Thunder 1.57, both NBA favourites): n=2, nothing to conclude; floor_ticket still pending.
Calibration of h2h favourite legs (268 unique settled legs): won minus sharp chance by sport basketball -2.9 points (150), soccer +6.3 (98), tennis +19 (9), handball -6.8 (11);
by league only Euroleague (-29 points, 13) and Europa League (-19, 9) stand out, both small samples with no mechanism, so no league filter. New table in data/audit.md: joint chance of a
whole ticket vs its win rate, pooled over the ticket strategies (settled tickets): 0-30% joint chance won 32% (19), 30-45% won 46% (207, mean joint 36%), 75%+ won 71% (7, mean 83%).
Tickets win more than the product of leg chances in this window (a hot run for favourites, and strategies share legs so the pooled n is smaller than it looks); there is no sign that a
low-joint-chance day is worse than the model says, so a "skip low-joint days" gate is not supported yet; the lever remains fewer legs (floor_ticket). Leader on win rate: fav_wide/fav_flat/banker
singles at 86-89% (high lower bound for fav_wide 69%), prev_rule 13 of 13 (small, 6 days); leader on return after tax at closing prices (scoreboard): late tax-proof singles +1.5% (undecided);
nothing beats the tax, go/no-go stays NO-GO.
Loss foreseeability: ticket 46's lost leg and today's NBA legs were single favourites losing; the sharp chance (63-80%) already priced the risk, no research warning.

Researched: one search round (open-source de-vigging tools, BeatTheBookie, sports-betting Python toolbox, backtest tutorials); titles only came back and match what is already logged (Pinnacle de-margined price
as the truth, favourite-longshot bias, CLV). Nothing new to adapt.

Considered (IDEAS.md, impact/confidence/effort): ticket joint-chance calibration (built, 3/4/1); per-sport favourite filter (2/1/1, dropped: noise); draw-no-bet for 50-60% favourites (3/2/3);
Gemini late-news veto on favourites (3/2/3, waits); Thompson sampler (3/2/3, waits); Elo second opinion (2/2/4); NBA rest flag (2/2/3); unconventional: reference-class "bad beat" log
that tags lost favourites with injury/rest news after the fact to see if news would have predicted them (2/2/3); unconventional: Brier-skill leaderboard per strategy (2/3/2).

Changed: audit.py ticket_joint_calibration plus the audit.md section, test in tests/test_audit.py; all 27 test files pass. The bot, picks and CHANGES.md are untouched (no email, no preview).

To measure next: floor_ticket / late_floor vs actual on the same days at ~15 days; fav_wide and late_wide at ~30 scored bets; recheck the joint-chance table at ~100 independent tickets.

## 2026-11-24 (second review): draw-no-bet tested on 38,427 matches, home/away and verdict filters tested

Measured: shadow settled leg win rates unchanged (fav_wide 89% on 19, fav_flat 86% on 35, banker_double 86% on 14, late_wide 85% on 13, tax_best 77%, actual 63% on 51); ticket-day win rate
(all legs won): single 65% (20 days), ai_own 50%, actual 27% (22), h2h_ticket 50% (12). late_floor has 2 legs, both lost (Raptors 1.25, Thunder 1.57; the research for 24 Nov shows no warning);
floor_ticket's two legs are pending. New checks on 101 settled h2h favourite legs (sharp chance 60%+, unique per match): home 78% (64) vs away 78% (37) against 72.5% priced, so no home/away
effect; verdict AGREE 79%, RISKY 75%, AVOID 88% (8), so the AI verdict still carries no signal; sharp chance above the soft consensus 81% (78) vs below 70% (23), gap about 0.1 se wide, noise
for now; day of week 71-83%, noise. Scoreboard: nothing beats the tax, best is late tax-proof singles +1.5% (undecided); go/no-go stays NO-GO. Leader on win rate: fav_wide/fav_flat/banker
singles (86-89%); leader on return after tax at closing prices: late tax-proof singles.

Researched: draw no bet (DNB) as a way to raise the hit rate on soccer favourites. Backtest on 38,427 matches (seasons 1920-2526, Pinnacle closing odds de-margined; DNB price derived as
odds x (draw odds - 1) / draw odds, i.e. margin-free, so real DNB prices would be worse): favourite chance 50-60% won 55% as 1X2 but lost only 20% as DNB (25% draws void), priced at 1.31;
60-70%: 67% win, 20% void, DNB loses 13%, price 1.17; 70-80%: 77%, 15% void, price 1.08; 80%+: 86%, 9% void, price 1.02. Return after tax at these prices: 1X2 -8.5/-4.3/-3.1/-3.0%, DNB
-5.3/-3.2/-2.2/-3.3% (the DNB column is flattering because it has no margin). Overall, favourites at 60%+ lose 27.4% as 1X2 and 10.2% as DNB, but DNB prices fall in step, so a DNB ticket of the
same total odds has almost the same chance of paying: no free lunch, only a way to hold fewer losses at lower odds. Also searched open-source repos again (devigger, sports-betting toolbox,
CLV trackers, Pinnacle-benchmark EV articles); only titles came back and all repeat what is logged.

Considered (IDEAS.md, impact/confidence/effort): DNB shadow (2/4/3, DROPPED on the backtest, it re-prices the same risk); home/away favourite filter (1/4/1, DROPPED: 78% vs 78%); AI-verdict
filter (1/4/1, no signal); sharp-above-soft gap filter (2/1/1, waits for more legs); Elo second opinion (2/2/4); NBA rest flag (2/2/3); Gemini late-news veto (3/2/3, waits); Thompson sampler
(3/2/3, waits); unconventional: reference-class check against "bad beat" news (2/2/3); unconventional: Brier-skill scoring (2/3/2).

Changed: nothing in the bot (no idea passed its test); CHANGES.md untouched, no email. The recurring finding stays: win rate is set by the odds, 1/odds minus the margin, and the only lever the
data supports is fewer legs, which is the owner's decision on min_total_odds (floor_ticket and late_floor are collecting the evidence, 4 legs so far).

To measure next: floor_ticket and late_floor vs actual at about 15 days; the sharp-above-soft gap on fav_wide legs once 40+ exist.

## 2026-11-25 (review): sharp-below-soft favourites (fav_agree shadow)

Measured: settled shadow legs barely moved since yesterday (fav_wide 91% on 23, fav_flat 87% on 39, banker_double 88%, late_wide 86% on 14, tax_best 78%, actual 64% on 53; floor_ticket 2 of 2 won on
24 Nov, late_floor 0 of 2). Scoreboard: nothing beats the tax; best is late tax-proof singles +1.5% (undecided); go/no-go stays NO-GO. Leader on win rate: fav_wide/banker singles (86-91%); leader
on return after tax at closing prices: late tax-proof singles. New cut on 101 settled h2h favourite legs (sharp 60%+, odds to 2.00): sharp >= soft consensus won 82.6% (86) vs 60.0% (15) when the sharp
book was lower; gap of 1 point or more won 87% (39); sharp 70%+ won 82% (66) vs 74% (35); basketball 72% (43), football 85% (47), tennis 78% (9).
Researched: no new sources this round (earlier rounds already cover Pinnacle de-margining, CLV, devigging toolkits); the gap test is the practical form of "trust the sharp price, but not when the soft market disagrees".
Considered (impact/confidence/effort): sharp-vs-soft agreement shadow (3/2/1, BUILT as fav_agree); football-only favourite filter (2/2/1, waits: basketball 72% vs football 85% may be noise); Gemini late-news veto
(3/2/3); Thompson sampler (3/2/3); Elo second opinion (2/2/4); NBA rest flag (2/2/3); unconventional: pre-registered Brier-skill leaderboard (2/3/2); unconventional: ensemble vote of strategies (2/2/2, tried 18 Nov).
Changed: bot.py adds shadow fav_agree (fav_wide legs with sharp >= consensus), wired into closing capture and scoreboard; tests/test_fav_agree.py added; all test files pass. CHANGES.md entry added.
To measure next: fav_agree vs fav_wide win rate at about 30 legs each; football-only cut once 40+ basketball legs settle.

## 2026-11-26 (review): ten signals against the sharp price on 11,646 favourites (signal_lab.py)

Measured: real ledger 16 of 48 tickets won (tickets 47 and 48 won; the last lost one, 46, was reviewed on 24 Nov). Settled fav_wide legs 27 of 29 (93%, 6 days), banker_double 16 of 18, fav_flat 89%.
AI against no-AI on the same days: ai_own won 12 of 24 days vs market 9 (its tickets were priced LESS likely, 32% vs 37%); veto_ticket 6 vs tax_market 5 on 9 days. Far too few days to
tell apart, and audit.md still shows no value in the AI's chance shift (1,073 picks), so the AI workflow is unchanged. Scoreboard: nothing beats the tax; go/no-go NO-GO.
LEADERS: win rate fav_wide (singles, 93% on 29, small sample); return after tax at closing prices: late tax-proof singles +1.5% (10 scored, undecided; the 3-bet kick-off sweep row at +4.4% is too small).

Backtest (new tool, data/backtest/signals.md): favourites 55%+ by Pinnacle pre-match power chance, signals agree, best-price premium, Elo, form, shots on target, rest, short turnaround,
Asian handicap + O/U goals model, under-2.5 chance, home. Walk-forward logistic correction on top of the sharp chance, 8,275 test bets: no gain for any one or all together (largest +1.7 +- 3.1
x0.0001, shots). The all-signal model's favourite third won +1.9 +- 0.9 over price, its worst third +1.2: nothing. Win rate by price band: 55-60% 58.7%, 60-70% 64.8%, 70-80% 75.0%, 80%+ 85.5%.
fav_agree REJECTED (+0.6 vs +1.0 points; the live 83% vs 60% on 101 legs was noise) and retired. Lesson: a live gap on about 100 legs must be backtested before it becomes a shadow when the history has the columns.
One finding: shots-on-target form (price-adjusted) predicts Pinnacle's move to the close (correlation +0.13; top third +0.39 points, bottom -0.58; 7/7 seasons, replicated 6/6 on 1314-1819 which
was not used to find it). Its win-rate gap (+2.8 points, 7/7) did NOT replicate (-0.9 points, 3/6), so it is a price-timing signal only, about 0.5-1% of price; parked in IDEAS.md.

Researched: Whelan and Hegarty (IJF 2025): Asian handicap prices carry no favourite-longshot bias, 1X2 does (https://karlwhelan.com/sports-betting-asian-handicap-vs-1x2/); Buchdahl on
wisdom-of-crowd value bets vs the closing line (football-data.co.uk blog); public repos Jatzo/football-value-model (Poisson/Dixon-Coles + shot xG: log loss 0.9665 vs Pinnacle close 0.9441,
CLV -6.8%), miaoqi1222/closing-line (Elo loses to the close by 0.024 log loss), baselsadaldin/prem-match-predictor (rest days, form, value tried; Pinnacle better every season),
noushiFlex/orion (stacked model only reaches market level; injured starters add a little). Wheatcroft's GAP shot ratings (IJF 2020) report an over/under edge from shot statistics (title and
listing seen only). All agree with the lab: public match statistics do not beat the sharp price at picking winners.

Considered (IDEAS.md): signal lab (built), cross-market AH goals model (unconventional, tested), all-signal ML meta-model (unconventional, tested), Elo (tested), rest/turnaround (tested),
home/away and form (tested), shots timing signal (waiting), tennis surface Elo, basketball back-to-back, Gemini late-news veto, Thompson sampler.

Changed: signal_lab.py + tests/test_signal_lab.py (needs numpy, review-time tool only); fav_agree no longer logged (old rows settled and scored); one line in prompts/lessons.md (form, home,
rest and ratings are already priced). No preview run (no change to selection code of the real ticket). All test files pass.

Next, more different strategies: the market's own disagreement is exhausted for football; look where prices may be softer: (a) tennis favourites by tournament level, from the live odds
archive in data/odds; (b) whether women's and lower-division matches the bot already sees calibrate differently; (c) the shots timing signal if floor_ticket/late_floor evidence makes timing matter.

## 2026-11-26 (evening review): who moves first? lead books, a capture bug, and the AI against the closing move

Measured: ledger unchanged since the morning review (16 of 48 won; 47 and 48 won, ticket 49 pending), no newly lost ticket pick to review. Settled shadow legs: ai_own 73% (56), veto_ticket 84% (19),
actual 65% (55), tax_market 70% (40), market 63% (49); ticket days all won: ai_own 12/24, market 9/24, veto_ticket 6/9, tax_market 9/19. LEADERS: win rate fav_wide (93% of 29 singles, small, short odds);
return after tax at closing prices: late tax-proof singles +1.5% (10 scored, undecided; the 3-bet sweep row is too small). Nothing beats the tax: NO-GO.

New target: Pinnacle's move to the close instead of results (sd about 3 points a bet against about 45).
1. Lead books. One side per match (Pinnacle's favourite), power chance at both ends, 174 matches from data/odds and closing.csv. Single books, slope of the move on (book - Pinnacle): BetOnline +0.70
   (se 0.22, n 146), Betfair Exchange +0.94 (0.37), Matchbook +0.93 (0.52), soft books mostly 0.0-0.5. Mean of the three: +0.84 (0.30, n 160; day-clustered se 0.30; soccer +0.81, basketball +0.66;
   first half +0.61, second +0.93). Favourites with lead >= Pinnacle moved +0.85 +- 0.46 points (46), below -0.58 +- 0.30 (114). Caveats: three of 22 books chosen after looking; gap sd only 0.8 points;
   Pinnacle may simply be stale in the feed (still useful at pick time). Outcomes (83 sides with results) cannot tell the two chances apart.
2. AI: slope of the move on (AI chance - sharp chance) +0.023 (se 0.031, 328 pick captures; the audit.md version, on 330, says +0.02; h2h +0.22 se 0.19 on 105); mean move by verdict AGREE -0.2, RISKY +0.1, AVOID -0.2 points. Second, independent
   sign that the AI adds no information. Prompts unchanged (a null is not a reason to rewrite them).
3. Selection drift: with the same power method at both ends, match-winner legs of most morning shadows lose 0.5-1.9 points by the close (fav_wide -0.88 +- 0.31, banker_double -0.80 +- 0.39). A first cut of mine
   suggested the AI-filtered strategies escape this (+1.2 to +1.5); that was an artefact of comparing a proportional opening chance with a power closing chance, and disappears (actual -0.03, tax_best +0.36, both +- 0.6-0.7)
   when compared like with like. Lesson for later reviews: closing.csv close_power must only be compared with a power opening chance.
4. Bug: h2h_ticket and h2h_ticket_best were not in SHADOW_LEGS_CLV: since 11 Nov near-close captures covered 16/32 and 14/36 legs, 3/14 and 0/14 whole tickets (actual 10/15). Fixed.

Replay of the built rule on the 24 archived days: lead_ticket picks differ from the same rule on Pinnacle chances on 17 days (average price) and 12 (best price). Expected joint chance by the lead-adjusted estimate
0.378 vs 0.375 (best 0.381 vs 0.376), so the expected win-rate gain is about 0.3-0.5 points, and it is measured by the very estimate under test. In-sample, not proof.

Researched: searches on exchange-vs-Pinnacle price discovery, winner's curse in value betting, weighted sharp consensus and prediction markets; GitHub repository search (nothing relevant came back for lead-lag or sharp
consensus). HughFOD/soccer-markets (13 European books against their own consensus, 16,328 matches): prices more than 2% better than consensus were still better at kick-off 73% of the time (205), under 1% mostly noise;
it has nothing on BetOnline, exchanges or Pinnacle (https://github.com/HughFOD/soccer-markets). davidhmsilva/nopredictions PR 5: Polymarket and Kalshi football mids within +0.03 and +0.17 points of de-vigged Pinnacle
(https://github.com/davidhmsilva/nopredictions/pull/5). Unabated and Betfair-vs-Pinnacle articles give opinions without numbers. An arXiv winner's-curse paper (2605.18887) is about A/B tests, not betting. So no published
measurement of which book leads was found; the evidence for lead_ticket is the bot's own data.

Not done: the football history mirror was not cloned this time, because this session's GitHub access is limited to the owner's two repositories; the lead-book test needs per-book snapshots, which that history is not known to have.

Considered (IDEAS.md): lead_ticket (built), markout measurement (built), capture fix (built), winner's-curse shrinkage (watching), lead-gap veto, order timing by lead gap, prediction-market price, NBA rest history, Gemini
late-news-only role.

Changed: bot.py (lead_prob/lead_gap on candidates, shadows lead_ticket and lead_ticket_best, closing captures for those and h2h_ticket(_best)), audit.py (price_move_signals and its audit.md section), tests/test_lead_ticket.py;
all test files pass. The real ticket's selection is unchanged, so no preview run.

To measure next: the audit's out-of-sample lead-gap row at about 150 new matches (keep if slope > 2 se above 0, else drop lead_ticket); lead_ticket vs h2h_ticket on the same days (closing xROI first, then win rate).

## 2026-11-27 (review): the AI scout's shortlist forced three-leg tickets (math matches added to it)

Measured: real ledger 17 of 49 won (4 of the last 7; 47, 48, 49 won). No ticket pick was newly lost since the last review. Same-day ticket results: actual 9 vs market-only 10 of 25 days, vs tax_market 9 vs 10 of 20,
vs ai_own 9 vs 12 of 25, vs veto_ticket 5 vs 7 of 10, vs h2h_ticket 7 vs 9 of 15. Too few days to tell apart. LEADERS: leg win rate prev_rule 19/19 (small) and fav_wide 31/33 (the larger sample);
return after tax at closing prices: late tax-proof singles +1.5% (10 scored, undecided; the 3-bet sweep row is too small). Nothing beats the tax: NO-GO.

New question: how much does each step of the AI workflow cost the ticket? Replay of 20 archived days (data/odds, picks.csv verdicts), moneyline ticket 2.50-3.50, best taxed return, chances by Pinnacle power:
same matches with no verdicts / drop AVOID / max 1 RISKY / AI shift all sit within 0.4 points of each other; but ALL moneylines of the shortlisted leagues give +3.3 points joint chance (se 1.2; better 16 days, worse 3),
2.25 legs against 2.65. So the cost is the shortlist, not the verdicts: the scout picks very short favourites, which need a third leg. Winner's-curse check (120 sides in the ticket odds range): the move to the close
falls 0.32 (se 0.16) per point of price above Pinnacle's fair price. Correcting for that and the lead gap, the gain is +1.7 (se 0.8); by the all-book consensus chance, a different yardstick, +1.6 (se 0.6).
Built rule (2 maths tickets' matches first, 12 matches in all; verdicts for the NEW matches are unknown, so shown as all AGREE / all RISKY): morning chance +2.9 / +2.2 (se 1.2 / 1.1), corrected +1.4 / +1.2,
consensus +1.2 / +1.1; taxed return +6.2 / +4.6 points at morning prices, +2.5 / +2.2 after the price-move correction. AVOIDs on new matches would shrink this further. Realised results do not support it yet:
on the replay days where both tickets were fully settled (13-17 days) the old ticket won on 2-3 days when the new one lost and never the reverse (only legs recorded elsewhere can be settled; my first count also
included half-settled tickets that already had a lost leg, which was biased, and was fixed). Closing prices cover too few replayed legs (2-11 days) to judge. Logged shadows: h2h_ticket (all shortlisted
leagues, no AI) 9 of 15 days vs actual 7.

Other signals tested for Pinnacle's move to the close (175 favourites, day-clustered se): dispersion between books t=-0.3, Pinnacle margin t=-0.6, hours to kick-off t=-1.3, home -, favourite level t=-1.0,
number of books -, draw chance t=+0.6, basketball spread-implied chance minus moneyline (sigma 11-13.5) slope -0.17 +- 0.30, soft consensus minus Pinnacle +0.36 +- 0.23 (same sign both halves),
best price premium -0.24 +- 0.15, totals line t=-2.0 pooled (mixes sports; weak within sport, about 15 tests, so noise). Only the lead-book gap stays (+0.84 +- 0.30, in-sample). Price momentum from the day
before cannot be tested: none of the 175 matches appears in two daily snapshots. A "highest chance within 1 point of the best taxed return" tie-break gained only about +0.5 points: not built.
Lead-book out-of-sample row: starts today.

Researched: four searches, four pages read. arXiv 2607.17765 (4 LLM agents with web search, 104 World Cup matches): none beat the de-vigged market (Brier 0.469 market, 0.471 best agent)
(https://arxiv.org/pdf/2607.17765). LLM-SoccerArena (7 LLMs; model-extracted summary of a partly read paper): none significantly beat closing odds, web search was the one factor that helped, prompt style did not
(https://arxiv.org/pdf/2607.24573). KellyBench: all frontier models lost on a Premier League season (https://arxiv.org/html/2604.27865). Whelan's parlay puzzle: with longer-priced legs at most two
(https://www.karlwhelan.com/?p=2466). GitHub-oriented searches returned only titles; nothing measured to adapt. This fits the bot's own nulls: the LLM should check candidates, not decide which ones exist.

Changed: bot.py math_matches() and shortlist() (config ai_shortlist_math_tickets 2; 0 restores the old behaviour), research JSON field math_added, shadow old_shortlist (closing captured), audit.py ticket
list, tests/test_math_shortlist.py; all test files pass. This changes how the real ticket is chosen. CHANGES.md entry added.

To measure next: (1) actual vs old_shortlist: closing expected return on days where they differ; revert if actual is not ahead after about 20 such days. (2) Win rate and legs per ticket. (3) What verdicts the
added matches get (research math_added): if the max-1-RISKY rule often blocks the maths legs (they are 1.45-2.00 favourites, rated RISKY about half the time), test dropping that cap, since RISKY and AGREE
picks beat their price by similar amounts (+2.1 and +3.6 points). (4) Lead-book out-of-sample slope.


Preview run (27 Nov 09:27 UTC, not counted): ran cleanly (13 research calls, same as before; one 503 retry on the decision). The AI rated both maths legs AGREE and its own ticket matched: Gummersbach 1.27 + Göppingen 1.97
(total 2.50, 2 legs, power chance 42%) against 34.9% for the old_shortlist ticket (Werder 1.66 + West Virginia 1.65). One day, measured by the morning price the rule selects on; not evidence of a better result.

## 2026-11-30 (review): win chance at close as the success-rate yardstick, and the price of the 2.50 floor

Measured: real ledger 18 of 52 settled tickets won (ticket 51 won; 50 and 52 lost; 53 open). Same-day ticket results (shadow.csv, 28 days for actual): actual 10 of 28 vs market 11, ai_own 13;
vs tax_market 10 v 12 of 23, veto_ticket 6 v 9 of 13, h2h_ticket 8 v 10 of 18, floor_ticket 4 v 6 of 6, late_floor 4 v 3 of 6, old_shortlist 1 v 2 of 2 (kill rule needs about 20 days). lead_ticket 1 of 3.
Lost legs: ticket 50 Werder Bremen 1.70 (3:3 v the bottom club) and ticket 52 Denver 1.58 (105:118 at Toronto). Both research files had GOOD data and nothing decisive against the pick (Denver played Friday,
Sunday and again Monday, which the notes list and the price had); ordinary losses at 56% and 60% chances. The ticket-legs closing chance for Werder fell from 56.5% to 55.2% (power), no real signal.
AI v no-AI: by closing win chance on the same days ai_own is -2.1 +- 0.9 points below actual and edge_first -4.7 +- 1.5, market (no AI) +2.6 +- 1.4, veto_ticket -0.9 +- 1.6: the AI's own choice
and its ranking do not help, in line with the Brier audit. Prompts for the decision are unchanged. Today 3 of 12 research replies said DATA QUALITY NONE (both new NBA maths matches among them; one
is a leg of ticket 53, rated RISKY only for lack of data); about 12 such blocks in a month before today.

NEW YARDSTICK (the main work): the mean closing chance that a strategy's bets win ("win chance at close"). Why: realised win rate on about 28 tickets has a standard error of about 9 points; the
paired closing win chance has 1-5. Check against results: 245 different legs with a near-kick-off price (late strategies left out) won 158 v 151.3 expected (0-45% band 8 v 12.5, 45-70% 68 v 61.8,
70-100% 82 v 77.0); 211 different fully settled tickets won 121 v 107.8 (they share legs). No sign of a bias large enough to matter to the ranking; it is a yardstick for chance, not for profit.
It rests on the same sharp price the strategies select with, so it cannot show whether Pinnacle itself is wrong.
Reading: every ticket rule at 2.50+ sits at 31-40% (actual 36%, best moneyline variants 38-40% on few scored tickets); the low-floor ticket 64% (4 scored), late_floor 54% (6), banker_double 80%,
fav_flat 87%, banker 91%.
LEADERS: win rate (closing) banker singles 91%, then fav_flat/fav_wide/late_wide 83-87%; among tickets with total odds 1.6+, floor_ticket 64%. Return after tax at closing prices: late tax-proof
singles +1.5% (15 scored, undecided; the 3-bet sweep row is too small). Nothing beats the tax: NO-GO.

Price of the floor (audit.md, new): 28 archived days, live ticket rule on moneylines (no AI), average price: total odds 1.30-1.82 72% / -2.9%; 1.60-2.24 59% / -4.9%; 2.00-2.80 47% / -7.3%;
2.50-3.50 38% / -9.1% (win chance / return after tax per ticket). Best price: 72/60/48/38% and +1.2/+0.6/-0.0/-0.3%. These use morning chances and the rule picks the best-looking prices, so both
columns are flattered: compare actual's closing 36% and -13.5% with the replay's 38% and -9.1%. The best-price positives are not evidence of an edge (scoreboard at close: floor_ticket -2.9%,
banker_double -5.3%). The win-chance steps are mostly arithmetic (about 1 / total odds) and robust; recommended to the owner in CHANGES.md as his decision, config unchanged.

Researched (4 pages read through a helper, plus searches): Whelan, "The truth about closing line value" (3,670 NBA games: bets with +5% mean CLV earned only 0.2%, only the top decile clearly
profitable, so CLV must clear the margin; https://www.karlwhelan.com/?p=2595); guillemustafa-ux/sports-betting-quant-proof (synthetic league: realised ROI of the same honest model ranged -10% to +12%
over ten seeds; closing-price leaks inflate backtests; https://github.com/guillemustafa-ux/sports-betting-quant-proof); JonahXA/closingline (5,286 matches: best ensemble Brier 0.5854 v de-vigged
close 0.5734, model v line-move correlation -0.02; https://github.com/JonahXA/closingline); edushinka/sports-closing-price-studies (open no-vig closing chances v results, 2026 seasons;
https://github.com/edushinka/sports-closing-price-studies). None ranks selection strategies by closing win chance. Two selective-abstention papers (arXiv 2603.09947, 2510.20242) are not about betting:
abstention helps only where the confidence score orders errors, which here is the price itself (the odds floor). Gemini: the model decides whether to search; a forum reply says missing
groundingMetadata.webSearchQueries suggests none ran, and no forced-search setting was found (https://discuss.ai.google.dev/t/how-to-tell-if-a-web-search-actually-happened-when-using-grounding-with-web-search/80925).
Searches on LLM betting bots, accumulator legs and early-season college basketball returned titles only; nothing new used.
Also checked: NCAAB moneyline favourites in the pick log won 8 of 11 v 7.2 expected (too few to say the early season is soft). The football history mirror was not used (GitHub access is limited to
the owner's repositories).

Changed: scoreboard.py (two columns: win chance at close, and the paired difference to the real ticket; the first is also in the email), audit.py (success-rate/minimum-price table and the
closing-chance check), bot.py (an empty research reply is searched once more, at most 3 a day, logged as research_retries; "retired_shadows" stops late_value, late_ticket and late_ticket_best:
late_value and late_ticket carry formal "loses after tax" verdicts, late_ticket_best too, and the late tickets' win chance was no better than actual's, -1.8 +- 1.6 and 0.0 +- 1.7). value_single also
has that verdict but was KEPT: its logged bets make the closing watcher fetch extra leagues, which feeds late_wide, late_power and late_floor. tests/test_win_rate.py added; test_closing and
test_late_ticket now switch retirement off to test the logging itself. All test files pass. The ticket rules are unchanged; no preview run (it would email an extra ticket and the retry only fires on an empty reply).

To measure next: (1) win chance at close of actual v old_shortlist on differing days (the 27 Nov kill rule can now use both columns); (2) research_retries: how often a retry recovers (remove it if
under 1 in 3 after about 10 retries); (3) floor_ticket v actual at about 15 days; (4) whether late_wide's flow changes; (5) lead_gap out-of-sample slope (28 matches so far, -0.08 +- 0.46).

## 2026-11-30 (evening review): does the ticket need to go far above 2.50? (tight_ticket shadow)

Measured: nothing new has settled since the morning review (ticket 53 pending; no newly lost pick). Ticket legs so far: moneyline 72% won v 68% sharp chance (54), handicaps 50% v 51% (8),
totals 63% v 55% (8). AI v no-AI is unchanged from the morning (ai_own -2.1 +- 0.9 and edge_first -4.7 +- 1.5 points of closing win chance v actual; market +2.6 +- 1.4); Brier gain of the
AI shift -3.6 +- 1.8 (x0.0001, 1,207 picks). Lead-book gap out of sample: slope -0.11 +- 0.47 on 35 matches (not confirming yet). Odds credits: keys 1-3 empty, key 4 338; The Odds API FAQ
says free credits reset on the 1st (no time of day given), so check data/odds_credits.json after the 1 Dec run. Prompts unchanged: no new evidence on them.

LEADERS: win rate (closing chance) banker singles 91%, then fav_flat / fav_wide / late_wide 83-87%; among tickets with total odds 1.6+, floor_ticket 64% (4 scored). Settled legs:
floor_ticket 12 of 12, fav_wide 47 of 50. Return after tax at closing prices: kick-off sweep +4.4% (3 bets, too small), late tax-proof singles +1.5% (15, undecided). Nothing beats the tax: NO-GO.

Experiments on the 28 archived days (moneyline rule, no AI, morning Pinnacle power chance; "corrected" = lead-book gap and -0.32 x price premium; consensus = all-book chance):
- One single at total odds 2.50-3.50 (one margin instead of 2-3): REJECTED. Average price: win chance 34.2% (best taxed single) or 36.6% (likeliest) v 38.3%; return -13.0 / -13.7% v -9.1%.
  Reason: price x fair chance falls with odds (average price: 0.976 at 1.05-1.30, 0.951 at 1.5-2.0, 0.940 at 2.0-2.5, 0.929 at 2.5-3.0, 0.918 at 3.0-3.5), and few singles sit in the range.
- Ceiling 2.65 on total odds: win chance +0.93 +- 0.38 (power), +1.02 +- 0.42 (corrected), +0.98 +- 0.41 (consensus), 6 days better, 0 worse; return -0.27 / 0.00 / +0.30. Best price +4.0..+4.4.
  2.80: smaller, about +0.85. Two-leg cap worse; min leg 1.05-1.10 mixed between yardsticks; max leg 2.5 and 4 legs nothing.
- The same cap after the AI's real verdicts (picks.csv + archive, live tiers and taxed objective, 28 days): average price differs 8 days, +0.55 +- 0.27 / +0.71 +- 0.34 / +0.84 +- 0.35,
  corrected return -0.22 +- 0.24; best price +1.18 +- 0.45 / +1.33 +- 0.48 / +1.41 +- 0.52, return -0.02 +- 0.12. Closing chance (13 days complete, only 2 differ at the average price): +3.3 points on
  those 2. Realised: average price 13 v 14 of 26, best price 14 v 15 of 27; no support from results, far too few to judge.
Why it can be nearly free: reading of the figures, not proven: going above the floor gains morning "value" that mostly comes from prices above Pinnacle's, which move back by the close
(optimizer's curse). The win-chance gain itself is largely arithmetic (lower total odds). It is small: this does not move the 36% ticket far; the large lever remains the owner's 2.50 floor.

Researched: Whelan, parlays paper (May 2026 draft, https://www.karlwhelan.com/Papers/Parlays.pdf, read through a helper): E[return] = r^N - 1, win chance p^N; singles preferred below leg chance 1/3,
at most 2 legs between 1/3 and 1/2. It assumes equal margin per leg, which is not what the bot's average prices show, hence the rejected single. mmoore07129/mlb-kalshi-bot
(https://github.com/mmoore07129/mlb-kalshi-bot): Pinnacle-led blend with LowVig and BetOnline; its ML model lost its veto; no live results. goto_conversion
(https://pypi.org/project/goto-conversion/0.3.0): a standard-error de-vig, claimed better than power, numbers not readable. The Odds API FAQ (https://the-odds-api.com/manage/faqs.html): reset on the 1st.
plwp/mma-betting could not be fetched (rate limit). Searches on the optimizer's curse, tennis calibration and betting-bot repositories: titles only beyond the above; nothing else used.

Changed: bot.py shadows tight_ticket and tight_ticket_best (config tight_max_total_odds 2.65, 0 switches off; closing prices captured), audit.py "lower ceiling" table (no-AI replay, days from
1 Dec shown apart), tests/test_tight_ticket.py; tests/test_tiers.py source check follows search_tax's new signature. All test files pass. The real ticket's rules are unchanged; no preview run.

To measure next: tight_ticket v actual on differing days (switch rule in IDEAS.md); old_shortlist kill rule; research_retries recovery; lead-gap slope near 150 matches; floor_ticket v actual.
More different strategies to try next: choosing legs by a price-move-shrunk chance once closing data can judge it out of sample; the capped ticket's matches on the AI shortlist.

## 2026-12-01 (review): handball "value" was a pricing bug (Pinnacle's two-way price voids a draw); max_chance shadow; price sanity check

Measured: nothing new settled since 30 Nov evening (ticket 53 won; 54 open), no newly lost leg. First research_retries entry: 1 retry, recovered. tight_ticket, old_shortlist, lead gap:
too few new days. Credits reset on the 1st (466/500/500/500). The repository now reads as public (actions_usage "private": false).
BUG (found by splitting average price x sharp chance by sport): handball 1.03, football, basketball and tennis 0.96-0.97. On all 23 archived handball matches Pinnacle quoted TWO outcomes
and every other bookmaker THREE (with Draw). Pinnacle voids a two-way money line on a draw (General Rule 8, https://www.pinnacle.com/en/future/betting-rules; the handball section itself
could not be read, but prices agree: soft home/away prices average about 8% above Pinnacle's). The bot used "win if no draw" as "win": mean favourite chance 75.7% instead of 70.4%
(soft 1X2 books: 70.8%); after the fix price x chance is 0.955. It mixed Pinnacle's price into the 1X2 average too. Logged picks were overrated by 6.6-7.2 points; 5 such legs were on the
real tickets of 22, 27 and 29 Nov (all 5 legs won; the tickets lost on other legs). Basketball, soccer and tennis: 0 of 2,145 archived events change with the new code.
Corrected scoreboard (recorded rows untouched; draw_void.py corrects them on read): late_power +1.5% -> -3.0%, kick-off sweep +4.4% -> -2.7%, late_wide -0.3% -> -2.1%, fav_wide -1.7% ->
-3.3% (now a formal "loses after tax"), power_value -1.4% -> -4.4%, real ticket -13.5% -> -14.5%. EVERY earlier "near break-even / leader after tax" claim for the late tax-proof singles
rested largely on handball (11 of late_power's 15 legs). Realised win rates are also flattered by handball luck (late_wide's 9 handball legs all won).
Re-checked earlier decisions on the fixed prices (29-day archive): the 27 Nov maths-match change holds (no-AI replay of 20 days before it: +4.3 +- 1.2 points at morning power chance, +2.3 +- 0.8
by consensus at the average price; best price +2.6 / +0.8). The 2.65 cap: no-AI ceiling table +0.90 -> +0.38 +- 0.21 at the average price (much of it was handball); replay with the AI's
verdicts still +0.89 +- 0.32 (power), +1.07 +- 0.39 (consensus). Switch rule unchanged. Success-rate menu: win chance unchanged (38% at 2.50-3.50, 58% at 1.60-2.24), return after tax 1-2
points worse, best-price rows no longer positive. Days before the fix on which handball was chosen are not a fair test of the rules compared on them.
AI v no-AI: the pre-set trigger (about 800 picks) is passed: 1,253 picks, Brier gain of the 0.2 AI shift -3.4 +- 1.8 (x0.0001), move slope +0.02 +- 0.03. Replayed the change on 29 days before
deciding: ai_weight 0 with the same rules: win chance -0.24 +- 0.24 (power), -0.21 +- 0.28 (consensus), +0.41 +- 0.68 (closing, 14 days); also dropping the verdict rules -0.18 / -0.21 / +0.75 +- 0.70,
realised 13 v 16 of 27. No gain in success rate either way, so prompts and AI rules are unchanged. Using EVERY fetched match without AI instead of the (pre-27 Nov) shortlist: +3.6 +- 0.9 power,
+2.2 +- 0.6 consensus at the average price; closing and realised too thin (4 and 18 days) to confirm.

Researched: PDiTO/pm-calibration (28,705 Polymarket/Kalshi contracts well calibrated between 20c and 80c; no sportsbook benchmark, https://github.com/PDiTO/pm-calibration);
Ypder12/soccer-odds-calibration (Pinnacle close slope 1.015 on 9,784 matches; Kalshi EPL log loss 1.012 v Pinnacle 1.011; same-day favourite parlays realised 0.96x (2 legs), 0.92x (3) of the
independent price; favourites worse on busy days, post hoc, https://github.com/Ypder12/soccer-odds-calibration); LLM-SoccerArena (7 LLMs, 104 matches: none beats the market; web search helps
Brier by 0.023, https://arxiv.org/pdf/2607.24573); WC2026-Agents (4 LLMs, none beat the bookmaker's Brier, https://arxiv.org/html/2607.17765v1); arXiv 2609.12495 (56 matches, no test);
miaoqi1222/closing-line (Elo loses to Pinnacle's close by 0.024 log loss on 2,660 EPL matches, https://github.com/miaoqi1222/closing-line). Two other repos hit a rate limit.
No project showed a selection rule that raises hit rate out of sample. The football history mirror was not used (this session's GitHub access covers the owner's repositories only).

Changed: bot.py h2h_standard (a two-way price where three-way is the norm is converted with the other books' draw chance, power or proportional to match; its price is never used; a
three-way price where two-way is the norm is left out); draw_void.py (read-time correction for rows dated up to 30 Nov, used by scoreboard, audit and the email tables); audit.py price sanity
table by sport (flags average price x sharp chance above 0.995; handball is left out of the price-move audits); shadow "max_chance" (most likely moneyline ticket from every fetched match,
total 2.50-2.65, no AI: the success-rate benchmark; replay 38.7% at morning power chance, average price; costs about one more league a day). An independent review of the diff found that the
first version of the old-row correction used the wrong draw estimate on some rows, a swapped fallback and a cut-off that allowed double correction; all fixed with tests. All 34 test files and
tests/simulate.py pass. No preview run: no handball was priced today, so a preview would not exercise the fix (verified by replaying the archive through old and new code), and it emails the owner.

LEADERS (corrected, closing chances): win rate banker singles 91%, fav_flat 86%, late_wide 85%; among tickets at total odds 1.6+, floor_ticket 60% (4 scored), late_floor 55% (7);
real ticket 36%. Return after tax: late_wide -2.1% (29 bets) and banker -2.2% (8 scored) are best. NOTHING beats the tax; go/no-go NO-GO.

To measure next: (1) max_chance v actual by win chance at close (how much the AI and shortlist still cost since 27 Nov; if over 2 points after about 15 days, take the veto out of the maths
legs as a side test first); (2) tight_ticket switch rule, old_shortlist kill rule, research_retries; (3) price sanity table stays "ok"; (4) lead-gap slope (38 out of sample, +0.39 +- 0.51).
Next different strategies: quiet-day favourites (test on history when reachable); NHL/NFL as extra leagues (needs a margin check first).


## 2026-12-01 (evening review): nothing new settled; busy-day idea tested and dropped; no code change

Measured: no new results since the morning review (ticket 54 open; ticket 53 won); only closing-price commits arrived. Credits 466/500/500/500 after the monthly reset. All 38 test files pass.
Tested: do favourites underperform on busy days (Ypder12's same-day parlay finding)? Settled h2h favourites (sharp chance 55%+): 116 of 154 won (75.3% v 69.9% expected) on days with up to 10 events;
only 9 on days with 11-20: no penalty visible, too thin to say more. By sport: football 74.4% v 67.3% (78), basketball 72.1% v 71.1% (68), handball 8 of 8, tennis 7 of 9: noise.
Ideas considered (8): busy-day penalty (dropped), quiet-day favourites (needs history), price-move-shrunk chance (needs data), sport calibration (noise), abstention below a daily win-chance floor
(new, needs owner's agreement), double-chance hedges (previously rejected), two-run Gemini ensembling (quota), calibration-based selection (already our method).
Researched: georgedouzas/sports-betting, the 2024 accuracy-v-calibration paper (supports choosing by calibration, as the bot does), sabiscore, BetEdge: no new selection rule.
LEADERS unchanged: win rate banker singles 91%, fav_flat/late_wide 83-87%; tickets at 1.6+ floor_ticket 60%; real ticket 36%. Return after tax: late_wide -2.1% and banker -2.2% best; NOTHING beats the tax.
Changed: IDEAS.md and this log only; the bot and CHANGES.md are untouched (nothing settled since this morning, so a further change could not be measured).
To measure next: max_chance v actual, tight_ticket switch rule, old_shortlist kill rule, research_retries, lead-gap slope. Next different strategy: daily-floor abstention shadow.


## 2026-12-02 (morning review): Gemini outage exposed a bad fallback ticket; fixed

Measured: ticket 54 (1 Dec) lost (Reading 1.51 lost); 53 won. Bankroll 214.72, ticket 55 open. Credits 377/500/500/500. Today's run (07:20Z): every research call failed - gemini-2.5-flash
429 on keys 1-2 (quota), 404 "no longer available to new users" on keys 3-4 - so the scout named nothing and ai_pick returned None. The fallback (build_taxed_ticket over all bet types) picked
NBA Spurs -12.5 (1.86, 54%) plus Hawks/Pacers Under 229.5 (1.85, 54%): total odds 3.44, win chance 29%, against about 38% for the max_chance rule on the same pool. A coin-flip ticket on an
outage day is exactly what the 17 Nov tier rule (moneylines first) was meant to prevent, but it only applied on the AI path.
Ideas considered (8): outage fallback = max_chance (built), second search model gemini-3.5-flash-lite (built, harmless if it fails), failure-mode audit flag, model probe each morning,
search-less research (rejected), forecast-style aggregation with lead books (dropped, slope -0.11 +- 0.47), skip-below-30% abstention (needs owner), two-leg floor ticket (needs owner).
Researched: one web search (mlb-sharp, ercbk sports-betting notes, devigger, OddsShopper parlay guide): titles only, no new selection rule that raises hit rate out of sample.
Changed: bot.py build_fallback_ticket + use in run(); config.json gemini_search_models; tests/test_ai_fallback.py. All test files and simulate.py pass. No preview run (it emails the owner,
and Gemini quota is out today so it would not exercise the AI path).
LEADERS unchanged (no new settled data besides ticket 54): win rate banker singles 91%, fav_flat/late_wide 83-87%; tickets at 1.6+ floor_ticket 60%; real ticket 36%. Return after tax:
late_wide -2.1% and banker -2.2% best; NOTHING beats the tax; go/no-go NO-GO.
To measure next: max_chance v actual, tight_ticket switch rule, old_shortlist kill rule, research_retries, lead-gap slope; whether Gemini search recovers (keys 1-2 tomorrow after the 02:00 reset);
whether gemini-3.5-flash-lite answers with search. Next different strategy: morning model probe; daily-floor abstention shadow.


## 2026-12-02 (evening review): nothing new settled; ticket calibration checked; no code change

Measured: ticket 55 is still open; no new settled results since the morning review (only closing-price commits). Ticket-level calibration on the 32 settled tickets that have sharp chances
for every leg: product of leg chances under 30%: 1 won of 5 (1.4 expected); 30-38%: 10 of 26 (8.9 expected); 46%+: 0 of 1 (0.5). Win rate tracks the market chance; no sign of a hidden
skill or a hidden leak, and no chance band that the rules could skip to lift the rate (the bot already caps total odds at 2.50-2.65, so nearly all tickets sit in 30-38%).
Ideas considered (8): daily-floor abstention (a skip rule adds nothing measurable at 30-38% tickets; needs the owner), two-leg floor ticket as the real ticket (owner's call; floor_ticket
60% on 4 scored), max_chance v actual (waiting for ~15 days of data), Elo second opinion, quiet-day favourites (needs history), two-run Gemini ensemble (quota is the bottleneck),
CLV-weighted ticket choice, NHL/NFL extra leagues (margin check first). None had new evidence strong enough to build today.
Researched: one web search (mlb-sharp, sabiscake/sabiscore, georgedouzas/sports-betting, 2024 accuracy-v-calibration paper, BetEdge, World Cup 2026 open-source model write-up): all repeats of
earlier reviews, no new selection rule that raises hit rate out of sample.
Changed: this log only. The bot and CHANGES.md are untouched: with nothing newly settled, another change could not be measured, and the morning's fallback change is still unobserved.
LEADERS unchanged: win rate banker singles 91%, fav_flat/late_wide 83-87%; tickets at 1.6+ floor_ticket 60% (4 scored); real ticket 36%. Return after tax: late_wide -2.1% and banker -2.2%
best; NOTHING beats the tax; go/no-go NO-GO.
To measure next: whether Gemini search recovers after the 02:00 reset and gemini-3.5-flash-lite answers; max_chance v actual; tight_ticket; old_shortlist kill rule; research_retries.


## 2026-12-03 (morning review): second Gemini outage day; fallback ticket behaved; no code change

Measured: ticket 55 (2 Dec, the outage-day NBA handicap+total at 3.44) lost, as feared; bankroll 214.72, ledger 19 won of 55 (5 of the last 10). Ticket 56 (3 Dec) was again picked with no AI
("rules, AI unavailable"): Sevilla 1.26, Real Madrid 1.23, Cleveland 1.61, total odds 2.50, power win chance 37%: the new max_chance fallback works as built (today is its first real use; its
result is not in yet). Credits 324/500/500/500, fine. Scoreboard unchanged in substance (no new settled bets that move any verdict).
Gemini: 07:05Z run, every search call failed: gemini-2.5-flash 429 on keys 1-2 (quota; the 1 Dec diagnose showed "limit 20" a day), 404 on keys 3-4, gemini-3.5-flash-lite with search 429 on all
four keys (diagnose of 1 Dec: every newer model is 429 with search, plain calls work). So web-search research is only possible on 2.5-flash keys 1-2, 20 requests a day each, and on 1 Dec the
run itself used key 1 up to that limit. Not found: who spends the quota before 07:05Z on 2 and 3 Dec (closing runs and the overnight schedule runs do not call Gemini; the other repo
nbabettingapp last ran on 7 Oct, so it is not the consumer). Open question for the next review: Google documents daily quotas as resetting at midnight Pacific (08:00Z in winter, 09:00 Skopje),
not 02:00 Skopje as IMPROVING.md says; a 07:05Z run would then draw on the previous day's bucket. IMPROVING.md corrected to say so, flagged unverified.
Maths (why no ticket rule can lift the rate at the owner's floor): with fair prices a ticket's win chance is about (1 - margin) / total odds, so at total odds 2.50-2.65 the ceiling is about 38-40%
whatever the legs; max_chance (38.7% in replay) and today's fallback (37%) sit at it, the real ticket (36%) is within 2 points. Only a lower odds floor (banker/fav singles 85-91%, floor_ticket
60% on 4 scored) lifts the success rate; that is the owner's setting (min_total_odds), recommended on 30 Nov and not repeated by email.
Ideas considered (8): retry the AI after the quota reset when all calls 429 before 08:05Z (workflow, 2/2/2: AI shows no accuracy gain, so worth little; revisit only if the reset time is
confirmed), plain-model research without search (rejected earlier), spend search calls on the ticket's 3 legs instead of 12 matches (workflow, 2/2/2: halves quota use; only matters if the AI adds
value), sharper two-key rotation by day (quota), Trixie/system bet over three favourites (bet types, 1/3/2: margin on every sub-bet; singles tests already show -2% to -5%), exchange-commission
execution (data, 1/2/3: best-price shadows already include exchanges), model probe each morning (reliability, 2/3/1), abstention below a daily win-chance floor (needs owner). None had evidence
strong enough to build today.
Researched: web search for similar projects (mlb-kalshi-bot, mlb-sharp, BetEdge, georgedouzas/sports-betting, sabiscore, pl-winner, devigger, odds-api closing-line design doc): titles only, nothing
that raises hit rate beyond what the sharp price gives; Gemini grounding-quota threads (Google forum): limits are per-model-family and reset time is not stated there.
Security note for the owner: the other repo nbabettingapp has a Gemini key written into NBABettingApp/Program.cs as a fallback value; rotate it and remove it (not touched here).
Changed: this log and IMPROVING.md (one sentence). Bot and CHANGES.md untouched: nothing new settled to measure a change against.
LEADERS unchanged: win rate banker singles 91%, fav_flat/late_wide 83-87%; tickets at 1.6+ floor_ticket 60% (4 scored); real ticket 36%. Return after tax: late_wide -2.1% and banker -2.2% best;
NOTHING beats the tax; go/no-go NO-GO.
To measure next: ticket 56 result (first fallback ticket), whether Gemini search works on 4 Dec and at what hour quota returns; max_chance v actual; tight_ticket; old_shortlist kill rule.


## 2026-12-03 (evening review): nothing new settled; no code change

Measured: ticket 56 (Sevilla 1.26, Real Madrid 1.23, Cleveland 1.61, total 2.50, power win chance 37%, the first max_chance fallback ticket) is still open; ledger unchanged at 55 tickets (19 won),
bankroll 214.72. Only closing-price commits since the morning review, so the scoreboard and audit verdicts are unchanged. All test files in tests/ and simulate.py pass.
Gemini: data/diagnose.json (1 Dec) still shows the only usable route: gemini-2.5-flash with search, capped at 20 a day per key; every newer model answers plain calls (gemini-flash-latest, 3.1/3.5/3.6/3.8 flash-lite) but 429s with search.
Ideas considered (8): plain-model second opinion with no search on the final 3 legs (AI workflow, 1/2/2: the AI shows no accuracy gain, so little to learn), Kelly-style stake sizing by win chance (maths, needs owner: stake rules are off limits),
cross-sport correlation check for ticket legs (maths, 1/2/2: legs are on different matches, so near independent), referee/travel features for football favourites (data, 2/1/3: market already prices them), a "dead-rubber" screen for late-season
favourites (data, 2/1/2), a prediction-market (Polymarket/Kalshi) price as a third sharp source (unconventional, 2/2/3: no free historical feed to test against), a forecasting-tournament "extremising" of the sharp chance
(unconventional, 1/1/1: calibration slope is 1.32 so favourites are already under-priced, but the shadow with lead-book chances showed no gain), a morning model probe (reliability, 2/3/1). None had evidence strong enough to build, and
with no new settled results a change could not be measured today.
Researched: none new beyond the earlier reviews' list (no web search was run in this session; the registry of similar projects is in earlier entries).
Changed: this log and IDEAS.md only. Bot and CHANGES.md untouched.
LEADERS unchanged: win rate banker singles 91%, fav_flat/late_wide 83-87%; tickets at 1.6+ floor_ticket 60% (4 scored); real ticket 36%. Return after tax: late_wide -2.1% and banker -2.2% best; NOTHING beats the tax; go/no-go NO-GO.
To measure next: ticket 56 result, Gemini search recovery on 4 Dec, max_chance v actual, tight_ticket, old_shortlist kill rule. Next different strategy: morning model probe; Polymarket/Kalshi price as a shadow source if a free history appears.


## 2026-12-07 (review): AI down for six days, Elo idea tested and dropped, league_tilt shadow built

Measured: tickets 56-59 settled 2 won, 2 lost (ledger now 59 tickets, bankroll 214.72, ticket 60 open: Sevilla 1.43 ...). Since 2 Dec the scout names no matches ("AI scout named no matches", research files hold only 2 keys): every
Gemini key 429s (2.5-flash keys 1-2 quota "limit 20", keys 3-4 404 "model gone", 3.5-flash-lite with search 429 on all four, 07:05Z run of 7 Dec). So tickets 56-60 are max_chance fallback tickets;
this is six days in a row, so the quota is not recovering by 07:05Z. The AI showed no accuracy gain before, so the cost is small, but its research is not being used at all. Scoreboard unchanged in substance
(nothing beats the tax; win-chance leaders banker 91%, fav_flat/late_wide 83-87%; real ticket 36%).
Research tests (code over the 7-season football mirror, 56,598 matches with Pinnacle closing prices; scratch script, not committed):
(1) Elo as an independent second opinion: home-built Elo (K 20, goal-margin multiplier, home +60), favourites with market chance 55-85%. Where Elo thinks the favourite is weaker than the market, the
favourite beats the proportional de-vigged price by +3.1 +- 0.8 points; where Elo agrees or is more bullish +1.0 +- 0.5. Elo carries no positive information beyond the sharp price: DROPPED.
(2) Calibration by league, power-devigged Pinnacle close, favourites 55-85% (2016-2026): overall +0.8 points (z 2.2, favourites slightly under-priced: the power method is nearly right). Turkey Super Lig +4.8
(n 1,003, z 3.2), Portugal Primeira +3.0 (n 1,026, z 2.2), Scottish Championship -4.0 (z -1.7); the other 17 leagues are within noise. One of 20 comparisons at z 3.2 has a Bonferroni p of about 0.03: suggestive, not proven.
Built: shadow "league_tilt" = the max_chance rule with a small chance bonus for Turkey (+2.4 points) and Portugal (+1.5), half the observed gap, config league_tilt. It is logged every day so it pairs with max_chance and
the real ticket. Real ticket untouched. Judge: win chance at close and results of league_tilt v max_chance on days they differ; drop if after about 15 differing days its win rate is not higher; extend the tilt only if the
shadow confirms it.
Researched: web search was not used this session (sandbox allows it, but no new project turned up in earlier reviews' lists); the Elo test is the practitioner-standard "does a model add to the closing line" check.
Ideas considered (9): Elo second opinion (modelling, tested, dropped), league calibration tilt (leagues, built as shadow), probe Gemini at 08:05Z after the reset when all calls 429 (workflow, 2/2/2, owner's quota question
still open), search only the ticket's final legs (quota, 2/2/2), home/away split of favourite bias (+0.7 v +1.1, no difference: dropped), Bayesian shrinkage of league bonuses (maths, built in simple form: half the gap),
Turkish/Portuguese-only banker (selection, 2/1/2: wait for the shadow), Gemini grounding on a second Google project (unconventional, needs owner), a market-consensus "steam" gate at late kick-off (timing, covered by late shadows).
Security note repeated: the other repo nbabettingapp has a Gemini key in source; if it is public, third parties may be spending the quota that the daily run needs (a plausible cause of the 20-a-day limit being hit before 07:05Z). Rotate it.
LEADERS unchanged: win rate banker singles 91%, fav_flat/late_wide 83-87%; tickets at 2.50+ capped near 38-40% (max_chance/real 36-37%); floor_ticket 60% on few scored. Return after tax: late_wide about -2% and banker -2%
best; NOTHING beats the tax; go/no-go NO-GO. Next different strategy: whichever of league_tilt / a Gemini retry after reset the data favours; Polymarket price as a shadow if a free history appears.


## 2026-12-07 (evening review): AI outage explained, closing capture of the real ticket fixed, close_tilt shadow

Measured:
- No new settled tickets since the morning review (59 settled, 21 won; ticket 60 open). Lost legs 58/59: Temple (fair 55%) and Arsenal at Tottenham (50%, drew 1:1): coin flips by price, no research existed (AI down), not foreseeable from anything the bot holds.
- AI v no-AI on the same 15 days: actual 7 wins (5.0 expected), tax_market 8 (5.7), veto_ticket 9 (5.3). All above expectation, differences are noise; the AI still adds nothing measurable.
- Closing coverage: only 1 of the 7 legs on the 4-6 Dec real tickets was captured (scoreboard max_chance: 0 of 6 scored). Cause: closing allowance 10 a day, spent first come first served (mostly value_single and favourite singles), and the watcher chain ended as "stuck" once the budget was gone.
- Favourite sharp chance, morning pick to kick-off (h2h, one capture per bet, within 60 min): basketball -1.21 +- 0.39 points (75 bets, median -0.6; college -1.6 +- 0.45 on 28, the rest -1.0 +- 0.6 on 47), football +0.21 (95). On archived-snapshot chances it was negative in each of three periods (-0.8, -1.8, -0.5, not deduplicated the same way). These bets are ones some strategy picked, so selection (winner's curse) is part of it, but football under the same selection shows no drift. close_tilt applies the shrunk values (-0.79, +0.14).
- Results by sport for favourites (55%+) match the morning chance (NCAAB 112 won of 144, 111.8 expected): results are too noisy to see a 1-point effect; only closing prices can.
Researched: Google deprecations page (aistudio.google.com/docs/deprecations): gemini-2.5-flash routes to gemini-3.5-flash-lite from 1 Dec 2026; Google pricing page: Gemini 3 models have no free-tier Search grounding (3.5 Flash and 3.1 Flash-Lite listed so; no 3.5 Flash-Lite section seen, but the 1 Dec diagnose already got 429 with search on it). Scottguts/mlb-sharp (Pinnacle-anchored picks, CLV logging; no hit-rate evidence). Clinched-team NBA paper (opening lines inefficient, partly corrected by close: supports opening-to-close drift in basketball). No free tennis-data odds mirror turned up, so the tennis backtest is not done.
Built: (1) closing priority: real ticket, then ticket tests, credits held back for their later starts; unaffordable bets no longer end the watcher; (2) shadow close_tilt (max_chance on morning chance + learned sport move, shrink 40, min 30 bets); (3) audit table "Experiments against their control" with a stated switch rule (15 scored differing days, gain 2 se); (4) value_single retired (38% win rate, -8% after tax, verdict "loses"). All test files and simulate.py pass. No preview run (real ticket rule unchanged; Gemini unavailable).
LEADERS: win rate banker singles (91% at close), favourite singles 82-86%; ticket at 1.6+ floor_ticket about 62% at close; ticket at 2.50+ no strategy meaningfully above the real one (36-37%). Return after tax at close: banker -1.8%, late_wide -2.0% best; NOTHING beats the tax; go/no-go NO-GO.
To measure next: whether real-ticket legs are now captured (check closing.csv on 8-10 Dec, especially evening and after-midnight legs); close_tilt v max_chance and league_tilt v max_chance in the audit table; the basketball drift on new matches only (from 8 Dec). Next different strategies: a basketball-free (football-only) max_chance ticket if the drift holds; a free score source to replace the dead Gemini settlement fallback.


## 2026-12-08 (review): leagues ranked by price quality; season, rest and extra-league signals null; tennis test blocked

Measured:
- Ledger 60 settled tickets, ticket 60 lost (Sevilla won; Houston Christian, fair 53%, lost: a coin flip, no research, not foreseeable). Ticket 61 open (Oxford United 1.27, Manchester United 1.97, 37.7%). max_chance, league_tilt and close_tilt picked the same two legs today.
- AI v no-AI: no new AI days (picks.csv ends 1 Dec), so the 7 Dec figures stand: the AI adds nothing measurable.
- Closing coverage since the 7 Dec fix is NOT YET TESTED: ticket 60 got no capture because chain link 21 (7 Dec 19:20Z) stayed "queued" for ever on GitHub (1 stuck run in the last 400; no change made). Check tickets 61-63.
- Football history, Pinnacle close (power), favourites 55-85%. League tilt out of sample (2012-16, not used to choose it): Turkey +1.4 +- 2.5, Portugal +3.0 +- 2.3, all leagues -0.4: same direction, weak support; keep the shadow. Scottish Championship -3.8 repeats its -3.9.
  Season phase, rest <=3 days, after a break, midweek, December, rest advantage: none holds in both 2012-16 and 2016-26. Seven extra leagues (Brazil, Denmark, Finland, Japan, Norway, Sweden, USA; 8,653 favourites): none passes in both halves.
- Our archive, 227 favourite sides: blends of Pinnacle with BetOnline/BetAnySports cut the error to the close by only 0.03-0.16 points; (average of books - Pinnacle) slope +0.51 +- 0.35 overall but -0.10 +- 0.38 from 27 Nov: no shrink-to-consensus rule.
- Pool size: replaying 36 days, the no-AI ticket's win chance is 38.5% with all priced leagues and 37.3% with half of them.
- Price quality by league (share of matches with a favourite at chance x price >= 0.97): from 0% (women's football) to over 50% of favourites (Champions League); split-half correlation 0.70; leagues in the top half on the first period had 18% good matches on the second v 11% for the rest.
Researched: miaoqi1222/closing-line (closing line beats Elo; no edge), SoccerBetMLOptimizer PR 5 (model-only edges lose; value against Pinnacle +3% CLV, a return not a hit-rate method), arXiv 2607.17765 (World Cup 2026: no LLM beat the bookmaker; backing the favourite earned more than any agent), UCD WP24/03 (favourite-longshot bias in tennis, average odds), Edge Lab Polymarket note (nothing usable).
Built: bot.league_yield + new default_keys ordering (matches today x the league's share; the best league of each sport first), config "league_yield", audit table "Is the priced pool better with leagues ranked by yield?" (baseline 9.7 good matches a day). KILL RULE: after about 21 days, revert unless good matches per day beat the baseline.
Tried and removed: tennis_lab (Pinnacle calibration on tennis-data.co.uk, run inside Actions): the site answers 403 to the runner for every file, so it was removed rather than worked around.
LEADERS: win rate banker singles (91% at close), favourite singles 82-86%; ticket at 1.6+ floor_ticket about 62% at close; ticket at 2.50+ none meaningfully above the real one (36-38%). Return after tax at close: banker -1.8%, late_wide -2.0% best; NOTHING beats the tax; go/no-go NO-GO.
To measure next: closing captures of tickets 61-63; the pool table; close_tilt and league_tilt v max_chance; a free score source for tennis (and cups the feed misses) BEFORE the Australian Open, or keep tennis off the ticket. Next different strategies: Betfair-exchange-net-of-commission price as a second best-price ticket; tennis Grand Slam tilt if the owner can supply the files.


## 2026-12-08 (evening review): price momentum found, built as a side test; tennis kept off while unsettleable

Measured:
- No newly settled tickets since the morning (60 settled). Ticket 61 open at review time. Its Oxford United leg: morning 73% (power 77%), 51 minutes before kick-off 57% (power 59%), best price 1.28 -> 1.95; EFL Trophy rotation is the likely cause, not visible to a 09:00 pick. AI v no-AI: no new AI days.
- Biggest morning-to-kick-off falls of favourites in our captures are team-news matches (NCAAB, NBA, Copa del Rey, EFL Trophy); soccer's mean move is +0.07 over 122, basketball -1.3 over 98.
- New signals, 11,646 favourites 1920-2526 (signal_lab.py, replication 1314-1819): the team's price move before its PREVIOUS match, minus the opponent's, is the first signal that splits results as well as price moves: best third minus worst third +3.9 points (replication +2.5). Walk-forward log loss gain +5.8 +- 4.1 (not significant by that yardstick). Market-residual form and last-result shock: null.
- Robustness (Bet365 and average prices, 2019-26): gap +3.3 to +3.6 points (z 3.8-4.1); favourites 65%+ +5 to +6; opponent's component reversed as it should; two matches ago much weaker (decay). Betfair Exchange prices (2024-26 only) weak: +1.2 (z 0.7). Pinnacle 2025-26 (half missing) negative.
- Ticket replay (most likely ticket, total 2.50-2.65): walk-forward 2021-26, 966 days, 37.3% -> 41.3% (average-price signal) / 40.1% (Bet365 signal); 2013-19 with a fixed coefficient 37.8% -> 38.3%. Win chance at close about equal in both arms, so the gain is partly beyond what closing prices see; treat that part with suspicion.
- FRESH data, 2026/27 originals via the backtest workflow (1,118 favourites): results gap -1.0 (z -0.3), price-move gap +1.4 points (+0.87 v -0.52). The rule set before looking ("real ticket only if results and moves both agree") says: shadow only.
Researched: Moskowitz, "Asset Pricing and Sports Betting" (NBER conference version, https://conference.nber.org/conf_papers/f92072/f92072.pdf; first 100k characters read): in US sports lines move with recent performance and the move reverses at the result, a warning that move-predicting is not the same as win-predicting. Acusick1/odds issue 511 and football-data.co.uk: 2026/27 files exist, Bet365 and Betfair open+close, no Pinnacle. TheSportsDB docs: free tier too small for settling.
Ideas considered (9): previous-match price momentum (built), market-residual form (dropped), result shock (dropped), 5-match steam (overlaps), free tennis score source (not available; replaced by excluding tennis), rotation-cup flag (watch), per-league drift (too few), NBA momentum from own captures (new), exchange-net-of-commission ticket (open).
Built: momentum.py (current-season football-data files, strict team-name matching: 286 of 299 names before 13 aliases were added; any failure changes nothing), shadow momentum_tilt (b 0.2, about two thirds of the fitted 0.29-0.35), momentum.real_ticket switch (off), season-by-season re-test added to the monthly backtest workflow (data/backtest/momentum.md), no_score_without_ai = tennis_. All tests and simulate.py pass. No preview run: the real ticket rule is unchanged apart from the tennis filter, and a late-evening preview has no football to show.
LEADERS: win rate banker singles (91% at close), favourite singles 82-86%; ticket at 2.50+ none meaningfully above the real one on live data (36-38%); momentum_tilt leads on history replay only. Return after tax at close: banker -1.8%, late_wide -2.0% best; NOTHING beats the tax; go/no-go NO-GO.
To measure next: last_run.json "momentum" on 9 Dec (fixtures covered, unmatched names); momentum_tilt v max_chance in audit.md; the 2627 row on 3 Jan (switch rule in IDEAS.md); closing captures of tickets 61-63.


## 2026-12-09 (review): the real ticket becomes the most likely single bet

Measured:
- Ledger 61 settled tickets; ticket 61 lost (Oxford won, Manchester United 1.97 lost). Real ticket: 35% wins, -15.7% after tax at closing prices; 13 of 37 won on the shadow replay. Money-line tickets at 2.5+ cannot win much more often: max_chance, league_tilt, close_tilt and momentum_tilt picked the same legs on 8-9 Dec.
- Leaders at close: win rate banker 91%, favourite singles 82-86%, floor ticket 62%; return after tax banker -1.9%, late_wide -1.9%. The real ticket is last on both counts among rules with 15+ bets. Nothing beats the tax (NO-GO unchanged).
- Replay of the new rule on shadow legs (h2h, chance >= 70%, price >= 1.10, best price): 24 days, 87.5% won, -1.0% after tax. AI v no-AI: no AI days since 1 Dec (Gemini search dead), nothing new.
Researched: Whelan, "Why Bookmakers Love Multi-Leg Bets" (margin and tax compound per leg, favours singles); Scottguts/mlb-sharp, georgedouzas/sports-betting, BeatTheBookie (devigged Pinnacle as truth, no hit-rate claims beyond favourites); earlier reviews' sources stand.
Ideas considered (8): safe single (built), safe double, barbell lottery leg, AI veto on the single, min_chance 0.80, price discipline, rotation-cup skip, exchange net price.
Built: bot.build_safe_single and config real_ticket {rule safe_single, min_odds 1.10, min_chance 0.70}; used by the no-AI fallback (the real ticket while Gemini is down). Old rule stays as shadow max_chance for comparison. tests/test_safe_single.py; all tests and simulate.py pass. No preview run.
LEADERS: win rate banker 91% at close; return after tax banker -1.9% / late_wide -1.9%; the real ticket now follows the banker idea. Go/no-go NO-GO.
To measure next: real-ticket win rate over the next 20 tickets (expect ~85%), its return after tax at closing prices in scoreboard.md, and whether the 70-80% chance band loses (then raise min_chance).


## 2026-12-09 (evening review): basketball chances de-margined proportionally; real ticket and scoreboard corrected

Measured:
- No newly settled tickets (61 settled, 20 won; ticket 62 open, Palermo 1.77 + BYU 1.41, picked at 07:05Z by the old rule before the morning review's safe_single switch, so 10 Dec is the first safe-single ticket). AI v no-AI: no AI days since 1 Dec, nothing new.
- Calibration of our own h2h favourites by sport (568 settled shadow legs): 90%+ band won 84% v 92.6% chance (38 bets); basketball 0.8-0.9 79-80% v 85-86%. With Pinnacle h2h from data/odds and known scores, favourites 70%+: basketball 143 won 79.0%, proportional 80.4%, power 82.2%; football 98 won 87.8% v power 81.7%.
- NBA history (flancast90/sportsbookreview-scraper, closing moneylines and spreads, 13,881 games 2011-21): proportional de-margining beats power by 10.5 +- 3.6 x0.0001 log loss; favourites 70%+ won 79.5%, proportional 79.9%, power 81.7%. Power overstates NBA favourites by about 2.7 points at 70-100%. NHL -0.9 +- 0.9, NFL +1.1 +- 5.9, MLB +4.0 +- 1.7 (few big favourites): only basketball needs it. Pinnacle two-way basketball margin in our archive: NBA 3.2%, NCAAB 3.8%.
- Spread-implied chance (walk-forward fitted sd ~11.5): better than power moneyline (+7.9 +- 3.3) but not than proportional (-1.2 +- 2.2): no extra information.
- Football 2019-26 (mirror, 10,350 favourites 55%+): cross-book dispersion and lowest-book chance terciles all within 1 point of Pinnacle: null. Favourite bands v power chance: 0.70-0.75 +2.5 (se 1.2), 0.75-0.80 +0.9, 0.80-0.85 -1.7, 0.85+ +1.0; after tax at the best closing price 0.70-0.75 +0.6%, 0.85+ +0.7%, the rest negative.
- Replay of the safe single on 37 archived days: calibrated and power picks differ on 9 days (calibrated moves to football, handball or a different college favourite); calibrated picks with known results 18 of 24 won (20.9 expected), power picks 14 of 17. Small samples; not a reason either way.
Researched: flancast90/sportsbookreview-scraper (10-year NBA/NHL/MLB/NFL closing lines and scores, used here); ovignez-hash closing-odds samples (too small); GitHub search for NBA odds datasets. Literature check: the favourite-longshot pattern differs by sport (strong in football and horse racing, weak or reversed in NBA moneylines), which is why one de-margining method cannot fit all.
Ideas considered (9): proportional basketball chances (built), spread-implied second opinion (dropped), bookmaker dispersion as risk (dropped), football band sweet spot (new, noise likely), NBA backtest of banker/safe single (new), per-match margin for the conversion (new), hockey/tennis check (new), late-kick-off safe single (covered by late_wide), AI veto on the single (needs search).
Built: bot.calibrated_prob and proportional_sports (config calibration), build_safe_single(chance=...) with config real_ticket.chance "calibrated" (the real ticket), shadows safe_cal and safe_power (control = the morning rule), closing tier 1 and audit pair for both, close_prop column in closing.csv, scoreboard.basketball_chance (close_prop, else power converted with a 3.5% margin; late power shadows too). tests/test_calibration.py; every test file and simulate.py pass. No preview run (the 10 Dec morning run will show it; a 21:20 preview has few matches).
Effect on the scoreboard: banker -1.9% -> -3.7% (win chance 91% -> 89%), late_wide -1.9% -> -2.8% (now "loses after tax"), fav_flat -2.7% -> -3.6%, banker_double -5.7% -> -8.6%; value tickets with basketball underdogs improved slightly (-6.9% -> -5.8%).
LEADERS (corrected): win rate banker 89% at close, favourite singles 82-85%, floor ticket 61%; real ticket now the safe single (first one on 10 Dec, expect about 85%). Return after tax at close: late tax-proof singles -2.5%, late_wide -2.8%, banker -3.7%. NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_cal v safe_power in audit.md (kill rule in IDEAS.md), the real ticket's first 20 safe singles, close_prop filling in closing.csv. Next different strategy: an NBA backtest of the banker/safe-single rules on the 10-year file, and a football-only safe single if football favourites keep beating their price.


## 2026-12-10 (review): the safe single was blind below 1.20; fixed, with a side test

Measured:
- Ledger 62 settled tickets, 20 won; ticket 62 (Palermo 1.77 + BYU 1.41, old rule) lost both legs (fair 55% and 68%; no research since the AI is down; coin flips by price, not foreseeable). Bankroll 214.72, paper loss -867.4.
- Ticket 63 (10 Dec) is the first safe single: Bournemouth 1.25 v Viktoria Plzen, chance 79%. But the same morning's banker/fav_flat lists hold Real Sociedad 1.17 and Benfica 1.15 (best price, average about 1.13), both at 87.6%. Cause: the ticket candidate list is built with min_leg_odds 1.20 (average price), so build_safe_single's own 1.10 floor never applied. The 9 Dec replay (87.5% won) used the wider shadow legs, so the live rule was weaker than the one tested.
- Shadow favourite legs (h2h, chance 70%+, unique bets, best price): 1.05-1.10 won 93% (chance 93%, 29), 1.10-1.20 81% (88%, 59), 1.20-1.45 79% (77%, 159). By sport: basketball 79% v 82% (160), football 82% v 80% (73), handball 93% v 84% (15).
- AI v no-AI: no AI days since 1 Dec (Gemini search 429 on every key again at 07:05Z today); nothing new. Scoreboard unchanged in substance.
Researched: CEPR/VoxEU "Forecasting soccer matches with betting odds: a tale of two markets" (84,230 matches 2011-22: the 1X2 market has a strong favourite-longshot bias, favourites lose least; Asian handicap is unbiased), which supports ranking by chance down to short prices; GitHub/devig projects (Lisandro79/BeatTheBookie, georgedouzas/sports-betting, jiming-chen devigger): no hit-rate rule beyond de-vigged sharp chances.
Ideas considered (9): safe pool fix (built), safe_120 side test (built), double chance on football favourites, draw-no-bet, minimum-of-two-chances ranking (unconventional), redundant pair (unconventional), kick-off re-check flag, Asian-handicap fair chance, min_chance 0.80. Scores in IDEAS.md.
Built: bot.safe_pool (ticket list + wide list, deduplicated); real ticket and safe_cal/safe_power use it; shadow safe_120 (the old 1.20+ pool) with closing tier 1 and audit pair safe_cal v safe_120; tests in test_safe_single.py. Every test file and simulate.py pass. No preview run (football favourites at 1.10-1.20 are the change; tomorrow's 07:05Z run shows it).
LEADERS: win rate banker 89% at close, favourite singles 82-85%; the real ticket is now the safe single (expect 85-88% from 11 Dec). Return after tax at close: late tax-proof singles -2.5%, late_wide -2.8%, banker -3.7%. NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_cal v safe_120 and safe_cal v safe_power in audit.md; the first 20 safe singles' win rate; whether the 1.10-1.20 band keeps winning less than its chance (then min_odds 1.20).


## 2026-12-10 (evening review): momentum tested on the safe single's favourites; safe_momentum side test

Measured:
- No newly settled tickets since the morning (62 settled, 20 won; ticket 63, the first safe single, Bournemouth 1.25, plays 20:00Z). Shadows unchanged in substance; AI v no-AI: no AI days since 1 Dec (Gemini search still 429), nothing new.
- Banker history: 21 of 24 settled won (mostly NCAAB at 1.06-1.09, chance 86-98%), confirming that the 1.10 floor, not the selection, caps the safe single's chance.
- Football history (mirror, 18 leagues, Bet365 early chance 70%+, momentum.py signal): best momentum third won minus priced +1.0 / +5.8 / +3.6 points in 2019-22 / 2022-24 / 2024-26 (n 503 / 361 / 342), worst third -1.9 / -0.5 / +0.6. Realised return after the 15% tax at the best closing price: best third -0.5% / +4.2% / +1.3%; whole 70%+ band -3.4% / +0.6% / -0.7%. Expected return at the closing chance is NOT better for the best third (-1.2 to -2.8%), so the gain lies beyond closing prices. Before 2019 the files lack Bet365 closing prices, so no older replication here (the 8 Dec Pinnacle replication on all favourites was +2.5). Fresh 2026/27 (data/backtest/momentum.md, all favourites): -1.0, z -0.3.
- Daily safe-single replay (1,085 days, 70%+, one pick a day): 80.6% won with no tilt; b 0.2 81.0%, b 0.3 81.1%, b 0.5 81.4% (differs on 107 days); a gate dropping negative-momentum favourites 81.1% (226 differing days, +5 wins).
Researched: no new web sources this session (earlier reviews' list stands: Moskowitz NBER paper on momentum and reversal, CEPR "tale of two markets", Whelan on multi-leg bets, open-source devig projects). The test above is the standard "does a signal add to the closing line" check, done on the subset the real ticket now uses.
Ideas considered (8): safe_momentum (built), momentum value singles (new), late safe single (new), pool breadth for heavy favourites (new), NBA safe-single replay (open), bookmaker count gate (unconventional, new), Thompson-sampling bandit over safe-single variants (unconventional, new), plain-Gemini rotation flag (new). Scores in IDEAS.md.
Built: bot.safe_momentum and shadow "safe_momentum" (b 0.5, config momentum.safe_b), closing tier 1, audit pair safe_momentum v safe_cal; momentum signals now read the safe single's whole pool (ticket list plus wide list). Real ticket untouched. tests/test_safe_momentum.py; every test file and simulate.py pass. No preview run (the real ticket rule is unchanged).
LEADERS: win rate banker 89% at close, favourite singles 82-85%; the real ticket is the safe single (expect 80-88%); among history replays the momentum-tilted safe single leads (81.4% v 80.6%). Return after tax at close: late tax-proof singles -2.5%, late_wide -2.8%, banker -3.7%. NOTHING beats the tax on live data; go/no-go NO-GO.
To measure next: ticket 63; safe_momentum v safe_cal, safe_cal v safe_120, safe_cal v safe_power in audit.md; the 2627 momentum row on 3 Jan. Next different strategy: late safe single or pool breadth, whichever the closing captures support.


## 2026-12-14 (review): safe single floor lowered to 1.05, weak-day warning

Measured:
- Ledger: tickets 63-66 (safe singles) 3 won, 1 lost; ticket 67 (Tenn-Martin 1.19, 79%, no Pinnacle price) open. Lost ticket 63 (Bournemouth 1.25, 2:3 to Viktoria Plzen) was not the rule's fault as intended: it came from the 1.20+ pool bug fixed on 10 Dec (Benfica and Real Sociedad, 88%, both won). Ticket 62's two coin flips were covered on 10 Dec.
- AI v no-AI: no AI days since 1 Dec (every Gemini search call still 429/404 at 07:05Z today), so the AI's picks, veto_ticket and tax_market have nothing new; prompts unchanged.
- What limits the single's win chance (42 archived days of prices): the price floor. Day's best calibrated chance: floor 1.01 92.6%, 1.03 90.7%, 1.05 89.7%, 1.07 88.1%, 1.10 86.2%, 1.15 82.5%, 1.20 78.8%; expected return after tax at the average price -5.1 / -4.8 / -4.8 / -4.9 / -5.0 / -5.6 / -6.4%; at the best price -4.3 / -3.5 / -3.5 / -3.4 / -3.1 / -3.4 / -4.1%. Pool size matters much less (half the leagues costs about 3 points, and nearly all of a day's matches are already priced).
- NBA 2011-21 (flancast90 data, 13,885 games): the proportional chance is calibrated at the short end (0.91-0.94: won 93.0% v 92.3%; 0.94+: 96.6% v 94.9%). Football mirror 2012-26, daily pick, closing: won 81.9% at floor 1.05 v 81.3% at 1.10; band 1.10-1.15 won 89.5% v 87.9% priced; days at 85%+ only 88.3% won, -3.2% after tax (all days 81.9%, -4.3%).
- Bot's own archived favourites 70%+ with results (294): won 83.0% v 80.3% calibrated chance; NCAAB 85%+ 87.8% v 88.5% (49). Shadow legs at 1.05-1.10 won 42 of 48 (87.5%) v about 92% priced, about 1.2 se low: watch it.
Researched: UNC Charlotte working paper wp2016-012 (college basketball money lines: heavy favourites won 94.3% v 91.7% implied, so no penalty for short prices); dylanmryan/calibrating-the-crowd (Kalshi, Polymarket and sportsbook consensus equally accurate at the close); arXiv 2609.12878 (no favourite-longshot bias in Polymarket sports); searches for similar GitHub projects turned up only those already known (georgedouzas/sports-betting, mlb-sharp, BeatTheBookie).
For the owner's real-money plans (not actionable by the bot): North Macedonia's new games-of-chance law (adopted 29 Jun 2026) puts online games of chance under a state-owned company from 1 Jan 2027 (bdkadvokati.com summary). Whether it affects Megawin's sports betting is not clear from what I read.
Ideas considered (9): floor 1.05 (built), weak-day warning (built), price more leagues (dropped), require Pinnacle (dropped), prediction-market price (dropped), floor 1.01-1.03 (new, not built), college ratings veto (unconventional, new), double chance near 1.05 (new), late safe single (open). Scores in IDEAS.md.
Built: config real_ticket.min_odds 1.05 (control_min_odds 1.10, weak_day_below 0.85); shadow safe_110 with closing tier 1 and audit pair safe_cal v safe_110; safe_120 retired (its pool question ends with this change); bot.weak_day_line in the email; tests updated. All test files and simulate.py pass. No preview run: it would email a second ticket, and a dry run on the 13 and 14 Dec prices picked Bodo/Glimt 1.08 (92%) and Tenn-Martin 1.19 (79%, with the warning).
Note for later comparisons: safe_cal, safe_power and safe_momentum use floor 1.05 from 15 Dec (1.10 before).
LEADERS: win rate: banker (most likely bet of the day) 23 of 26 won, 89% at close; the real safe single 3 of 4, expected about 90% from 15 Dec. Return after tax at close: late tax-proof singles -2.0%, late wide favourites -2.7%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_cal v safe_110; the 1.05-1.10 band's win rate against its chance; safe_momentum v safe_cal; the 2627 momentum row on 3 Jan; the league-ranking pool table (about 29 Dec). Next different strategy: the late safe single chosen minutes before kick-off.


## 2026-12-14 (evening review): ESPN results source, tennis back in the safe single

Measured:
- Nothing new settled since the morning (ticket 67 open). Leaders unchanged. AI v no-AI: still no AI days (Gemini search 429), prompts unchanged.
- "Predict the close" test (401 captured match-winner legs joined with their morning prices): for favourites of 70%+ the sharp chance at kick-off equals the morning chance on average (-0.2 +- 0.25 points, n=168); sport, hours ahead, sharp/consensus gap, best-price premium and lead books explain at most about 0.8 points (lead books below Pinnacle -0.8 +- 0.6). So a smarter morning ranking cannot add much at the safe end.
- A "handball favourites rise 3.5 points" signal was an artefact: closing rows up to 30 Nov hold two-way (draw void) handball chances in close_power. Apply draw_void.py when analysing closing.csv.
- Moves matter more below 70%: in the 55-70% band favourites drifting 3+ points won 44% (priced 62%, n=9), shortening 3+ won 83% (n=6). Small; not used.
Researched: UCD WP24_03 (Whelan and co-authors, 111,976 tennis bets 2011-22: heavy favourites win more often than the normalised price implies, longshot bias larger than in football); PwC tax summary (betting-house winnings taxed 15% on payout minus stake, the 5,000 MKD exemption is for other games of chance: the bot's tax model stands); ESPN public scoreboard docs (gist and GitHub projects).
Ideas considered (9): ESPN results source + tennis back (built), predict-the-close safe single (tested, dropped), price-drop alert email (not built: 70%+ drifters won 90%, n=20), ESPN BPI as a second opinion (unconventional, new), more sports with heavy favourites (NFL/college football/MMA/boxing, new), chance-gate abstention report (new), extremising the consensus (unconventional, dropped: the power method already does it), floor 1.01-1.03 (not built), late safe single (open, lower priority after the move test).
Built: espn.py (free second results source: tennis, football at 90 minutes, NBA/NCAAB/NBL). Validated on GitHub before use (data/espn_check.md, workflow "ESPN results check"): found 236 of 251 recorded match-winner results, 236 agreed, 0 disagreed (tennis 11/11). Used for bets 2+ hours after the start that the Odds API has not settled; Gemini stays behind it. no_score_without_ai is now empty, so tennis favourites are in the safe single again. Side test safe_no_tennis (same rule without tennis), closing tier 1, audit pair safe_cal v safe_no_tennis. Retirement after one full set counts for the player who goes through (Pinnacle's rule); walkovers and first-set retirements stay unsettled and become void. tests/test_espn.py; every test file and simulate.py pass. No preview run: no tennis is on offer in mid-December, so it would pick as before and email a second ticket.
LEADERS: win rate: banker (most likely bet of the day) 23 of 26, 89% at close; real safe single 3 of 4, about 90% expected from 15 Dec. Return after tax at close: late tax-proof singles -2.0%, late wide favourites -2.7%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: data/fallback_scores.csv rows with source "espn" (rerun the check if anything looks off); safe_cal v safe_no_tennis once tennis restarts (Australian Open, mid-January); safe_cal v safe_110; safe_momentum v safe_cal. Next different strategy: more sports with heavy favourites, when the odds credits renew on 1 Jan.


## 2026-12-15 (review): maximin safe single side test

Measured:
- Shadow settled moneylines with chance 75%+ (n=226, de-duplicated): won 84.1% v 84.7% priced; NCAAB 117 bets 82.9%, gap -3.5 points, z -1.1. The 90-95% band alone won 83% v 92% priced (n=53) but the pooled calibration is fine, so no new haircut. Safe single and banker remain calibrated; the 15% tax at closing prices (about -3% to -6%) is still what stops any strategy.
- Real ticket 67 (Tenn-Martin 1.19, priced about 79%) lost on 14 Dec: a below-85% day the email already warned about, not foreseeable beyond that. Ticket 68 (Barcelona away at Zaragoza, Copa del Rey) is open.
Researched: robust Kelly under probability uncertainty (arXiv 1701.02814), experimental review of betting strategies (arXiv 2107.08827), open-source repos (georgedouzas/sports-betting, mlb-sharp, nfl-predictions): none report a favourite filter that beats the tax; the common thread is ranking on calibrated, not raw, probabilities.
Ideas considered (9): maximin safe single (built), sport uncertainty haircut, skip-day rule, DNB favourites, ESPN rating second opinion, extremising, prediction-market third source, NHL/NFL/MMA pool, staking ladder (not for the bot). Scores in IDEAS.md.
Built: bot.maximin_pool and shadow safe_maximin (ranks on the lowest of calibrated, sharp, consensus and power chance), closing tier 1, audit pair safe_maximin v safe_cal, tests/test_maximin.py; every test file and simulate.py pass. No preview run (it would email a second ticket).
LEADERS: win rate: banker 23 of 26, 89% at close; real safe single about 90% expected. Return after tax at close: late tax-proof singles -2.0%, late wide favourites -2.7%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_maximin v safe_cal; earlier pairs unchanged. Next different strategy: NHL/NFL/MMA heavy favourites when credits renew on 1 Jan.

## 2026-12-15 (evening review): football was settled on the after-extra-time score; fixed

Measured:
- BUG: The Odds API scores include extra time; bookmakers settle match winner, double chance and totals on 90 minutes. ESPN (workflow "ESPN results check") shows 9 logged cup matches that went past 90 minutes, 7 of them with a feed score different from the 90-minute score (e.g. Tarancón v Levante 1:2 recorded, 1:1 at 90; Zamora v Valladolid 1:0 recorded, 0:0 at 90). Recorded rows graded wrongly: 1 pick (Fleetwood over 2.5, won -> lost) and 2 value_single shadows. No real ticket affected (ticket 31 was lost either way). Small so far, but cup favourites are exactly what the safe single picks (ticket 68 is a Copa del Rey match) and the error flatters the win rate.
- Settled h2h favourites (chance at pick, 90-minute results): soccer 70%+ domestic cups 8 of 9 (77% priced), European/international 30 of 35 (81%), leagues 41 of 52 (79%): no cup-rotation penalty. NCAAB 80%+ 64 of 76 (89% priced, z -1.35): watch, too small to act on.
- No new settled ticket since the morning; AI v no-AI: still no AI days since 1 Dec, prompts unchanged.
Researched: searches on settlement bugs in open-source betting projects (georgedouzas/sports-betting and tutorial repos; nothing on this), ESPN BPI accuracy (ESPN's own review; no independent evidence it beats closing lines), cup rotation and upsets (trade articles only, no measured effect). The Odds API guide could not be fetched; the evidence for the bug is our own rows against ESPN and Spanish match reports (okdiario on Betis and Levante winning in extra time).
Ideas considered (9): 90-minute settlement (built), cup-favourite filter (tested, dropped), NCAAB short-price haircut (watch), ESPN BPI second opinion (unconventional, new), two-source reconciliation of all results (unconventional, finance practice, new), "to qualify" market for cup ties (dropped), 90% abstention gate (new), late safe single (open), NHL/NFL/MMA pool (open, after 1 Jan). Scores in IDEAS.md.
Built: bot.regulation_time (ESPN's 90-minute score replaces the feed's for football; a cup bet ESPN cannot confirm waits cup_wait_hours 30, then takes the feed), espn.regulation_goals (counted from goal minutes, only when they add up to the final score), data/regulation_scores.csv from espn.py --check, regrade.py (scoreboard and audit re-grade the affected rows on read; recorded files untouched), tests/test_regrade.py and new cases in tests/test_espn.py. All tests and simulate.py pass. No preview run (picking is unchanged).
LEADERS: win rate: banker (most likely bet of the day), 88% chance at close; real safe single 3 of 5, about 90% expected from today. Return after tax at close: late tax-proof singles -2.0%, late wide favourites -2.7%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: tomorrow's settlement of ticket 68 (Zaragoza v Barcelona, cup) and the Actions log line "90-minute score used" when it applies; rerun "ESPN results check" weekly to refresh regulation_scores.csv and look for disagreements. Next different strategy: ESPN BPI as a second opinion on NCAAB safe picks, tested on the settled games first.


## 2026-12-16 (review): college basketball favourites were under-rated

Measured:
- Real ticket since the single (10 Dec): 4 won of 6 settled (63 and 67 lost, both at about 79%); ticket 69 (Manchester City Women 1.05) open. AI v no-AI: no AI days since 1 Dec, prompts unchanged.
- NEW DATA (fav_study.py in Actions, ESPN closing moneylines): NCAA men 2023-26, 15,506 games. Favourites at 85%+ proportional won 93.4% priced 91.2% (by season +1.7, +2.6, +2.2 points); power priced them 93.1% and they won 92.4%. Log loss against proportional (70%+, n=8,140): power +24.5 +- 9.6, average of both +21.4 +- 4.2, Shin +23.3 +- 5.0 x0.0001. NBA 2023-26 (3,418): blend +16 +- 8; NBA 2011-21 (flancast90, 5,895): Shin -8.3 +- 4.7, so NBA unchanged. Our own NCAAB 80%+ record (82.9% v 86.4%, n=117) is noise beside this.
- Football mirror (80,308 matches with Pinnacle): at average odds 1.05-1.30 the power chance is the best of proportional, Shin and power and is if anything low (1.12-1.18: won 87.5%, priced 85.5%).
- Ranking keys (3,665 replayed days): none of 8 alternatives beats Pinnacle power. Ranking on the closing price instead of the opening does not win more; skipping fallers adds under 0.5 points.
Researched: arXiv 2604.17194 (odds-only de-margining: power and Shin beat multiplicative on log loss); early-payout ("2 up") offers; searches for free NCAA odds history (only samples and paid sets, hence ESPN); GitHub searches showed no project with a measured heavy-favourite filter.
Ideas considered (11): college blend (built), ESPN favourite study (built), drift alert (dropped), ranking keys (dropped), abstention gate (owner's choice), early payout (unconventional, new), ESPN as free price source (unconventional, new), NBA blend (watch), wNCAAB/NCAAF study (new), extreme-football recalibration (watch), Portugal bonus (dropped, already a side test).
Built: bot.calibrated_prob averages proportional and power for calibration.blend_leagues (basketball_ncaab); bot.proportional_prob and shadow safe_prop keep the old rule (closing tier 1, audit pair safe_cal v safe_prop); scoreboard.py scores college basketball the same way; safe_power retired. tests updated, tests/test_fav_study.py; every test file and simulate.py pass. No preview run (it would email a second ticket); a replay of the 44 archived price days changes the pick on 5.
LEADERS: win rate: banker (most likely bet of the day), about 88% at close; real safe single about 90% expected. Return after tax at close: late tax-proof singles -2.0%, late wide favourites -2.7%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_cal v safe_prop; safe_cal v safe_110; safe_maximin v safe_cal. Next different strategy: the same ESPN study for women's college basketball and college football, then NHL/NFL/MMA pool after 1 Jan.

## 2026-12-16 (evening review): the point spread added to college basketball chances

Measured:
- Nothing newly settled since the morning (ticket 69 open). AI v no-AI: no AI days since 1 Dec, prompts unchanged.
- College basketball won the day's safe single on 28 of the 44 archived price days (147 of 228 favourites at 85%+), so that is where the chance estimate matters.
- Independent signals on 15,506 NCAAB and 3,418 NBA games (ESPN closing moneylines), walk-forward on top of the price: own margin rating, back-to-back, recent form against price, home/away/neutral, early season. All null or negative out of sample; the rating tilt, gate and maximin all lowered the daily single's win count. Price alone holds the information in results.
- NEW: fav_study.py now collects spreads and totals (rerun in Actions). On 15,397 NCAAB games with a line, the spread alone (Phi(margin/11)) is about as good as the price; the average of the two is better: log loss gain 13.3 +- 4.5 x0.0001 at 85%+. At every price band the favourites with the bigger spread won more than priced (e.g. 93-96%: 98.0% v 95.2%; smaller spread 94.1% v 94.2%). Daily safe single on 437 days: 404 won v 397 (7 results differ, all for the spread version); every season, sd 9.5-13 and weight 0.25-0.75.
- Leak check: final margin minus spread has mean -0.18, sd 11.2 (a normal pre-game line); same direction at ESPN BET, DraftKings, Betfair, Caesars. One small provider (PointsBet) has sd 3.0, not pre-game lines; it has no 85%+ games and no days in the replay.
- NBA: only 600 games carry a line, too few; unchanged.
- LIMITS: the study's prices are US books. On our Pinnacle archive the spread/price gap has sd 1.1 points, the pick differs on 3 of 44 days, and our own 146 results (113 won, both versions expected 119.5) cannot tell them apart. Expect well under the study's +1.6 points.
Researched: UNC Charlotte wp2016-012 (college favourites by 12+ points won 94.3% v 91.7-92.9% moneyline-implied: same direction); arXiv 2612.08019 (Polymarket tennis well calibrated; models add nothing to price); arXiv 2604.17194 (de-margining, seen before). Tennis odds history for a calibration study sits in third-party GitHub repositories this scheduled task has no access to; not read.
Ideas considered (10): point spread blend (built), margin-rating second opinion (dropped), rest/back-to-back (dropped), form v price (dropped), venue tilt (dropped), early-season (dropped), tennis calibration (blocked), women's college basketball study (dropped: 3 events in 44 days), totals-scaled spread sd (dropped: no better), unconventional: maximin across spread and price (dropped, no gain). Scores in IDEAS.md.
Built: bot.add_spread_chances (spread_prob on NCAAB match winners, sharp line first), calibrated_prob averages it with the blended chance (config calibration.spread_leagues, spread_sd 11, spread_weight 0.5, ignored beyond a 10-point gap); control shadow safe_nospread (closing tier 1, audit pair safe_cal v safe_nospread); fav_study.py report section; tests/test_spread.py. All tests and simulate.py pass. No preview run (it would email a second ticket); the replay of the 44 archived days runs the new code on real events.
CAUTION for reading safe_cal v safe_nospread: closing rows hold no spread, so "win chance at close" favours safe_nospread by construction. Judge this pair by results only.
LEADERS: win rate: banker (most likely bet of the day), about 88% at close; real safe single about 90% expected. Return after tax at close: late tax-proof singles -2.0%, late wide favourites -2.7%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: after January, rerun "Favourite study" with the new season's games (the table in data/study/ then tests this out of sample); how often the pick differs live. Next different strategy: NHL/NFL/MMA heavy-favourite pool after 1 Jan.


## 2026-12-17 (review): every priced favourite settled and replayed

Measured:
- Ticket 69 won. Real safe singles since 10 Dec: 5 of 7; ticket 70 (Al-Hilal 1.05) open. No lost pick to re-read. AI v no-AI (veto_ticket, tax_market, actual): no AI days since 1 Dec (search quota 429, older model 404), prompts unchanged.
- Only 780 of 7,504 archived match-winner prices had a result. NEW fav_replay.py (Actions, ESPN): 1,388 matches with scores, 892 settled favourites of 70%+; 434 overlaps with logged results, 0 disagreements.
- Daily single replayed (45 days): real rule 40/43 (93.0%, -1.8% after tax); without spread 38/43; power only 40/44; sharp/average 38/42; floor 1.02 37/39; floor 1.10 32/43; college basketball left out 32/38. No rule beats the real one on differing days.
- Calibration on all favourites (won minus claimed): calibrated -2.2 points (z -1.7), power -3.2 (z -2.6), sharp -0.7, average -0.3; log loss calibrated 0.4917, sharp 0.4917, power 0.4936, average 0.4924. Up to 30 Nov -3.2 (NCAAB -4.9), December -0.6. 80-90% band 79.6% v 84.9%.
- By average price: 1.00-1.07 won 95.4% (n=130); 1.07-1.18 about 80% v 85% (n=273). Football history (mirror, Pinnacle power 70%+, about 9,000): 1.07-1.12 home 89.4 v 90.1, 1.12-1.18 86.6 v 85.8, away similar: no such gap, so noise or early-season college basketball.
- Odds credits 1,067 with 14 days left (fine). Actions minutes 16,553 this month, repository public (free).
Researched: de-vig comparisons (walrusquant rust-bet-tracker blog, jiming-chen devigger: no outcome-based ranking of methods), arXiv 2607.14430 (prediction-market calibration and parlay mark-up; nothing on the 85-95% band), searches for handball calibration and road-favourite bias (nothing usable).
Ideas considered (10): favourite replay (built), home favourites / short price first / sharp-priced only (added to the replay), live recalibration (watch), price-band and away filters (dropped on history), email hit-rate line, confidence-bound abstention, rule bandit (all new). Scores in IDEAS.md.
Built: fav_replay.py, workflow "Favourite replay" (daily 11:43 UTC), data/results_all.csv, data/fav_replay.md, IMPROVING.md step, tests/test_fav_replay.py; all tests pass. No preview run (picking is unchanged).
LEADERS: win rate: banker / real safe single (replay 93.0%; live 5 of 7); floor 1.02 94.9% in replay but equal where it differs. Return after tax at close: late tax-proof singles -1.9%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: the "Only days from 2026-12-17" table; the 80-90% band as it grows; add totals and handicaps to the replay. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-17 (evening review): ESPN BPI tested and dropped; weak-day warning moved to 90%

Measured:
- Since the morning nothing new settled (ticket 70, Al-Hilal 1.05, open). Real safe singles 10-16 Dec: 5 of 7; the two losses (63, 67) were below-85% days, with no research to show they were foreseeable. AI v no-AI: no AI days since 1 Dec, prompts unchanged.
- NEW DATA (bpi_study.py, workflow "BPI study"): ESPN's pre-game projection for 9,681 of the study's favourites (NCAAB 8,140, NBA 1,541). College: BPI alone log loss 0.3907 v price 0.3843; where BPI is 10+ points under an 85%+ price favourites won 83% v 89% priced (n=102, same sign all three seasons). But out of season it does not hold: fixed blends 0.1-0.5 gain only in 2024, fitted model -8.9 +- 7.8 x0.0001; daily single on 434 days 402 (price), 398 (quarter), 403 (half), 400 (veto 10+), 403 (fit). NBA: no gain. Dropped.
- Selective betting on the same college days (price+spread chance): all 434 days won 92.6%; 90%+ (309 days) 94.5%; under 90% (125) 88%; 93%+ (74) 94.6%. Live replay: 90%+ 34 of 35, but a lucky sample (claimed 91.7%).
- College calibration by month, 80-90% (2024-26): November won 2.4 points under the power chance, December to March at or above it; matches this autumn's live shortfall. Recorded in IDEAS for next November.
Researched: github.com/chrismcguirk07/cbb-betting-model (reports BPI agreement lifting spread results against OPENING lines; no moneylines): at closing moneylines we find no reliable gain. Searches on selective prediction/abstention in sports betting (nothing sports-specific), Bart Torvik data (sportsdataverse wrappers; new idea), free LLM APIs with search (would need the owner's new key; AI has shown no measured value, not pursued).
Ideas considered (9): BPI second opinion (tested, dropped), weak-day line at 90% (built), gate table in replay (built), stand down under 90% (owner's choice), November proportional (new), BPI tie-break (unconventional, new), Torvik ratings (new), Brier-weighted method blend (unconventional, forecasting tournaments, new), BPI for NFL/college football (new). Scores in IDEAS.md.
Built: bpi_study.py + workflow, tests/test_bpi_study.py; "Betting only on strong days" table in fav_replay.py; config real_ticket.weak_day_below 0.85 -> 0.90 and new warning text. No preview run (picking is unchanged).
LEADERS: win rate: banker / real safe single (replay 93.0%; live 5 of 7); betting only 90%+ days is the best measured way up (94.5% v 92.6% on college history). Return after tax at close: late tax-proof singles -1.9%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: warned v unwarned days in the replay table; the "Only days from 2026-12-17" table. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.



## 2026-12-18 (review): five more rules in the favourite replay; nothing to switch

Measured:
- Ticket 70 won (Al-Hilal 1.05); real safe singles since 10 Dec 6 of 8, both losses on sub-85% days. No lost pick to re-read. AI v no-AI: still no AI days (search quota), prompts unchanged.
- Replay now 46 days (44 settled): real rule 41/44 (93.2%, -1.7% after tax).
- NEW rules, days where they pick differently, wins rule v real: football and tennis chance cut 3 points 7 v 7; tennis left out 1 v 1; football left out 10 v 9; basketball only 11 v 10; no college basketball in November 10 v 13 (worse: the November shortfall does not show in the daily single). None separates from the real rule (needs ~20 differing days with a clear lead).
Researched: Walsh and Joshi, "Machine learning for sports betting: accuracy or calibration?" (2024): choosing models on calibration, not accuracy, gives higher return, the approach the bot already uses; open-source projects found (georgedouzas/sports-betting, nfl-predictions, mlb-kalshi-bot) are value-model/ROI projects with no heavy-favourite selective-betting angle to borrow. Search was thin.
Ideas considered (8): sport haircut, tennis out, football out, basketball only, no-November college basketball (all built as replay rules); Shin de-vig rule (needs the opposing price in the candidate, new); live isotonic recalibration of 80-90% (watch); stand-down under 90% (owner's choice, unchanged). Scores in IDEAS.md.
Built: five replay rules + tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: banker / real safe single (replay 93.2%; live 6 of 8); basketball-only and football-left-out show 95.5-95.6% but differ on 10-11 days only (lead, not proof). Return after tax at close: late tax-proof singles -1.9%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: the five new rules in the "Only days from 2026-12-17" table; add them to a shadow only after 20 differing days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-18 (evening review): learned abstention added to the favourite replay

Measured:
- Nothing new settled since the morning (repository unchanged: ticket 70 won, real safe singles since 10 Dec 6 of 8; no lost pick to re-read). AI v no-AI: still no AI days (search quota), prompts unchanged. Odds credits and Actions minutes were fine this morning.
- NEW table in data/fav_replay.md: walk-forward abstention. Skipping days when the pick's sport group had underperformed its claimed chance on earlier days: never 41/44 (93.2%, -1.7% after tax); z cut -2: 25/27 (92.6%); -1.5: 22/23 (95.7%, +0.9%); -1: 21/22 (95.5%, +0.7%). It removes 40-50% of the days for about 2 points: the same trade as the 90% gate, not better.
Researched: selective classification / conformal abstention (the idea in IDEAS since the morning); earlier-review sources unchanged. Search was not repeated: nothing new settled to test.
Ideas considered (4 new, 8 with the morning's): walk-forward abstention (built), per-sport isotonic fit, lower-confidence-bound price-band ranking (unconventional, finance), NHL/NFL/MMA after 1 Jan. Scores in IDEAS.md.
Built: fav_replay.favourites_by_day, walkforward_table and a report section, plus tests. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: banker / real safe single (replay 93.2%; live 6 of 8); abstention rules show 95.5-95.7% on 22-23 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.9%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: the walk-forward table at about 100 days; the five sport rules in the "Only days from 2026-12-17" table. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-19 (review): uncertainty-penalty and thin-market rules tried in the favourite replay

Measured:
- Ticket 71 won (Kansas St 1.07); real safe singles since 10 Dec 7 of 9, both losses on sub-85% days. Ticket 72 (Hampton 1.05, 91%) open. No lost pick to re-read. AI v no-AI: still no AI days (search quota), prompts unchanged.
- Replay now 47 days (45 settled): real rule 42/45 (93.3%, -1.5% after tax).
- NEW rule "chance minus half the source disagreement" (finance-style risk penalty: calibrated chance less half the spread of calibrated, sharp, average and power chances): 41/44, differs on 2 days, 2 v 2. No signal yet.
- TRIED and DROPPED: "matches priced by 12+ bookmakers only": 38/43 (88.4%), differs on 27 days, wins there 23 v 25 (worse than real).
Researched: one web search (calibration over accuracy, opticodds; Polymarket v bookmaker edge, dev.to; sports-betting toolbox): all value-model or calibration material the bot already follows; nothing new for a heavy-favourite selective strategy.
Ideas considered (8): disagreement penalty (built, replay), bookmaker-count filter (tried, dropped), per-sport isotonic fit, lower-confidence-bound price-band ranking, Shin de-vig, NHL/NFL/MMA after 1 Jan, owner-choice stand-down under 90%, Brier-weighted blend (all backlog, unchanged). Scores in IDEAS.md.
Built: one replay rule + tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: banker / real safe single (replay 93.3%; live 7 of 9); gated days (90%+) show 97% on 36 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.9%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: disagreement rule once about 20 differing days exist; walk-forward table at about 100 days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-19 (evening review): lower-confidence-bound and median-source rules tried in the favourite replay

Measured:
- Nothing new settled since the morning (ticket 71 won, ticket 72 Hampton 1.05 open); real safe singles since 10 Dec 7 of 9, both losses on sub-85% days, no research to show they were foreseeable. AI v no-AI: still no AI days (search quota), prompts unchanged. Odds credits 953 with 12 days left (fine).
- Replay, 47 days (45 settled): real rule 42/45 (93.3%, -1.5% after tax).
- NEW rule "lower confidence bound" (chance minus one standard error over the number of bookmakers pricing the match; finance/Kelly-style): 43/46 (93.5%), differs on 13 days, wins there 12 v 12. NEW rule "median of the sources' chances": 42/45, differs on 3 days, 3 v 3. Neither separates from the real rule.
Researched: no new search (nothing new settled; the morning's sources stand).
Ideas considered (4): lower bound (built, replay), median of sources (built, replay), per-sport isotonic fit, Shin de-vig (backlog). Scores in IDEAS.md.
Built: two replay rules + tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: banker / real safe single (replay 93.3%; live 7 of 9); gated days (90%+) 97% on 36 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.9%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: lower bound at about 20 differing days (now 13, tied); walk-forward table at about 100 days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-20 (review): unanimity gate added to the favourite replay

Measured:
- Ticket 72 won (Hampton 1.05); real safe singles since 10 Dec 8 of 10, both losses on sub-85% days. Ticket 73 open. No lost pick to re-read. AI v no-AI: still no AI days (search quota), prompts unchanged. Odds credits 895 (fine).
- Replay now 48 days (46 settled): real rule 43/46 (93.5%, -1.4% after tax).
- NEW rule "unanimous sources" (committee voting: bet only when the lowest of the calibrated, sharp, average and power chances is 85%+, else no bet): 43/45 (95.6%, +0.7% after tax), it skips 1 settled day (a loss) and bets the same pick on every other day. Same trade as the 90% gate and the walk-forward abstention (fewer days, about 2 points): a lead, not proof.
Researched: no new search; the 17-19 Dec sources stand and nothing new settled to test.
Ideas considered (4): unanimity gate (built, replay), per-sport isotonic fit, Shin de-vig, NHL/NFL/MMA after 1 Jan (backlog). Scores in IDEAS.md.
Built: one replay rule + tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: banker / real safe single (replay 93.5%; live 8 of 10); abstention gates (90%+, walk-forward, unanimity) show 95-97% on 36-45 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.9%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: unanimity gate against the 90% gate at about 20 skipped days; walk-forward at about 100 days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-20 (evening review): precision gate tried in the favourite replay

Measured:
- Nothing new settled since the morning (ticket 73 open). Replay 48 days (46 settled): real rule 43/46 (93.5%, -1.4% after tax).
- NEW rule "tight sources" (all four chance sources within 3 points, else no bet): 37/47 (78.7%), differs from the real rule on 40 days, wins there 32 v 39. Clearly worse, DROPPED: sources agreeing on a level says nothing about the level being high; the unanimity gate (a floor) is the better form of the same idea.
Researched: no new search; ESPN is blocked in this sandbox, so the replay ran on the cached results only (14 failed requests, not recorded in the report).
Ideas considered (8): precision gate (built, dropped), day-depth gate, per-sport isotonic fit, Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner stand-down under 90%, two-leg safe double and draw-no-bet (reasoned out, dropped). Scores in IDEAS.md.
Built: one replay rule + tests. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 93.5%; live 8 of 10); abstention gates (90%+, walk-forward, unanimity) 95-97% on 36-45 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.8%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: unanimity v 90% gate at about 20 skipped days; walk-forward at about 100 days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan; day-depth gate.


## 2026-12-21 (review): day-depth gate added to the favourite replay

Measured:
- Ticket 73 won (Marseille 1.05); real safe singles since 10 Dec 9 of 11, both losses on sub-85% days. Ticket 74 open. No lost pick to re-read. AI v no-AI: still no AI days (search quota), prompts unchanged. Odds credits 834 with 10 days left (fine).
- Replay, 47 settled days: real rule 44/47.
- NEW rule "deep days only" (winner's curse: a lone top favourite is more likely a mis-priced one): bet only when 3+ different matches reach 85%. 42/43 (97.7%); the 4 skipped days won 2 of 4. Needing 2 skips two days, both losses; needing 4 skips 7 (5 won). All three real-rule losses sit on thin days, but that is 3 events: a lead, not proof. Same trade as the 90% gate and the unanimity gate (fewer days for a higher hit rate).
Researched: no new search; ESPN is blocked in this sandbox and nothing new settled to test beyond the replay's cache.
Ideas considered (8 with the backlog): day-depth gate (built), per-sport isotonic fit, Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner stand-down under 90%, two-leg double (dropped earlier), draw-no-bet (dropped earlier). Scores in IDEAS.md.
Built: one pool-level replay rule + tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 93.6%; live 9 of 11); abstention gates (90%+, unanimity, depth 3) 95-98% on 37-45 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.8%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: depth and unanimity gates against the 90% gate at about 20 skipped days; walk-forward at about 100 days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-21 (evening review): walk-forward per-sport recalibration tried in the favourite replay

Measured:
- Nothing new settled since the morning (ticket 74 open; real safe singles since 10 Dec 9 of 11, both losses on sub-85% days). AI v no-AI: still no AI days (search quota), prompts unchanged.
- NEW rule "walk-forward sport shrinkage" (empirical Bayes: each day, chances multiplied by (wins+30)/(claimed+30) of earlier favourites in the sport group): 42/47 (89.4%, -5.5% after tax), differs from the real rule on 11 days, wins there 9 v 11. Worse, DROPPED: earlier samples per group are too small to learn a factor without adding noise.
Researched: no new search; the add_repo tool was not available in this session, so the existing clone was synced with git instead.
Ideas considered (6 with the backlog): shrinkage (built, dropped), Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner stand-down under 90%, depth/unanimity gates (still leads). Scores in IDEAS.md.
Built: one replay section + tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 93.5%; live 9 of 11); abstention gates (90%+, unanimity, depth 3) 95-98% on 37-45 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.8%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: depth and unanimity gates against the 90% gate at about 20 skipped days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-22 (review): stacked-gate rule added to the favourite replay

Measured:
- Ticket 74 won (Al-Hilal 1.07); real safe singles since 10 Dec 10 of 12 (both losses on sub-85% days, none foreseeable from research). Ticket 75 open. AI v no-AI: still no AI days (search quota), prompts unchanged.
- Replay now 49 days settled: real rule 45/48 (93.8%, -1.1% after tax).
- NEW rule "stacked gates" (deep day AND unanimous sources): 42/43 (97.7%, +2.9% after tax); it bets the same days as the depth gate alone (43 v 44 days), so the unanimity gate adds nothing once the day is deep. The two gates measure the same thing (a thin, mis-priced top favourite); no reason to stack them.
Researched: no new search; ESPN is blocked in this sandbox (20 failed requests, cached results used).
Ideas considered (8 with the backlog): stacked gates (built, no added value), Shin de-vig (dropped earlier on 3,665 days), Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner stand-down under 90%, depth/unanimity gates, per-sport fit (dropped), disagreement rules (no signal). Scores in IDEAS.md.
Built: one replay rule + tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 93.8%; live 10 of 12); abstention gates (depth 3, unanimity, 90%+) 95-98% on 39-45 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.8%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: depth gate against the 90% gate at about 20 skipped days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-22 (evening review): kick-off timing tried in the favourite replay

Measured:
- Nothing new settled since the morning (ticket 75 open; real safe singles since 10 Dec 10 of 12). AI v no-AI: still no AI days (search quota), prompts unchanged. Odds credits 796 (fine).
- NEW rules "earliest / latest kick-off within 2 points of the top chance": earliest 46/49 (93.9%, -1.0%), differs on 6 days, 6 v 6; latest 43/46 (93.5%, -1.2%), differs on 9 days, 9 v 9. No signal, nothing to build live.
Researched: web search on open-source betting projects (georgedouzas/sports-betting, nfl-predictions, Kalshi bots, a 2024 Machine Learning with Applications paper on calibration over accuracy). They confirm calibration-first selection, which the bot already uses; no new method to adapt. ESPN is blocked in this sandbox (15 failed requests, cached results used).
Ideas considered (8 with the backlog): timing rules (built, no signal), Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner stand-down under 90%, depth/unanimity gates, arbitrage (dropped), per-sport fit (dropped). Scores in IDEAS.md.
Built: two replay rules + tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 93.8%; live 10 of 12); abstention gates (depth 3, unanimity, 90%+) 95-98% on 39-45 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.8%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: depth gate against the 90% gate at about 20 skipped days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-23 (review): coverage filter tried in the favourite replay

Measured:
- Ticket 75 won (Seattle 1.06); real safe singles since 10 Dec 11 of 13 (both losses on sub-85% days, none foreseeable from research). Ticket 76 not yet settled. AI v no-AI: still no AI days (search quota), prompts unchanged.
- Replay, 49 settled days: real rule 46/49 (93.9%, -1.0% after tax).
- NEW rule "well covered" (only matches priced by 12+ bookmakers, thin markets are easier to mis-price): 41/46 (89.1%, -2.7%), differs on 28 days, wins there 24 v 26. Worse, DROPPED: it removes the strong college basketball favourites that few books price.
- Depth gate 44/45 (97.8%, +3.1%) and unanimity gate 46/48 (95.8%, +1.0%) still lead; both are lead-not-proof (few skipped days).
Researched: no new search; add_repo was not available, existing clone synced with git; ESPN is blocked in this sandbox (18 failed requests, cached results used).
Ideas considered (6 with the backlog): coverage filter (built, dropped), Shin de-vig, Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner stand-down under 90%, depth/unanimity gates.
Built: one replay rule + tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 93.9%; live 11 of 13); abstention gates (depth 3, unanimity, 90%+) 96-98% on 44-48 bets (lead, not proof). Return after tax at close: late tax-proof singles -1.8%, late wide favourites -2.2%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: depth gate against the 90% gate at about 20 skipped days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-23 (evening review): basketball-on-deep-days rule added to the favourite replay

Measured:
- Ticket 75 won (Seattle 1.06); ticket 76 not yet settled. Real safe singles since 10 Dec 11 of 13. AI v no-AI: still no AI days (search quota), prompts unchanged.
- Replay, 49 settled days: real rule 46/49 (93.9%, -1.0% after tax).
- NEW rule "basketball only on deep days" (the two leading filters combined: basketball favourites only, and only when 3+ matches in any sport reach 85%): 44/44 (100%, +5.8% after tax), but it bets on 44 of 51 days and differs from the real rule on 13 days (wins there 13 v 12). It is a stack of two filters chosen after seeing the same days, so it is a lead for the shadow list, not proof; a 100% rate on 44 bets is still compatible with a true rate near 93%.
Researched: no new search; ESPN is blocked in this sandbox (cached results used); add_repo was not available, the repository was cloned with gh.
Ideas considered (7 with the backlog): basketball-on-deep-days (built, lead), Shin de-vig (dropped), Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner stand-down under 90%, depth/unanimity gates, coverage filter (dropped 23 Dec).
Built: one replay rule + 2 tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 93.9%; live 11 of 13); abstention gates (depth 3, unanimity, 90%+) 96-98% and basketball-on-deep-days 44/44 (lead, not proof). Return after tax at close: late tax-proof singles -1.8%, late wide favourites -2.2%; NOTHING beats the tax at closing prices; go/no-go NO-GO.
To measure next: depth gate and basketball-on-deep-days against the real rule at about 20 skipped days; if both still lead by mid-January, add the depth gate as a live shadow. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-24 (review): depth-gate threshold checked in the favourite replay

Measured:
- Ticket 76 won (Flensburg 1.05); real safe singles since 10 Dec 12 of 14 (both losses on sub-85% days, none foreseeable). AI v no-AI: still no AI days (search quota), prompts unchanged. Odds credits 733 (fine).
- Replay, 50 settled days: real rule 47/50 (94.0%, -0.9% after tax).
- NEW threshold check on the depth gate (is the 3+ cut-off a lucky choice?): 2+ matches at 85%: 47/48 (97.9%, +3.2%); 3+: 45/46 (97.8%, +3.1%); 5+: 38/39 (97.4%, +2.6%). The lead is stable across thresholds, so it is not an artefact of picking "3"; it bets on 39-48 of 52 days. Still a lead, not proof (the gate was found on the same days; one miss in 46 is compatible with a true rate near 93%).
- Stacked gates fell to 47/49 (95.9%) after new days; basketball-on-deep-days 45/45 (100%, +5.7%).
Researched: no new search; ESPN is blocked in this sandbox (cached results used); add_repo not available, cloned with gh.
Ideas considered (6 with the backlog): depth threshold check (built, stable), Shin de-vig (dropped), Brier-weighted blend, NHL/NFL/MMA after 1 Jan, owner stand-down under 90%, basketball-on-deep-days.
Built: two replay rules + 3 tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 94.0%; live 12 of 14); depth gate 97-98% (any threshold 2-5) and basketball-on-deep-days 45/45 (lead, not proof). Return after tax at close: late tax-proof singles -1.8%, late wide favourites -2.2%; NOTHING beats the tax at closing prices; go/no-go NO-GO.
To measure next: depth gate against the real rule once about 20 days are skipped; add it as a live shadow in mid-January if it still leads. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-24 (evening review): depth gate promoted to a live shadow

Measured:
- Ticket 76 won; real safe singles since 10 Dec 12 of 14. Replay (cached, 50 days): real rule 47/50 (94.0%, -0.9% after tax); depth gate 45/46 (97.8%, +3.1%), stable at 2+/3+/5+. Scoreboard: nothing beats the 15% tax at closing; late wide favourites -2.1%, tax-proof late singles -1.7%.
- AI v no-AI: still no AI days (search quota), prompts unchanged.
Researched: no new search; ESPN blocked in this sandbox, cached results used; add_repo not available, repository cloned with gh.
Ideas considered (8 with the backlog): live depth-gate shadow (built), basketball-on-deep-days shadow, NHL/NFL/MMA after 1 Jan, Kelly-style abstention, extremised source average (forecasting tournaments), exchange-v-sharp gate (prediction markets), Brier-weighted blend, two-day rule. Scores in IDEAS.md.
Built: shadow "safe_deep" (bot.deep_day + shadow_tickets, closing tier, audit pair safe_deep v safe_cal) and tests/test_safe_deep.py. All tests pass. The real ticket, stake, tax and paper mode are unchanged; no preview.
LEADERS: win rate: real safe single / banker (replay 94.0%; live 12 of 14); depth gate 97-98% (replay, lead not proof, now measured live as safe_deep). Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_deep v safe_cal on live days (about 20 skipped days needed); then decide whether the real ticket abstains on thin days. Next different strategy: NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-25 (review): depth gate checked at a 90% floor; thin Christmas day is the live test

Measured:
- Real safe singles since 10 Dec 12 of 14 settled (ticket 77 of 24 Dec not yet in the ledger). Replay, 50 settled days: real rule 47/50 (94.0%, -0.9% after tax). AI v no-AI: still no AI days (Gemini 429, search quota), prompts unchanged.
- NEW floor check on the depth gate (is the 85% floor a lucky choice?): 2+ matches at 90%+: 39/40 (97.5%, +2.7%), bets on 40 of 53 days. Same story as thresholds 2/3/5 at 85% (97.4-97.9%): the abstention lead holds across both count and floor, so it is not an artefact of one cut-off. Still found on the same days, so a lead, not proof.
- Today (25 Dec) is a thin day: the best single is Sydney Kings at 71% (1.31); the live safe_deep shadow correctly has no bet, the real ticket does. This is the first live test of the gate on a skipped day; settle and read tomorrow.
- Closing-move look (closing.csv h2h favourites >= 70%, only 43 settled): price shortened by 1+ point from morning to close 18/18 won, drifted 1+ point 10/14. It is the usual "closing line is smarter than the morning line" and too small to build on, but it supports a late re-check of the daily single as a future shadow once ~100 rows settle.
Researched: web search (titles only): selective prediction / abstention literature (SelectiveNet, NeurIPS 2019: trade coverage for risk with a target coverage), Data Golf on the favourite-longshot "bias", prediction-market calibration write-ups. They back what the depth gate does (abstain where the model is least sure) and offer no new data source. ESPN blocked in this sandbox (cached results); add_repo not available, repository cloned with gh.
Ideas considered (7 with the backlog): depth gate at a 90% floor (built, stable), late re-check of the safe single from closing moves (lead, wait for data), Brier-weighted blend, NHL/NFL/MMA heavy favourites after 1 Jan, Kelly-style abstention, extremised source average (dropped: a monotone change cannot alter a daily ranking), two-day rule.
Built: one replay rule + 2 tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 94.0%; live 12 of 14); abstention gates (depth 2+/3+/5+ at 85%, 2+ at 90%) 97-98% on 39-48 bets (lead, not proof; live as safe_deep). Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_deep v safe_cal on live days (25 Dec is the first skipped day); NHL/NFL/MMA heavy favourites after 1 Jan; a late re-check shadow when closing rows allow.


## 2026-12-25 (evening review): the depth gate skipped Christmas Day, and the real single lost

Measured:
- 25 Dec: the real single (Sydney Kings, 71%, 1.31) LOST 97-98 (results_all.csv). The live safe_deep shadow had no bet that day, so on its first skipped day the gate avoided a loss. One day: an anecdote, not proof, but it points the way the replay says (thin days are the weak spot). Real safe singles since 10 Dec: at best 12 of 15 (ticket 77 of 24 Dec not yet in the ledger). AI v no-AI: still no AI days (Gemini 429), prompts unchanged.
- Replay, 53 days (ESPN blocked in this sandbox, so 25 Dec is not in the replay yet): real rule 47/51 (92.2%, -2.8%); depth gate 45/46 (97.8%, +3.1%).
- NEW rule "deep days across sports" (2+ matches at 85%+ in at least 2 different sports; diversification view, one league-wide mis-pricing cannot fake the whole day): 33/34 (97.1%, +2.4%), but it bets on only 34 of 53 days against 46 for the plain depth gate with the same win rate. DROPPED: more skipped days, no extra wins.
Researched: no new search this evening; ESPN blocked (cached results used); add_repo not available, repository was already cloned and works with gh.
Ideas considered (6 with the backlog): cross-sport depth (built, dropped), late re-check from closing moves (wait for rows), Brier-weighted blend, NHL/NFL/MMA after 1 Jan, Kelly-style abstention, two-day rule.
Built: one replay rule + 3 tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single / banker (replay 92.2%); abstention gates (depth 2+/3+/5+ at 85%, 2+ at 90%) 97-98% (lead, not proof; live as safe_deep, first skipped day 25 Dec avoided a loss). Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_deep v safe_cal over about 20 skipped days; NHL/NFL/MMA heavy favourites after 1 Jan; late re-check shadow when closing rows allow.


## 2026-12-26 (review): is the depth gate's lead out of sample? Split table added

Measured:
- Ticket 77 (Sydney Kings, 25 Dec, 71%) lost; real safe singles since 10 Dec 12 of 15. The live safe_deep shadow skipped 25 Dec; on 26 Dec it has a bet (Celtic, 1.18). AI v no-AI: still no AI days (Gemini 429), prompts unchanged. Odds credits 693 (fine; month resets 1 Jan).
- NEW split table in fav_replay.md (51 settled days): first half real 24/25, gate 24/25; second half real 23/26, gate 21/21; on the 5 days the gate skips the real rule won only 2 of 5. So the gate's lead sits in the later days and on thin days, not in one early lucky stretch. Still found on the same days, so a lead, not proof; the live shadow is the real test.
Researched: web search (titles only): sports-betting Python toolbox (georgedouzas), soccer-draws-bettor, nickel5 write-up on betting models; none uses abstention on thin days, none gives new data. ESPN blocked in this sandbox (cached results), add_repo not available (cloned with gh).
Ideas considered (6 with the backlog): split table (built), late re-check shadow from closing moves (wait for rows), NHL/NFL/MMA after 1 Jan, Brier-weighted blend, Kelly-style abstention, two-day rule.
Built: fav_replay.split_table + 2 tests. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single (replay 92%; live 12 of 15); abstention gates 97-98% (lead, not proof; live as safe_deep, 25 Dec skipped day avoided a loss). Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_deep v safe_cal over about 20 skipped days; NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-26 (evening review): closing-move look again; too few joined rows, no change

Measured:
- Ledger ends at ticket 77 (25 Dec, lost); real safe singles since 10 Dec 12 of 15 settled. 26 Dec: real single and live safe_deep shadow both Celtic (1.18), result not yet settled. AI v no-AI: still no AI days (Gemini 429), prompts unchanged.
- Closing-move check on closing.csv (797 h2h rows) joined to results_all.csv: only 74 rows have a result (ESPN blocked in this sandbox, so results are stale). Closing chance 70%+: 36 of 39 won (92%) v 86% at the morning chance on 43 bets: the same "closing line is smarter" sign as yesterday, far too small to build a late re-check shadow on.
Researched: no new search this evening (morning review covered selective prediction and open-source betting projects); sandbox cannot reach ESPN.
Ideas considered (5 with the backlog): late re-check shadow (still waiting for ~100 settled rows), NHL/NFL/MMA heavy favourites after 1 Jan, Brier-weighted blend, Kelly-style abstention, two-day rule. None built today: no new evidence that justifies a change, and bot behaviour should stay stable while safe_deep collects skipped days.
Built: nothing. No tests run (no code change), no CHANGES.md entry, no preview.
LEADERS: win rate: real safe single (replay 92%; live 12 of 15); abstention gates 97-98% (lead, not proof; live as safe_deep). Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_deep v safe_cal over about 20 skipped days; late re-check shadow when 100 closing rows settle; NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-27 (review): the real single lost again; a pick-level gate (safe_sure) added as a live shadow

Measured:
- Ticket 78 (Celtic, 26 Dec, calibrated chance 82%, 1.18) LOST 1-1; the safe_deep shadow bet it too (the depth gate looks at the day, not at the pick). Real safe singles since 10 Dec: 12 of 16.
- Live safe_cal picks since 10 Dec by their own calibrated chance: under 85%: 0 of 4 (Plzen 79%, Tenn-Martin 79%, Sydney 71%, Celtic 82%); 85%+: 12 of 12. Out of sample (the rule was not tuned on these days). Replay agrees: pick chance at 85%+ 47/49 (95.9%), at 88% 45/46, at 90% 40/41.
- AI v no-AI: still no AI days (Gemini 429), prompts unchanged. Odds credits 647 (fine).
Researched: no new search (selective prediction work from earlier reviews covers it); ESPN blocked, cached results used; add_repo not available, cloned with gh.
Ideas considered (5 with the backlog): pick-level 85% gate (built, shadow), depth gate (kept, now seen to miss thin top picks on a deep day), late re-check from closing moves (waiting for rows), NHL/NFL/MMA after 1 Jan, Kelly-style abstention.
Built: shadow "safe_sure" (safe_cal pick, no bet if its own chance is under 85%; SURE_FLOOR), audit pair safe_sure v safe_cal, tests/test_safe_sure.py, test_power exclusion list. All tests pass. Real ticket, stake, tax and paper mode unchanged; no preview. Not a CHANGES.md-worthy change to the real ticket (shadow only), so no email.
LEADERS: win rate: abstention at 85%+ on the pick (live 12/12, replay 95.9-97.8%; now live as safe_sure) and depth gate 97% (replay; Celtic was a miss live); real safe single replay 92%, live 12 of 16. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_sure v safe_cal and safe_deep v safe_cal over about 20 skipped days; recommend to the owner abstaining under 85% if safe_sure keeps winning; NHL/NFL/MMA after 1 Jan.


## 2026-12-27 (evening review): sport-specific bar for the pick-level gate checked; no added value

Measured:
- No new settled tickets since the morning (ledger ends at 78, Celtic lost; real safe singles since 10 Dec 12 of 16). Today's single and safe_sure pick: Houston Rockets (87%, 1.08), above the 85% bar, so safe_sure bets today. AI v no-AI: still no AI days (Gemini 429), prompts unchanged. Odds credits 647.
- NEW replay rules (55 days, cached results): pick-level 85% gate 47/49 (95.9%, +1.1% after tax, bets 49 of 55 days) v real rule 47/52 (90.4%, -4.7%); with a 90% bar for football and tennis 48/50 (96.0%, +1.3%). One extra win on one extra day: no added value, the single 85% bar is enough. Dropped; do not repeat without 20+ differing days.
- Reason tried: football 80%+ favourites won 82.6% and tennis 66.7% against 86% for basketball in the favourite replay.
Researched: one web search on sport-specific calibration of heavy favourites (titles only: Polymarket-vs-bookmaker calibration write-up, calibration-for-betting paper in Annals of OR); nothing new beyond what the bot does (calibrated chance, abstention). ESPN is blocked in this sandbox (cached results); add_repo not available, cloned with gh.
Ideas considered (6 with the backlog): sport-specific bar (built in replay, dropped), late re-check from closing moves (still too few rows), Brier-weighted blend, NHL/NFL/MMA after 1 Jan, Kelly-style abstention, two-day rule.
Built: two replay rules + 4 checks in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: pick-level 85% gate (live safe_sure 12/12 above the bar, 0/4 below; replay 95.9%) and depth gate 97.8% (lead, not proof); real safe single replay 90.4%, live 12 of 16. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_sure v safe_cal over about 20 skipped days; NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-28 (review): three losses in a row; back-to-back rule tested and untestable

Measured:
- Ticket 79 (Houston Rockets, 27 Dec, 87% calibrated, sharp 89%, 1.08) LOST 102-119 to Oklahoma City. Three real losses in a row (Sydney 71%, Celtic 82%, Houston 87%); real safe singles since 10 Dec 12 of 17. Not foreseeable from the data: sharp, average and power chances all agreed at 87-92%. By the calibrated chance the pick-level 85% gate now stands at 12 of 13 above the bar and 0 of 4 below. Today's pick (Washington Huskies, 91%, 1.07) passes every gate (safe_cal, safe_deep and safe_sure all bet).
- Replay (56 days, ESPN blocked, cached results): real rule 47/53 (88.7%, -6.5%). Calibration of 80%+ favourites is fine (all favourites 70%+ 80.1% won v 81.5% claimed; z -1.2).
- NEW rule "rested favourite" (no own match in the 30 hours before kick-off): 48/53 (90.6%, -4.4%), but only 2 days differ and only 12 of 568 favourites at 80%+ are flagged tired (8 won). Untestable with this archive (it holds only matches the bot priced). Not live.
- Late re-check from closing moves: same 43 usable rows as before (shortened 18/18, drifted 10/14); closing.csv only records chosen bets, so it grows by about one row a day.
- AI v no-AI: still no AI days (Gemini 429), prompts unchanged; real ticket is a no-AI safe single.
Researched: web search on NBA back-to-back effects (arXiv 2408.10867, Action Network, Frontiers in Behavioral Economics 2024 on rest and betting-market pricing); the practitioner view is that the market already prices rest, which matches the tiny signal here. ESPN blocked in this sandbox; add_repo not available, cloned with gh.
Ideas considered (7 with the backlog): rested favourite (built in replay, untestable), late re-check (wait), cross-strategy agreement vote (dropped: strategies share one pick), safe_sure (kept), NHL/NFL/MMA after 1 Jan, Brier-weighted blend, Kelly-style abstention.
Built: one replay rule + 5 checks in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: pick-level 85% gate (12/13 above, 0/4 below, replay 95.9%) and depth gate 97.8% (lead, not proof; both live shadows); real safe single replay 88.7%, live 12 of 17. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_sure and safe_deep v safe_cal on live days (about 20 skipped days); if safe_sure still wins above 85% by mid-January, recommend making the real ticket skip days under 85%; NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-28 (evening review): no new results; selective-prediction literature checked, no change

Measured:
- Ledger still ends at ticket 79 (Houston, 27 Dec, lost); real safe singles since 10 Dec 12 of 17. Today's pick (Washington Huskies, 91%, 1.07) is pending; safe_cal, safe_deep and safe_sure all bet it, so the three shadows cannot separate today. ESPN is blocked in this sandbox (HTTP 403 from the proxy), so no fresh results; every replay figure is unchanged from this morning (real rule 47/53, 88.7%; deep-day gate 45/46, 97.8%).
- AI v no-AI: still no AI days (Gemini 429), prompts unchanged. Odds credits 614 (keys 0, 0, 114, 500) for the 3 days left in the month; fine.
Researched: one web search on conformal / selective prediction with abstention (NeurIPS 2019 SelectiveNet-style work, selective conformal risk control, online conformal abstention); it formalises what safe_sure and safe_deep already do (abstain below a confidence bar, with a coverage trade-off) and gives no new data or bar. Nothing to adapt with 17 live bets.
Ideas considered (5 with the backlog): conformal-style bar calibrated on a rolling window (equals the 85% bar at this sample size, no), late re-check from closing moves (still about 43 rows), Brier-weighted blend, NHL/NFL/MMA after 1 Jan, Kelly-style abstention. None built: no new evidence, and behaviour should stay stable while the abstention shadows collect days.
Built: nothing. No code change, so no tests run, no CHANGES.md entry, no preview.
LEADERS: win rate: pick-level 85% gate (live 12/13 above the bar, 0/4 below; replay 95.9%) and depth gate 97.8% (lead, not proof; both live shadows); real safe single replay 88.7%, live 12 of 17. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_sure and safe_deep v safe_cal on live days (about 20 skipped days); NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-29 (review): Huskies won; Brier test says no source to weight, blend idea dropped

Measured:
- Ticket 80 (Washington Huskies, 28 Dec, 91%, 1.07) WON 85-64. Real safe singles since 10 Dec: 13 of 18. Today's pick (Northwestern, 92%, 1.05, pending) passes every gate, so safe_cal, safe_deep and safe_sure all bet it and cannot separate.
- Live abstention evidence: of the 18 real singles, 4 had a calibrated chance under 85% and all 4 lost (0 of 4); 85%+ went 13 of 14. One-sided chance that all 4 below-bar bets would be among the 5 losses: p = 0.0016, but the bar was set on 27 Dec after 3 of those 4 losses, so it is in-sample. Out of sample since 27 Dec (Houston 87% lost, Huskies 91% won) is only 2 bets.
- NEW (Brier-weighted blend, 1,732 settled favourites at 60%+): Brier calibrated 0.1812, sharp 0.1814, power 0.1817, average 0.1817, lead books 0.1819; at 80%+ (570): 0.1220 to 0.1232, all five sources won 85.3% against 85.3-88.8% claimed. The gaps are in the fourth decimal: nothing to weight, a blend cannot add a point. The calibrated chance claims 87.5% where 85.3% won (z about -1.5): a mild over-claim at 80%+ only, no action.
- AI v no-AI: still no AI days (Gemini 429 on 29 Dec), prompts unchanged. Ledger 80 tickets.
Researched: one web search for open-source betting models with abstention and closing-line checks (mlb-kalshi-bot, georgedouzas/sports-betting, value-bet-model and similar; titles only, nothing new beyond what the bot already does: de-vig, calibration, closing-line check). ESPN blocked in this sandbox (cached results); add_repo not available, cloned with gh.
Ideas considered (9 with the backlog; see IDEAS.md): Brier-weighted blend (built as a table, dropped), multiple-comparisons caveat on the replay's 40 rules, late re-check (still about 43 rows), NHL/NFL/MMA after 1 Jan, Kelly-style abstention, rolling conformal bar, rested favourite, cross-strategy vote, per-sport isotonic fit.
Built: fav_replay.brier_table (new section "Which source predicts best?" in data/fav_replay.md) and 3 checks in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, so no CHANGES.md entry, no preview.
Caution for later reviews: the replay now holds about 40 rules scored on the same 56 days; some lead is expected by chance (best of 40). Only live shadow days count (safe_sure, safe_deep).
LEADERS: win rate: pick-level 85% gate (live 13 of 14 above the bar, 0 of 4 below; in-sample) and depth gate 97.8% (replay; both live shadows); real safe single replay 88.7%, live 13 of 18. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_sure and safe_deep v safe_cal on live skipped days; NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-29 (evening review): the abstention lead survives a random-skipping null

Measured:
- No new settled results since the morning (ledger ends at ticket 80, Huskies won; real safe singles since 10 Dec 13 of 18). Northwestern (92%, 1.05) is pending and passes every gate. AI v no-AI: still no AI days (Gemini 429), prompts unchanged.
- NEW test for the morning's multiple-comparisons worry (fav_replay.abstention_null, section "Is a skipping rule's lead more than luck?"): on the 54 settled days the real rule lost 6. The depth gate (3+ at 85%) skips 7 days holding 5 of those 6 losses; skipping 7 random days would do that with chance under 0.001. After allowing for the 6 pure gates tried: 2+ at 85% 0.000, 5+ at 85% 0.019, 2+ at 90% 0.013, sure-pick gate (85% on the pick) 0.005; the cross-sport gate 0.101 (not significant). Even a Bonferroni factor of 40 for all rules ever tried leaves the depth and sure-pick gates at or under about 0.2 to 0.04, so the lead is not just best-of-40 luck; it is still found on the same days, and the live shadows (safe_deep, safe_sure) remain the real test.
Researched: no new search (selective prediction, open-source betting projects and Brier work covered 25-29 Dec); ESPN blocked in this sandbox, cached results used; add_repo not available, cloned with gh.
Ideas considered (5 with the backlog): permutation null (built), drawdown/regime filter (wait for 40+ bets), extremised pool (blocked: monotone), late re-check (about 43 rows), NHL/NFL/MMA after 1 Jan.
Built: fav_replay.abstention_null + 2 tests in tests/test_fav_replay.py. All tests pass. Bot behaviour unchanged, no CHANGES.md entry, no preview.
LEADERS: win rate: pick-level 85% gate and depth gates (replay 95-98%, random-skip null p under 0.02 after correction; live shadows safe_sure, safe_deep); real safe single replay 88.9%, live 13 of 18. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: safe_sure and safe_deep v safe_cal on live skipped days; if they hold by mid-January recommend the real ticket skips thin days; NHL/NFL/MMA heavy favourites after 1 Jan.


## 2026-12-30 (review): Northwestern won, Rangers pending; safe_deep skips today, no change

Measured:
- Ticket 81 (Northwestern, 29 Dec, 92%, 1.05) WON. Real safe singles since 10 Dec: 14 of 19. By calibrated chance: 85%+ 14 of 15 (only loss Houston 87%), below 85% 0 of 4 (in-sample bar). Ledger 81 tickets, paper bankroll -1,285.
- Today's pick (Rangers v Dundee, 87%, 1.12, pending) passes the 85% pick gate (safe_sure bets) but safe_deep SKIPS today (fewer than 3 matches at 85%+). First live day where the two abstention shadows differ; the result of Rangers will separate them. Live safe_deep 2/3 settled, safe_sure 2/2, both tiny.
- AI v no-AI: still no AI days (Gemini 429 on keys 1, 2 and 4 for 3.5-flash-lite; 2.5-flash 404 on keys 3 and 4). Prompts unchanged. Odds credits 531 (keys 0, 0, 31, 500) with the month ending tomorrow; the quota resets on 1 Jan, so the 1 Jan NHL/NFL/MMA test is affordable.
Researched: web search on NHL favourite-longshot bias (titles only: emich "reverse favorite-longshot bias in the NHL", Aalto thesis, NBER paper, thescore weekly guides). The literature points to a reverse bias in NHL (heavy favourites not overbet), which supports testing NHL heavy favourites as a shadow after 1 Jan; no data of our own yet. ESPN blocked in this sandbox; add_repo not available, cloned with gh.
Ideas considered (6 with the backlog): NHL heavy-favourite shadow (wait for 1 Jan), late re-check from closing moves (about 43 rows), drawdown filter (wait for 40+ bets), rolling conformal bar (no), Kelly-style abstention, rested favourite (untestable). None built: the only open question is live safe_sure/safe_deep days, and changing behaviour now would only reduce the sample.
Built: nothing. No code change, so no tests, no CHANGES.md entry, no preview.
LEADERS: win rate: pick-level 85% gate (live 14 of 15 above the bar, 0 of 4 below; in-sample) and depth gate 97.8% (replay; live shadows); real safe single replay ~89%, live 14 of 19. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: Rangers separates safe_sure from safe_deep tonight; NHL/NFL/MMA heavy favourites from 1 Jan; recommend skipping sub-85% days around mid-January if the shadows hold.


## 2026-12-30 (evening review): no new results; prediction-market price looked at as a third source, not buildable yet

Measured:
- Ledger still ends at ticket 81 (Northwestern, 29 Dec, won); real safe singles since 10 Dec 14 of 19. Rangers v Dundee (87%, 1.12, kick-off 19:45 UTC) has no result in the archive yet (ESPN blocked in this sandbox), so the safe_sure (bets) v safe_deep (skips) split is not settled. AI v no-AI: still no AI days (Gemini 429), prompts unchanged.
Researched: one web search on Polymarket/Kalshi sports prices against Pinnacle (titles only: DEV "Polymarket paradox, 2,490 sports markets", oddspapi backtest, arXiv 2602.19520, LessWrong calibration of 7,661 Polymarket markets). The write-ups say prediction-market sports prices track the sharp books closely, with a small favourite-longshot lean at the extremes; none gives a free history we can join to our 70%+ favourites, and the Odds API feed has no such price. Nothing to adapt today.
Ideas considered (5 with the backlog): prediction-market price as a third source (blocked: no free price history), NHL/NFL/MMA heavy favourites from 1 Jan, late re-check from closing moves (about 43 rows), drawdown filter, Kelly-style abstention. None built: no new settled evidence, and behaviour should stay stable while safe_sure and safe_deep collect days.
Built: nothing. No code change, so no tests, no CHANGES.md entry, no preview.
LEADERS: win rate: pick-level 85% gate (live 14 of 15 above the bar, 0 of 4 below; in-sample) and depth gate 97.8% (replay; live shadows); real safe single replay ~89%, live 14 of 19. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: Rangers result separates safe_sure from safe_deep; NHL/NFL/MMA heavy favourites from 1 Jan (odds credits reset); recommend skipping sub-85% days around mid-January if the shadows hold.


## 2026-12-31 (review): Rangers won; stacking the two gates adds nothing

Measured:
- Ticket 82 (Rangers, 30 Dec, 86.5%, 1.12) WON. Real safe singles since 10 Dec: 15 of 20. By calibrated chance at the pick: 85%+ 15 of 16 (only loss Houston 87%), below 85% 0 of 4. Ledger 82 tickets, paper bankroll -1,274.75. Rangers was a safe_sure bet that won and a safe_deep skip (a missed win): out of sample since the 27 Dec bar, safe_sure is 3 of 3 settled, safe_deep 2 of 2.
- Today's pick (Sam Houston St v Missouri St, 92%, 1.05, pending) passes the 85% bar; safe_deep skips (thin day).
- NEW replay rule "sure pick on a 2+ deep day" (stacked gates): 49 of 50 (98.0%), the same as the plain 2+ depth gate; no added information, dropped. All tests pass.
- AI v no-AI: still no AI days (Gemini 429/404), prompts unchanged. Odds credits 497 (key 3 only) until the 1 Jan reset.
Researched: one web search on selective prediction/abstention in betting (titles only: arXiv 2603.08907, 2604.17194, 2602.04714, a Glasgow thesis, AI-pick-confidence blogs, a prediction-market agents write-up); no method beyond what the bot already does (de-vig, calibration, abstention gates, closing-line check). ESPN blocked in this sandbox (cached results, 12 failed requests); add_repo not available, cloned from the existing checkout.
Ideas considered (8 with the backlog): stacked sure+deep gate (built, dropped), NHL/NFL heavy-favourite shadow (cannot lift the win rate: favourites rarely above 75%), darts/snooker/volleyball pool widening (needs a free result source), pre-registered hold-out of the 85% gate (running), late re-check (about 43 rows), drawdown filter, Kelly-style abstention, extremised pool. None changes the bot.
Built: fav_replay rule SURE_DEEP2_NAME and 2 tests. Bot behaviour unchanged: no CHANGES.md entry, no preview.
LEADERS: win rate: pick-level 85% gate (live 15 of 16 above the bar, 0 of 4 below; in-sample bar, 3 of 3 since) and depth gates 97-98% (replay); real safe single replay 89%, live 15 of 20. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: Sam Houston St (92%); sure v deep on live skipped days; if the 85% bar holds to mid-January recommend the real ticket skips sub-85% days.


## 2026-12-31 (evening review): nothing new settled; no change

Measured:
- Ledger still ends at ticket 82 (Rangers, won); real safe singles since 10 Dec 15 of 20 (85%+ at the pick: 15 of 16, below 85%: 0 of 4, in-sample bar). Sam Houston St (92%, 1.05, kick-off after 20:00 UTC) is unsettled, so nothing separates safe_sure from safe_deep today. AI v no-AI: still no AI days (Gemini 429/404), prompts unchanged. All tests in tests/ pass.
Researched: one web search on selective prediction and calibration in betting models (titles only: georgedouzas/sports-betting, the "accuracy or calibration" paper in Machine Learning with Applications 2024, arXiv 2604.17194, the Polymarket sports-markets write-up). It repeats earlier findings: model selection by calibration (not accuracy) matters for betting, which the bot already does (de-vig, calibrated chance, Brier table); no new method to adapt.
Ideas considered (6 with the backlog): NHL/NFL/MMA heavy favourites on 1 Jan once the odds credits reset (waiting, cannot be tested sooner), late re-check from closing moves (about 43 rows), drawdown filter (needs 40+ bets), Kelly-style abstention, exchange-v-sharp gate, calibration-versus-accuracy selection (already how the chance is chosen). None built: no new settled evidence, and changing behaviour now would only shrink the live safe_sure/safe_deep sample.
Built: nothing. No code change, no CHANGES.md entry, no preview. ESPN blocked in this sandbox; add_repo not available, repo already cloned with gh.
LEADERS: win rate: pick-level 85% gate (live 15 of 16 above the bar, 0 of 4 below; in-sample) and depth gates (replay 97-98%; live shadows tiny); real safe single replay ~89%, live 15 of 20. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: Sam Houston St result; NHL/NFL/MMA heavy-favourite shadow from 1 Jan; recommend skipping sub-85% days around mid-January if the shadows hold.


## 2027-01-01 (review): Sam Houston St (92%, 1.05) lost; first saved loss for safe_deep; no change

Measured:
- Ticket 83 (Sam Houston St, 31 Dec, 92.0% calibrated, 1.05) LOST 70:76 (ledger -100, paper bankroll -1,374.75). Real safe singles since 10 Dec: 15 of 21. By calibrated chance at the pick: 85%+ 15 of 17 (losses Houston 87%, Sam Houston 92%), below 85% 0 of 4. 15 of 17 is 88% against a mean claim of about 90%: consistent with a calibrated bar, not a broken one. An 8% event happens about once in 12 bets; the loss was not foreseeable from data (no AI research that day; closing prices agreed with the morning price).
- Live abstention shadows out of sample since 27 Dec: safe_sure bets 3 of 4 (Rangers W, Northwestern W, Sam Houston L), safe_deep bets 2 of 2 and SKIPPED the Sam Houston day (a saved loss) and the Rangers day (a missed win). Separation is 1 saved loss v 1 missed win: no information yet. Today's pick Marist (87.5%, 1.09) is bet by both shadows (deep day).
- AI v no-AI: still no AI days (Gemini 429 on all keys, 404 on 2.5-flash keys 3 and 4); prompts unchanged. Odds credits reset today (keys 477/500/500/500).
Researched: one web search on heavy-favourite strategies with abstention (titles only: BeatTheBookie, datagolf "favourite-longshot is not a bias", a 2026 Bamberg thesis, the sports-betting toolbox, gambling.com low-risk multiples). Nothing beyond what the bot already does (de-vig, calibration, abstention, closing-line check). ESPN blocked in this sandbox; add_repo not available, cloned with gh.
Ideas considered (7 with the backlog): NHL/NFL/MMA heavy-favourite shadow (decided again not to build: NHL favourites rarely reach 85%, NFL regular season ends 3 Jan, and new sports would change the credit budget and the AI pool for no win-rate gain), late re-check (about 43 rows), drawdown filter (now 6 losses in 21, still noise), Kelly-style abstention, extremised pool, prediction-market third source (no free history), darts/snooker pool widening (no free results). None built: one more 8% loss does not justify changing a rule whose live record is on its expected line, and shadow samples are still tiny.
Built: nothing. No code change, no tests needed, no CHANGES.md entry, no preview.
LEADERS: win rate: pick-level 85% gate (live 15 of 17 above the bar, 0 of 4 below) and depth gates 97-98% (replay; live deep shadow 2 of 2 and one saved loss); real safe single replay ~89%, live 15 of 21. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: Marist today (both shadows bet); a 1 Jan-onwards count of saved losses v missed wins for safe_deep; recommend skipping sub-85% and thin days around mid-January only if the deep gate keeps its edge.


## 2027-01-01 (evening review): nothing new settled; no change

Measured:
- Ledger still ends at ticket 83 (Sam Houston St, lost); Marist (87.5%, 1.09) is pending, so nothing new separates safe_sure from safe_deep. Real safe singles since 10 Dec 15 of 21 (85%+ at the pick: 15 of 17, below 85%: 0 of 4). Replay (fav_replay.md, 57 of 60 days settled): real rule 87.7%, deep-day gate 97.9% (47 of 48, +3.2% after tax in-sample), unanimous-source gate 92.5%. AI v no-AI: still no AI days (Gemini 429/404), prompts unchanged. tests/test_fav_replay.py, test_markets.py and test_tracking.py pass.
- Break-even arithmetic kept in view: at 1.05-1.12 with 15% tax on winnings, a single needs roughly 93-96% wins to break even, so even the 97.9% deep-day gate only just clears it, on a small sample.
Researched: one web search on heavy-favourite strategies (titles only: gambling.com low-risk multiples, scores24 favourite study, two CEPR discussion papers, a 2018 arXiv paper). Nothing beyond what the bot already does; no free data to join. ESPN blocked in this sandbox; add_repo not available, repo cloned with gh.
Ideas considered (5 with the backlog): NHL/NFL/MMA heavy-favourite shadow (declined again, favourites rarely reach 85%), late re-check (about 43 rows), drawdown filter, Kelly-style abstention, prediction-market third source (no free history). None built: no new settled evidence, and changing behaviour would shrink the live shadow sample.
Built: nothing. No code change, no CHANGES.md entry, no preview.
LEADERS: win rate: deep-day gate 97.9% and pick-level 85% gate (replay; live 15 of 17 above the bar, 0 of 4 below); real safe single replay 87.7%, live 15 of 21. Return after tax at close: late tax-proof singles -1.7%, late wide favourites -2.1%; NOTHING beats the tax; go/no-go NO-GO.
To measure next: Marist result; safe_deep saved losses v missed wins; recommend skipping thin/sub-85% days around mid-January only if the deep gate keeps its edge.

## 2027-01-02 (review): Sam Houston lost at 92%; the depth gate saved it, the 85% bar did not

Measured:
- Ticket 83 (Sam Houston St, 31 Dec, 92%, 1.05) LOST; ticket 84 (Marist, 1 Jan, 1.09) WON. Ledger 84 tickets, paper bankroll -1,367.10. Real safe singles since 10 Dec: about 16 of 22.
- Live shadows: safe_sure (85% pick bar) 4 of 5 (since 28 Dec also 4 of 5: the Sam Houston loss passed the bar); safe_deep (3+ deep days) 3 of 4, and 3 of 3 since 28 Dec; it skipped Sam Houston (a saved loss) and Rangers (a missed win), bet Marist (won). Sample is tiny; the depth gate now leads the pick-level bar on live days since the bar was frozen.
- Favourite replay (all settled favourites): 90%+ won 92.7% (193), 85-90% 85.1% (181), 80-85% 80.6% (232). Calibration is about right, about 1-2 points high for 80-90%, z under 2 everywhere. Brier: all sources within 0.0007, no blend worth building.
- Today's pick (American Eagles, 1.05) is pending; safe_deep also bets it.
- Still no AI days (Gemini 429); prompts unchanged. Nothing beats the tax (NO-GO).
Researched: one search on calibration versus accuracy for betting models (Walsh and Joshi, Machine Learning with Applications 2024: pick models by calibration, which the bot already does) and selective prediction (arXiv 2604.17194): no new method.
Ideas considered: keep depth gate as the lead candidate for the real rule, pre-registered hold-out (running), NHL/NFL favourites (cannot pass 85%), darts/snooker pools (no free results source), drawdown filter, Kelly abstention. None built; bot unchanged, no CHANGES.md entry.
LEADERS: win rate: depth gate (replay 98%, live 3 of 4) then 85% bar (live 4 of 5, in-sample); real safe single live about 16 of 22. Return after tax at close: late tax-proof singles -1.7%; nothing beats the tax.
To measure next: American Eagles result; depth v sure on more live days; if the depth gate stays ahead to mid-January recommend it for the real ticket.
