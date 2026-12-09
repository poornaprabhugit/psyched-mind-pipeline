# Production status – package-test long videos 8–12 Dec (resume file)

All three scripts APPROVED by the user 7 Dec 22:12. Read this first when resuming after a usage-limit pause.

| Video | Script | Job (search → render) | Air | Status |
|---|---|---|---|---|
| Tue 8 detox | script-tue08-detox.md | jobs/2026-12-07-long08d | Tue 8 Dec 18:00 Amsterdam | cards ✓ · picks ✓ (gap round ✓) · RENDER pushed 7 Dec ~22:50 (jobs/2026-12-07-long08dr) → next: review render |
| Thu 10 last minute | script-thu10-lastminute.md | jobs/2026-12-07-long09l | Thu 10 Dec 18:00 | cards ✓ · picks ✓ · render job ready (batches/2026-12-07-long/render/long09l-render.json) → push to jobs/2026-12-07-long09lr after Tue render finishes |
| Sat 12 stay up late | script-sat12-staysup.md | jobs/2026-12-07-long10s | Sat 12 Dec 18:00 | cards ✓ · picks ✓ · render job ready (batches/2026-12-07-long/render/long10s-render.json) → push to jobs/2026-12-07-long10sr after Thu render |

## Steps per video (same as long 07/08)
1. Cards/diagrams: tools/diagrams_2026_12_07_<id>.py (copy the look of tools/diagrams_2026_12_08.py) → render mp4s → commit to assets/2026-12-07-<id>/ (repo:assets/... in render.json). Every 🟨 mark in the script = one card/diagram.
2. Picks: look at EVERY contact sheet (results/<job>-search), one literal clip per line (+ card), no AI faces/cartoons/logos/text. Gap search for weak lines (simpler queries, then photos).
3. render.json like jobs/2026-12-05-long08r/render.json (segments per chapter, settings 16:9, voice_rate 1.1, tighten) → push jobs/<job>r/render.json (never two render pushes back to back).
4. Jev clip check: write `clips=jobs/<job>r/render.json` to jobs/jev-check, push; re-pick fit_score < 1.5.
5. Review the render (frames, loudness −14 LUFS, blackdetect, joins, first 30 s) + fresh psyched-mind-review final gate.
6. Thumbnails (2 per video) + upload sheet (title 2 options for Test & compare, description, tags, pinned comment, Related/end screen notes) → SendUserFile; user uploads/schedules in Studio (or Chrome session).

## Deadlines and fallback
- Tue detox must be rendered + reviewed by **Tue 8 Dec 15:00 Amsterdam**. Otherwise: rendered long 08 (jobs/2026-12-05-long08r, "Why You Speed Up When You're Almost Done") airs Tue 8 and detox moves to Sun 13 Dec 18:00. Tell the user either way.
- Rendered long 08 → Tue 15, long 09 → Thu 17; long 10 (repetition test, script only) → Sat 19.
- Production first: don't run research/radar work while these renders are pending.

