# Research log

## 2026-11-20 – Turning viewers into subscribers and likes (user request, 19 Nov)

**Question:** Why do our viewers rarely like or subscribe, and which tested changes could raise that conversion? This feeds the 28 Nov batch (proposals in `batches/proposals-2026-11-20-conversion.md`, waiting for the user's decision).

**Short answer:** Our like rate is about a third of the rate at top psychology/facts Shorts channels. Our subscriber rate is too small to measure (3 subs in Analytics, all from doorway). YouTube does not say that likes or subscriber counts push a video by themselves. Instead it describes per-viewer satisfaction signals: watch time, likes, shares and surveys. Subscribers skip ~90% of uploads. The best-supported lever is still the one we already know: most viewers swipe away in the first seconds (~80%), so very few are left to like or subscribe. The only measured comparison of subscribe CTAs we could find is old, long-form and weak. It shows a spoken ask far ahead of on-screen text, and on-screen text ahead of nothing. There is no evidence for series titles, pinned comments, trailers or community posts.

### (a) What YouTube says (opened pages)
- Likes, dislikes, subscriptions and surveys are used **per viewer**. Likes "predict the likelihood that you will be interested in similar videos". Surveys help the system "understand satisfaction, not just watch time". [YT] https://support.google.com/youtube/answer/16089387
- "People are more likely to be satisfied by videos that they share or like." Only 4–5-star survey answers count as "valued watchtime". How much each signal weighs differs per viewer. [YT, Cristos Goodrow, 15 Sep 2021] https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/
- Shorts: a view should "encode for your intent of watching". "The audience is the algorithm." Analytics shows viewed vs swiped away. [YT staff Todd Sherman, via SEJ, 28 Aug 2023] https://searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953
- Subscribers don't guarantee views. "90% of the time, your subscribed audience isn't deciding to watch." Subscriber click-through is "10% or less". "No metric on its own is a good indicator of value." [YT staff Todd Beaupré, Creator Insider via PPC Land, 1 Sep 2026] https://ppc.land/subscribers-skip-90-of-uploads-in-their-feed-youtube-director-says/
- **Not on record:** we found no YouTube statement that a video's like total or the channel's subscriber count is a direct ranking factor. We also found none saying they are not. Don't claim either.

### (b) Our conversion vs benchmarks (stats 2026-11-20 07:35 UTC)
| Video | Views | Likes | Likes/1k | Subs (Analytics) |
|---|---|---|---|---|
| Free chocolate (n04) | 748 | 8 | 10.7 | – (lag) |
| Doorway (r1) | 724 | 11 | 15.2 | 3 (4.1/1k) |
| Because (n02) | 242 | 0 | 0 | 0 |
| Choice blindness (s03) | 182 | 1 | 5.5 | – |
| Can't-sleep | 113 | 0 | 0 | 0 |
| Sunk cost (s02) | 89 | 0 | 0 | 0 |
| **Channel** | 2,441 | 22 | **9.0** | 3 in Analytics (6 total, 3 on launch day 10 Nov) → **~1.2/1k** |
- **Per engaged view** (Analytics, all videos to ~17 Nov): 12 likes / 299 engaged views = 40 per 1k engaged views. Doorway is 11/160 = 69 per 1k engaged. Read: the viewers who stay do like at a normal rate. The problem is that ~80% leave before they could.
- **Top channels, our own pull** (research/psych-shorts-2026-11-17.json): 45 psychology/facts Shorts channels (US/IN/GB search, ≥50K subs). For Shorts ≤180 s with ≥1,000 views, the median **likes per 1k views is 30.8** (IQR 21.6–41.0; this includes a few channels with hidden likes = 0). Lifetime subs per 1k channel views has a median of 3.3. That figure mixes in long videos and is survivor-biased. Some views in the sample predate the 24 Aug 2026 view-count change, which may inflate their like rates a little.
- Shorts get **1.4× more likes per view** than regular videos [study, Violot et al., WebSci '24, N = 9.88M Shorts + 6.86M videos from 70,712 channels] https://arxiv.org/html/2403.00454v1
- Engagement rate ((likes + comments + shares) ÷ views): Shorts 3.6%, long 2.9% [vendor, Dash Social, 630 brand channels, H1 2025] https://pages.dashsocial.com/hubfs/social-media-benchmark/2025/H2/youtube.pdf
- Long videos convert more subscribers per view than Shorts, except on channels with more than 1M subscribers [anecdote/small sample, Paddy Galloway, 33 channels/5,400 Shorts, Apr 2023] https://threadreaderapp.com/thread/1646898356419981315.html
- **Gap:** no large published study of subscribers per 1,000 Shorts views.

### (c) Tactics and how strong the evidence is
| Tactic | Evidence | Strength |
|---|---|---|
| Keep more viewers past the first seconds (hook) | Likes, shares and surveys can only come from viewers who stay. YouTube: viewed vs swiped. Our data: 40 likes per 1k engaged views vs 9 per 1k views | YT + Ours – strongest |
| Spoken subscribe ask | No CTA 1 in 1,500 · on-screen text 1 in 950 · voiceover 1 in 115 (2015, long-form, unnamed channels, no N) https://castfromclay.co.uk/how-to/increase-youtube-subscription-rates-by-200x | anecdote – weak |
| On-screen subscribe/follow text | same source (~1.6× vs none) | anecdote – weak |
| Related video link + spoken CTA (Shorts → long) | YouTube says the link is "designed to … encourage viewers to watch more of your content" https://support.google.com/youtube/answer/14075157 . AIR: ~0.5% click-through with link + verbal CTA vs 0.04% without (method not stated) https://air.io/en/audience-growth/do-youtube-shorts-help-your-long-form-videos-grow-data-from-18000-channels | YT (mechanism) + vendor |
| Deliver on the promise of the title/hook | Rene Ritchie (YouTube liaison), advice, not data https://www.searchenginejournal.com/youtube-algorithm-insights-from-creator-liaison-renee-ritchie/493901/ | YT advice |
| Series / numbered formats | None of the 45 top channels uses numbered-series titles on ≥20% of its Shorts (our pull). No study found | not supported |
| Pinned comment, trailer, community posts, watermark, end-screen subscribe | No measured effect found | not supported |

### (d) What top US/IN/GB psychology/facts Shorts channels do (our data)
- Lengths are mostly 35–60 s (17 Nov research). Numbered series in titles are rare: 0 of 45 channels at ≥20%.
- **Spoken/on-screen CTAs: unknown.** The API pull has titles and counts only, with no transcripts or frames, so we can't tell whether they say "follow for more". This needs a manual watch of ~10 top Shorts or a transcript pull. Treat it as an open question, not a pattern.

### Not supported by evidence
1. "Likes and subscriber count push a video into recommendations" (YouTube describes per-viewer satisfaction signals; no metric works alone).
2. "Subscribers see every upload" (they skip ~90%).
3. "Shorts are a strong subscriber engine for small channels" (the only data says long videos convert better per view).

## 2026-11-21 – weekly check (batch 2026-11-21)
**What changed (14–21 Nov):** nothing material found. YouTube Help "Creator updates" has no entries dated 14–21 Nov (https://support.google.com/youtube/answer/9072033). YPP 2027 change unchanged: from 1 Feb 2027 new applicants need 8,000 qualified watch hours in **365 days** or 20M Shorts views in 90 days; current members unaffected (https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/, 10 Aug 2026). One Shorts item: YouTube Studio's Clips tool turns podcast episodes into Shorts (Search Engine Journal, 15 Nov 2026, https://www.searchenginejournal.com/youtube-studio-clips-podcast-episodes-shorts/597408/ – article not opened; not relevant to us). No new AI-disclosure / inauthentic-content items (latest: May/Jul 2026). No Instagram/Facebook creator news found for the week (latest FB monetization item: Creator Fast Track, 18 Mar 2026, https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/).

**Upload compliance: OK (low confidence – canonical pages not readable this run).** The videos resource page (developers.google.cn mirror, "Last updated 2026-11-17 UTC", https://developers.google.cn/youtube/v3/docs/videos?hl=en) says videos from unverified API projects are not restricted to private; publishAt settable while private; containsSyntheticMedia settable by the owner – matches the 15 Nov baseline. videos.insert: own 100 calls/day bucket. Terms revision history (https://developers.google.com/youtube/terms/revision-history) newest entry 1 Jun 2026 → no ToS/Developer Policies change since 15 Nov. The Data API revision history (https://developers.google.com/youtube/v3/revision_history) could not be fetched; the .cn mirror is stale. Nothing found that conflicts with scripts/upload.py. Auto-upload still not used: YT_REFRESH_TOKEN with youtube.upload not yet confirmed by the user → manual upload this week.

**Channel-research pull** (jobs/research/topshorts-2026-11-21.json → research/topshorts-2026-11-21.json; same settings as 15 Nov, publishedAfter 14 Nov; compare: `python tools/weekly_pull_compare.py research/topshorts-2026-11-15.json 2026-11-08 research/topshorts-2026-11-21.json 2026-11-14`). 16 channels with ≥10 Shorts (15 Nov: 30 – the search found a different, smaller set), 237 Shorts from the last 7 days. Views vs own channel median (Shorts ≤180 s): all 0.70×; brain/memory titles n=25 0.52×; money n=9 0.34×; 'Why…' n=7 0.58×; by length 0–30 s 0.91× (n=67), 31–60 s 0.50× (n=114), 61–180 s 0.83× (n=56). Top outliers: Hindi/Bengali psychology lists and 'The Brain Maze' body-facts Shorts (8–9× median). **Read:** 7-day-old Shorts vs lifetime medians are biased by age, the channel sets differ between pulls, and n per topic is small → no decision-grade signal; nothing here changes slots, length, topics or format. The 17 Nov what-works study (3,411 Shorts, own-median method) stays the main evidence. Fact base for the length question is still mixed (17 Nov: 61–180 s 1.45×; this pull: 0–30 s highest) → the planned length test (waiting for the user) is the right way to settle it.

## 2026-11-25 – Why no Short reaches 1,000 views (user request)
Doc: https://claude.ai/artifact/D5T761tdtjDStuY8mu3KYw
**Short answer:** every Short stalls the same way – test audience swipes (27% stayed: 1,043 engaged / 3,839 views, Analytics to ~22 Nov), **0 shares in 3,839 views**, likes 11/1k vs 30.8/1k at 45 top channels → no second wave. Topic does not predict a single Short (this week: lost ticket 669 vs phantom buzz 182, yawns 79, FREE tips 14; Claude's topic scores were inverted). Top channels: median length 51 s (IQR 39–66; 3/45 ≤25 s), median 4.4 Shorts/week. Faceless/AI-voice penalty is reported by press (TNW) but NOT confirmed by YouTube → risk, not proof. Top country NL (663) ahead of US 182 – cause unknown.
**Options (user decides):** paste Studio viewed-vs-swiped for B01–B06; run the planned length test (35–45 s); face-in-first-2-s test (2 vs 2); share-trigger ending; stop using topic scores as predictions.

## 2026-11-28 – weekly check (batch 2026-11-28)
**What changed (21–28 Nov): nothing new found in the window.**
- YouTube Help "Creator updates" (https://support.google.com/youtube/answer/9072033): newest dated entry May 2026. Nothing for Shorts, YPP, or AI/originality in the window.
- Latest Shorts reused-content item (outside the window, for context): YouTube is cutting Shorts reach for reposts of other creators' content (Android Authority, 2 Oct 2026, https://www.androidauthority.com/youtube-shorts-promoting-original-content-reposts-3718668/). This doesn't affect us: every Short is our own script and voice. The inauthentic-content policy stays as of the July 2026 update (https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/).
- Instagram/Facebook: nothing in the window. The newest roundup is dated 17 Nov (https://stackinfluence.com/blog/november-2026-social-media-news-and-updates-for-creators): Edits for Mac and Effect Builder, neither relevant.

**Upload compliance: OK, with one tooling gap.**
- Data API revision history (https://developers.google.com/youtube/v3/revision_history), newest entry 16 Nov 2026:
  - (a) Co-views are now counted in public view counts. YPP is unaffected. Read view jumps after 16 Nov with care.
  - (b) `paidProductPlacementDetails.hasPaidProductPlacement` **no longer defaults to false** on videos.insert/update. scripts/upload.py does not set it, so the fix is proposed in batches/2026-11-28/playbook-diff.md and not applied.
  - (c) 3 Nov: thumbnails.set works for Shorts.
  - (d) 2 Nov: an omitted privacyStatus defaults to public. upload.py always sends "private", so we are OK.
- API Terms revision history (https://developers.google.com/youtube/terms/revision-history): newest entry 1 Jun 2026, so there is no Terms or Developer Policies change.
- Auto-upload is still unused because the token with youtube.upload is not confirmed. Upload stays manual this week. The batch is scripts only anyway.

**Fact checks this batch:** 14 studies were checked on the primary papers (or labeled secondary) by 3 research subagents and added to facts.md.
- Dropped: pen-color (Kim & Markus 1999). The original is 74% vs 24%, but a 2022 replication (N=729) found 62.5% vs 50% (r .12 vs .50).
- Dropped: deadlines (exact numbers appear only in a working paper).
- Spare held back, not verified: jelly-bean ratio bias (Denes-Raj & Epstein 1994).

## 2026-12-05 – weekly check (batch 2026-12-05)
**What changed (28 Nov – 5 Dec): nothing new found in the window.**
- YouTube Help "Creator updates" (https://support.google.com/youtube/answer/9072033): newest dated entry still May 2026.
- Inauthentic-content / AI-slop policy: unchanged since the July 2026 update (https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/, https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/). AI labels: May 2026 change only (https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators/).
- **Missing from our notes (Aug 2026, not new):** from 1 Feb 2027 Shorts Creator Pool earnings need 10M qualified Shorts views per rolling 90 days; below that the channel keeps long-form earnings (https://www.searchenginejournal.com/youtube-updates-partner-program-terms-shorts-payout-rules/585331/, https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/). Proposed as a §3 line in batches/2026-12-05/playbook-diff.md.
**Upload compliance: OK.** Manual Studio uploads; real-look stock with every clip used once + own scripts/cards fits the inauthentic-content policy; "Altered content: No" stays right. Data API revision history not opened this run (permission prompt timed out); last checked 28 Nov (newest entry 16 Nov) – not needed while uploads are manual.


## 2026-12-11 – weekly check (batch 2026-12-12)
**What changed (4–11 Dec): nothing that affects a narrated real-stock psychology channel.**
- 4 Dec (secondary – ITechPost, YouTube's own post not opened): no subscription royalties for fully AI-generated music; likeness detection extended to singing voices. Us: no AI music (we use none). https://www.itechpost.com/articles/237976/20261207/youtube-introduces-stricter-ai-music-restrictions-under-new-monetization-policy.htm
- Policy updates page (https://support.google.com/youtube/answer/10008196): newest entries Nov 2026 (altered/synthetic labels for YouTube Music), Oct, Sep – no December items. Creator updates page (https://support.google.com/youtube/answer/9072033): no Nov/Dec items (stored copy, may lag).
- **YPP 1 Feb 2027 (re-confirmed, official):** new applicants need 1,000 subs + 8,000 qualified watch hours/365 days or 20M qualified Shorts views/90 days; current bar (4,000 h / 10M) until 31 Jan 2027 – YouTube blog 10 Aug 2026 https://blog.youtube/news-and-events/new-opportunities-to-earn-and-changes-to-the-youtube-partner-program/ . Shorts revenue share needs 10M qualified views/90 days from Feb 2027 (SEJ, 11 Aug: https://www.searchenginejournal.com/youtube-updates-partner-program-terms-shorts-payout-rules/585331/).
- Inauthentic-content policy: unchanged since July 2026. Shorts, Related video, Test & compare, AI-voice disclosure: no change found.
- Not reached: Creator Insider videos, X/community posts, Help Center YPP page (fetch blocked). Search depth: standard only.
**Upload compliance: OK** (manual Studio uploads; own scripts/studies, every clip used once, code-drawn cards; "Altered content: No" stays right – standard TTS voice, real stock, drawn lips are clearly animated).


## 2026-12-18 – weekly check (batch 2026-12-19)
**What changed (11–18 Dec): nothing that affects a narrated real-stock psychology channel.**
- 12 Dec (YouTube Insider video; reported by PPC Land 15 Dec): Creator Insider renamed **YouTube Insider**; Ask Studio can generate new thumbnails for older videos ("this month", desktop, eligible channels); multi-language audio for all channels with advanced features; likeness detection restated (7 Dec). Optional tools, no rule change. https://ppc.land/youtubes-ask-studio-now-redraws-thumbnails-for-a-channels-old-videos/ · https://blog.youtube/inside-youtube/welcome-youtube-insider/ (9 Dec)
- YouTube Official Blog: only post dated 11–18 Dec = Rosalía Popcast livestream (14 Dec) – nothing on Shorts/YPP/policy. https://blog.youtube/?hl=en
- Policy updates page: newest entries Nov 2026 (TV co-views in public view counts from 16 Nov; GenAI labels for YouTube Music) – no December item. https://support.google.com/youtube/answer/10008196
- Creator updates page: newest entry May 2026. https://support.google.com/youtube/answer/9072033
- Monetization/inauthentic content: unchanged since July 2026; third-party timeline (updated 10 Dec) lists only the 4 Dec AI-music payout change. https://air.io/en/monetization/youtube-monetization-policy-changes-2026-a-complete-dated-timeline
- AI/altered-content disclosure Help page: no change since May 2026. https://support.google.com/youtube/answer/14328491
- Older, re-seen (not new): 1 Oct 2026 "Prioritizing original content on Shorts" (re-uploads of other creators' videos lose reach; original narrated Shorts not targeted). https://ppc.land/re-uploaded-shorts-lose-reach-as-youtube-favours-original-clips/
- Not reached: the Insider videos themselves (only via PPC Land). Search depth: standard.
**Upload compliance: OK** (manual Studio uploads; own scripts/studies, every clip used once; "Altered content: No" stays right).

## 2026-12-25 – weekly research check (batch 2026-12-26)
- No relevant change 18–25 Dec. YouTube blog: only an 18 Dec music post (https://blog.youtube/?hl=en). Shorts Related video still needs a public/unlisted target (https://support.google.com/youtube/answer/14075157). YPP 2027 post unchanged (https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/). AI disclosure page unchanged (https://support.google.com/youtube/answer/14328491). Inauthentic content policy last noted Jul 2025 (https://support.google.com/youtube/answer/1311392). Data API 21 Dec: posts.statistics.impressionCount only (https://developers.google.com/youtube/v3/revision_history) → upload compliance unchanged.
- 22 Dec: TeamYouTube acknowledged fluctuating Shorts view counts (https://x.com/TeamYouTube/status/2135260436555559140) – cause/fix unconfirmed.
- Press (Notebookcheck, not YouTube): new YPP terms must be accepted in Studio by 31 Jan 2027.
