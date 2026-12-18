# Proposed playbook change – batch 2026-12-19 (NOT applied – the user decides)

The research check found nothing that needs a change (11–18 Dec: no policy, Shorts, YPP or disclosure updates). One change is suggested by the trial data.

## 1. Long-video trial stop rule (playbook, 28 Nov 2026 entry): measure clicks and views, not only impressions

Reason: all 5 trial long videos with Studio data got 103–466 impressions, so the "< ~100 impressions" trigger never fires. Yet they got CTR 0.9–2.9%, 2–32 views, 15–34% avg viewed and 0 subs (batches/2026-12-19/weekly-report.md). As written, the rule watches a stage that is not the bottleneck.

```diff
-  - **Stop rule:** if most trial long videos still get < ~100 impressions after 3 weeks, go back to 1/week and put the effort into the Shorts → long bridge. Track per long video: impressions, CTR, avg % viewed, subs.
+  - **Stop rule:** if most trial long videos still get < ~100 impressions after 3 weeks, go back to 1/week and put the effort into the Shorts → long bridge. Track per long video: impressions, CTR, avg % viewed, subs.
+  - **Stop rule, click stage (proposed 18 Dec):** if most long videos of the last 3 weeks have CTR < 2% AND < 50 views at day 7, the problem is the click, not reach → go to 1/week (or pause, user decides) and change only the packaging (title + thumbnail, Test & compare) until one long video passes 4% CTR. Day-7 Studio numbers (impressions, CTR, 30-s hold) are collected per long video for this check.
```

What it does not change: the cadence. The user picks one of the three options in the weekly report.