## Log
- 7 Dec 22:15 – Tue search done (10 sheets); Thu/Sat searches pushed; resume file written.
- 7 Dec ~22:50 – all picks done (108 unique clips, deduped across the 3 videos). Tue render pushed. Jev clip check (batches/2026-12-07-long/render/jev-clips.md) still running – apply re-picks after, re-render only the affected chapter. Picks files: batches/2026-12-07-long/picks-<vid>.json; builder: tools/build_long_2026_12_07.py (needs the results branches' candidates JSON in /tmp – re-fetch results/2026-12-07-<vid>-search and -gap-search).
- 8 Dec ~01:05 (resumed after limit) – Tue RENDERED (results/2026-12-07-long08dr-render, long08d.mp4 4:46, −14.0 LUFS, 1080p; chapters 0:00/0:30/1:15/2:08/3:09/3:44/4:16) + thumbs A/B in thumbs/; fresh final review running. Thu RENDERED (results/2026-12-07-long09lr-render, 4:24, −14.1 LUFS; chapters 0:00/0:28/1:04/1:49/2:17/2:56/3:31/3:51) + thumbs; my checks pass; possible swaps: dentist chair (health center line), bikini meditation (L39 'that task you named'), Apple logo on final laptop clip. Sat render pushed ~01:00.
- 8 Dec ~01:40 – Tue final review FIX (6 items) → swaps (drawer, plain room, phone unlock, daylight share clip), stray quotes removed, chapters 0/1/2/3/6 re-rendered (results/2026-12-08-long08dfix-render) + old L4/L5, joined in session, END CARD HOLD added with tools/finish_long.py (MPT leaves a black tail – applies to ALL long videos). Finals (session only, not in git – too big): /tmp/segs08/long08d_final.mp4 (Tue v2, 4:53), /tmp/v09/long09l_final.mp4 (Thu, 4:32), /tmp/v10/long10s_final.mp4 (Sat, 4:48). If /tmp is gone: re-fetch results branches and rerun join_long.py + finish_long.py. Tue v2 re-review running; Thu/Sat final reviews next.
- 8 Dec ~02:10 – Thu final review FIX (8) → fixed, full re-render v2 (results/2026-12-08-long09lr2-render), finished: /tmp/v09b/long09l_final.mp4 (4:31) – re-review running. Sat final review FIX (6 clips + quotes + 25-min diagram) → fixed, full re-render v2 queued (jobs/2026-12-08-long10sr2) → then finish_long.py + re-review. Tue v2 re-review waits for the USER to approve the reviewer's Bash permission prompt.
- 8 Dec (later) – Sat v2 review: FIX 1 (L9b Tokyo manga reader under "Chinese social media"). L1 re-rendered (jobs 2026-12-08-long10sL1b: real night apartments + night road; the first try reused the rejected CGI city 50352 – caught, the used-clip filter missed new-style URLs `/<id>_large.mp4`, fixed regex). Sat v3 joined + finished locally: /tmp/v10c/long10s_final.mp4 (4:46, −14.1 LUFS, chapters unchanged). Thumbs A "TIRED. STILL UP." / B "JUST ONE MORE" (tools/thumbs_sat12.py). Upload sheet updated. Re-check sent to the Sat reviewer.
- Sat v3 PASS (reviewer). Reviewer spotted v3 darker than v2 → cause: runner join flags output yuvj420p/pc while pixels are TV range; finish_long converted pc→tv and lifted blacks (Y 33→45). Fixed finish_long (setparams=range=tv). Thu final re-finished (levels now match segments; content identical) and re-sent. Tue (joined locally, tv) unaffected. Sat delivered.
- 8 Dec ~03:15 UTC – Tue: old reviewer stuck on a permission prompt → stopped; fresh reviewer: FIX (kids at dinner 147 s, ChatGPT UI 208 s, iPhone home screen 121 s, subscribe card looped 182 s, sheet chapters, facts line). Re-rendered L2–L4 (jobs/2026-12-08-long08dr3), new card c34_ten, subscribe card 11 s, facts.md line added. v3 at /tmp/v08c/long08d_final.mp4 → re-check sent.
- Tue v3 PASS (fresh reviewer). Delivered Tue video + thumbs + sheet. All three package-test videos delivered.
- 8 Dec ~13:30 – Tue v5d UPLOADED via Chrome + SCHEDULED Tue 8 Dec 18:00 GMT+1: https://youtu.be/3QopIJgBsIQ · title A/B test (A+A2 vs B+B2) set · end screen 4:30 (subscribe + best for viewer) · not for kids · AI disclosure No · Education/English. After live: pin comment, Related video on matching Shorts.
- 8 Dec ~15:30 – Thu + Sat rebuilt as HYBRID v5b (user rule 8 Dec): motion-kit scenes for cards/data/asks, stock for story moments. Process: Sonnet adversarial first pass (memory/review-adversarial.md) → one fix round (clip swaps, hedged lines, chapter hold 2.6 s, bigger source tags) → Opus final go/no-go → last blockers patched in-session (Thu 1:23 red frames covered; Sat: phone-alarm UI replaced by night window, smart-TV home screen covered by bedroom shot, watch brand blurred). Delivered: Thu v5b FINAL (4:25), Sat v5b FINAL (4:41), sheets + thumbs A2/B2. Not yet uploaded to Studio.
- 8 Dec ~16:20 – Tue v6 (opening re-voiced at 1.05, whole video 7% slower, keypad shot replaced, last line captioned; Sonnet pre-upload check after fix) UPLOADED + SCHEDULED Tue 8 Dec 18:00 GMT+1: https://youtu.be/kfuqj4kLIkE · A/B test A2 (drawn) vs B3 (stock photo) · end screen 4:43. Old v5d (3QopIJgBslQ) deleted forever (user approved). Reviewer forecast 30-s hold 50–60%.

## 9 Dec 2026 19:30 – Thu + Sat uploaded and scheduled (Studio via Chrome)
- Thu v6b → https://youtu.be/e0FdkCaqK6A, public Thu 10 Dec 18:00 (GMT+1). Title+thumbnail test: A + A3 vs B ("…(It's Not Laziness)") + B3. End screen: Subscribe + Tue detox video (kfuqj4kLIkE). AI use No, not for kids, Education, tags set.
- Sat v6b → https://youtu.be/EqTxQjqgYcE, public Sat 12 Dec 18:00 (GMT+1). Title+thumbnail test: A + A3 vs B ("Why You Stay Up Late Even When You're Exhausted") + B3. End screen: Subscribe + Thu video. AI use No, not for kids, Education, tags set.
- Tue went public 8 Dec 18:00 as planned.
- After each goes live: pin comment; Related video on matching Shorts.
