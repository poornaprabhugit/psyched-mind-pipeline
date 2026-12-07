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

### Scoring key – rubric v1 (user, 30 Nov 2026)
_Goal: the same signal gets the same score on any day, so accuracy can be checked later. Scouts may suggest numbers; the **analyst sets every score from this key only**. Each number must name the measurement it rests on in the `signal` text (e.g. "D4: 33.1K searches/mo · V0: marked Peaked · C2 unchecked · F5"). Take the **highest level the evidence reaches**; every piece of evidence needs a link. Signals scored before 30 Nov are pre-rubric._

**Demand: how many people want it now**
| | evidence (any one, in US/IN/UK or global) |
|---|---|
| 5 | ≥ 100K searches/month · a video on it with ≥ 1M views in the last 30 days · a poll showing ≥ 25% of adults in a target country want or do it |
| 4 | 20K–100K searches/month · video 250K–1M views (last 30 days) · ≥ 3 threads/posts with ≥ 500 upvotes or comments each |
| 3 | 5K–20K searches/month · video 50K–250K views · ≥ 3 independent sources ask or cover it (no counts) |
| 2 | 1–2 sources mention it, below the numbers above |
| 1 | no data (no link with a count, and fewer than 3 sources) |
| 0 | evidence that almost nobody cares (< 1K searches/month, outliers flop) |

**Velocity: direction over the last 7–30 days**
| | evidence |
|---|---|
| 5 | a dated metric at least doubled in the last 7 days · or a confirmed dated event within the next 7 days |
| 4 | dated metric up ≥ 50% over 30 days · or a confirmed event 8–21 days ahead |
| 3 | rising without a % (new trend lists, new coverage in the window) · or a seasonal peak that past years show starts within 30 days |
| 2 | flat / steady (evergreen coverage, no change) |
| 1 | no data (nothing dated in the last 30 days) |
| 0 | falling: marked "peaked", down ≥ 30%, or the event has passed |

**Competition: how well YouTube already covers our angle (5 = gap)**
Check: the top 10 YouTube results for the main search phrase (YouTube scout data or a YouTube search), last 12 months; count videos on the same angle with ≥ 100K views.
| | evidence |
|---|---|
| 5 | 0–1 such videos |
| 4 | 2–3 |
| 3 | 4–6 |
| 2 | 7–9 · **or not checked** (write "unchecked" – assume crowded) |
| 1 | 10 of 10, or a channel with ≥ 1M subs covered it in the last 30 days |

**Fit: one point for each box ticked (max 5)**
1. a psychology or brain mechanism (not general life tips or motivation)
2. an everyday moment people in the US/India/UK know
3. a citable peer-reviewed study exists (named; numbers verified later on the paper)
4. matches the current topic focus (trial: dopamine & habits) **or** a pattern that already worked for us (memory/scoreboard.md "Working")
5. no medical, financial-advice or YouTube-policy risk
Cap: if box 5 fails (medical/financial/policy risk), fit is **max 2**.

**Lifespan:** `48h` = tied to a dated event in the next 7 days or a news spike · `weeks` = a seasonal or social trend expected to last 2–8 weeks · `evergreen` = a question people asked a year ago and will ask a year from now.

**Ties:** in the watchlist, rank equal scores by fit, then by velocity.

### Checking the key (calibration)
- `picks.csv` already checks demand 4 weeks later. On top of that, the **Friday brief** checks signals scored 28+ days earlier: did signals scored ≥ 18 grow (Trends / outliers / more coverage) more often than those scored ≤ 14? Did velocity 4–5 signals actually keep rising? Report it in one line ("rubric check").
- If a level never or always fires, or high scores don't beat low scores, the strategist **proposes** a change (thresholds, weights, alert bar). The user approves it, and it is logged below with the date and a new version number. Old rows keep their version; never re-score history silently.

### Rubric changes
- **v1 – 30 Nov 2026 (user):** first fixed key (above). Alert bar unchanged at ≥ 21. First run under v1: 1 Dec 2026. On that run the watchlist marks changed scores "v1" instead of an arrow (the change comes from the key, not the trend); normal arrows from 2 Dec. Sample re-scores of 30 Nov signals under v1: New Year resolutions 20 → 20 (D5 poll 31% · V3 seasonal · C2 unchecked · F5); dopamine detox 18 → 17 (C1: 5M-sub channel covered it in Nov); Spotify Wrapped 17 → 16 (D3 no count · V5 event in 2 days · F3 no named study, not the trial topic).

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

