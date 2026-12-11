# Jev pre-check – 2026-12-12

Model: typesafe/jev-1.14-20261014 · 7 Shorts, 2 long scripts.
Mechanical check only. For each flag: fix it, or write "false alarm – why" next to it. The fresh reviewer still runs in full.

## Rule flags (P > 0.5)

- **script-tue15-tvon.md** (Status: SCRIPT ONLY – waiting for approval.) · advice · P=0.58 – The script tells the viewer what they should do about their health, fitness or money.

## Long-video structure flags

- none

## Length (word counts, code)

| item | arm | words |
|---|---|---|
| T01 |  | 61 |
| T02 |  | 64 |
| T03 |  | 59 |
| T04 |  | 66 |
| T05 |  | 66 |
| T06 |  | 64 |
| T07 |  | 68 |

Summary: 1 rule flags, 0 structure flags.

## Claude's notes (11 Dec)
- **script-tue15-tvon.md · advice P=0.58 → FIXED.** Jev read the pre-review version ("try this tonight: set the sleep timer for thirty or sixty minutes" right after the heart-rate/weight lines). Now: "here's one idea to try tonight – our idea, not something these studies tested: set the sleep timer…", no minute numbers, the "keep this part short" recap line removed, and the weight finding reported as the adjusted 17% link. No health, fitness or money instruction remains.
- Word counts above are the pre-trim drafts' code counts; final Shorts are 60–69 words (scripts.md).
- Workflow fix: the commit step's `git add batches/*/jev-check.md jobs/*/jev-clips.md` aborted on the missing `jobs/*` glob, so the first two runs produced the report but never committed it (fixed in .github/workflows/jev-check.yml).
