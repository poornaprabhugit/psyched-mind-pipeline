# Batch 2026-12-12 – SCRIPTS (tied Shorts week) – APPROVED by the user 11 Dec 2026 – in production.

_Written Fri 11 Dec 2026, 13:34–17:30 Amsterdam (scheduled weekly batch). SCRIPTS ONLY – no clip search, render or upload before the user's approval is recorded (memory/scoreboard.md or claude/channel-status.md)._

**Week:** Mon 14 – Sun 20 Dec 2026 · **7 Shorts, 1 per day at 16:00 Amsterdam** + **2 long videos, MON 14 + FRI 18 at 12:00** (user, 11 Dec: moved from Tue/Sat 18:00 so each Short's Related video can be set before it goes out) (user, 8 Dec 21:44).
- **Long 11 · Mon 14, 12:00:** "Why Sleeping With the TV On Feels Like Company" – batches/2026-12-12-long/script-tue15-tvon.md (file name kept) (proven idea: "Psychology of People Who Sleep With the TV On", 123× on a 14.2K channel).
- **Long 12 · Fri 18, 12:00:** "Why Songs Get Stuck in Your Head (and Words Sound Weird)" – batches/2026-12-12-long/script-sat19-songs.md (our only proven topic: breakouts word 1,400 + stuck song 1,176).

**This week's ONE change = TIED SHORTS (user, 8 + 9 Dec).** Every Short belongs to one of the week's long videos: it gives a real result, leaves ONE question open that the long video answers, and ends with a ~3 s spoken + on-screen pointer – **"The full answer is in the video linked below."** – instead of the loop ending. Related video = that long video once public. No other variable changes: same voice (Christopher until the user picks a new one), real-look stock, hook card, end card, length ~22–25 s (60–69 words incl. the pointer). The LENGTH test stays postponed; no ACT/CUR arms this week (openings are varied, no "Ever…" template).

**Shorts topic filter (user, 9 Dec):** each study chosen to pass ≥ 2 of (a) happens to your body/senses/memory without choosing, (b) you can feel or test it during the Short, (c) a small everyday habit people secretly do. All 7 pass (T04 hotel Short swapped for the tablet-vs-book study, user 11 Dec). No topic from memory/topics_log.md is repeated.

## Schedule
| Day (16:00) | ID | Topic | Filter | Linked long → its open question | Related link live | Prediction |
|---|---|---|---|---|---|---|
| Mon 14 | **T01** | Light through closed eyelids | a + b | TV long (Mon) → "Why do so many of us sleep with the TV on?" | live (Mon 12:00) | medium |
| Tue 15 | **T02** | One night with the light on (heart rate) | a + c | TV long (Mon) → same | live | medium |
| Wed 16 | **T03** | Replaying the day keeps you up | a + c | TV long (Mon) → "Why do so many people fall asleep to a TV instead of silence?" | live | medium |
| Thu 17 | **T04** | Tablet vs paper book before bed (swapped in for the hotel Short) | a + c | TV long (Mon) → "Why do so many of us fall asleep to an even bigger screen?" | live | medium |
| Fri 18 | **T05** | Write a word 30 times – it looks wrong (jamais vu) | a + b (try right after – 30 copies take ~1 min) | Songs long (Fri) → "Why does repeating break a word, but make a song stick?" | live (Fri 12:00) | high |
| Sat 19 | **T06** | Your own voice on a recording | a + b | Songs long (Fri) → "Why does a repeated word sound weird?" | live | high |
| Sun 20 | **T07** | Seeing lips changes what you hear | a + b | Songs long (Fri) → "Why does a word you repeat start to sound weird?" | live | medium |

**Why 4 + 3 and the 12:00 release (user, 11 Dec):** each long video goes public at 12:00 on the day of its first tied Short (Mon 14, Fri 18); the Short goes out at 16:00. **Go-live step for the user:** right after 12:00 set the Related video on that day's Short (it can be set while the Short is still scheduled); the later Shorts get it at upload. Each Short's description also names the long video (links in Shorts descriptions are not clickable – the Related video is the click path).

**Predictions** (bands: low < 50 / medium 50–200 / high > 200 day-1 views → memory/predictions.csv). High = a self-test or a moment almost everyone has had (hotel first night, word looking wrong, own voice) – the shape of our two breakouts. The pointer ending is new, so calibration is weaker than usual.

**Spare (verified, not scheduled):** musical chills – Salimpoor et al. 2011, Nature Neuroscience (8 PET + fMRI, dopamine release in caudate while waiting for the peak, nucleus accumbens at the chills) – fails the filter (only (a); no song audio allowed, so viewers can't feel it during the Short). **Dropped:** "counting sheep" angle (not a condition in Harvey & Payne 2002 – press-only); McGurk percentages "98% of adults" (secondary sources only – the 1976 full text was not reachable; T07 uses the abstract's claim + the 2015 full-text study instead).

## CLIP RULES AT PICK STAGE (user, 9 Dec – for the render session; apply to every Short and both long videos)
1. **Reject children** – any clip with a child or baby, even in the background.
2. **Reject readable screens** – phone, app, TV or laptop screens with readable text/UI. TV lines show the glow on faces and walls, or the screen out of focus / from the side.
3. **Reject logos and brands** – on clothing, TVs, gum packs, cups, laptops (blur only as a last resort).
4. **Reject CGI / 3D renders**, AI-looking faces, cartoons, letterboxed, near-black or flat-color clips.
5. **Reject places or cultures that don't match the line** (e.g. Tokyo under "China"; a US-poll line shows a US-looking street or home).
6. Per-line queries below are written to find the literal action first; if a sheet has no literal match → simpler filmable query → matching photo with slow zoom → never a generic "thinking person".
7. Every clip used once on the channel (search.py skips earlier jobs).

## Common to all 7
- **Pointer (last ~3 s, spoken + on-screen card "Full answer: video linked below ↓"):** "The full answer is in the video linked below." Same sentence on all 7 by design (it is the format being tested); everything before it is different per Short.
- **End card:** unchanged (dark frame, "Thanks for watching", no placeholder boxes).
- **Voice:** en-US-ChristopherNeural, voice_rate 1.0 for the Shorts' first line, 1.1 after (as last week), flowing sentences, ≤ 1 deliberate fragment per line.
- **No researcher names, universities or years in the VO** (description only).

---

## T01 · Mon 14 Dec 16:00 · linked: Mon long (TV on) · filter a + b · predicted medium
**Title:** Can you see light with your eyes closed? 👁️
**Hook card:** Eyes closed. Still see light?
**Script (60 words ≈ 22 s):**
Close your eyes facing a bright light and you'll see a red glow, because your eyelids don't block it all. About six percent of red light gets through, but well under one percent of blue and green. So why do so many of us sleep with a TV glowing all night? The full answer is in the video linked below.

| # | Line | Pixabay queries |
|---|---|---|
| 1 | Close your eyes facing a bright light and you'll see a red glow, because your eyelids don't block it all. | woman closing eyes facing window light · man eyes closed face in sunlight · close up closed eyes warm light |
| 2 | About six percent of red light gets through, | red light glowing dark room · sunlight through closed eyes close up |
| 3 | but well under one percent of blue and green. | blue light in dark room · blue glow on wall at night |
| 4 | So why do so many of us sleep with a TV glowing all night? | woman asleep on couch tv light night · living room blue tv glow at night |
| 5 | The full answer is in the video linked below. | dark living room tv glow · remote on blanket |

**First clip:** a face with eyes closed toward a window/lamp (literal line 1); hook card on frame 1. Lines 3–4 get a small 🟨 number card "RED: ~6% · BLUE/GREEN: ~0.3%". The Tue long names the eyelid finding at L26 ("closed eyelids still let some light through") so the tie holds.
**Description:** Closed eyelids block most light, but not all. In a classic measurement, about 5.6% of red light passed through the eyelid, but only about 0.3% of blue and green light – the eyelid works like a red filter, which is why you see red with your eyes closed in bright light.
Source: Ando, K., & Kripke, D. F. (1996). Light attenuation by the human eyelid. Biological Psychiatry, 39(1), 22–25. https://doi.org/10.1016/0006-3223(95)00109-3 (abstract checked; N not stated in the abstract – not used).
Full video: Why You Can't Fall Asleep Without the TV On.
**Pinned comment:** Did you see the red glow? 👀 Do you sleep with the TV on?
**Prediction:** medium – a real 2-second self-test (like our breakouts), but "light through eyelids" is less of a daily moment than a stuck song.

## T02 · Tue 15 Dec 16:00 · linked: Mon long (TV on) · filter a + c · predicted medium
**Title:** What one night with the light on does while you sleep 💡
**Hook card:** One night with the light on.
**Script (68 words ≈ 25 s):**
In a small lab study, a night under room light kept sleepers' hearts beating faster. Twenty young adults slept a night in dim light, then half slept a night under room light. The next morning their bodies handled insulin less well, yet they didn't feel they'd slept worse. So why do so many of us leave the TV on? The full answer is in the video linked below.

| # | Line | Pixabay queries |
|---|---|---|
| 1 | In a small lab study, a night under room light kept sleepers' hearts beating faster. | woman sleeping in bed with lamp on · bedroom ceiling light on at night · man asleep light on |
| 2 | Twenty young adults slept a night in dim light, then half slept a night under room light. | dark bedroom night sleeping · light switch turned on at night |
| 3 | The next morning their bodies handled insulin less well, | woman waking up in morning bed · man sitting on bed morning tired |
| 4 | yet they didn't feel they'd slept worse. | woman stretching after waking smiling · man waking up refreshed |
| 5 | So why do so many of us leave the TV on? | living room tv glow night sofa · sleeping on couch blue light |
| 6 | The full answer is in the video linked below. | dark living room tv glow · person asleep on sofa tv light |

**First clip:** someone asleep with a lamp/ceiling light on (literal); 🟨 card on line 1 "Room light ON → heart rate higher all night". No hospital/medical-device clips (not a medical Short).
**Description:** In a randomized lab study, 20 healthy adults (18–40) slept one night in dim light (< 3 lux); on the second night, half slept under 100 lux overhead room light. Under the light, heart rate stayed higher during sleep and next-morning insulin resistance rose (HOMA-IR ~+15% vs ~−4% in the dim group), while people rated their sleep the same. Small study, one night, overhead light (not a TV). Research finding, not medical advice.
Source: Mason, I. C., Grimaldi, D., Reid, K. J., et al. (2022). Light exposure during sleep impairs cardiometabolic function. PNAS, 119(12), e2113290119. https://doi.org/10.1073/pnas.2113290119 · https://pmc.ncbi.nlm.nih.gov/articles/PMC8944904/
Full video: Why You Can't Fall Asleep Without the TV On.
**Pinned comment:** Light on or pitch dark – how do you sleep? 👇
**Prediction:** medium – a habit many people have (c) + a surprising "you didn't feel it" twist; health-adjacent topics have been mid for us (nature 233).
_"handled insulin less well" = insulin resistance in plain words; no advice line._

## T03 · Wed 16 Dec 16:00 · linked: Mon long (TV on) · filter a + c · predicted medium
**Title:** Replaying the day in bed? What a study found 🌙
**Hook card:** Replaying it all in bed?
**Script (61 words ≈ 22 s):**
Replaying something awkward in bed may keep you awake longer. In one study, people gave a stressful speech in front of judges, and those who kept going over it said they took longer to fall asleep that night. So why do so many people fall asleep to a TV instead of silence? The full answer is in the video linked below.

| # | Line | Pixabay queries |
|---|---|---|
| 1 | Replaying something awkward in bed may keep you awake longer. | man lying awake in bed thinking · woman staring at ceiling in bed at night |
| 2 | In one study, people gave a stressful speech in front of judges, | nervous woman giving speech to panel · man presenting in meeting room |
| 3 | and those who kept going over it said they took longer to fall asleep that night. | woman lying awake looking at clock · man rubbing eyes in bed at night |
| 4 | So why do so many people fall asleep to a TV instead of silence? | living room at night tv glow · woman on couch at night blanket |
| 5 | The full answer is in the video linked below. | person asleep on sofa tv light · remote on blanket |

**First clip:** a person awake in bed, eyes open, at night (literal); 🟨 card on line 3 "Kept replaying a stressful speech · linked to taking longer to fall asleep".
**Description:** 70 people gave a stressful 5-minute speech in front of evaluators. Those who ruminated about the speech reported taking longer to fall asleep that night; people who tend to ruminate in general took longer to fall asleep on a wrist activity monitor. Rumination wasn't linked to total sleep time. (Abstract-level check; no minute values used.)
Source: Zoccola, P. M., Dickerson, S. S., & Lam, S. (2009). Rumination predicts longer sleep onset latency after an acute psychosocial stressor. Psychosomatic Medicine, 71(7), 771–775. https://doi.org/10.1097/PSY.0b013e3181ae58e8
Full video: Why You Can't Fall Asleep Without the TV On.
**Pinned comment:** What does your brain replay at night? A word is enough 👇
**Prediction:** medium – very relatable bedtime moment (c), but no number and no self-test.

## T04 · Thu 17 Dec 16:00 · linked: Mon long (TV on) · filter a + c · predicted medium
_Swapped in 11 Dec (user: swap the hotel Short, which passed the filter on (a) only)._
**Title:** Tablet vs paper book before bed: what changed? 📖
**Hook card:** Tablet vs paper book before bed
**Script (66 words ≈ 24 s):**
In a small sleep lab study, people who read on a bright tablet before bed took about ten minutes longer to fall asleep than with a paper book. Their sleep hormone, melatonin, was cut by about half, and the next morning they felt sleepier. So why do so many of us fall asleep to an even bigger screen? The full answer is in the video linked below.

| # | Line | Pixabay queries |
|---|---|---|
| 1 | In a small sleep lab study, people who read on a bright tablet before bed | woman reading tablet in bed at night screen not visible · man in bed holding tablet face lit |
| 2 | took about ten minutes longer to fall asleep than with a paper book. | woman reading paper book in bed lamp · man reading book in bed night |
| 3 | Their sleep hormone, melatonin, was cut by about half, | dark bedroom person lying awake · woman awake in bed eyes open night |
| 4 | and the next morning they felt sleepier. | tired woman yawning in morning kitchen · man sleepy with coffee morning |
| 5 | So why do so many of us fall asleep to an even bigger screen? | living room tv glow on wall at night · person asleep on sofa blue light |
| 6 | The full answer is in the video linked below. | dark living room tv glow · remote on blanket |

**First clip:** a person in bed with a tablet, face lit, screen NOT readable (side/back angle); hook card on frame 1; 🟨 card on lines 2–3 "Tablet: ~10 min longer to fall asleep · melatonin ~½".
**Description:** In a randomized crossover lab study, 12 healthy young adults read for ~4 hours before bed for 5 evenings on a light-emitting tablet (iPad, max brightness) and 5 evenings from a printed book. With the tablet they took longer to fall asleep (25.7 vs 15.8 min), evening melatonin was suppressed ~55%, melatonin onset came ~1.5 h later, they had less REM sleep, felt less sleepy in the evening and sleepier the next morning. Small lab study.
Source: Chang, A.-M., Aeschbach, D., Duffy, J. F., & Czeisler, C. A. (2015). Evening use of light-emitting eReaders negatively affects sleep, circadian timing, and next-morning alertness. PNAS, 112(4), 1232–1237. https://doi.org/10.1073/pnas.1418490112 · https://pmc.ncbi.nlm.nih.gov/articles/PMC4313820/
Full video: Why Sleeping With the TV On Feels Like Company.
**Pinned comment:** Book or screen in bed – which one are you? 👇
**Prediction:** medium – a habit most viewers have (c) + a clear number, but "tablet" is a bit narrower than "phone".

## T05 · Fri 18 Dec 16:00 · linked: Fri long (songs/words) · filter a + b · predicted high
**Title:** Write a word 30 times – it can start to look wrong ✍️
**Hook card:** Try it later: write one word 30 times.
**Script (68 words ≈ 25 s):**
Write one word over and over, and around thirty times it may start to look wrong. About seven in ten students copying a word by hand stopped at least once because it looked strange – many said they knew it was spelled right, but it looked wrong. So why does repeating break a word, but make a song stick? The full answer is in the video linked below.

| # | Line | Pixabay queries |
|---|---|---|
| 1 | Write one word over and over, and around thirty times it may start to look wrong. | hand writing word over and over notebook · close up pen writing on paper · student handwriting lines |
| 2 | About seven in ten students copying a word by hand stopped at least once because it looked strange – | young adult writing in notebook at library · woman stops writing looks confused |
| 3 | many said they knew it was spelled right, but it looked wrong. | close up handwritten words on paper · man staring at paper puzzled |
| 4 | So why does repeating break a word, but make a song stick? | woman humming with earbuds · man singing along while driving |
| 5 | The full answer is in the video linked below. | headphones on desk · woman humming washing dishes |

**First clip:** a hand writing the same word line after line (literal); 🟨 card on line 2 "~7 in 10 stopped: 'it looked wrong'". (Students = university, adult – no children.)
**Description:** "Jamais vu" is the opposite of déjà vu: something familiar suddenly feels new or unreal. In the lab, students copied a word by hand as long as they wished; about two-thirds stopped at least once because of jamais vu, typically after ~30 repetitions (about a minute). The most common reason: "I knew it was spelt right, but it seemed wrong." In a second experiment with the word "the", 55% stopped for this reason after ~28 repetitions on average. Self-report, student samples.
Source: Moulin, C. J. A., Bell, N., Turunen, M., Baharin, A., & O'Connor, A. R. (2021). The the the the induction of jamais vu in the laboratory: word alienation and semantic satiation. Memory, 29(7). https://research-portal.st-andrews.ac.uk/en/publications/the-the-the-the-induction-of-jamais-vu-in-the-laboratory-word-ali/ (DOI to confirm at upload – not shown on the portal; author manuscript checked: Exp 1 N = 93, 66 of 93 = 70.9% stopped at least once for jamais vu; Exp 2 N = 120, "the", 55.0%, mean 27.7 reps).
Full video: Why Songs Get Stuck in Your Head (and Words Sound Weird).
**Pinned comment:** Try it with your own name. How many times until it looked wrong? 👇
**Prediction:** high – a self-test from our proven topic (word 1,400), new study and new angle (writing, not saying).
_Follow-up of the "say one word" breakout with its own study (playbook §4 – never a clone): writing instead of saying, jamais vu instead of meaning ratings._

## T06 · Sat 19 Dec 16:00 · linked: Fri long (songs/words) · filter a + b · predicted high
**Title:** Why your voice sounds weird on a recording 🎙️
**Hook card:** Hum with your ears covered.
**Script (69 words ≈ 25 s):**
Cover your ears and hum – that deeper sound is the voice only you hear. Part of your voice reaches you through the bones of your head, which may make it sound lower to you, and a recording leaves that part out. Your voice isn't the only sound your brain changes – so why does a repeated word sound weird? The full answer is in the video linked below.

| # | Line | Pixabay queries |
|---|---|---|
| 1 | Cover your ears and hum – that deeper sound is the voice only you hear. | woman covering ears with hands eyes closed · man hands over ears humming |
| 2 | Part of your voice reaches you through the bones of your head, | woman speaking close up side profile · man talking face close up |
| 3 | which may make it sound lower to you, and a recording leaves that part out. | woman listening to recording on headphones surprised · man speaking into microphone |
| 4 | Your voice isn't the only sound your brain changes – so why does a repeated word sound weird? | woman repeating word to herself · confused man talking to himself |
| 5 | The full answer is in the video linked below. | headphones on table · microphone in studio |

**First clip:** a person pressing hands over both ears with eyes closed (literal action); 🎬 small code-drawn diagram on line 2 (head outline: sound through air + through bone, two paths) – motion-kit, 3 s.
**Description:** When you speak, you hear your voice through the air and through your skull (bone conduction). Bone conduction is thought to act like a low-pass filter, so your own voice sounds lower and fuller to you; recordings capture only the air-conducted sound, one of the main reasons playback sounds strange. Fun extra: in one study (N = 80), people who weren't told their own voice was among the recordings rated it more attractive than other listeners did.
Sources: Reinfeldt, S., Östli, P., Håkansson, B., & Stenfelt, S. (2010). Hearing one's own voice during phoneme vocalization—Transmission by air and bone conduction. JASA, 128(2), 751–762. https://doi.org/10.1121/1.3458855 · Orepic, P., et al. (2023). Bone conduction facilitates self-other voice discrimination. Royal Society Open Science, 10, 221561. https://doi.org/10.1098/rsos.221561 · Hughes, S. M., & Harrison, M. A. (2013). I like my voice better. Perception, 42(9), 941–949. https://doi.org/10.1068/p7526
Full video: Why Songs Get Stuck in Your Head (and Words Sound Weird).
**Pinned comment:** Do you hate hearing your own voice on a recording? Be honest 👇
**Prediction:** high – near-universal moment + a 2-second self-test (ears covered).
_"may make your voice sound lower" – Orepic says bone conduction "is assumed to" act as a low-pass filter → hedged. Hughes & Harrison only in the description (abstract-level)._

## T07 · Sun 20 Dec 16:00 · linked: Fri long (songs/words) · filter a + b · predicted medium
**Title:** Watch these lips – what do you hear? 👄
**Hook card:** Watch the lips. What do you hear?
**Script (67 words ≈ 24 s):**
Watch the lips and listen: bah, bah, bah. The sound is "bah", but the lips say "gah", and many people hear "dah" – for them, the eyes change what the ears report. Of three hundred sixty people in one study, some never heard it, others every time. So why does a word you repeat start to sound weird? The full answer is in the video linked below.

| # | Line | Visual |
|---|---|---|
| 1 | Watch the lips and listen: bah, bah, bah. | 🎬 CODE-DRAWN LIPS (motion-kit, 1080×1920): a simple mouth that opens wide and stays open for "ga" (no lip closure) in sync with the TTS "ba ba ba"; 3 repeats; hook card on top |
| 2 | The sound is "bah", but the lips say "gah", and many people hear "dah" – for them, the eyes change what the ears report. | 🎬 same lips + labels "SOUND: ba" / "LIPS: ga" / "MANY HEAR: da" |
| 3 | Of three hundred sixty people in one study, some never heard it, others every time. | 🎬 card "360 people · from 0% to 100% of the time" · then 🎞 "woman listening closely watching speaker" |
| 4 | So why does a word you repeat start to sound weird? | 🎞 "man repeating word to himself confused" · "woman talking to herself mirror" |
| 5 | The full answer is in the video linked below. | 🎞 "headphones on desk" · "woman humming with earbuds" |

**Production note (user, 9 Dec: code-drawn lips, not stock):** the illusion depends on seeing a "ga" mouth (open, no lip closure) while hearing "ba". A drawn mouth gives a weaker cue than a real face, so some viewers won't get "da" – the script already says "many people" and "it varies a lot", so it stays true either way. Render check: the "ba" syllables must land exactly on the open-mouth frames (word timings from voice-tracks).
**Description:** The McGurk effect: when the sound "ba" is dubbed onto lips saying "ga", many people hear "da" – what you see changes what you hear. First reported in Nature in 1976. In a study of 360 people with 20 different versions, how often people heard the illusion ranged from 0% to 100% of the time.
Sources: McGurk, H., & MacDonald, J. (1976). Hearing lips and seeing voices. Nature, 264, 746–748. https://doi.org/10.1038/264746a0 (abstract checked: auditory [ba] on lip movements for [ga] → "normal adults reported hearing [da]"; full text not reachable, so no percentages used) · Basu Mallick, D., Magnotti, J. F., & Beauchamp, M. S. (2015). Variability and stability in the McGurk effect. Psychonomic Bulletin & Review, 22(5), 1299–1307. https://doi.org/10.3758/s13423-015-0817-4 · https://pmc.ncbi.nlm.nih.gov/articles/PMC4580505/
Full video: Why Songs Get Stuck in Your Head (and Words Sound Weird).
**Pinned comment:** Be honest: did you hear "ba" or "da"? 👇
**Prediction:** medium – a true self-test, but a drawn mouth may weaken the illusion for some viewers.

---

## Facts added to memory/facts.md (11 Dec, primary source as noted per Short)
Ando & Kripke 1996 (abstract) · Mason et al. 2022 (full text) · Zoccola et al. 2009 (abstract) · Tamaki et al. 2016 (full text) · Moulin et al. 2021 (author manuscript) · Reinfeldt 2010 (abstract) + Orepic 2023 (full text) + Hughes & Harrison 2013 (abstract) · McGurk & MacDonald 1976 (abstract) + Basu Mallick 2015 (full text) · spare Salimpoor 2011 (author PDF) · Tue long: Gradisar 2013, Park 2019, Derrick 2009 (full texts), Harvey & Payne 2002 (abstract).