## Fixes 7 Dec 2026 (user: "eliminate the blockers")
- **Named channels never cut:** scripts/channel_research.py now always keeps the channels in `handles` (outside the `max_channels` cap and `min_subs`) and logs every handle lookup found true/false. Before, they were looked up and then dropped, because only the 20 channels with the most search hits were kept.
- **No more watch-page fetches needed:** each upload now carries the first 300 characters of its description (`desc`) and its thumbnail URL (`thumb`), so the YouTube scout reads hooks from the data and can open the thumbnail image instead of the refused youtube.com page.
- **Competition measured:** `query_results` lists the top 10 videos per query and region (title, channel, views, length, date) – the rubric's competition count comes from this instead of "unchecked".
- **Page refusals:** scouts get every URL from a WebSearch result first (never typed from memory), which is what the unattended run allows.

## Idea mine – the "5:1" proven-idea lens (user, 7 Dec 2026 – applies from the next scout run)
_Why: our radar only kept channels ≥ 100K subs and called a video an outlier at ≥ 3× its own channel's median. That misses the clearest demand signal there is: a **small channel's** video that got far more views than the channel has subscribers – especially when it is badly made, because then the IDEA carried it. Source of the method: Shane Hummus, "3 Boring But EASIEST steps to get 1,000 YouTube Subscribers" (transcript read 7 Dec): channels < 100K subs, views ≥ 5× subs, weak thumbnail/production → remake the idea better (never copy the video). Same idea as Paddy Galloway's "study outliers in your niche". Docs vs reality: YouTube doesn't comment on this; our own idea-mine hit rate is the judge (tracked below)._

**Data (scripts/channel_research.py since 7 Dec):** every research job now returns `idea_mine` – all videos found by its searches with views ≥ `idea_ratio` (5) × channel subs, on channels with 1K–100K subs (hidden counts skipped), sorted by ratio, with title, views, subs, ratio, length, date, `desc`, `thumb`. It scans the `video_queries` results for free, plus optional `idea_queries` with their own window and length.

**YouTube scout, every run (on top of the 15 trend searches – user-approved extra ~600 quota units/day; still skipped when the production busy check fails):** add to the day's job file
`"idea_queries": [2 queries – the next 2 from research/trends/idea-queries.md, rotating], "idea_duration": "medium", "idea_published_after": <12 months ago>, "idea_ratio": 5, "idea_min_subs": 1000, "idea_max_subs": 100000`.
Then, from `research/trend-<date>.json` → `idea_mine`, for the top 10 by ratio:
1. Open the thumbnail (download `thumb` with curl into the scratchpad and Read it; WebFetch if curl is refused) and read title + `desc`.
2. Production: **WEAK** = any of: the title repeated as text on the thumbnail, no clear focal point/face, low contrast or blurry still frame, slideshow / no-voice / text-only hints in the description, rambling or generic title. Otherwise **OK**.
3. A WEAK video with ratio ≥ 5 = **PROVEN IDEA** (the idea carried it). OK production with ratio ≥ 5 = good idea + good packaging – still log it (packaging lesson for packaging.md).
4. Append one row per video to `research/trends/idea-mine.md`: date · title + link (https://youtu.be/<id>) · channel · subs · views · ratio · length · published · production WEAK/OK + why · the idea in one line (the viewer's question) · our better angle in one line (our study, everyday moment, packaging) · fits dopamine & habits yes/no · already made? (memory/topics_log.md).
5. Analyst: the top 3 PROVEN IDEAS (weak production, fits the current topic rule, not made yet) go into `watchlist.md` under a section **"Proven ideas"** with their ratio and link.
Rules: never copy a title, thumbnail, structure or script – same viewer question, our own study, story and packaging (playbook §1, YouTube inauthentic-content policy). A ratio from a channel < 1K subs or a video < 30 days old is noise – skip.

**Strategist (Friday):** reads `idea-mine.md` (last 7 days) and adds section **(g) Proven ideas** to the brief: top 5 with ratio, why production was weak, our better version, format (long first – watch hours), and which upcoming slot it fits. At least 2 of the 8 step-5 candidates come from the idea mine when it has fitting rows. Scoreboard: each proven idea we make gets `source=idea-mine` in picks.csv so its day-7/day-28 result can be compared with our other videos (hit rate of the lens).
