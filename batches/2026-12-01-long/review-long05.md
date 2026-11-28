# Review – Long 05 "What Dopamine Really Does" (Tue 1 Dec 18:00)

Reviewer: independent (did not make the video). Reviewed 28 Nov 2026.
Bar: would Kurzgesagt, Psych2Go or The School of Life post this as it is?

## Verdict: **FIX**

The science is mostly right, and the story (buzz → juice → no juice → liking vs. wanting → the maybe) is clear and well paced. The tech specs are clean. It does not clear the bar yet, for four reasons:

1. **There is no sound design at all.** No music bed, no SFX, and digital silence (−79 to −91 dB) between chapters. In a video about a phone *buzz*, the buzz makes no sound.
2. **A ~18 s near-static stretch** at 4:00–4:18.
3. **Arjun's notification and the "= no juice" tag sit on Maya's head** at 2:46–2:51. It reads as if Maya got the message.
4. **The description's chapter times are wrong**, plus two overclaims in the narration and two in the on-screen text.

## Tech (measured)
| Check | Result |
|---|---|
| Resolution | 1920×1080, 30 fps ✔ |
| Stream durations | video 347.333 s / audio 347.360 s → Δ 0.027 s ✔ |
| Loudness | −14.3 LUFS integrated, true peak −1.3 dBTP, LRA 2.7 ✔ |
| Silence > 1.0 s (−35 dB) | 5 chapter joins: 0:57.7 (1.45 s), 1:56.9 (1.40 s), 2:50.0 (1.41 s), 3:43.6 (1.44 s), 4:46.9 (1.38 s). End hold 5:38.1–5:47.4 (9.2 s, OK) ✘ |
| Black frames | 0.10 s at 2:51.3 and 0.13 s at 3:44.9 (chapter fades) ✔ |
| Actual chapter starts | 0:00 · 0:59 · 1:58 · 2:51 · 3:45 · 4:48 |

## Issues

