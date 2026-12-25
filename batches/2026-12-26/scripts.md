# Batch 2026-12-26 – SCRIPTS – Mon 28 Dec – Sun 3 Jan – WAIT FOR THE USER'S OK

_Written Fri 25 Dec 2026, 13:34–18:00 Amsterdam (scheduled weekly batch). SCRIPTS ONLY – no voice, animation, clip search, render or upload before the user's approval is recorded (memory/scoreboard.md or claude/channel-status.md)._

**How I read this week (unattended run, no one to ask):** the user had Muse make the 21–27 Dec videos (24 Dec 18:19) and said Claude may be used for something else if Muse does better. This batch is written anyway, as the schedule asks, so the user has a ready plan whichever tool makes it. It follows the **newest user-approved format** (animated story Shorts with Arjun, Maya and Leo – memory/shorts-standard.md, 23 Dec; animated long like the long 14 remake) instead of the 11 Dec stock/tied-pointer format in the task prompt, because the 22–23 Dec decisions are newer. Where the two differ I say so below.

**Week:** 7 Shorts, 1 per day at **16:00 Amsterdam** + 2 long videos at **12:00** (Mon 28 Dec + Fri 1 Jan).
- **Long A · Mon 28 Dec 12:00 – REUSE, already finished:** "Psychology of People Who Keep Their New Year's Resolutions" (Claude's animated long 14 remake, 4:57, C2-resolutions-long.mp4 + 2 thumbnails, never uploaded; user 24 Dec: "keep them, reuse later"). New Year topic → it has to go out before ~mid-January. See batches/2026-12-26-long/mon28-resolutions-reuse.md. **No new script; check first that Muse did not publish its own resolutions long on 26 Dec.**
- **Long B · Fri 1 Jan 12:00 – NEW:** "Your Brain Fills In Sounds You Never Heard" (working title) – batches/2026-12-26-long/script-fri01-hearing.md. Follow-up of the **T05 "write a word" BREAKOUT** (438 day-7 FINAL = 7.0× the median, 25 Dec) and of the words & sound self-test signal (word 1,401 · stuck song 1,176 · McGurk 1,005 · own voice 643 · write a word 438). Main study Warren 1970 (Science) – new to the channel.
- Fri 1 Jan is New Year's Day (traffic unknown). Option for the user: move long B to Sat 2 Jan 12:00 and tie only Sat–Sun Shorts to it.

## Schedule
| Day 16:00 | ID | Topic (study) | Filter | Linked long → the question it leaves open | Related link live | Prediction (day-1) |
|---|---|---|---|---|---|---|
| Mon 28 Dec | **T01** | "I don't" vs "I can't" (Patrick & Hagtvedt 2012) – **REUSE, finished** (YVdZgGN7f6Q, private) | b + c | Resolutions long → "So which resolutions actually last a year?" | live (Mon 12:00) | medium |
| Tue 29 Dec | **T02** | Future me feels like a stranger (Ersner-Hershfield 2009) – **REUSE, finished** (MrX3RU1TvC8, private) | a + b | Resolutions long → same | live | low |
| Wed 30 Dec | **T03** | Habits stay behind when you move (Wood, Tam & Witt 2005) – NEW | a + c | Resolutions long → "If a new date doesn't change your kitchen, what makes a resolution stick?" | live | medium |
| Thu 31 Dec | **T04** | Talk to yourself as "you" (Dolcos & Albarracín 2014) – NEW | b + c | Resolutions long → "What should the resolution itself say?" | live | medium |
| Fri 1 Jan | **T05** | A spoken phrase turns into a song (Deutsch et al. 2011) – NEW | a + b | Hearing long → "Why does repetition change what you hear?" | live (Fri 12:00) | high |
| Sat 2 Jan | **T06** | Bouba or kiki? (Ćwiek et al. 2022) – NEW | a + b | Hearing long → "Why do people with different languages agree?" | live | high |
| Sun 3 Jan | **T07** | You can read jumbled words… slower (Rayner et al. 2006) – NEW | a + b | Hearing long → "If you can read it, what is your brain doing?" | live | high |

**Filter (user, 9 Dec, ≥ 2 of 3):** (a) happens to your body/senses/memory without choosing, (b) you can feel or test it during the Short, (c) a small everyday habit people secretly do. All 7 pass two. T05–T07 are self-tests – the shape of all five recent Shorts that beat the median by far.

**Predictions** (bands: low < 50 / medium 50–200 / high > 200 day-1 → memory/predictions.csv). High = live self-test on the words & sound / perception theme. Holiday week (28 Dec – 3 Jan) traffic is unknown → weaker calibration. Day-7 is the fairer judge (lesson 25 Dec: slow climbers).

**Ending (differs from the task prompt):** memory/shorts-standard.md (23 Dec, user approved T04 v8 with it) drops the spoken "full answer is in the video linked below" line – measured click-through ≤ 0.14–0.8% (scoreboard 23 Dec). So every Short ends with an either/or question + the like/follow joke. The tie stays: **Related video = the linked long**, and the description names it. If the user wants the pointer back, each new Short has a ready **[optional pointer]** line (adds ~3 s).

**No stock clips this week** (all animated, cast + code-drawn props) → no Pixabay queries needed. The CLIP RULES below apply only if a scene falls back to stock.

## CLIP RULES AT PICK STAGE (user, 9 Dec – only for any stock fallback)
1. No children. 2. No readable phone/app/TV screens. 3. No logos or brands. 4. No CGI/3D renders. 5. Places and cultures must match the line. 6. No AI faces, cartoons from other sources, letterboxing, near-black or flat-colour clips. 7. First frame must literally match line 1. 8. A bad clip is swapped for a better stock clip, unless the line is about data (then animation).

## Production notes (render session, after approval)
- Voice: Andrew (en-US-AndrewMultilingualNeural), connected passages of 1–3 lines, rate ≈ −8 %, `prep4.py 1.25`; 160–195 wpm per line.
- Page: copy `tools/anim/s2/regift3.html`; reuse cast, sets.js/sets2.js; `preflight.py` before render; checklist in shorts-standard.md §6; one independent review + one fix round.
- T05 needs our own voice repeating the phrase (no copied audio); T06 two code-drawn shapes; T07 code-drawn text cards.
- AI disclosure **Yes** on every upload (user, 22 Dec).

---

## T01 · Mon 28 Dec 16:00 · Psychology of People Who Say "I Don't" ✋ — REUSE
Finished video YVdZgGN7f6Q (private, built 24 Dec, passed review). Script: batches/2026-12-22-rebuild/t06-t07-drafts.md (T06). Change only the schedule and the Related video (→ resolutions long, after Mon 12:00). Pinned comment: "I can't" or "I don't" – which one do you say? 👇 · Filter b + c · Prediction medium.

## T02 · Tue 29 Dec 16:00 · Psychology of People Who Leave It to Future Me 🪞 — REUSE
Finished video MrX3RU1TvC8 (private, built 24 Dec, passed review). Script: batches/2026-12-22-rebuild/t06-t07-drafts.md (T07). Related video → resolutions long. Pinned comment: Do it now, or leave it to future you? 👇 · Filter a + b · Prediction low (abstract topic, 18-student study).

---

## T03 · Wed 30 Dec 16:00 · Psychology of People Whose Habits Stay Behind When They Move 📦
**Hook card:** NEW CITY. NO HABITS.
**Linked long:** Psychology of People Who Keep Their New Year's Resolutions (Mon 28) · **Filter:** a + c · **Prediction:** medium (everyday moment, no number contrast)

| # | Voice | Picture |
|---|---|---|
| 1 | Leo jogged every single morning... until he moved to a new city. | Leo jogging past his old bakery; a moving box lands on him, cut to a new street, Leo in pajamas, confused |
| 2 | His running shoes? Still in a box! | Shoes in a box labeled SHOES, looking lost; Leo spins with a map upside down |
| 3 | Researchers followed 115 students who switched colleges, and asked about exercise, the news and TV, a month before the move and four weeks after. | Study credit: Wood, Tam & Guerrero Witt 2005 · 115 students. Three icons: shoe, newspaper, TV; calendar flips |
| 4 | A habit mostly survived when its setting stayed the same, like working out in a similar gym. | Maya lifts weights in an old gym and a new gym that look alike – she shrugs, keeps going |
| 5 | When the setting changed, the old autopilot lost its grip, and people did more of what they actually intended. | Leo's old habit (a little gray TV couch) waves goodbye from the moving truck; a thought bubble "I MEANT to read more" turns real |
| 6 | It's one small study, and people rated themselves, so it's a clue, not a rule. | Arjun stamps "CLUE" on a sticky note, not "RULE" |
| 7 | So for Leo, a new city might be the best time to start... anything. | Leo opens a box: a book, a guitar and a skateboard tumble out on his head |
| 8 | Fresh start in a new place, or same old routine? Tell us below. | Two signs: NEW PLACE / SAME ROUTINE |
| 9 | And follow us. We're a habit worth packing! | Leo zips Arjun's follow button into a suitcase; buttons FOLLOW / SEND TO A FRIEND |

[optional pointer] Which New Year's resolutions last? The full answer is in our video on this channel.
**Description:** A habit is tied to the place where it happens. In a study of 115 students who transferred colleges, exercise, newspaper and TV habits mostly survived the move only when their setting stayed similar; when the setting changed, behavior moved closer to what people intended. Self-reports, one sample – a pattern, not proof. Full video: "Psychology of People Who Keep Their New Year's Resolutions" (on our channel).
Source: Wood, W., Tam, L., & Guerrero Witt, M. (2005). Changing circumstances, disrupting habits. Journal of Personality and Social Psychology, 88(6), 918–933. https://doi.org/10.1037/0022-3514.88.6.918
**Pinned comment:** New place, new habit – or same routine anywhere? 👇
**Gags:** box on Leo; lost shoes; habit-couch waving from the truck; objects falling on Leo.

## T04 · Thu 31 Dec 16:00 · Psychology of People Who Talk to Themselves as "You" 🗣️
**Hook card:** "I CAN" OR "YOU CAN"?
**Linked long:** Psychology of People Who Keep Their New Year's Resolutions (Mon 28) · **Filter:** b + c · **Prediction:** medium (say-it-now test on New Year's Eve; small effect)

