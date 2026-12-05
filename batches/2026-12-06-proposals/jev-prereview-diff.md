# Proposal (6 Dec 2026, waiting for the user's approval): Jev pre-check before the independent review

Evidence: research/jev-review/2026-12-05/summary-tests-*.md on branch jev-review (claude/jev-review.md in the project).
- Script rules: 5 rules × 14 scripts with one planted break each → 70/70 caught; 2 false alarms in 70 clean checks.
- Long structure: opening cut, ending cut, shuffled middle → detected 7/7 (open_loops and opening_promise not reliable → left out).
- Clip frames vs line (long videos): real line ranked above a wrong line ~3 in 4 (AUC 0.77).
Cost: a few cents a week, ~1 minute, no Claude usage. Not a prediction tool (no signal on views or stayed-to-watch).

## 1. Code (after approval)
- Merge branch `jev-review` tooling into main as `scripts/jev_check.py`: one command, `python scripts/jev_check.py batches/<date>` →
  rules on every Short + long script, structure checklist on long scripts, writes `batches/<date>/jev-check.md` (flags only, with the line).
- Clip-frame check as a step of the long-video render plan: `python scripts/jev_check.py --clips jobs/<job>/render.json` → flags lines with fit_score < 1.5 for a re-pick before rendering.
- Runs as a GitHub Actions workflow (`jev-check`, triggered by `jobs/jev-check`), key from the existing `OPENROUTER_API_KEY` secret.

## 2. Weekly batch prompt – add after step 5 (before the review gate)
```diff
+5b. JEV PRE-CHECK (user approved <date>): push jobs/jev-check with the batch folder; wait for batches/<date>/jev-check.md
+    (max 5 min – if it does not arrive, skip and say so; never delay delivery). Fix every real flag; for a false alarm,
+    note why in the file. Jev is a mechanical check only – the fresh reviewer (psyched-mind-review) still runs in full,
+    and gets jev-check.md as context.
```
In the delivery message add one line: "Jev pre-check: X flags, Y fixed, Z false alarms."

## 3. Long-video render plan – add before rendering
```diff
+After clip picks: run the Jev clip-frame check on jobs/<job>/render.json; re-pick lines flagged fit_score < 1.5
+(one gap round), then render. Report flagged lines in the render message.
```

## 4. Playbook dated entry
```diff
+## <date> – Jev pre-check (user approved)
+Jev (TypeSafe, via OpenRouter) checks scripts for rule breaks (currency lines, British spelling, overclaims,
+health/money advice, fear words) and long-video structure before the fresh reviewer, and long-video clip picks
+against their lines from a frame. Evidence: jev-review tests 6 Dec. Not used for predictions.
```

## 5. Review after 3 weeks
Count real flags caught, false alarms, and review rounds per batch before vs after. Keep / cut.
