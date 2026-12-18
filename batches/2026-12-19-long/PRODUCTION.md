# Production status – batch 2026-12-19 (resume file)

Approved by the user 18 Dec (~14:30 Amsterdam). User asked 18 Dec "Are you creating the videos for the full week?" → yes, this session makes all 9 (no separate render task exists). Releases: long 13 gifts **Mon 21 12:00** (lock Sun 20 23:00), long 14 resolutions **Sat 26 12:00** (lock Thu 24 23:00); Shorts T01–T07 daily 16:00 Mon 21–Sun 27. No MPT random bgm (Content ID claim on T02 last week).

| Item | Search | Picks | Cards/scenes | Render | Review | Delivered |
|---|---|---|---|---|---|---|
| Long 13 gifts (Mon 21) | done + gap long13g | done (jobs/2026-12-19-long13r/picks.json; Jev: 3 weak clips dropped) | done – tools/scenes_mon21_v6.py → assets/2026-12-19-long13 (25 animated scenes) | started 18 Dec ~23:50 (jobs/2026-12-19-long13r) | – | – |
| Shorts T01–T07 | done + gap shortsg | done (jobs/2026-12-19-shortsg/picks.json; T02/T05 thin – no gift-card footage on Pixabay) | hook + pointer cards via render.py; number cards = post-render overlay (to do) | running (jobs/2026-12-19-shortsr, no bgm) | – | – |
| Long 14 resolutions (Sat 26) | done + gap long14g | done (jobs/2026-12-19-long14r/picks.json) | tools/scenes_sat26_v6.py → assets/2026-12-19-long14 (rendering) | – | – | – |

## Long 13 picks (first search; line n = script line × 10)
L10 → 10-2 (woman, Santa hat, red gift box) · L50 → 50-0 / 50-1 (man hands gift box to woman, park) · L150 → 150-5 (stacked wrapped gifts) · L190 → 190-2 (woman smiling with a rose) · L200 → 200-5 / 200-7 (morning mug) · L240 → 240-0 (couple on bench, closeness), 240-1 (adult group class) · L250 → 250-2 (pottery hands, alone) · L290 → 290-2 (yoga class hall) · L310 → 310-6 (couple at fair) · L320 → 320-2 (London shopping street), 320-4 (man with shopping bags). Rejected: animals, landscapes, Nutella (brand), kids (190-4), letterboxed 100-1, birthday-cake render 100-2.

## Log
- 18 Dec ~23:50 – first render runs (Shorts + long 13) rendered fine but **failed at upload: GitHub artifact storage quota hit** ("Usage is recalculated every 6-12 hours"). Fix: .github/workflows/render.yml now pushes each rendered video to its own branch `results/<job>-part-<id>`; the collect job clones those and publishes `results/<job>-render` as before (no artifacts). Old runs cancelled; Shorts + long 13 re-run.
- Long 14: Jev clip check flagged 7 single-clip lines (< 1.5) → one gap round (jobs/2026-12-19-long14g2) → re-picked L3, L5, L8, L16, L19, L21, L30 → render started (jobs/2026-12-19-long14r).
- Shorts: number cards are a post-render overlay (tools/shorts_cards.py, black on #FFE600 at h·0.20 while the study line is spoken; timing from word position).
- Next: when results land → finish_long + post_v5 for both longs (end card, chime), shorts_cards for T01–T07, own frame-grid check, one adversarial video review (Sonnet) per item, one fix round, deliver.
- 19 Dec ~00:15 – **GitHub Actions stopped starting jobs: "recent account payments have failed or your spending limit needs to be increased" (Billing & plans).** Told the user (message + push). Blocked: T03, T05 v2, long 14 L5/L6, all v2 re-renders.
- Rendered before the block: Shorts T01, T02, T04, T05 (v1), T06, T07 (part branches results/2026-12-19-shortsr-part-*); long 13 all segments (joined locally → 4:37 v1 with end card + chime); long 14 L0–L4.
- **v1 problems found:** voice_rate 1.0 + tighten 0.85 ran ~195–245 wpm (rule ≤ 190) and cut every animated scene short (scenes were sized for 144 wpm) → long 13 v1 is 4:37, below 5 min, with half-finished animations. Adversarial Sonnet review of T01/T02/T04/T06/T07: all FIX (child in a mall clip, store signage, CGI tree, letterboxed clips, fireworks over the study, Polish handwriting, missing brain diagram in T07, pace).
- **v2 prepared (push when billing works):** voice_rate 0.92 everywhere; long scenes re-rendered with T = words/3.0 + 1 s (measured pace); long 13 juggling clip out; Shorts v2 clip lists in batches/2026-12-19/render-shorts-v2.json (bad clips out; code-drawn 9:16 clips tools/shorts_scenes_1219.py → assets/2026-12-19-shorts: T02 gift cards, T05 gift card vs cash, T07 brain now vs in 10 years); long render jobs staged in batches/2026-12-19-long/render/long13-render.json + long14-render.json (copy to jobs/<job>/render.json to start).