| # | Voice | Picture |
|---|---|---|
| 1 | Do you talk to yourself? Maya does... in the mirror. | Maya at a mirror, fists up like a boxer; Arjun peeks in, slowly backs out |
| 2 | So, does she say "I can do this"... or "you can do this"? | Two speech bubbles: I CAN / YOU CAN |
| 3 | Researchers asked 90 students to write themselves advice before a word puzzle. Half started with "I". Half started with "you". | Study credit: Dolcos & Albarracín 2014 · 90 students. Two desks, pencils, anagram tiles |
| 4 | The "you" group solved more puzzles, about 17 and a half, versus 16. | Two stacks of tiles grow: 17.5 / 16.0, scale starts at zero |
| 5 | With exercise, "you" advice meant more planned workout hours for the next two weeks. | Leo writes "YOU" on a gym bag; a little calendar fills with dumbbells |
| 6 | Small studies, and plans aren't actual workouts. So don't fire your gym buddy yet. | Leo's gym buddy (a dumbbell with eyes) holds a "PLEASE" sign |
| 7 | One idea: "you" sounds like a coach talking! | A tiny whistle appears around Maya's reflection's neck; real Maya salutes it |
| 8 | Try it now: say your goal for next year, starting with "you". | Big caption: "YOU …" with a blinking cursor |
| 9 | So, which one do you say: "I can" or "you can"? Tell us below. | Two buttons: I CAN / YOU CAN |
| 10 | And you... you're going to follow us. See? It works! | Maya's reflection points at the viewer; FOLLOW / SEND TO A FRIEND |

