# Script review – batch 2026-12-26 (25 Dec)

## Jev pre-check (batches/2026-12-26/jev-check.md)
- First run parsed 0 Shorts (new table format had no **Title:**/**Script:** block) → blocks added; re-run requested.
- Long: overclaim P = 0.52 on a picture note – false alarm ("every listener" is the paper's wording; no "proven/always/guaranteed" in the voice). opening_situation 0.32 + title_delivered 0.07 → fixed (L1 opens on the situation; title changed to "Your Brain Is Guessing What You Hear and Read").

- **Re-run (5 Shorts parsed):** 0 rule flags. title_delivered 0.07 – likely a parser miss (the file had no **Title:** line, so it read another bold line; line added). one_story 0.38 – partly fair: the long is four tests held together by one question (who heard the missing sound?) and one game night; the answer chapter ties all four back to the cough. If the user prefers a single-study story, the fallback is Warren + Rayner only (~3:30) plus a new 3rd study.

## Adversarial script review (fresh Sonnet sub-agent, memory/review-adversarial.md adapted to scripts)
Verdict FIX on all three files: 3 Critical, ~20 High. All Critical/High fixed in one round:
- **Critical:** Deutsch sample misstated (only 18 of 54 musicians heard exact repeats) – T05 + long L15 rewritten; T07 voice read the jumbled answer aloud – voice now says "Can you read this sign? Go!" with a silent 2 s.
- **High (Shorts):** open question now spoken in every new Short (pointer stays dropped); T03 "newspapers" not "the news", setting example marked as an example, "best time to start" advice removed, hook card "NEW CITY. SAME HABITS?"; T04 three asks cut to one; T06 "Leo is special" (mocked the minority) cut, non-Latin claim not in facts replaced, TTS-hostile "boo-ba/kee-kee" replaced; T07 "working overtime" → "it costs you time".
- **High (long):** title vs content, ears-vs-brain scoreboard dropped, L1/L6/L11/L20/L25/L28 hedged to the facts, new details in rounds 2–4 (end letters 26 %, sing-back, 22 vs 11 languages).
- **Declined (with reason):** move the long's subscribe ask after L28 – playbook (7 Dec) puts it after the biggest twist; reuse note "Woolley 2025 summary only" – false alarm, full text read 24 Dec (facts.md).
- **Medium, left as noted:** T03 passes filter (c) only weakly (noted in the script); T05 total length must be timed after voice (7 repeats).
Final go/no-go happens at video stage after approval.
