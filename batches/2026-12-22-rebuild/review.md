# Review – T04 regift rebuild (22 Dec)
- Round 1 (fresh Sonnet reviewer, v3 script cut): FIX, 9 High + 10 Medium. Fixed: candle drawn as a candle, hiding gesture, scale scene motion, floating props, roles labelled, source line moved out of the Shorts interface zone, tag twist labels, speech ≤ 190 wpm, final hand-over.
- Round 2 (another fresh reviewer): one-second test on frame 0 passed (video idea named correctly, wanted to know more); FIX for 1 High (candle floated behind Arjun) + 5 Medium + 6 Low. All addressed in v3 final; checked by the maker on frames, no third independent round (max 2).
- Not checked by anyone: how the voice sounds (owner listens).
- Script as spoken: jobs/2026-12-22-regift-v3 + -v4 (v4 lines win). Render: tools/anim/s2 (prep3.py → render.py → sound3.py). Final 62.9 s, -14.2 LUFS.
- 23 Dec (user feedback): voice re-recorded ~10% faster (lines ~160-200 wpm, shorter pauses, 55 s total); arms rebuilt with real shoulder/elbow/wrist. Final = T04-regift-short-v4.mp4. Lines: jobs/2026-12-23-regift-v5.
- 23 Dec 13:30: v5 after Gemini's audio review of v3 (transcript = script, no misheard words). Voice AndrewMultilingual, choppy/clipped lines reworded, closet crash softened, bass thinned under the numbers. Measured pitch variation same as standard Andrew (3.4 st) -> real modulation needs a better voice service. Lines: jobs/2026-12-23-regift-v6 + v7.
- 23 Dec evening: v6 (50 s) after a third outside review: setup, scale and ending tightened, twist now spoken ('Plot twist: Leo gave it to Maya, and Arjun gave it to Leo'), 'share' -> 'send to a friend'. Not taken: 'tag error' (intended twist), '33 friends regifted' (11 did), 'social suicide' wording. Lines: jobs/2026-12-23-regift-v6..v9 (latest wins).
- 23 Dec 19:40: v7 (52 s). Twist simplified ('It was Arjun's candle, all along!'), slower candle grab, voice recorded as 7 connected passages with speech punctuation (jobs/2026-12-23-regift-flow) + pitch movement widened x1.25 with PSOLA (tools/anim/s2/prep4.py): 4.55 -> 5.38 semitones SD. Passages alone did not change the SD. Use prep4.py for the next Shorts.
- 23 Dec 19:35: v8 (51.5 s) after a fourth outside review: number cards centred on their pins (pins were already right), 'THE GIVER' label in the opening, no cropped waving arm, closet .3 s shorter. No further review rounds planned.

## T05 gift card – 23 Dec
Independent review: one-second test PASS, verdict FIX (1 High, 5 Medium, 7 Low; no wrong numbers). All 13 fixed in one round, checked by the maker only. preflight PASS (54.0 s). Build: `PAGE=giftcard.html`, `prep4.py 1.25 2026-12-23-giftcard-flow`, `sound4.py … giftcard.events.py`, `grid.sh page times out.jpg`.

## Fact + standard check, 23 Dec ~22:45 (strategist chat; fresh adversarial reviewer, papers opened)
- **T05 gift cards (built): PASS.** Numbers match Helion & Gilovich 2014 (38 students, 47% vs 76%; store 21% vs 52%). Frame 0 rendered and checked: question only ("GIFT CARD… FOR TOOTHPASTE?!"), no number before ~18 s. 126 words ≈ 43 s. Note for any re-render: line 5 "the same shoppers did it too" → "real shoppers who used both" (they were 332 store customers, not the 38 students). Pinned comment changed to an either/or question.
- **T06 "I don't": PASS** after fixes – line 1 no longer reveals the winner; third group mentioned; either/or question before the follow gag. 121 words ≈ 41 s.
- **T07 future you: PASS** – either/or question added. 125 words ≈ 43 s.
- **Long 14 remake: FIX → applied** in claude/script-sat26-resolutions-v2.md: "checked in with most of the people every month" (basics group had only 3 check-ins); "the gap was small" (some help 62.3% vs basics 55.9%, significant); China study = Lunar New Year goals, one month; experiment line narrowed to the real Study 4 (app framed as fun → more use over 24 h); "a simple plan with one supporter, not a giant one". **Still open before render:** read Woolley, Giurge & Fishbach 2025 in full and confirm the Ns (facts.md has the abstract only). Medium: the thumbnail (Maya in color, others gray) hints at the answer.

## T06 + T07 – 24 Dec
Independent review: both FIX, no wrong numbers. T06: detached arm in the tattoo gag (now Leo's own forearm), tag under caption, floating sign (now held), LEO label. T07: brains labelled with the wrong Arjun (each now has his own portrait), note text, gifts over the face, "(a rough decade)" joke for the white hair, closet doors/candle continuity. All fixed in one round, checked by the maker. Lines "who" 206 and "guy" 235 wpm left (short lines).
T04 + T05 scheduled on YouTube 24 Dec (FOxMxD21e4g today 16:00, OfSGAdeEAiU Fri 16:00); old RLJzIdhzRIo + Q6j3-TnCYko set to private. Uploads as ≤3.8 MB re-encodes (SSIM .99) through Chrome file_upload. Facebook: T04 Reel picked by the user, scheduled 24 Dec 16:00.

## Long 14 remake – 24 Dec
Independent review: spoken numbers all correct; FIX for 2 High (group chart not starting at 0, 3 s empty scene), 6 Medium, 8 Low. All 16 fixed in one round, checked by the maker. Full texts read before the render (Woolley 2017 S1, Woolley 2025). 4:57, 1080p, −14 LUFS. Thumbnails: the "others in gray" idea was dropped (bad look, and misleading: nobody lost).
YouTube: T06 YVdZgGN7f6Q (Sat 16:00), T07 MrX3RU1TvC8 (Sun 16:00) scheduled 24 Dec; old MvyBrsvy5I0 + LCumJMnmRok private.
