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
