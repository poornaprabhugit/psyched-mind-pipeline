# Trend radar – how it works

_Set up 28 Nov 2026 (user approved). **Test mode** until the long-video trial verdict (19 Dec batch): it watches, scores and predicts, but changes nothing in batches, topics or schedule. After the verdict the user decides whether its picks feed the weekly batch._

## Goal
Find topics and angles with real, rising demand in **US > India > UK** that fit The Psyched Mind, and turn them into a weekly shortlist that grows **watch hours** (the YPP bottleneck: 4,000 public long-form hours), not just views or money.

## Who does what

| Agent | Runs | Job |
|---|---|---|
| **YouTube scout** | daily (skipped if uploads ran/queued – API quota) | Videos in psychology / self-improvement / brain niches from the last 7 days that beat their own channel's median (outliers), US/IN/GB, via `jobs/research/*.json` → research workflow. Also YouTube search suggestions. |
| **Search scout** | daily | Rising Google Trends queries (when reachable), autocomplete, "people also ask". |
| **Community scout** | daily | Repeated questions on Reddit (r/psychology, r/getdisciplined, r/decidingtobebetter, r/productivity, r/india, r/AskUK, r/NoStupidQuestions) and Quora. Repeated questions = demand. |
| **Science & news scout** | daily | New studies (PsyPost, ScienceDaily, EurekAlert, journals' press pages) and news with a psychology angle. |
| **Culture & calendar scout** | daily | Public coverage of what is viral on TikTok / Instagram / X (no scraping – YouTube/platform terms rule), plus a 60-day calendar of US/IN/UK events (New Year, exams, festivals, awareness days, Valentine's…). This is the realistic "prediction" part. |
| **Analyst** | end of each daily run | Merges and de-duplicates scout output into `signals.csv` and scores each signal (below). Updates `watchlist.md` (rolling top 15 + an **Angles** section: max 2 video angles for each of the top 5 signals, each citing its evidence – a search phrase, an outlier title or a real question – no study numbers until verified on the paper; angles without evidence are skipped; test mode: angles never feed the batch). |
| **Skeptic** | Friday | Fresh agent that has NOT seen the strategist's reasoning. Attacks each candidate: is the evidence real (open the links)? is demand in our regions or elsewhere? is there a citable study? would it break a channel rule? |
| **Senior strategist** | Friday | Treats the channel as its own business. Writes the weekly brief: **first our own channel's week** (what worked / didn't and why, vs niche outliers) and **max 3 recommendations for next week**, then top 5 topics with angle, hook, title, format (Short / long), why now, evidence, and predicted range. Opens every brief with its own scoreboard. |
| **Scoreboard** | Friday | Grades the strategist's past calls (below). |

Scouts run on a cheaper model; the skeptic and strategist on the main model.

## Cadence
Scouts: **once a day, thorough, 05:41 Amsterdam, Sun–Fri** (no run on Saturday = weekly batch day). Strategist: Friday 17:17 (brief ready ~18:00). Our own channel's numbers come from the existing daily summary / stats files – no extra collection.

## Production first (user rule, 28 Nov – overrides everything)
Video production must never be slowed by the radar (Claude weekly usage, GitHub, YouTube API quota).
- If any production task (weekly batch, script run, daily summary) failed or hit a usage/rate limit → scouts skip the day (logged in `runs/skipped.md`); the strategist writes a short brief from repo data only.
- If render / voice / clip search / upload workflows are running or queued, or uploads ran in the last 24 h → no YouTube scout, no workflow triggers.
- Caps: 5 scouts on the cheaper model, ~30 tool calls each, ~25 min per run; YouTube scout max 15 searches; strategist never calls the YouTube API or GitHub workflows, max 1 sub-agent.
- The Claude weekly usage meter can't be read by the tasks: if it shows > ~70 % before Thursday, the user says so and the radar is paused (one switch).

## Scoring a signal (0–5 each, analyst)
- **demand** – how many people want it (search volume, views, repeated questions)
- **velocity** – rising, flat or falling over the last 7–30 days
- **competition** – how well top channels already cover it (5 = gap)
- **fit** – psychology, everyday moment, citable study, our audience, no medical/financial advice
- **lifespan** – `48h` / `weeks` / `evergreen`

`score = demand + velocity + competition + 2×fit` (max 25). Short-lifespan signals only matter if we can ship in time.

**Fast-lane alert:** score ≥ 21 *and* lifespan `48h` or `weeks` *and* a clear fit → push notification to the user. Expected rarely (target: ≤ 2 per month).

## Improvements (user approved 28 Nov 22:55)
1. **Lazy baseline:** every hit rate is also compared with the dumb rule "always predict the most common band of the last 4 weeks". The strategist only counts as useful if it beats that rule, not just the batch.
2. **One voice for recommendations:** the Friday brief is the only place for weekly change proposals; the daily summary reports facts and flags only.
3. **Data age:** the brief marks numbers FINAL (day-7 reached) or EARLY and draws lessons only from FINAL ones.
4. **Radar health:** each scout run logs scouts ok x/5, YouTube scout ran/skipped and failed sources in `health.md`; the brief reports it and proposes replacing a source that failed ≥ 3 times.
5. **Packaging:** the YouTube scout records outliers' title patterns, hooks, thumbnail styles and length in `packaging.md`; at least one weekly recommendation is about packaging (swipe-away and long-video CTR are our main problems).
6. **Verdict:** EARLY verdict in the brief of Fri 4 Dec (health, cost, usefulness – accuracy not gradable yet) and FULL verdict on Fri 18 Dec: a RADAR VERDICT – keep / cut / expand, with hit rates vs the lazy rule and the batch, recommendations that proved right, health and cost – for the user to decide.

## Skin in the game – the scoreboard
The strategist is graded two ways, and every brief starts with both numbers:
1. **Head-to-head predictions** (`shadow-predictions.csv`): every **Sunday** (first scout run after the Saturday batch has written the scripts, before Monday's first video) it predicts the **day-1** band (low < 50 · medium 50–200 · high > 200 views in ~24 h – the batch's own metric, so the contest is fair and graded within days) for every video going live that week, reading the scripts with the batch's predictions filtered out. The Friday brief grades them (`actual_day1`). Week 0 (30 Nov–6 Dec, predicted 28 Nov) was not blind and is excluded from the headline. Its hit rate is compared with the batch's (16–22 Nov: 21%; 23–29 Nov so far: 10%). If it can't beat that, its judgment doesn't earn more say.
2. **Demand forecasts** (`picks.csv`): for each shortlisted topic it predicts whether demand will be higher in 4 weeks (Trends / YouTube outliers). Checked on `check_date`.

After the trial: topics it picks that we actually make get tracked on watch hours, avg % viewed and subs per 1,000 views.

## Files
- `signals.csv` – every scored signal (one row each, with source link)
- `runs/<date>.md` – raw notes per scout run (+ `runs/skipped.md`)
- `health.md` – one line per run (scouts ok, sources failed)
- `packaging.md` – outliers' titles, hooks, thumbnails, length
- `watchlist.md` – rolling top 15 + upcoming calendar
- `briefs/<date>.md` – Friday brief
- `shadow-predictions.csv`, `picks.csv` – scoreboard

## Fixes after the first run (28 Nov)
Skeptic gets the candidates pasted into its prompt (not just a file); blind predictions moved to Sunday and the batch's calls filtered out; `git pull --rebase` before every push; fallback if the repo-attach step is missing; busy check falls back from gh → public REST → git log, and if nothing works the YouTube scout is skipped (fail safe). Study numbers count only when checked on the paper or its official abstract. The strategist reports setup problems but never edits tasks.

## Rules (same as the rest of the pipeline)
Fact-based: every signal has a source link; "no data" beats a guess. No scraping of logged-in platforms. Proposals only – strategy changes wait for the user.
