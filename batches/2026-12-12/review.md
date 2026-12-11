# Script review – batch 2026-12-12 (11 Dec 2026)

**1 · Jev pre-check** (batches/2026-12-12/jev-check.md): 1 rule flag (Tue long, advice P=0.58) → fixed; 0 structure flags.

**2 · Adversarial first pass** (fresh Sonnet sub-agent, memory/review-adversarial.md adapted to scripts): **VERDICT FIX** – 0 Critical; High on Tue, Sat, T01–T05; T06/T07 PASS (Medium only). One fix round applied:

| Script | High finding | Fix applied |
|---|---|---|
| Tue | "So the TV helps you drift off" asserted after admitting no study tested a TV | "So a TV may help…", L34/L37/L39 hedged |
| Tue | Sleep-timer "30 or 60 minutes" reads as sleep advice after health lines | framed as "our idea, not something these studies tested", no minutes, recap line cut (also the Jev flag) |
| Tue | Raw 21.5% vs 15.6% inflates the link (adjusted RR 1.17) | VO + diagram now "17% more likely once other differences were allowed for"; raw numbers small grey |
| Tue | 48-word L27 + long lines | split into sentences (L6, L24, L27) |
| Tue | L41 "that's this video" / "two in the morning" confusing | "the next video is for you" |
| Tue | Clip queries returning readable TVs, phone UI, kids' rooms | TV-glow-on-wall / silhouette / screen-not-visible / empty-hallway night light |
| Sat | 8 "milk"s for ~5 s can't produce satiation (needs ~15 s) + metronome rhythm | "keep going while I talk – milk, milk, milk"; L6 "after about fifteen seconds"; MILK card stays up ~15 s |
| Sat | "a stuck song is mostly just sound" unhedged | "may be… that part is our reading, not a measured result" |
| Sat | Four abstract task diagrams (~50 s), effect size never said | compressed to 2 lines; "about two hundredths of a second" added |
| Sat | Gum dropped, TRY TODAY contradicts the breakout Short's fix | gum kept as the lab result + TRY TODAY "play it to the end – or chew some gum" |
| Sat | L44 "that's this video" | "and that's the next video" |
| Sat | Brand/children risks (gum pack, supermarket, speaker, guitar, outdoor friends) | unbranded / no-packaging / adult-only queries |
| T01 | open question didn't follow from eyelids; "red glow" fails in dim rooms; hard numbers | "bright light", "six percent… well under one percent", question "a TV glowing all night"; Tue L26 now names eyelids |
| T02 | design wrong (between-group, dim not dark), no "small study" | rewritten to the real design: 20 adults, dim night, then half under room light |
| T03 | "costing you sleep" overclaims (no total-sleep link); "→" card implies cause | "may keep you awake longer"; card "linked to"; title "Replaying the day in bed? What a study found" |
| T04 | passes filter (a) only; sleep-lab stock risk | flagged to the user (swap option in scripts.md); lab line = motion-kit brain halves |
| T05 | "two in three" vs 70.9%; (b) can't happen inside 24 s; "they knew" overstated | "seven in ten"; hook card "Try it later: …"; "many said" |

Medium items applied where cheap (Tue L3 "Often", L8 loop, promise "two reasons that fit the research", on-screen title no longer mirrors the source title, Harvey & Payne wording kept to the abstract; Sat L14, L17, L18/L20 hedges, cut L3/L4 throat-clearing; T06 bridge line; T07 "bah/gah/dah" for TTS + "for them"). Timestamps recomputed at 155 wpm (+2 s per chapter opener); re-hook gaps ≤ 79 s.

**Not changed (Medium, noted):** Tue subscribe ask sits at ~78% (after the biggest twist – earlier would cut a reason in half); T01/T05 point to a long that goes public 26 h later (user sets Related video at go-live); one shared pointer sentence on all 7 Shorts is the format under test.

**Final go/no-go** happens at video stage (Opus final review + Gemini if GEMINI_API_KEY exists), after the user approves the scripts.
