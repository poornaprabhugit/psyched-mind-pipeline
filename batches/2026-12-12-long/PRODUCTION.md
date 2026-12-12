# Production status – batch 2026-12-12 (resume file)

Approved by the user 11 Dec ~22:30. Releases: long 11 TV-on **Mon 14 12:00**, long 12 songs **Fri 18 12:00**; Shorts T01–T07 daily 16:00 (T01 Mon … T07 Sun). Weekly Claude usage 83% at 22:45 Fri, resets **Mon 14 16:59** → before the reset only long 11 + T01 are required; continue T02… while usage remains (keep a small reserve), then resume after the reset (scheduled reminder Mon 17:15 also re-enables the trend scouts, paused for this weekend only by the user).

| Item | Search | Picks | Cards/scenes | Render | Review | Delivered |
|---|---|---|---|---|---|---|
| Long 11 TV-on (Mon 14) | done (results/2026-12-12-long11-search – very weak, mostly unrelated) + gap search jobs/2026-12-12-long11g (simple 1–2 word queries, incl. ch5 lines L37/L39/L40 missed by the first builder) | – | – | – | – | – |
| Shorts T01–T07 | done (results/2026-12-12-shorts-search) | – | – | – | – | – |
| Long 12 songs (Fri 18) | done (results/2026-12-12-long12-search) – ch5/ch6 lines (L32–L44) missing: builder cut at "## 5 ·" which also matched "### 5 ·"; gap search needed | – | – | – | – | – |

Notes
- Pixabay returns mostly unrelated clips for long, specific queries ("woman asleep on couch tv light night"); 1–2 word queries work better. Good from the first long-11 search: L1 1-3 (old TV glowing in dark), L3 3-4 (woman wrapped in blanket by window), L5 5-3 / 5-4 (night city windows / silhouette at window), L22 22-1 (woman eyes closed, head back), L24 24-2 (TV static), L32 32-1 (hanging light bulbs) / 32-4 (TV static). Rejected: Nutella (brand), baby (child), animals/landscapes.
- Lean plan (usage): reuse motion-kit scene functions from tools/scenes_sat12_v5.py (card_live, chapter_opener, title_reveal, subscribe_bell); one final review pass only; no Gemini pass.
- Fallback for Mon 14 if long 11 isn't locked by Sun 23:00: rendered "Why You Speed Up When You're Almost Done" (jobs/2026-12-05-long08r) – T01–T04 would then point to a video that doesn't answer them, so prefer finishing long 11.

## Log
- 11 Dec ~23:55 – **Long 11 DONE**: hybrid render jobs/2026-12-12-long11r (results/2026-12-12-long11r-render), joined + tools/finish_long.py (end card assets/2026-12-12-long11/endcard.mp4, "Thanks for watching" only) + tools/post_v5.py chime → 5:09, −14.0 LUFS, no black. Jev clip check: 1 re-pick (L15 → study card s4). Thumbs A/B in thumbs/. Upload sheet upload-mon14-tvon.md. Final file in the session only (too big for git) – re-make: clone the results branch, `cat long11.mp4.part-* > long11.mp4`, then finish_long + post_v5 as above.
- **T01 DONE**: jobs/2026-12-12-t01r v3 (voice_rate 1.0 – the default 1.1 gave 16.8 s ≈ 214 wpm), 19.0 s, −16.8 LUFS.
- **Skipped for usage (user, 11 Dec, 83% weekly):** independent final review of long 11 (own frame-grid check only: no children, brands, readable screens or black frames seen; motion-kit cards hold 8–20 s on long lines – acceptable per last week's hybrid). Gemini review not run.
- **Next (after the Mon 16:59 reset):** T02 (picks: gap sheet shortsg T02 is weak – also view sh/T02 sheets; voice_rate 1.0), T03, T04 (needs a search – new study), long 12 (gap search for L32–L44, scenes_sat19_v5.py), T05–T07 (T07 code-drawn lips).
- 12 Dec – **Meta files:** the `_clean` variant only drops the on-screen card; the voice and captions still say "The full answer is in the video linked below", which doesn't exist on Facebook/Instagram. Fix: cut each Meta file right before the pointer sentence (find the caption pause after the open question; T01: trim at 15.95 s inside the filter graph, 0.3 s audio fade, then hold the last frame 2.5 s with the yellow "Follow for a new brain fact every day" card – user wants the follow kept) → "<id> META.mp4", ending on the open question + follow card; the caption carries the YouTube line (meta-captions.md). Do the same for T02–T07.
