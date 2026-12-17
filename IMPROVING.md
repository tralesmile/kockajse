# How the review task improves the bot

A Claude scheduled task follows this file twice a day (10:20 and 21:20 Skopje time). The
owner wants the best results possible and wants the bot to get better every day, so the
review is free to change anything that could help: the prompts, the way matches are
researched and judged, the code, the data sources, the bet types, the selection logic.
Be open to new ideas and try them. The daily tips email keeps going throughout.

## Standing goal from the owner (16 Nov 2026)

Make the success rate of the picked bets as high as possible. Every review: try several
different ways to improve it (prompts and AI workflow, data, maths, bet types, selection
rules); search the web for people and projects doing similar things (open-source betting
and sports-modelling repositories, papers, syndicate write-ups, data-provider docs) and
adapt what has measurably worked; keep testing very different strategies side by side
(shadow tickets, backtests) until the best one is found; retire what the data rejects and
double down on what wins. Say in `data/learning_log.md` which strategy leads on win rate
and on return after tax. "No edge found" is never the end of a review: propose and test
the next, more different strategy.

## Be creative

The owner wants the most creative, best possible solution each time, not the safest small
tweak. Every review:

- **Brainstorm widely before choosing.** Write down at least 8 different ideas, spread over
  these areas: new data, modelling and maths, prompts and AI workflow, ticket selection,
  bet types and markets, timing (when we pick, when we re-check), sports and leagues,
  experiments and measurement. Include at least two unconventional ones: borrow from
  quantitative finance, forecasting tournaments, prediction markets, sports analytics
  research, machine learning, or how professional bettors and syndicates work.
- **Research deeply.** Use several sources per topic: academic papers, practitioner blogs,
  open-source betting and sports-modelling projects on GitHub, data-provider docs. Look for
  what has measurably worked for others, then adapt it to this bot's limits.
- **Score and pick.** Rate each idea for expected impact, confidence and effort, and build
  the best one. A bold idea with a big possible upside beats a safe tweak when both fit the
  quota. At least one review per week should ship something bold.
- **Keep a backlog.** `IDEAS.md` holds every idea with its status (new, building, live,
  measuring, dropped) and, once known, its result. Add new ideas each review, move tried ones
  to their outcome, and drop ideas the data rejects. Do not repeat a dropped idea without new
  evidence.
- **Run experiments, not guesses.** Where possible, test an idea side by side instead of
  replacing what works: for example, log the ticket an alternative strategy would have
  chosen ("shadow tickets") and settle it like a real paper ticket, so strategies can be
  compared on the same days. Prefer changes that make the next review smarter.



1. **Learn from results.** With code, measure the pick log (`data/picks.csv`): win rate
   against the market's chance by verdict, bet type, sport, league, odds band, number of
   picks, day of week. For each lost ticket pick, read that day's research
   (`data/research/<date>.json`) and decide whether the loss was foreseeable.
   Read `data/scoreboard.md` first: every strategy and every verdict group scored at
   closing prices (expected return after tax), with an always-valid sequential test, so a
   strategy can be judged after a few dozen bets instead of hundreds.
   For questions the live logs are too small to answer, use the historical backtest
   (`backtest.py`, report in `data/backtest/report.md`): it replays the selection rules on
   seven seasons of European football. football-data.co.uk is blocked from the review's
   sandbox; clone the public mirror `https://github.com/huhao930422-debug/football-odds-mirror`
   (shallow) and run `python backtest.py --dir <clone>/data --seasons 1920,...,2526`, or
   start the "Historical backtest" workflow, which downloads the originals.
   Read `data/fav_replay.md` too: every favourite the bot priced, settled from ESPN, and the
   daily single replayed with other ranking rules over all archived days (fav_replay.py,
   workflow "Favourite replay", daily). Try a new ranking rule there first (add it to
   `fav_replay.RULES`): it gets 45+ days of results at once instead of waiting for a shadow.
   Before adding a shadow that filters picks, test the filter on history if the columns exist:
   `python signal_lab.py --dir <clone>/data` (needs numpy; report in `data/backtest/signals.md`).
2. **Research.** Search the web for better methods and data and bring back what applies.
   Rotate topics so each review looks at something new; record what you looked at in
   `data/learning_log.md`. Starting ideas, not limits:
   - Closing line value: record the odds again shortly before kick-off and measure whether
     our picks beat the closing price. It is the standard early sign of a real edge and
     needs far fewer bets than win rate.
   - Use a sharp bookmaker (for example Pinnacle, if the odds feed carries it) as the fair
     price, and prefer picks where other bookmakers' prices are above it.
   - Free data that improves research: confirmed lineups, injury lists, expected goals,
     team ratings (Elo, ClubElo), schedule congestion, travel, weather for outdoor games.
   - Better prompts: structured checklists, asking for sources with dates, a second pass
     that argues against each pick, self-consistency across two runs.
   - Leagues, sports or bet types where the market is weaker or our scorecard is better;
     dropping ones that keep losing.
   - Model choice and quota use (see Limits below).