[optional pointer] So what should the resolution itself say? The full answer is in our video on this channel.
**Description:** Talking to yourself as "you" instead of "I" may help a little. In three small experiments with psychology students, people who wrote self-advice starting with "you" solved more anagrams (17.53 vs 15.96, n = 90) and, in an exercise study (n = 128), reported more planned exercise hours for the next two weeks (12.59 vs 10.34). Intentions, not measured workouts. Full video: "Psychology of People Who Keep Their New Year's Resolutions" (on our channel).
Source: Dolcos, S., & Albarracín, D. (2014). The inner speech of behavioral regulation: Intentions and task performance strengthen when you talk to yourself as a You. European Journal of Social Psychology, 44(6), 636–642. https://doi.org/10.1002/ejsp.2048
**Pinned comment:** "I can" or "you can" – which do you say to yourself? 👇
**Gags:** Arjun backing out; dumbbell buddy's "PLEASE" sign; the reflection's whistle; final "it works" point.

---

## T05 · Fri 1 Jan 16:00 · Psychology of People Who Hear Songs in Speech 🎵
**Alt. title (self-test style, like Muse's "Say the Color, Not the Word"):** Listen to This Phrase 8 Times. Is It Singing Now? 🎵
**Hook card:** SPEECH… OR A SONG?
**Linked long:** Your Brain Fills In Sounds You Never Heard (Fri 1 Jan) · **Filter:** a + b · **Prediction:** high (live self-test, words & sound theme)

| # | Voice | Picture |
|---|---|---|
| 1 | Listen to this phrase: "sometimes behave so strangely". Just normal talking, right? | Arjun says it into a mic; the words float up as plain gray text |
| 2 | Now, listen again. And again. | Same phrase repeated (our voice, identical copies ×6, ~9 s); Leo starts tapping a foot; Maya nods along |
| 3 | Is it... starting to sound like singing? | The gray words slowly bounce on music-note stems |
| 4 | That's what a psychologist found. 54 musicians heard that phrase ten times. On a scale from one, "speech", to five, "song", it started as speech, and ended up close to singing. | Study credit: Deutsch, Henthorn & Lapidis 2011 · 54 musicians. Slider 1 SPEECH → 5 SONG moves right |
| 5 | Here's the twist: when each repeat was shifted up or down in pitch, just a little, it stayed plain speech. | Same slider snaps back to SPEECH; Leo freezes mid-dance |
| 6 | They tested trained musicians, so it may not work on everyone. Did it work on you? | Arjun holds a sign: WORKED? YES / NO |
| 7 | Meanwhile, Leo has turned it into an album. | Leo in sunglasses, a record cover "SOMETIMES BEHAVE SO STRANGELY – THE ALBUM"; Maya covers her ears |
| 8 | So, speech or song? Tell us below. | Two buttons: SPEECH / SONG |
| 9 | And if you follow us, Leo promises... no second album. | Leo winks; FOLLOW / SEND TO A FRIEND |

[optional pointer] Why does repetition change what you hear? The full answer is in our video on this channel.
**Description:** The speech-to-song illusion: when a short spoken phrase is repeated exactly, many listeners start to hear it as singing. In the study, 54 musically trained listeners rated the phrase "sometimes behave so strangely" on a 1–5 scale (speech → song); the first time it sounded like speech, after ten exact repeats like song. Shifting the pitch of each repeat a little kept it sounding like speech. Musicians only; our version uses our own narrator voice. Full video: "Your Brain Fills In Sounds You Never Heard" (on our channel).
Source: Deutsch, D., Henthorn, T., & Lapidis, R. (2011). Illusory transformation from speech to song. Journal of the Acoustical Society of America, 129(4), 2245–2252. https://doi.org/10.1121/1.3562174
**Pinned comment:** Did it turn into a song for you – yes or no? 👇
**Gags:** Leo's foot tapping; Leo freezing when the pitch shifts; the album cover; "no second album".
**Note:** the ×6 repeats are one line in the word count; total voice ≈ 52 s with the repeats – check after voice. If over 55 s, cut line 6's second sentence.

## T06 · Sat 2 Jan 16:00 · Psychology of People Who Know Which One Is "Bouba" 🔷
**Alt. title:** Which Shape Is "Bouba"? Pick Before the Reveal 🔷
**Hook card:** WHICH ONE IS BOUBA?
**Linked long:** Your Brain Fills In Sounds You Never Heard (Fri 1 Jan) · **Filter:** a + b · **Prediction:** high (pick-before-reveal self-test; India hook in the comment question)

| # | Voice | Picture |
|---|---|---|
| 1 | Two shapes. One is called "bouba", the other is "kiki". Which one is bouba? Pick now! | A soft round blob and a spiky star, held up by Maya and Arjun; a 3-second countdown |
| 2 | Leo picked the spiky one. Leo is... special. | Leo proudly hugs the star and gets poked; "OUCH" |
| 3 | Researchers asked 917 people, speaking 25 different languages, with ten different writing systems. | Study credit: Ćwiek et al. 2022 · 917 people · 25 languages. A globe spins, speech bubbles in different scripts pop up |
| 4 | 72 percent matched both: bouba with the round shape, kiki with the spiky one. | Bar to 72% (scale 0–100); round blob and star snap into place |
| 5 | Even in languages that don't use the Latin alphabet, round "bouba" mostly won. | Scripts float by, each one pointing at the blob |
| 6 | One idea: your mouth makes a round shape for "boo-ba", and a sharp one for "kee-kee". | Close-up of Arjun saying "boo" (round lips) and "kee" (wide grin) – drawn, no real mouth |
| 7 | Not every language agreed, and Hindi wasn't in the study. So, does it work for you? | Small map with a question mark over India |
| 8 | Bouba: round or spiky? And what language do you speak? Tell us below. | Two buttons: ROUND / SPIKY |
| 9 | Follow us. We're very bouba. Soft, round, and friendly. | The blob gets Leo's follow button as a hat; FOLLOW / SEND TO A FRIEND |

[optional pointer] Why do people with different languages agree? The full answer is in our video on this channel.
**Description:** The bouba/kiki effect: most people match the made-up word "bouba" with a round shape and "kiki" with a spiky one. In an online study of 917 people speaking 25 languages (9 language families, 10 writing systems), 72% matched both words that way. Round-bouba held up in most languages; kiki-spiky in fewer. English was included, Hindi was not. Full video: "Your Brain Fills In Sounds You Never Heard" (on our channel).
Source: Ćwiek, A., et al. (2022). The bouba/kiki effect is robust across cultures and writing systems. Philosophical Transactions of the Royal Society B, 377(1841), 20200390. https://doi.org/10.1098/rstb.2020.0390
**Pinned comment:** Bouba: round or spiky? And which language do you speak? 👇
**Gags:** Leo hugging the star; drawn lip shapes; blob wearing the follow button.
**Caution:** "Not every language agreed" covers Romanian 36% and below-50% Mandarin/Turkish (intervals include chance) – no "everyone in the world" lines.

## T07 · Sun 3 Jan 16:00 · Psychology of People Who Can Raed Tihs 🧩
**Alt. title:** Can You Raed Tihs? There's a Catch 🧩
**Hook card:** CAN YOU RAED TIHS?
**Linked long:** Your Brain Fills In Sounds You Never Heard (Fri 1 Jan) · **Filter:** a + b · **Prediction:** high (viewer reads it live; famous internet myth)

| # | Voice | Picture |
|---|---|---|
| 1 | Can you read this? "Yuor barin is azmanig." Easy, right? | Jumbled sentence on a big sign held by Arjun; letters wobble |
| 2 | You've probably seen the famous message: "a Cambridge study says only the first and last letters matter". | Old chain-message style card (no real logos, no university crest) |
| 3 | Plot twist: there was no Cambridge study. | Card crumples; Leo throws it into a bin and misses |
| 4 | But later, researchers really tested it. They tracked the eyes of 30 students, reading sentences with mixed-up letters. | Study credit: Rayner et al. 2006 · 30 students. A drawn eye follows words across a line |
| 5 | Middle letters swapped? Reading was 12 percent slower. First letters swapped? 36 percent slower! | Two bars from zero: 12% / 36% |
| 6 | So yes, your brain can read it... but it's working overtime. | Inside Arjun's head, tiny Maya and Leo frantically swap letter blocks back |
| 7 | Small study, but you just felt it yourself. | Arjun squints at the sign, then turns it upside down |
| 8 | Did you read it fast, or slow? Tell us below. | Two buttons: FSAT / SOLW (then flip to FAST / SLOW) |
| 9 | And flolow us. Sorry... follow us! | Follow button letters scramble, then snap back; FOLLOW / SEND TO A FRIEND |

[optional pointer] If you can read it, what is your brain doing? The full answer is in our video on this channel.
**Description:** You can read words with mixed-up letters – but it costs you. The viral "Cambridge University" message was never a real study. When researchers tracked the eyes of 30 students, normal text was read at 255 words per minute; swapping middle letters slowed reading by about 12%, end letters 26%, first letters 36%. Small sample. Full video: "Your Brain Fills In Sounds You Never Heard" (on our channel).
Source: Rayner, K., White, S. J., Johnson, R. L., & Liversedge, S. P. (2006). Raeding wrods with jubmled lettres: There is a cost. Psychological Science, 17(3), 192–193. https://doi.org/10.1111/j.1467-9280.2006.01684.x
**Pinned comment:** Did you read the jumbled line fast or slow? 👇
**Gags:** Leo missing the bin; tiny friends swapping letters in Arjun's head; Arjun turning the sign upside down; "flolow".
**Note:** voice must read the jumbled words naturally – write them in the voice text as the real words ("Your brain is amazing") and show the jumbled spelling only on screen, so TTS doesn't stumble. Same for "flolow" → voice says "flollow… sorry, follow".

---

## Word counts (counted with code, voice lines only, excluding the [optional pointer])
See the table at the end of the file (filled by tools run 25 Dec).