| # | Issue | Severity | Time / location | Exact fix |
|---|---|---|---|---|
| 1 | No music bed or SFX anywhere. Gaps are digital silence; the "BZZ!" visuals (0:00, 4:38, 5:14) make no sound. The "sad little boop" planned in the script (ch02 dip) is missing. | must-fix | whole video | Add a soft music bed about 18–20 LU under the voice (fade under each chapter join, so the 5 gaps are no longer silent). Add SFX: phone vibration at 0:00, 2:44, 4:38, 5:14; juice "drip" at 1:13 and 1:44; light "ping" at 1:30, 1:40, 2:00; a low "boop" at the dip (2:06–2:12); a soft whoosh on each chapter card. Re-check that the total stays at −14 LUFS. |
| 2 | Near-static screen for ~18 s: three cards ALWAYS/HALF/NEVER with no change, while the VO walks through certain → impossible → fifty-fifty. Also there is no monkey in this chapter, but the VO says "showed monkeys different pictures… while the monkey waited". | must-fix | 3:58–4:18 (VO 3:51–4:17) | Bring back the monkey, facing a screen. Highlight each card as it is named: ALWAYS on "certain" (4:03), NEVER on "impossible" (4:06), then HALF on "fifty-fifty picture" (4:08). Dim the other two. Show a mini trace under each card: flat for ALWAYS and NEVER, a ramp rising for HALF, drawn during "activity slowly rose… might come" (4:11–4:17). Fill the empty stage at 3:50–3:55 with the monkey walking in / the screen turning on. |
| 3 | Arjun's notification "Your package is on its way" and the red "= no juice" pill sit on Maya's head and hair. Viewers will read it as Maya's message. | must-fix | 2:46–2:51 | Anchor both above Arjun (x ≈ 330/960 in the frame), the same as at 0:18. Keep them clear of both faces. |
| 4 | The description chapters are the script estimates (0:55 / 2:00 / 3:05 / 4:10 / 5:10). From chapter 2 on, each one is 3–22 s late. | must-fix | Description | Replace with: `0:00 Why the buzz feels better than the message` · `0:59 The juice experiment` · `1:58 When the juice doesn't come` · `2:51 Wanting is not liking` · `3:45 The maybe effect` · `4:48 The answer` |
| 5 | Overclaim: "And it explains why the phone is so hard to put down." Fiorillo 2003 is a monkey study. The script's own note says the phone link is "our example, not part of the study". | must-fix | 3:45 (ch04, 224.9–228.3 s) | Change to: "And it may help explain why the phone is so hard to put down." Re-voice ch04 only. |
| 6 | Overclaim / contradicts ch01: "It peaks at the signal and the maybe, not at the moment you get it." In ch01 an *unexpected* juice did cause a burst. | should-fix | 5:02–5:07 (ch05) | Change to: "Once the brain has learned the signal, it peaks at the signal and the maybe, not at the moment you get it." |
| 7 | On-screen "−99%" drops the "up to" / "in some rats" that the VO and facts.md have (depletion of *up to* 99%). | should-fix | 3:08–3:10 | Change the text to "up to −99%". |
| 8 | On-screen "← this is dopamine" next to WANTING makes dopamine *equal* wanting. Berridge & Robinson say dopamine is *needed for* wanting. | should-fix | 3:40–3:43 | Change it to "← needs dopamine". |
| 9 | The rat's thought bubble text overflows the bubble on both sides ("No" touches the left edge, "fun?" runs out the right) and collides with the "dopamine" meter label ("…mine"). It is also the scientists' expectation, not the rat's. | should-fix | 3:10–3:15 | Widen the bubble by ~20% and move it left of the meter. Change it to a lab-clipboard caption: "Expected: no dopamine → no fun?" |
| 10 | "Maya doesn't even look up" – but Maya looks straight at the camera with eyes up and smiling. | should-fix | 0:25.8–0:28.5 | Keep Maya's eyes down on the book (reading pose) until 0:29, then play the eye-roll on "She's seen this before". |
| 11 | The camera push-in crops the notification bubble at the top edge ("Your package" cut off). | should-fix | 0:26.5–0:28.5 | Move the bubble down ~80 px during the zoom, or zoom to 1.15× instead of the current ~1.3×. |
| 12 | The text "50%" overlaps the fading "dopamine build-up while waiting" label. For ~1 s there is double text before the curve draws. | should-fix | 4:18–4:20 | Fade the "build-up" label out fully before the axis labels fade in (or hide it at 4:17.5). |
| 13 | Mostly static: burst trace done, only the "Juice → burst" pill pops at 1:24.5. ~11 s with almost no change. | should-fix | 1:18.8–1:30.0 | Replay a second juice drop at ~1:23 ("Juice, burst." at 1:23.5) so a second burst appears in time with the words. Have the monkey smack its lips once at ~1:27. |
| 14 | Chapter 5 opens on a near-static couch for ~8 s while the VO repeats the open question. There is also no chapter label ("The answer" appears only later, half under the panel). | should-fix | 4:48–4:56 | Bring back the question card from 0:52 ("Why is the rush BEFORE the message…" + curve) over the couch for 4:48–4:55. Show the "The answer" label at 4:48. Start the dopamine panel lower or to the right so it does not cover the label at 5:00–5:15. |
| 15 | The dopamine panel covers the top of Maya's hair bun and half of the "The answer" chapter pill. | nice | 4:56–5:15 | Make the panel ~40 px shorter or move it right by 120 px. |
| 16 | The end screen area is busy: the couch and both faces are in the center for the final hold. YouTube end-screen elements (Subscribe + video) will sit on the faces. Note: the Thursday video is not public on Tue, so the end-screen element must be "Best for viewer" or be updated on Thu. | should-fix | 5:38–5:47 | From 5:38, scale the couch scene to ~60% and move it to the lower-left. Leave the right half and the center-bottom clear for the end-screen elements. |
| 17 | "Scientists believed that too" and "They expected the rats to stop enjoying sweet things" are true historically (the anhedonia hypothesis), but they are not in facts.md. "Without help, they wouldn't even eat on their own" comes from Berridge et al. 1989, which is not cited in the description. | should-fix | 0:42; 3:09; 3:26; description | Add to facts.md one line on the 1980s "dopamine = pleasure/anhedonia" hypothesis (Wise, 1982, Behav Brain Sci 5:39–87) with a link. Add Berridge, Venier & Robinson (1989), Behav Neurosci 103:36–45 to the description Sources. |
| 18 | VO simplifies Fiorillo's design: "One picture always meant juice. One meant juice half the time. One meant no juice at all". The study used 5 probabilities (0, .25, .5, .75, 1). The on-screen curve implies more points than 3. | nice | 3:51–4:00 | Optional VO: "Some pictures always meant juice. Some never did. Others, somewhere in between – like half the time." Or keep it and accept the simplification. |
| 19 | The lab chapter labels ("The juice experiment", etc.) show in ch01–ch04 but not in ch00 or the first part of ch05. | nice | 0:00–0:58, 4:48–4:58 | Add a chapter pill to ch05 from 4:48 (see #14). Leaving ch00 without one is fine. |
| 20 | Script file out of sync with the VO. The VO adds the Maya lines in ch00/ch04 and "their pockets", and says "nineteen eighties and nineties", not "1980s and 90s". | nice | script-tue01.md | Paste the final VO text into the script so future reviews and Shorts cut-downs use the real lines. |
| 21 | Thumbnail A repeats the title words: "IT'S NOT PLEASURE" next to the title "… (It's Not Pleasure)". The subtitle "What dopamine really does" is unreadable at small size and also repeats the title. | should-fix | thumb_A.jpg | Drop the subtitle. Change the big text to something the title doesn't say, e.g. "NOT THE PLEASURE CHEMICAL?" or "THE BUZZ > THE MESSAGE". Keep Arjun's wide-eyed face. |
| 22 | The thumbnails are not clearly different for Test & compare. They use the same layout (character left, 2-line yellow/white text right), the same dark purple background and the same glow; only the character changes. "(before you read it)" is unreadable at small size and touches the buzz arcs. | should-fix | thumb_B.jpg | Make B a different concept, e.g. the script's idea B: lightbulb vs. juice drop split, with a big green spark over the lightbulb only. Use a lighter or contrasting background (teal/orange) and "DOPAMINE FIRES HERE" with the arrow at the lightbulb. Delete "(before you read it)". |
| 23 | Title "What Dopamine Really Does (It's Not Pleasure)" (46 chars) is strong and has the search word "dopamine" first. It breaks the house title rule (voice.md: a question with "you" + one emoji), which was written for Shorts. | nice | Title | Keep it as is for the long video (recommended). If the voice.md rule is meant to cover long videos too, test it in Test & compare: "What Dopamine Really Does to You (It's Not Pleasure) 🧠". Then update voice.md so it is clear whether the rule covers long videos. |

## What already works (keep)
- **Facts:** Schultz (burst moves to the cue; little response to predicted juice; dip when juice is withheld), Berridge & Robinson (up to 99% depletion; "liking" reactions intact; dopamine needed for wanting), and Fiorillo (sustained ramp to reward time, largest at p = 0.5, absent at 0 and 1) all match facts.md and the papers.
- **Language and safety:** plain American English, no British spellings, no banned words, no medical advice, no expert persona. The safety line is in the description.
- **Visuals that match the VO:** the burst at 1:18 lands on "the dopamine cells fired" (1:17). The light at 1:30 lands on "added a signal". "A dip" at 2:12 lands on the word. "−99%" lands at 3:08. The BZZ at 5:14 lands on "Until the next buzz". The Thursday card matches the real Thu 3 Dec video (habits / not 21 days).
- **Story:** the open question is asked at 0:52 and answered at 4:48; the Maya payoff in ch04 is a good touch.
