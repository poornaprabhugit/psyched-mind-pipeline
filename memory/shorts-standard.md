# Shorts standard – animated story Shorts (23 Dec 2026)

_Everything learned while making the regifting Short (8 versions, 2 own reviews, 5 outside reviews, user feedback). Goal: the next Short gets it right in round 1. Read this before writing a script; run the checklist at the end before anyone sees the video. Not proven yet: no Short in this style has view data. Judge after 2–3 days with Studio's "Viewed vs swiped away"._

## 1. Research first
- Read the **full paper**, not the abstract, before writing. The best jokes and the real "why" were in the full text (bad gifts, toothpaste).
- Add exact numbers, sample sizes and scale labels to `memory/facts.md` first. Say "one reason", "may", "expected"; never "proves" or "opposite".
- Check who did what: "33 students in groups of three" is not "33 people regifted".

## 2. Script (100–130 words, 40–55 seconds)
- **Topic:** a small everyday habit that says something about the viewer. Title "Psychology of People Who …" + one emoji. Don't start titles with "Why".
- **Line 1:** the surprise or the awkward moment, shown on screen in the same second.
- **One story** with a problem, a test, a reason and a twist. Study starts by ~14 s.
- **Name every character out loud** the first time and show the name label.
- **One comparison, two numbers.** Say both, show both. Explain the scale in one short line.
- **Twist in one plain sentence.** If it needs working out, it's too hard (a three-step chain of tags lost two reviewers).
- **Honest caveat as a joke**, one line ("don't bet grandma's ring on it").
- **Three gags or more**, all from the story, readable without sound.
- **Ending:** the follow/share ask is the last joke. User OK'd two buttons (like + follow / send to a friend). No "watch the full video" line (about 0.14% clicked).
- Never use suicide, illness or trauma as a figure of speech.

## 3. Voice (Andrew, free, until a better voice is chosen)
- `en-US-AndrewMultilingualNeural`, recorded as **connected passages of 1–3 lines**, never line by line (that sounds like a list).
- Rate about −8%. Aim for **160–195 words per minute per line**. User: 175 with long pauses = "very slow", 208 = too fast.
- Punctuation for speech: commas for breaths, "..." for suspense, "?" and "!" where the tone moves. Short sentences.
- Avoid words that clip: "she'll be", not "she'd be".
- `prep4.py 1.25` widens the pitch movement (4.55 → 5.38 semitones). Punctuation alone doesn't.
- Pauses inside a line ≤ 0.42 s. Longer pauses only where a gag fills them.
- Music under the voice, no heavy bass under numbers, no sudden loud hits.
- Claude can't hear: the user or Gemini listens once.

## 4. Picture
- Cast: **Arjun, Maya, Leo** (approved 22 Dec), code in `tools/anim/s2/cast.js`. Same three friends every time.
- **Frame 0 passes the one-second test:** someone who sees only that frame can say what the video is about and wants to know more.
- Key object visible and recognizable from frame 0 (a candle looks like a candle, not a box); held for ~1 s before anything hides it.
- **Hands hold props.** Use `hand()`; every object is in a hand, on a surface or flying on purpose.
- **Every handover is seen:** give, take and grab back each last ≥ 0.4 s. Nothing teleports.
- Arms have real elbows, bending down/outward. Hands hang at rest; hands on hips only when annoyed. No arms across faces.
- Nobody is cut off at the edge, except while walking in or out.
- Something changes at least every 2 s: a reaction, a move or a new shot.
- Numbers sit exactly above their place on the scale. Never show a number that isn't in the study, not even while counting up.
- Labels say the role when it matters (GIVER, REGIFTER, FRIEND).
- Study credit on screen from the first study line: authors, year, sample size.
- **Safe zone:** important things between y = 160 and y = 1560 (of 1920); nothing important right of x = 960 below y = 900.
- Captions: 2–4 words, no single leftover words, current word yellow.

## 5. Making it (order matters)
1. Full paper → facts.md → script → **user OK**.
2. Voice passages: `jobs/<name>/voice.json` with `lines` per item → workflow voice-tracks (retries itself, a few minutes).
3. Page: copy `tools/anim/s2/regift3.html`, reuse cast, props, scale, tag, closet and captions.
4. `prep4.py` → `render.py still` at every line → look at all frames → fix → **`preflight.py`** → one render → `sound3.py` mix.
5. One independent review by a fresh reviewer who gets the whole video + one-second test, then **one** fix round. Then send.
6. Outside AI reviews: check every claim against the real frames first. Fix what two reviewers or the user stumble over. Many only see stills. Stop after one.

## 6. Checklist before sending (all yes)
- [ ] Every number and claim is in facts.md; source on screen and in the description
- [ ] Frame 0: topic clear in one second, key object visible
- [ ] Names spoken and labeled at first appearance
- [ ] Every handover visible; no floating, cropped or teleporting things
- [ ] Elbows, hands and faces checked in every scene
- [ ] Numbers above the right spot on the scale
- [ ] Twist understood from the picture alone and from the voice alone
- [ ] ≥ 3 gags, readable on mute
- [ ] 40–55 s; no line above ~200 wpm (very short lines excepted); no dead air
- [ ] −14 LUFS ± 1, no black frames, 1080×1920
- [ ] Title, description, pinned comment, AI disclosure Yes

## Upload facts
- YouTube can't swap the file of a scheduled video: unschedule the old one, upload the new one. Automatic upload doesn't work yet (missing permission), so the user or a Chrome session uploads.