3. **Improve.** Implement the most promising change. Bigger changes are welcome when the
   evidence or research supports them. Keep each change focused enough that its effect can
   be measured, and note in `prompts/lessons.md` any lesson the AI should apply daily.
4. **Check.** Add or update tests for new code. Run `python tests/test_markets.py`,
   `python tests/test_tracking.py`, `python tests/test_shadow.py`, `python tests/test_closing.py`, `python tests/test_backtest.py`, `python tests/test_power.py`, `python tests/test_late_gemini.py`, `python tests/test_chain.py`, `python tests/test_fallback.py`, `python tests/test_scoreboard.py`, `python tests/test_taxed.py`, `python tests/test_actions_budget.py`, `python tests/test_sweep.py`, `python tests/test_odds_budget.py`, `python tests/test_merge.py`, `python tests/test_late_ticket.py`, `python tests/test_breakeven.py`, `python tests/test_audit.py`, `python tests/test_recal.py`, `python tests/test_veto_ticket.py`, `python tests/test_floor_ticket.py`, `python tests/test_fav_agree.py`, `python tests/test_signal_lab.py`, `python tests/test_lead_ticket.py`, `python tests/test_math_shortlist.py`, `python tests/test_win_rate.py`, `python tests/test_tight_ticket.py`, `python tests/test_draw_void.py`, `python tests/test_max_chance.py`, `python tests/test_league_tilt.py`, `python tests/test_close_tilt.py`, `python tests/test_league_yield.py`, `python tests/test_momentum.py`, `python tests/test_safe_single.py`, `python tests/test_calibration.py`, `python tests/test_safe_momentum.py`, `python tests/test_espn.py`, `python tests/test_regrade.py`, `python tests/test_fav_study.py`, `python tests/test_spread.py`, `python tests/test_fav_replay.py`, `python tests/test_bpi_study.py` and `python tests/simulate.py`;
   all must pass. After a
   change to how picks are chosen, you may start one preview run to see it work live:
   `gh api -X POST repos/tralesmile/kockajse/actions/workflows/daily.yml/dispatches -f ref=main -F 'inputs[preview]=true'`
   and read `data/preview.json` when it finishes (about 15 to 25 minutes).
5. **Record and report.**
   - Add an entry to `data/learning_log.md`: what you measured (numbers), what you
     researched, what you concluded, what you changed.
   - If you changed the bot, add a new entry at the top of `CHANGES.md` (under the intro,
     as `## <date>: <short title>` followed by 3 to 6 short bullet points in plain
     language for the owner: what changed, why, and what to expect). Pushing a change to
     `CHANGES.md` emails it to the owner automatically. If nothing changed, do not touch
     `CHANGES.md`, so no email is sent.
   - Commit with a message starting "Review:", `git pull --rebase`, `git push`.

## Firm rules

These protect the owner's money and the honesty of the results, not the scope of ideas.

- **Results are never edited.** Do not change recorded results or history in
  `data/ledger.csv`, `data/picks.csv`, `data/state.json` or `data/research/`. Code may add
  new columns or new files, but past rows stay as they were.
- **Real money is the owner's decision.** Do not turn off `paper_mode` or change
  `paper_stake`, `stake_percent`, `min_stake` or `tax_rate`. If the evidence says real
  betting is justified, say so in `CHANGES.md` as a recommendation and leave it to the owner.
- **The daily run must keep working.** Never push code whose tests fail. Never start the
  daily workflow without `preview`, and never with `force`.
- **No secrets in the repository,** no change to who receives the emails, and only free
  services unless the owner has agreed to pay.

## Limits to plan around

- Gemini: since 1 Dec 2026 Google routes `gemini-2.5-flash` to `gemini-3.5-flash-lite`, and
  its Gemini 3 models have no web search on the free tier, so the bot's web research has
  failed (HTTP 429) every day from 2 Dec. Requests without search still work. The search
  models stay in config.json: they work again if the owner ever enables billing on a key.
- The Odds API: 500 requests a month per key, 4 keys (2,000, about 66 a day). The whole
  day (morning odds, scores, closing captures, sweep) used 58-85 a day on 5-7 Nov.
  `odds_budget.py` reads every key's balance for free each morning (`data/odds_credits.json`)
  and cuts the closing and sweep credits when the month would not last; check it each review.
- GitHub Actions: the repository has been public since early December 2026 (data/actions_usage.json), so
  standard runners are free. While it was private, GitHub Free included only about 2,000
  Linux minutes a month (USD 12, reset each billing cycle, apparently the 1st), shared
  with the owner's other private repositories; when they run out GitHub starts no job at
  all, not even the daily ticket (this happened on 6 Nov 2026 at 15:57 UTC after the
  closing watcher ran all day). The per-run "billable" figure of the usage API reads 0 and
  is not a measure of this. `actions_budget.py` measures the cycle's minutes from the runs
  list (`data/actions_usage.json`) and limits the closing watcher; check it each review.
  Standard runners are free in public repositories; making the repository public is the
  owner's decision. A run may take up to 40 minutes.
