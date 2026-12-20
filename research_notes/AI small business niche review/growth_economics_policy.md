# Growth base rates, earnings benchmarks and YPP policy for a new faceless tutorial channel (checked 2026-12-20)

**How this was researched.** No Nexlev tools and no payment or wallet tools were used. The web-fetch tool could not reach any page from this container: support.google.com, vidiq.com and searchenginejournal.com all failed DNS lookup, and theverge.com is blocked for search. Every figure below therefore comes from search-engine result snippets and summaries, not full page reads. The source URL is given each time. Spot-check the numbers on the live pages before treating them as final, starting with YouTube Help and the vidIQ research pages. To fetch full pages, support.google.com and vidiq.com would have to be allowed in the session's network settings. Most growth and RPM data comes from creator-tool vendors (vidIQ, OverseerOS, AIR Media-Tech, OutlierKit). These companies have a commercial interest, and none of their figures has been independently audited. I found no peer-reviewed study.

**What the plan assumes (from README.md):** 1,000 subscribers and 4,000 public watch hours in 14 days, 4:00 average view duration (AVD) on 7–12 minute videos, 1.6% net subscribers per view (also tested at 1%–2.5%), 62,500–75,000 long-form views, and about 10 uploads averaging 6,600 views each.

---

## 1. How long do new channels take to reach 1,000 subscribers and 4,000 hours, and what share ever reach YPP?

### Takeaway
The largest dataset available (vidIQ, 32.9M channels) shows that even channels uploading heavily mostly fail to reach 1,000 subscribers within a full year. Only about 31% of channels that added 52 or more videos in 360 days got there, and only about 1.9% of channels that added 1–11 videos. No dataset reports reaching YPP in 14 days, and every base rate puts the plan's timeline far outside normal outcomes.

### Cited Findings
- vidIQ studied 32,926,088 channels that had fewer than 1,000 subscribers and at least one video 360 days earlier, over the 360 days ending 2026-09-10. Share that reached 1,000 subscribers within the window, by net change in video count: no new videos 0.20%; 1–11 more videos 1.86%; 12–51 more 8.65%; 52+ more 30.77% (883,403 channels in that group). vidIQ calls this an association, not causation: the groups were not matched on age, resources or quality. It also notes that reaching 1,000 subscribers "does not mean a channel qualified for YPP". Published September 2026. — [vidIQ Research: Reaching 1,000 Subscribers, a 32.9M-Channel Study](https://vidiq.com/research/youtube-uploads-1000-subscribers/)
- A search summary computed that 500,409 channels in the vidIQ dataset reached 1,000 subscribers, about 1.5% of the 32.9M. The denominator could not be verified, so treat this as approximate. — [vidIQ Research (Sept 2026)](https://vidiq.com/research/youtube-uploads-1000-subscribers/)
- ScaleLab claims an average of 254 days to 1,000 subscribers and that 31% of channels needed more than 150 uploads. The methodology and date were not visible. This is an MCN/agency marketing source. — [ScaleLab](https://scalelab.com/how-long-does-it-take-to-have-1000-subscribers)
- OverseerOS studied 26 channels near 1,000 subscribers and found a median public catalog age of 52 days, with a very wide range. OverseerOS itself warns this is a selected cohort, not a random sample of new channels (survivorship bias). Date: 2026 per page title, exact date unknown. — [OverseerOS: How long does it take to get 1,000 subscribers](https://www.overseeros.com/blog/how-long-to-get-1000-subscribers-on-youtube)
- TubeMilestone estimates that channels uploading 1–2 videos a week with reasonable niche fit mostly reach 1,000 subscribers in 4–12 months, while sporadic uploaders take 1–2+ years or never get there. This is an opinion estimate with no disclosed dataset. — [TubeMilestone](https://tubemilestone.com/blog/how-long-to-reach-1000-subscribers)
- OverseerOS (1,434 channels) reports a median of about 199,000 lifetime views per 1,000 current subscribers, with a range of about 47,600 to 1.14M. Its 26-channel near-1K cohort had a median of 140.3 lifetime public views per subscriber. One page also carries a conflicting "100,000 views" callout. — [OverseerOS: How many views to get 1,000 subscribers (1,434 channels)](https://www.overseeros.com/blog/how-many-views-to-get-1000-youtube-subscribers)
- Hashtag Network estimates, from its own "network observations", that 85–90% of faceless channels and about 75% of on-camera channels fail to reach 1,000 subscribers in year one. This is weak, self-reported evidence. — [Hashtag Network](https://www.hashtagnetwork.net/youtube-money/faceless-channels)

### Inferences
- **What 140–199 lifetime views per subscriber implies:** 1,000 subscribers typically corresponds to roughly 140,000–199,000 lifetime views. The plan needs 1,000 subscribers from 62,500 views, about 62.5 views per subscriber. That is 2.2–3.2× better than the typical channel at this milestone.
- **Where the plan sits in the vidIQ data:** about 10 uploads in 14 days, which by day 14 is the "1–11 videos" bucket. Even over a full year, only about 1.9% of that bucket reached 1,000 subscribers. If the channel keeps uploading about 5 videos a week, it lands in the 52+ bucket, where about 31% reached 1,000 subscribers within 12 months. That is a reasonable optimistic base rate for a one-year horizon, and it still says nothing about the 4,000 watch hours.
- **No base rate exists for a 14-day finish.** Given these numbers, the probability is very likely well under 1%. That is an inference; no study measures it.
- **Realistic planning horizon:** about 6–12+ months for 1,000 subscribers with sustained weekly output, and only a minority of channels get there within 12 months. The watch-hour target is now a moving target too (see §6, Feb 2027 change).

### Gaps
- No public study reports time to 4,000 watch hours, or the combined YPP-eligible milestone, for a random sample of new channels. YouTube does not publish the share of channels that are YPP members. Unknown.
- vidIQ's per-bucket median days to 1,000 subscribers was not visible in the snippets. Unknown.

---

## 2. Subscriber conversion (subscribers per view): is 1.6% net realistic?

### Takeaway
The only published cross-channel benchmark (OverseerOS, 76 channels) gives a median of **1.91 net subscribers per 1,000 views (0.19%)**, with a middle-50% range of 0.50–4.57 per 1,000 (0.05%–0.46%). The plan's 1.6% (16 per 1,000) is about 8× the median and about 3.5× the 75th percentile. Even the plan's "low" test of 1% is above the 75th percentile.

### Cited Findings
- OverseerOS tracked 76 channels and found a median net subscriber acquisition rate of 1.91 per 1,000 new views (0.191%). P25 was 0.50 per 1,000 and P75 was 4.57 per 1,000. The metric is net subscriber change divided by views over the same period; OverseerOS says it is not directly comparable to gross subscriber figures in Studio. Single-vendor study, 2026, exact date unknown. — [OverseerOS: What is a good YouTube subscriber conversion rate? (76 channels)](https://www.overseeros.com/blog/youtube-subscriber-conversion-rate)
- At the 1.91-per-1,000 median, 1,000 subscribers takes roughly 520,000 new views, according to OverseerOS's own arithmetic as summarized in search results. — [OverseerOS (1,434-channel study page)](https://www.overseeros.com/blog/how-many-views-to-get-1000-youtube-subscribers)
- A P90 value from the 76-channel study was not legible in the search results. One search summary inferred roughly 8 per 1,000 from a third-party comparison; this is not a reported figure. — [OverseerOS](https://www.overseeros.com/blog/youtube-subscriber-conversion-rate)
- Amplify, using data on 852,982 channels, reports that typical long-form views equal about 25% of subscriber count, and that the ratio falls as channels grow: about 65% for channels with 100–1K subscribers and 1.6% at 1M+. This is a views-to-subscribers ratio, not conversion. — [Amplify: YouTube view-to-subscriber ratio](https://withamplify.ai/free-tools/youtube-benchmarks/view-to-subscriber-ratio/)

### Inferences
- **Views needed for 1,000 net subscribers at each conversion rate:** 2,000,000 at P25 (0.50/1k); about 524,000 at the median (1.91/1k); about 219,000 at P75 (4.57/1k); 100,000 at the plan's 1%; 62,500 at the plan's 1.6%; 40,000 at the plan's 2.5%.
- **The plan's 62,500 views would yield about 119 subscribers at the median rate**, or about 286 at P75, not 1,000.
- **Subscribers, not watch hours, are the binding constraint.** At 4:00 AVD, 4,000 hours needs 60,000 views. Unless conversion exceeds about 16.7 per 1,000, subscribers lag hours. Under the Feb 2027 rule (8,000 hours ≈ 120,000 views at 4:00 AVD), subscribers stay binding unless conversion exceeds about 8.3 per 1,000.
- **Possible upside, untested:** how-to content solving a specific recurring problem (a "series" viewers want more of) may convert above median. No niche-specific data was found, so 1.6% should be treated as an outlier-case assumption, not a planning base. A defensible planning range is 0.2%–0.5% (2–5 per 1,000).

### Gaps
- No subscriber-conversion benchmark specific to educational, how-to or B2B content was found. Unknown.
- No data on whether conversion is systematically higher in a channel's first weeks, when the audience is small and every viewer is new. Unknown.
- YouTube publishes no official benchmark.

---

## 3. Average view duration and average percentage viewed for 7–12 minute tutorial videos

### Takeaway
Third-party benchmarks put "good" retention for a roughly 10-minute tutorial at about 45–60% average percentage viewed (APV), i.e. 4.5–6 minutes. A 4:00 AVD on 7–12 minute videos means 33–57% APV. That is the **least unrealistic** assumption in the plan, but it describes a good-to-strong video, not a typical new-channel one. None of these benchmarks comes from YouTube.

### Cited Findings
- One guide states that 5–6 minute AVDs (50–60% retention) are typical for tutorial and how-to content on 10-minute videos. — [Prepublish.ai: Good average view duration (2026 benchmarks)](https://prepublish.ai/blog/good-average-view-duration-youtube)
- Another lists 45–55% as the "strong" range for educational and tutorial content. — [Wild and Free Tools: Good average watch time by niche](https://wildandfreetools.com/blog/good-average-watch-time-youtube-by-niche/)
- Owlclaw cites 48–55% APV for educational and tutorial content on a 10-minute video, attributed to Vidooly 2024 data (dated 2024). It rates 40–50% "Good" and over 50% "Excellent" for YouTube generally. — [Owlclaw: Video marketing benchmarks 2025](https://owlclaw.com/benchmarks/video-marketing-benchmarks/)
- A separate source describes a "typical" channel as 40–50% AVD, with 60%+ strong. — [Epidemic Sound: YouTube average view duration](https://www.epidemicsound.com/blog/youtube-average-view-duration/)

### Inferences
- **4:00 AVD implies these APVs:** 57% on a 7-minute video, 50% on 8 minutes, 40% on 10 minutes, 33% on 12 minutes. The plan is realistic on 10–12 minute videos and ambitious on 7–8 minute ones.
- **Cold traffic watches less.** Retention on a new channel's early uploads, mostly search and browse traffic from strangers, tends to be lower than these blended figures. No data quantifies this.
- **Sensitivity:** if real AVD is 3:00 instead of 4:00, 4,000 hours needs 80,000 views (160,000 under the 2027 rule) instead of 60,000.

### Gaps
- No primary or large-sample dataset on AVD/APV for 7–12 minute tutorials on channels under 1,000 subscribers. The benchmarks above come from SEO/vendor blogs with undisclosed samples, except the Vidooly attribution (2024). Unknown.

---

## 4. How many views do a new channel's first 10 videos get in their first 14 days?

### Takeaway
vidIQ's first-10-videos study of channels created January–June 2025 finds that the **typical first long-form video gets about 180 views after 30 days**, and the typical *best* long-form video of the first ten gets about 1,948. The plan assumes an average of 6,600 views per video within 14 days. That is about 3.4× the typical best video and roughly 24–37× the typical per-video median, measured over a shorter window.

### Cited Findings
- vidIQ studied channels created January–June 2025 that posted at least 10 same-format videos in their first 90 days. Typical first long-form upload (excluding live streams): 180 views after 30 days. Typical first Short: 1,362 views. Typical best long-form of the first 10: 1,948 views, 10.8× the first upload. 57.8% of channels had at least one of their first ten long-form videos reach 1,000 views within 30 days, and 30.8% had one reach 10,000; for Shorts the figures were 86.5% and 48.0%. vidIQ says these figures describe channels that kept going, not a benchmark every new channel should expect (survivorship bias). Publication date not visible, after mid-2025. — [vidIQ Research: First 10 YouTube Videos, Shorts vs Long-Form](https://vidiq.com/research/youtube-first-10-videos-study/)
- A secondary breakdown of the same vidIQ study reports the typical 10th long-form video at about 272 views (up from about 180 for the first), while Shorts stayed flat at about 1,344 by the 10th. This is a secondhand reading. — [Rank Kiwi](https://rankkiwi.com/blog/youtube-shorts-ideas/)
- Among 76 channels still under 1,000 subscribers, OverseerOS found a median of 181 views on the first currently-public video, with an IQR of 56–1,202 and a median observation age of about 133 days. — [OverseerOS: How many views should your first YouTube video get? (264 channels)](https://www.overseeros.com/blog/how-many-views-should-first-youtube-video-get)
- TubeMind puts 155 views as "normal" for a long-form video on a channel under 1,000 subscribers. No dataset is disclosed. — [TubeMind](https://tubemind.io/blog/how-many-views-should-a-youtube-video-get)
- Another guide suggests 50–500 median views per video is realistic for channels under 1,000 subscribers. The data source is undisclosed. — [Wild and Free Tools](https://wildandfreetools.com/blog/youtube-channel-audit-small-channel/)

### Inferences
- **A typical 10-video catalog at about 30 days totals a few thousand views.** For example, nine videos at about 180–272 views plus one "best" video at about 1,950 comes to roughly 3,600–4,400 views. That is my rough inference: summing medians is not the median of sums. Within 14 days the total would be lower, because most videos would be only a few days old. Against the 62,500–75,000-view target, that is a shortfall of roughly 15–20×.
- **What a typical catalog delivers:** about 4,000 views × 4:00 AVD ≈ 267 watch hours (about 7% of 4,000), and 4,000 views × 1.91/1k ≈ 8 net subscribers (about 18 at P75).
- **The plan needs several breakouts within two weeks.** About 31% of persistent new channels get one long-form video to 10,000 views within 30 days. The plan needs roughly 62,500 views across ten videos in 14 days, which means several such breakouts within two weeks. No dataset gives the probability of that; it is likely a small fraction of the 31%.

### Gaps
- No dataset reports a new channel's 14-day (rather than 30-day) cumulative views across its first 10 uploads, or the full distribution (P90/P99) of 10-video totals. Unknown.
- OverseerOS 7-day (436 uploads) and 30-day (1,051 uploads) benchmarks exist, but their numbers were not visible in the search snippets: [7-day](https://www.overseeros.com/blog/how-many-views-youtube-video-7-days), [30-day](https://www.overseeros.com/blog/how-many-views-youtube-video-30-days).
- No data specific to faceless screen-recording or B2B tutorial channels.

---

## 5. RPM and CPM benchmarks for US business, B2B software, finance, technology/AI and tutorial niches (2025–2026)

### Takeaway
YouTube publishes no niche RPMs. The only measured multi-channel dataset (AIR Media-Tech, 300 channels, May 2025–May 2026, geography not confirmed as US) gives an **all-niche median RPM of $2.30**, **Education & Science at $10.22**, and **Business & Finance at only $2.01** (a three-channel sample). Vendor planning ranges for US business, software and finance run about **$4–$12 RPM**, and the top advertiser **CPMs** (B2B SaaS, finance, legal) run about **$15–$22**. "High RPM" for small-business software is plausible but unverified, and the plan should budget around $2–$10 RPM rather than CPM-level numbers.

### Cited Findings
**Definitions and revenue share**
- YouTube Help defines RPM as revenue earned per 1,000 video views, *after* YouTube's revenue share. It includes ads, memberships, Premium, Super Chat and Super Stickers. CPM is the cost per 1,000 ad impressions *before* the revenue share, so RPM is usually lower than CPM. For Shorts, RPM is per 1,000 engaged views. — [YouTube Help: Understand ad revenue analytics](https://support.google.com/youtube/answer/9314357?hl=en)
- Google states that creators receive 55% of revenue on long-form videos and 45% on Shorts, with "Net Revenue" defined in the contract terms. The post date was not confirmed in this session. — [Google blog (MENA): New opportunities to earn and changes to the YouTube Partner Program](https://blog.google/intl/en-mena/product-updates/connect-communicate/new-opportunities-to-earn-and-changes-to-the-youtube-partner-program/)
- YouTube Help says revenue share is "your percentage of gross revenue that is outlined in your specific partner agreements". The governing figure is the one in the creator's own agreement (YouTube Studio > Settings > Agreements). Shorts creators keep 45% of allocated revenue. — [YouTube Help: Partner earnings overview](https://support.google.com/youtube/answer/72902?hl=en-GB); [YouTube Help: Shorts monetization policies](https://support.google.com/youtube/answer/12504220?hl=en)

**Measured data**
- AIR Media-Tech studied 300 channels it works with (3,595 monetized channel-months, May 2025–May 2026). Median RPM by niche: all niches $2.30; Education & Science $10.22 (highest); Transport $5.69; Lifestyle $2.98; Music $2.28; Gaming $2.05; Business & Finance $2.01 (IQR $0.73–$5.17, but only three channels, which AIR flags as directional); Kids & Teens $0.33. Median RPM peaked at $2.35 in November and fell to $1.56 in January. Within a niche, channel RPMs often differed several-fold. AIR is a media-tech/MCN company, so this is a self-reported, vendor-curated sample, and its audience geography (US vs global) was not confirmed. — [AIR Media-Tech: YouTube monetization statistics 2026 (300 channels)](https://air.io/en/air-data-findings/youtube-monetization-statistics-2026); [AIR: Which niche makes the most money in 2026](https://air.io/en/air-data-findings/which-youtube-niche-makes-the-most-money-in-2026-ranked-by-real-rpm-and-cpm); republished by [OverseerOS: RPM by niche 2026](https://www.overseeros.com/blog/youtube-rpm-by-niche)

**Vendor estimates (marketing-driven; US focus where stated)**
- vidIQ 2026 RPM planning ranges, as quoted secondhand from vidIQ's March 2026 RPM guide: Finance/Investing $4–$12; Digital Marketing/Business $4–$9; Technology/Software $4–$10. vidIQ's personal-finance page estimates $4.80–$12.80 per 1,000 US long-form views. — [vidIQ: Highest-paying niches 2026](https://www.vidiq.com/blog/post/most-profitable-youtube-niches); [vidIQ niche report: personal finance](https://vidiq.com/youtube-niches/personal-finance/)
- vidIQ's 2026 niche guide gives CPM (advertiser-side, before revenue share) of about $15–$22 for personal finance, B2B SaaS and legal, and about $10–$15 for real estate and tech reviews. — [vidIQ: Best YouTube niches](https://vidiq.com/blog/post/best-youtube-niches/)
- Other sites quote US CPMs of $14–$35 for Business & Entrepreneurship and $12–$30 for Software/SaaS (RPM about $6–$16), B2B SaaS RPM of $7–$12, and Finance RPM of $8–$15 or even $14–$35. These conflict with each other and with vidIQ. — summarized via [OutlierKit: Best YouTube niches by CPM](https://outlierkit.com/resources/youtube-niches-guide/), [Fluxnote](https://fluxnote.io/guides/youtube-rpm-by-niche-usa-2026), [ytface](https://www.ytface.com/high-rpm-niches)
- OutlierKit notes that most "RPM by niche" tables actually quote CPM, and estimates RPM at about 55% of CPM. — [OutlierKit: YouTube RPM benchmarks, compared and sourced](https://outlierkit.com/resources/youtube-rpm-benchmarks/)

### Inferences
- **Ceiling from CPM:** a B2B SaaS CPM of $15–$22 × 55% share gives at most about $8–$12 per 1,000 *monetized* impressions. RPM counts every view, including those with no ad, so realistic RPM should sit below that. This fits vidIQ's $4–$10 range for business and software.
- **Earnings scenarios** (only after YPP acceptance; per 100,000 monthly long-form views):
  - AIR all-niche median $2.30 → about $230.
  - AIR Business & Finance median $2.01 → about $200.
  - vidIQ business/software range $4–$10 → $400–$1,000.
  - AIR Education & Science median $10.22 → about $1,020.
- **Q1 dip:** if a Dec-2026 launch monetized at all in early 2027, it would sit in the January trough (AIR: November $2.35 → January $1.56, about 34% lower).
- **Not retroactive:** pre-YPP views earn no ad revenue. This is widely understood but was not confirmed on a YouTube page in this session.
- **The 14-day plan's own numbers:** 62,500 views, even at $10 RPM, would equal about $625 of hypothetical revenue. Revenue is not the constraint; eligibility is.

### Gaps
- No measured, US-only RPM dataset for "small-business software tutorials" or "AI tools for business" was found. The AIR Business & Finance figure rests on three channels.
- No creator-published Studio screenshots with RPM for a B2B or small-business tutorial channel were found in this session. Unknown.
- The date of the Google 55%/45% blog post could not be confirmed.

---

## 6. Current YPP rules: thresholds, the expanded tier, what counts, review time

### Takeaway
**As of 2026-12-20:** full YPP (ad revenue) requires 1,000 subscribers plus 4,000 qualified public long-form watch hours in the last 12 months, or 10M Shorts views in 90 days. The expanded tier requires 500 subscribers, 3 public uploads in 90 days and 3,000 hours (or 3M Shorts views), and unlocks fan funding and Shopping only, not ad revenue. **The critical new fact: from 1 February 2027, new applicants need 8,000 qualified watch hours in 365 days (or 20M Shorts views) plus 1,000 subscribers.** Review typically takes about a month.

### Cited Findings
**Current thresholds**
- Standard YPP: 1,000 subscribers plus 4,000 qualified long-form watch hours in the last 12 months, or 1,000 subscribers plus 10M qualified Shorts views in the last 90 days. Watch hours from Shorts do not count toward the 4,000. Meeting the threshold does not guarantee entry; every channel goes through a standard review. — [YouTube Help: YPP overview and eligibility](https://support.google.com/youtube/answer/72851?hl=en)
- Expanded YPP: 500 subscribers, 3 valid public uploads in the last 90 days, and either 3,000 valid public watch hours in the last 12 months or 3M valid public Shorts views in the last 90 days. It unlocks fan funding (memberships, Super Thanks and similar) and Shopping, not ad revenue sharing. — [YouTube Help: Overview of the expanded YPP](https://support.google.com/youtube/answer/13429240?hl=en)

**The February 2027 change**
- Announced 10 August 2026, effective 1 February 2027. New applicants need 1,000 subscribers plus 8,000 qualified watch hours in the last 365 days, or 20M qualified Shorts views in the last 90 days.
- Existing YPP members are grandfathered.
- Shorts ad revenue requires 10M qualified Shorts views in 90 days, checked monthly.
- An "active channel" test applies: 1,000 qualified watch hours in 365 days, or 1M Shorts views in 90 days, or 2 long-form videos (or 5 Shorts) every 90 days, with a 90-day recovery window.
- The fan funding and Shopping tier stays at 500 subscribers plus 3,000 hours or 3M Shorts views.
- Members must accept the updated terms in YouTube Studio by 31 January 2027.
- Sources: [YouTube Blog: New opportunities to earn and changes to YPP](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/); [YouTube Help: Changes to the YPP](https://support.google.com/youtube/answer/12843009?hl=en); [TechCrunch, 2026-08-10: "YouTube now requires creators to have twice as many watch hours to start earning money"](https://techcrunch.com/2026/08/10/youtube-now-requires-creators-to-have-twice-as-many-watch-hours-to-start-earning-money/); [Tubefilter, 2026-08-10](https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/)

**Pending applications**
- Third-party blogs disagree on whether an application submitted before 1 February 2027 but still under review is judged against the 4,000-hour rule. One says applications reaching YouTube by 31 January 2027 use the old bar. Another says that hitting 4,000 hours in January but applying in February makes you a new applicant under the new rule. No official answer was found. — [Creator Policy Log](https://creatorpolicylog.com/guides/youtube-partner-program-changes-february-2027/); [Versely](https://www.versely.studio/blog/apply-to-ypp-before-february-2027-if-you-are-close); [AIR Media-Tech YPP guide](https://air.io/en/monetization/youtube-partner-program-requirements-2026-the-complete-guide)

**Metric definitions**
- Earlier in 2026, YouTube renamed eligibility metrics to "qualified" watch hours and views, and changed public view counting to count a view from the first frame. One search summary said YPP eligibility and earnings still use "engaged" metrics. This is unclear. — [YouTube Community: An update to how we count public views](https://support.google.com/youtube/thread/433409976?hl=en&msgid=480300798)

**Review time**
- YouTube Help says a decision typically comes about 1 month after the channel enters review. Delays can come from high application volume, system issues or resource limits, and some channels need multiple reviews when reviewers disagree. — [YouTube Help: YPP overview (review timing)](https://support.google.com/youtube/answer/72851?hl=en); [YouTube Help: My channel was rejected for monetization FAQs](https://support.google.com/youtube/answer/9235730?hl=en)

### Inferences
- **The best case cannot beat the deadline comfortably.** Today is 2026-12-20. A 14-day finish (about 2027-01-03) plus an about-1-month review puts the decision around early February. Whether that application would be grandfathered is officially unclear.
- **Any realistic multi-month timeline means 8,000 hours, not 4,000.** At 4:00 AVD that is about 120,000 long-form views. The README's 4,000-hour goal is effectively out of date for this channel.
- **The expanded tier (500 subscribers / 3,000 hours) is a nearer, still-valid milestone,** but it brings fan funding and Shopping only, not ad revenue.

### Gaps
- The exact current list of exclusions from qualified watch hours could not be verified from a fetched page in this session. Commonly reported exclusions are private, unlisted and deleted videos, ads, and Shorts-feed views. Verify on [support.google.com/youtube/answer/72851](https://support.google.com/youtube/answer/72851).
- Country availability of the expanded tier (US inclusion is commonly reported) was not verified.
- Rejection and reapplication waiting periods were not verified in this session.

---

## 7. July 2025 "inauthentic content" update, 2025–2026 enforcement, AI voice and disclosure rules, and what keeps screen-recording tutorials eligible

### Takeaway
On 15 July 2025, YouTube renamed "repetitious content" to "inauthentic content", aimed at mass-produced or templated videos. On 16 July 2026 it clarified the policy into three non-monetizable categories: generic or repetitive content; unsatisfying or off-putting content; and **AI personas presented as human experts on health, legal, financial or political topics**. AI tools and AI voices are not disqualifying in themselves. For an AI-narrated small-business channel, the real risks are templated sameness across uploads and an AI "expert" persona giving financial or legal advice. Original screen recordings with distinct, verifiable tests per episode are the protective pattern.

### Cited Findings
**The July 2025 change**
- YouTube announced a YPP policy update effective 15 July 2025 to better identify mass-produced and repetitious content. TechCrunch (2025-07-09) and Tubefilter (2025-07-03) covered it as a response to "AI slop".
- YouTube said: "There is no change to our reused content policy which reviews content like commentary, clips, compilations, and reaction videos."
- Sources: [TechCrunch, 2025-07-09](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows/); [Tubefilter, 2025-07-03](https://www.tubefilter.com/2025/07/03/youtube-crackdown-repetitive-non-original-content/); [Social Media Today (July 2025)](https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/); [Gulf News (July 2025)](https://gulfnews.com/technology/youtube-updates-monetisation-policies-ai-and-repetitive-content-ban-begins-july-15-1.500192660)

**Official policy text**
- The rule was renamed from "repetitious content" to "inauthentic content" and covers "mass-produced or repetitive content, which viewers often consider spam".
- YouTube's examples: narrated stories with only superficial differences; slideshows with the same narration; image slideshows, templated storylines or scrolling text with minimal or no narrative, commentary or educational value.
- Recurring formats are fine when each video has a distinct storyline, focus or concept. Product-review channels are given as an acceptable example.
- Violations can remove monetization from the whole channel.
- Sources: [YouTube Help: Channel monetization policies](https://support.google.com/youtube/answer/1311392?hl=en); [YouTube Community: Response to creator questions about YPP policies (July 2025)](https://support.google.com/youtube/blog/356734251)

**The July 2026 clarification**
- Rolled out 16 July 2026 for all YPP members. It reorganized the guidance into: (1) generic or repetitive content; (2) unsatisfying or off-putting content; (3) AI personas on sensitive topics, meaning content that "presents itself as a human expert providing advice to viewers on topics such as health, legal issues, finances, or politics" (examples: an AI "doctor" or AI "lawyer").
- Tubefilter calls it a communications fix with "no material changes" in what is allowed.
- YouTube restated that channels using AI "remain eligible for monetization".
- Sources: [Tubefilter, 2026-07-13](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/); [TechCrunch, 2026-07-20](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)

**Enforcement, 2025–2026 (secondary sources only)**
- Secondary reports describe a January 2026 wave in which large "AI slop" channels were terminated or hidden. Counts conflict: 16 to 18 channels; another report says 11 terminated and 6 wiped; one claims 4.7B views removed.
- One account cites a YouTube spokesperson (via The Verge) saying the terminations were for spam-policy violations. That is a separate track from YPP demonetization. The Verge could not be checked.
- Sources: [OutlierKit: AI slop crackdown 2026](https://outlierkit.com/resources/youtube-ai-slop-crackdown-2026/); [Tech Times, 2026-07-15](https://www.techtimes.com/articles/320629/20260715/youtube-wiped-35m-subscribers-over-ai-slop-now-its-judging-your-taste.htm). Treat these as reported estimates.

**AI disclosure**
- Creators must disclose GenAI content that makes a real person appear to say or do something they didn't, alters footage of a real event or place, or generates a realistic scene that didn't occur.
- Production assistance (AI-generated scripts, outlines), minor aesthetic edits and non-realistic content do not need disclosure.
- Applying the label does not by itself affect recommendations or monetization eligibility. Consistently failing to disclose can lead to a label being applied manually, content removal, or YPP suspension.
- Sources: [YouTube Help: Disclosing use of GenAI content](https://support.google.com/youtube/answer/14328491?hl=en); [YouTube Community: Updates to AI content disclosure and labels](https://support.google.com/youtube/blog/424874071/updates-to-ai-content-disclosure-and-labels?hl=en)

**AI voices**
- Community-forum answers (unofficial) say YouTube does not ban AI or text-to-speech narration.
- A third-party guide claims monotone TTS is "frequently rejected". This is not in official policy text; treat it as an unverified claim.
- Sources: [YouTube Community thread: Is using AI voice allowed?](https://support.google.com/youtube/thread/398057983/is-using-ai-voice-allowed-on-youtube-videos?hl=en); [YouTube Help: Reused content FAQ (community guide)](https://support.google.com/youtube/community-guide/271248162/%F0%9F%94%8E-faq-reused-content-youtube%E2%80%99s-partner-program?hl=en)

### Inferences
- **Disclosure is probably not required for the pilot format.** Screen recordings of real AI tools producing real outputs are not "realistic synthetic scenes". Disclosure becomes relevant only if the channel clones a real person's voice or fabricates realistic footage.
- **The July 2026 "AI persona" rule bears directly on this niche.** Pricing jobs, invoicing and replacing paid software are financial advice to business owners. An AI voice presented as a human "expert" giving pricing or financial recommendations is the pattern YouTube named.
- **Mitigations:**
  - A real human narrator.
  - Framing each video explicitly as a test of tools, not personal advice.
  - Showing the independent check (cost, accuracy, time saved) on screen.
- **Templating is the other risk.** Ten uploads in 14 days built from the same script template, voice and B-roll structure is the profile the "generic or repetitive" category describes. Each episode needs a distinct task, distinct findings and visible original work.

### Gaps
- No YouTube statistics on YPP rejection rates by reason (inauthentic or reused content), or for faceless vs on-camera applicants. Unknown.
- The primary Verge report on the January 2026 terminations could not be accessed (domain blocked), so the counts are unverified.
- No official statement on whether a disclosed or undisclosed *synthetic narrator voice* (not cloned from a real person) on a tutorial needs the altered-content label. The official text found covers realistic depictions only.

---

## 8. Does showing a face or using a human voice measurably affect growth or monetization approval for tutorial channels?

### Takeaway
No rigorous, YouTube-specific, tutorial-specific evidence exists. Vendor studies conflict: some show faceless channels ahead on Shorts and views per subscriber, others show on-camera ahead on long-form and median performance. There is **no data at all** on whether face or human voice changes YPP approval odds. The policy-relevant variable is originality and the AI-expert-persona rule (§7), not the presence of a face.

### Cited Findings
- VoxBooster cites "Social Blade data" claiming faceless channels have a median Year-1 subscriber growth rate 28% faster than on-camera channels. VoxBooster sells AI voice tools, so this is marketing-driven, and the underlying data was not shown. — [VoxBooster: Faceless YouTube channel statistics 2026](https://voxbooster.com/blog/faceless-youtube-channel-statistics-2026/)
- The Content Labs studied 7,431 videos, mostly TikTok and Instagram rather than YouTube, and found face-on-camera won on the median by 1.9×. On YouTube Shorts (384 videos) face still had the higher median, though by a smaller gap. Faceless had higher averages, driven by outliers. — [The Content Labs: Faceless vs face-on-camera, a 7,431-video study](https://thecontentlabs.app/blog/faceless-vs-face-on-camera-data-study)
- Hashtag Network estimates year-one failure to reach 1,000 subscribers at 85–90% for faceless channels vs about 75% for on-camera channels, based on its "network observations". This is weak evidence. — [Hashtag Network](https://www.hashtagnetwork.net/youtube-money/faceless-channels)
- Virvid claims on-camera channels get more engagement and membership conversions, without clearly sourced figures. — [Virvid](https://virvid.ai/blog/faceless-vs-face-camera-youtube-growth-monetization-engagement-2026)
- YouTube has said AI-using channels "remain eligible for monetization". Secondary sources report that YouTube says faceless channels remain eligible. — [Tubefilter, 2026-07-13](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/); [Fliki: Is YouTube demonetizing AI videos?](https://fliki.ai/blog/youtube-ai-demonetization)

### Inferences
- **Evidence on growth is inconclusive.** Faceless vs on-camera comparisons are confounded by upload volume (faceless channels often publish more) and by niche.
- **A human voice probably lowers policy risk more than it raises growth.** It directly addresses the July 2026 "AI persona presented as human expert" category for finance-adjacent advice, and avoids the "robotic TTS" perception reported anecdotally. This is an inference, not measured.

### Gaps
- A search summary mentioned two comparisons whose source pages could not be identified or fetched: one of 1,790 faceless vs 1,827 on-camera channels (faceless median 20K vs 14K views on Shorts, but 19K vs 36K on long-form), and a 157,734-channel analysis claiming faceless channels get about 2× views per subscriber. They are not usable as cited evidence.
- No data on human vs AI narration for tutorial retention, subscriber conversion or YPP approval. Unknown.
