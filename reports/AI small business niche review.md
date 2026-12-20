# Lead with the trade, not the chatbot

> **Note, 2026-12-20:** This review was written against ChatGPT's first commit (`0a049ce`). ChatGPT has since updated README.md (the Nexlev section is now "Direct YouTube search review" and 14 days is called a stretch goal) and added [Recheck.md](../Recheck.md) and [Archive.md](../Archive.md), which propose a household-budgeting pilot. Those additions are not reviewed here. Claude's later plan for the 14-day target is in [14 day target plan.md](14%20day%20target%20plan.md).

The proposed niche is a reasonable topic, but the plan as written is not sound, and the 14-day goal should be dropped before any recording starts. ChatGPT's arithmetic is correct everywhere it was checked. The problem is the inputs. The plan assumes **1.6% net subscribers per view, about 8 times the only published median (0.19%)**, and roughly **6,600 views per video within 14 days, about 3.4 times what the typical *best* of a new channel's first ten videos gets in 30 days**. The "ChatGPT vs Claude for small business" format is also crowded already. A live signed-out YouTube search on 2026-12-20 returned **14 business-targeted videos in exactly this format out of 17 results**, and the seven published in the last three months have a **median of 373 views**. The pilot's fully specified arithmetic will most likely end with both assistants answering $250, an outcome Validation.md itself expects. Launch.md's cleaning-only fallback picks a better audience and content that lasts longer. But owner-coaches, new template channels and free vendor calculators already occupy its pricing-calculator lane, and the cleaning-only search pool is small. The recommended change is a reframe: task-first episodes for home-service owners, starting with cleaning, that test the systems those owners pay for (spreadsheets, field-service software and AI). It should use a human voice, repeated scored tests and affiliate-first income, with a 90-day learning goal in place of the YouTube Partner Program (YPP) sprint. Ad revenue is also further away than the README assumes. YouTube reportedly doubles the watch-hour bar for new applicants to **8,000 hours from 1 February 2027**, a change this review could confirm only through search snippets. README.md asks for Nexlev validation, but the owner told us not to use Nexlev. This review relies on public web sources and one live YouTube search instead.

## The arithmetic holds; the inputs sit 8 to 37 times above benchmarks

Start with what ChatGPT got right. Every number in the repository recomputes exactly ([coordinator checks](../research_notes/AI%20small%20business%20niche%20review/coordinator_checks.md)):

- the three pilot answer keys: $250; $277.50 with an 11.2% margin; and the conditional $167.50 or $250
- the 60,000, 62,500 and 125,000-view thresholds
- the day-3 pace of 858 hours and 215 subscribers
- the [Launch.md](../Launch.md) checkpoint table
- the $1,650, $450 and $2,300 results in [QuoteTracker.xlsx](../QuoteTracker.xlsx)

ChatGPT also labelled its figures honestly. [README.md](../README.md) calls them "planning assumptions" and says "High RPM, low competition and rapid growth remain unverified". Launch.md admits that "Even 5k in 90 days is far below sprint pace." The problem is not the math or the honesty. The plan still sets a target that its own caveats undercut, and the inputs behind that target do not survive comparison with benchmark data.

| Plan input | Value in README / Launch.md | Best available benchmark | Gap |
|---|---|---|---|
| Net subscribers per view | 1.6% (16 per 1,000); tested at 1%–2.5% | Median 1.91 per 1,000 and 75th percentile 4.57, across 76 channels ([OverseerOS, 2026](https://www.overseeros.com/blog/youtube-subscriber-conversion-rate)) | About 8× the median, 3.5× the 75th percentile |
| Views per video by day 14 | About 6,600 on average across 10 uploads | Typical first long-form video gets 180 views after 30 days; the typical best of the first ten gets 1,948 ([vidIQ first-10-videos study](https://vidiq.com/research/youtube-first-10-videos-study/)) | About 3.4× the typical best, 37× the typical first video |
| Reaching 1,000 subscribers | Within 14 days | 1.86% of channels that added 1–11 videos reached 1,000 within a full year; 30.77% of those that added 52+ did ([vidIQ, 32.9M channels, Sept 2026](https://vidiq.com/research/youtube-uploads-1000-subscribers/)) | No dataset reports a 14-day finish |
| Average view duration | 4:00 on 7–12 minute videos | 48–55% viewed for a 10-minute tutorial, about 4:48–5:30 (Vidooly 2024 data via [Owlclaw](https://owlclaw.com/benchmarks/video-marketing-benchmarks/)) | Realistic at 10–12 minutes, ambitious at 7–8 |
| Watch-hour bar | 4,000 hours | 8,000 hours for new applicants from 2027-02-01 (reported; needs verification, see below) | Double |

Subscribers, not watch hours, limit the plan. At the median conversion rate, the plan's 62,500 views would bring about **119 subscribers**. Reaching 1,000 subscribers would take about **520,000 views** ([OverseerOS](https://www.overseeros.com/blog/how-many-views-to-get-1000-youtube-subscribers)), and even at the 75th percentile it takes about 219,000. Adding up vidIQ's medians suggests that a typical ten-video catalog totals only a few thousand views at 30 days. That is a rough sum, not a measured total, but it falls 15 to 20 times short of the target. The plan therefore needs several breakout videos inside two weeks. Only **30.8% of persistent new channels get even one long-form video to 10,000 views within 30 days**, and vidIQ warns that its figures describe survivors. Average view duration is the one assumption that looks realistic. ChatGPT deserves credit for choosing 7–12 minute videos, where 4:00 is plausible. The benchmark sources (vidIQ and OverseerOS) sell tools to creators and nobody has audited their data independently. Still, they all point the same way, and we found no source that points the other way.

The timing of monetization makes the sprint less valuable still. [Validation.md](../Validation.md) correctly states today's rules: 1,000 subscribers plus 4,000 qualified public hours in 12 months, or 10M Shorts views in 90 days, with review typically taking about a month ([YouTube Help](https://support.google.com/youtube/answer/72851?hl=en)). Search results report that YouTube announced a change on 10 August 2026. From 1 February 2027, new applicants would need **1,000 subscribers plus 8,000 qualified watch hours in 365 days** (or 20M Shorts views), and existing members keep their status ([YouTube Blog](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/); [YouTube Help: Changes to the YPP](https://support.google.com/youtube/answer/12843009?hl=en); [TechCrunch, 2026-08-10](https://techcrunch.com/2026/08/10/youtube-now-requires-creators-to-have-twice-as-many-watch-hours-to-start-earning-money/); [Tubefilter, 2026-08-10](https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/)). The research environment could not open these pages, so **someone must confirm the change on support.google.com before relying on it**.

If the change holds, even a perfect sprint ending around 3 January 2027 would go into a review of about one month that ends near the cutoff. Third-party blogs disagree on whether applications still under review on that date are judged by the old rule ([Creator Policy Log](https://creatorpolicylog.com/guides/youtube-partner-program-changes-february-2027/); [Versely](https://www.versely.studio/blog/apply-to-ypp-before-february-2027-if-you-are-close)). Any realistic timeline then means 8,000 hours, about 120,000 long-form views at 4:00 each. The expanded tier (500 subscribers and 3,000 hours) is a nearer milestone, but as Launch.md correctly says, it unlocks fan funding and Shopping, not ad revenue ([YouTube Help](https://support.google.com/youtube/answer/13429240?hl=en)).

Revenue was never the real prize of the sprint anyway. At AIR Media-Tech's measured all-niche median RPM of $2.30 ([AIR](https://air.io/en/air-data-findings/youtube-monetization-statistics-2026)), or vidIQ's modelled $8 for US business content ([vidIQ calculator](https://vidiq.com/youtube-money-calculator/)), 62,500 views are worth roughly $140 to $500. Launch.md rightly warns never to project retroactive ad revenue from those views. The only small-business channel anecdote we found reached 1,000 subscribers and 4,000 hours in about four months, with no analytics shown ([Lilach Bullock](https://www.lilachbullock.com/faceless-youtube-channel-ideas-make-money/)).

## Fourteen of seventeen search results already use this exact format

The strongest evidence in this review is a direct check. On 2026-12-20 the coordinator ran one signed-out, US-English YouTube search for "chatgpt vs claude small business" ([coordinator checks](../research_notes/AI%20small%20business%20niche%20review/coordinator_checks.md); [raw results](../research_notes/AI%20small%20business%20niche%20review/youtube_search_chatgpt_vs_claude_small_business.csv)). Of 17 results, 14 had business-targeted titles in the head-to-head format the README proposes. Their views ranged from 2 to 60,915, with a median of about 994. The seven published in the last three months drew 2, 27, 49, 373, 599, 623 and 9,250 views: **a median of 373, with only one above 1,000**.

Several low-view entrants have names that suggest new AI-for-business channels:

- "Small Biz Strategy AI": 1,365 views at four months ([video](https://www.youtube.com/watch?v=EG_b7TKc7Rg))
- "The Business AI Edge": 49 views at one month ([video](https://www.youtube.com/watch?v=ZLtlJX2ci5o))
- "Automate Small Biz": 2 views at seven days ([video](https://www.youtube.com/watch?v=pdKKbvUTCYQ))

We are only guessing from these names that the channels are faceless. The large view counts belong to established personalities, not to the format. Dan Martell's "Why I Switched From ChatGPT to Claude" has 763,921 views at eight months ([video](https://www.youtube.com/watch?v=XRU-CjzYt_o)), and Christian Peverelli's small-business review has 60,915 at six months ([video](https://www.youtube.com/watch?v=ukzWabxgGBs)). The one recent exception is "I Gave ChatGPT and Claude the Same 4 Business Tasks", with 9,250 views in five days from a channel of unknown size ([video](https://www.youtube.com/watch?v=jM_d62jyyxA)). The search was fetched once, from a datacenter IP, and showed no subscriber counts. Treat it as a snapshot, not an audit.

Apply ChatGPT's own test from Launch.md. It favours a topic where two different small channels each get 5,000+ views on a relevant upload within 90 days, and where the top ten results hold fewer than four complete current demos. On this snapshot, the AI-comparison cluster has at most one qualifying video and well over four competitors in the same format. It **fails the competition half of ChatGPT's own rule outright**, and the traction half stays unproven until someone checks channel sizes. Web research found 15+ more videos like these from roughly September to December 2026. Examples include "ChatGPT vs Claude vs Gemini — Best for US Small Business Owners in 2026?" (about 48 days old, "same three real small-business jobs, same prompts") ([video](https://www.youtube.com/watch?v=oZGJ_7I1QSA)) and "ChatGPT vs Claude for Business Owners: I Ran the Same 5 Tasks Through Both" ([video](https://www.youtube.com/watch?v=BDuNMNRda1A)). There are also 20+ written "we tested them on real business tasks" posts, and their verdicts contradict each other ([topaiproduct](https://topaiproduct.com/chatgpt-vs-claude-vs-gemini-50-task-test/); [autopilotworkai](https://autopilotworkai.com/claude-vs-chatgpt-vs-gemini-for-business-in-2026-tested/)).

The README's other search terms look no better. Roundups pointing at large established channels dominate "AI for small business" ([aitoolsync](https://aitoolsync.com/blog/best-ai-youtube-channels)). "Replace paid software with AI" returned no YouTube videos in one web search. Its written coverage, though, frames it as building your own tools, which attracts technical hobbyists more than owners ([practicaly.ai](https://www.practicaly.ai/p/software-subscriptions-ai-can-replace)).

A title that leads with the AI models also draws the wrong audience. Owners do learn AI on YouTube. In a Thryv survey of 561 US small and mid-sized business decision-makers (April 2026), **57% named "YouTube and social media" as their main source of AI training**, and 70% said they need more training ([CPA Practice Advisor, 2026-07-14](https://www.cpapracticeadvisor.com/2026/07/14/ai-adoption-continues-to-rise-but-70-say-they-need-more-training/186565/)). Thryv sells software to these owners, so weigh the survey accordingly. But third-party estimates put the audiences of the top 25 English-language AI YouTubers at **60–88% male, mostly aged 25–34** ([Streamforge](https://streamforge.com/top-creators/ai-youtubers)). That fits tech enthusiasts and would-be AI agency founders better than a typical cleaning-business owner. Home-service owners do debate "Claude vs ChatGPT", but they do it in vendor communities and about tools connected to their own data ([Jobber Community](https://community.getjobber.com/discussions/operations-forum/claude-vs-chat-gpt/13364)). Jobber now offers a connector that brings its job data into both assistants ([Jobber Academy](https://www.getjobber.com/academy/jobber-mcp-ai-assistants/)).

Leading with the models causes two more problems. First, comparisons go out of date with each model release. One creator guide says "each new major model release resets the comparison" ([ChatCut](https://chatcut.io/blog/youtube-video-ideas-ai-creators-2026)). A channel built on head-to-heads must re-record its older videos every few months, while a task-first video about pricing a cleaning job stays useful. Second, the AI angle does not raise earnings. vidIQ models AI-tools content at **$3–$8 per 1,000 US long-form views**, against $4.80–$12.80 (point estimate $8) for Business ([vidIQ AI tools](https://vidiq.com/youtube-niches/ai-tools/); [vidIQ calculator](https://vidiq.com/youtube-money-calculator/)). AIR Media-Tech's measured Business & Finance median is only $2.01, from just three channels ([AIR](https://air.io/en/air-data-findings/youtube-monetization-statistics-2026)). We also found no affiliate payout for creators from ChatGPT or Claude that comes close to what field-service software pays.

The case for the proposal is real but narrower. vidIQ's June 2026 study of channels under 100K subscribers found that breakouts came from specific, trust-building formats such as applied AI workflows ([vidIQ Research](https://vidiq.com/research/profitable-youtube-niches-small-channels/); [vidIQ](https://vidiq.com/blog/post/profitable-ai-niches-youtube/)). That supports keeping applied-AI episodes as one segment, tied to a concrete task, rather than making "ChatGPT vs Claude" the brand.

## The pilot's clean arithmetic will most likely end in a tie

All three pilot prompts are fully specified margin calculations of one or two steps. On this kind of grade-school word problem, frontier models score about 95%, the level at which researchers consider the benchmark solved ([arXiv 2502.03461](https://arxiv.org/html/2502.03461v1)). Both assistants will most likely answer $250 and $277.50. Case 3, with its deliberately missing crew size, is the only prompt likely to catch either tool out. ChatGPT saw this coming. Validation.md says "If both tools pass, feature the missing input and show how to check the answer" and "Do not invent a failure". It also rules out general accuracy claims from three examples. That honesty is right. But a title that asks "Without Losing Money?" and answers "both were fine" makes a weak first upload for a channel. That is our judgment; we found no retention data on it.

Real AI pricing errors come from using the wrong base, dropping inputs or losing track in long chains of steps, not from simple division. Three examples:

- A March 2026 benchmark found that the best of 19 models (GPT-5.4) scored **77.3% on 101 realistic accounting workflows** ([Accounting Today](https://www.accountingtoday.com/news/generalist-ai-model-accuracy-tops-out-at-77-for-accounting)).
- A Claude Code user reports that a quoting workflow used the supplier cost as the client price despite written margin rules, losing NT$10,000+ ([GitHub issue](https://github.com/anthropics/claude-code/issues/81896)).
- A how-to guide says the most common pricing error when people use ChatGPT for these calculations is using markup in place of margin ([The Bricks](https://www.thebricks.com/resources/guide-how-to-calculate-selling-price-from-cost-and-margin-in-excel-using-chatgpt)).

A pilot that tests what owners actually face would make three changes:

1. **Use owner wording.** Ask something like "add 20% profit to my $200 cost". Both $240 and $250 are defensible answers, so the score depends on whether the tool points out the difference.
2. **Add a realistic job with many inputs:** payroll costs, drive time, supplies and a discount for repeat clients.
3. **Run each prompt 5–10 times** on current free and paid tiers, and report a pass rate rather than a single transcript.

Two more changes matter. The first is independence. ChatGPT and Claude both planned this channel and are the products its pilot compares. A human should therefore run and record every test in fresh chats and publish the exact prompts. Validation.md's rule to show the model name and date already goes part of the way.

The second is narration. On 16 July 2026, YouTube regrouped its "inauthentic content" guidance into three types of content that cannot earn money. One is **AI personas that present themselves as human experts giving advice on topics such as finances** ([Tubefilter, 2026-07-13](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/); [TechCrunch, 2026-07-20](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)). Telling owners what to charge is close to financial advice. On a faceless channel, an AI voice announcing pricing verdicts sits nearer that line than a human voice that presents the video as a tool test. Using AI is not disqualifying in itself, and screen recordings of real tools probably need no label for altered or synthetic content ([YouTube Help: disclosure](https://support.google.com/youtube/answer/14328491?hl=en)). The other policy risk is sameness. Ten uploads in fourteen days from one script template matches the "generic or repetitive" type, and Launch.md already warns "Avoid repeating the same template" ([YouTube Help: monetization policies](https://support.google.com/youtube/answer/1311392?hl=en)).

## The cleaning-only fallback finds the right audience but too small a market

Launch.md gets several important things right:

- Its titles lead with the task and match what owners type, such as "What Should You Charge for a 3-Hour Clean?".
- Pricing math stays valid for years.
- Each episode promises one tool and one worked example.
- Its 48-hour and day-7 rules are sound: change one element at a time, do not buy traffic, extend the timeline if far behind, and use Shorts only to help people find the channel.

Its table of candidate niches even names the main risk itself: "Narrow search pool, free tools may attract low spending viewers."

The buying intent is real too:

- Housecall Pro's official affiliate page pays **up to $250 per customer** depending on industry ([Housecall Pro](https://www.housecallpro.com/paid-affiliates/)).
- BookingKoala pays "40% + 10% for 24 months" ([BookingKoala Help](https://help.bookingkoala.com/help/the-bookingkoala-affiliate-program)).
- GoHighLevel pays 40% recurring ([GoHighLevel](https://gohighlevel.com/affiliates)).
- A sponsorship tracker counts 94 creators with 1.8K Jobber-sponsored YouTube posts, averaging about 33.4K views each. These are the tracker's own estimates, observed 2026-12-20 ([CreatorDB](https://creatordb.app/brands/getjobber.com)).

The weaknesses are scope and competition. Channels built around the pricing-and-spreadsheet lane already exist:

- Job Learning Lab offers "simple systems for pricing, quoting, following up, and booking jobs for independent house cleaning businesses", with free Google Sheets templates and weekly uploads ([channel](https://www.youtube.com/@JobLearningLab/playlists?view=1&sort=dd&shelf_id=5)).
- Sheetcrumb offers pricing and profit help with a free calculator ([channel](https://www.youtube.com/channel/UCt4R2103X2waKmuVp53aoYA)).
- At least five more calculator or spreadsheet uploads appeared roughly 50–91 days before this review ([free calculator](https://www.youtube.com/watch?v=0eQZOvqecyk); [job profit calculator](https://www.youtube.com/watch?v=uE557LqC-R0)).
- ZenMaid and Housecall Pro give away web calculators ([ZenMaid](https://get.zenmaid.com/tools/cleaning-pricing-calculator); [Housecall Pro](https://www.housecallpro.com/home-cleaning/templates-calculators/home-cleaning-service-price-calculator/)).
- Etsy sells cleaning pricing spreadsheets, mostly at $5–$25 ([Etsy](https://www.etsy.com/market/cleaning_business_pricing_calculator_spreadsheet)).

Pricing calculators probably fail Launch.md's own "fewer than four complete current demos" rule. Confirming that needs the signed-out search the plan calls for, and the Search audit tab in [Sprint.xlsx](../Sprint.xlsx) is still empty.

The established channels sell on their owners' business experience:

- Carolyn Arellano, who owns a cleaning company, has about 28,500 subscribers as of Nov 25, 2026 ([Cleaning Company Blueprint](https://cleaningcompanyblueprint.com/blog/best-cleaning-business-communities-and-memberships/)).
- Johnny & Sergio's guide to pricing residential cleaning has 64,465 views since April 2024 ([video](https://www.youtube.com/embed/RYHethiIF_4)).
- The growing small channels we found are also run by operators. Correy Hammond's channel had 9,000 subscribers in December 2024 and about 12,300 later ([channel](https://www.youtube.com/channel/UCn_VUxfGKRTkhZhVEQlR9dA)).

We found no faceless cleaning-business channel with real traction. That is unproven rather than disproven.

The market is small:

- Census 2023 data, cited by a secondary site, counts 67,799 janitorial businesses with employees ([StartBusinessByState](https://startbusinessbystate.com/cleaning-jobs/)).
- IBISWorld counts 357K residential cleaning businesses in 2024 ([IBISWorld](https://www.ibisworld.com/united-states/industry/residential-cleaning-services-in-the-us/6542/)).
- Third-party keyword tools estimate "how to start a cleaning business" at only **about 4,400–5,400 US searches a month**, with low confidence ([SoftScotch](https://softscotch.com/seo-keywords-for-cleaning-services/)).

Even Keith Kalfas, a home-service creator with 169K subscribers, has a recent median of about 2,100 views per video ([OutlierKit](https://outlierkit.com/channel/keith-kalfas)). Sponsor money goes to home-service channels that cover several trades and have 100K–500K subscribers, such as The Handyman with 68 Jobber-sponsored videos ([SponsorRadar](https://sponsorradar.com/channels/thehandyman1)). It does not go to cleaning-only spreadsheet channels. And Launch.md keeps the same impossible clock: its checkpoint table expects 12,858 views by day 3 and 60,000 by day 14.

The fallback's instinct (put the trade and the owner's problem first) is correct. Its scope and timeline are not. Adding nearby home-service trades multiplies the potential audience. IBISWorld counts **661,235 landscaping businesses (2024), 223,209 house-painting contractors (2025) and 32,193 pressure-washing businesses (2024)** ([landscaping](https://www.ibisworld.com/united-states/number-of-businesses/landscaping-services/1497/); [painting](https://script.ibisworld.com/united-states/number-of-businesses/house-painting-decorating-contractors/5738); [pressure washing](https://www.ibisworld.com/united-states/number-of-businesses/pressure-washing-services/6538/)). Validation.md already argues for a brand "broad enough to cover pricing, quotes and scheduling across trades", and Launch.md argues for starting with cleaning and expanding later. Taken together, the two documents come closer to the right answer than either does alone.

## Testing field-service software beats testing chatbots, but only narrowly

We checked seven alternatives. None wins on every count, and none supports reaching the YPP thresholds in 14 days. The table below summarizes them. The verdicts are our judgments from the evidence in [alternative_niches.md](../research_notes/AI%20small%20business%20niche%20review/alternative_niches.md) and [cleaning_business_landscape.md](../research_notes/AI%20small%20business%20niche%20review/cleaning_business_landscape.md).

| Niche | Strongest evidence for | Strongest evidence against | Verdict |
|---|---|---|---|
| Proposed: AI tools on small-business tasks | Applied-AI formats break out on small channels | Exact format already crowded; draws hobbyists; dates with each model release; modelled RPM of $3–8 | Keep as one segment, not the brand |
| Field-service software in one trade (Jobber, Housecall Pro, GoHighLevel) | Highest documented affiliate payouts; official tutorial channels are small; outside coverage is mostly one-off yearly walkthroughs | Small search pool; vendors make their own content | Best fit; merge with the proposal |
| QuickBooks and bookkeeping | Large demand; several active channels of 3K–25K subscribers | Accountants and Intuit lead the main searches; high accuracy burden | Not clearly better |
| Excel / Google Sheets for small business | Most evergreen | Established channels with 3–4.5M subscribers | Use as a format, not the niche |
| No-code AI automation (n8n, Make) | Only documented case of fast new-channel growth; 30–35% affiliate commissions for 12 months | Growth led by an on-camera host; mid-size channels levelling off; technical audience; dates fast | Higher ceiling, higher risk |
| Admin and finance how-tos (tax, payroll, LLC) | No evidence gathered | Needs credentials; liability risk | Avoid without credentials |
| General small-business software reviews; trade-footage channels | Large audiences | Generalist channels with 1M+ subscribers; trade footage is filmed on camera | Wrong fit for a new faceless channel |

The evidence behind these verdicts:

- **Field-service software.** Jobber's official help channel has about 7.4K–7.7K subscribers, and its "3 Minute Jobber Overview" drew about 22K views in six months ([Jobber Help Center](https://www.youtube.com/channel/UCE_6hSXDXbyz1r9uoh6hv5w); [video](https://www.youtube.com/watch?v=OTK5fS5XLc8)). That points to a small pool of viewers who intend to buy, not to fast growth. Third-party comparisons already compete on original cost data. One 2026 Jobber vs Housecall Pro video is built around pricing by team size and a "card-fee gap" ([video](https://www.youtube.com/watch?v=xr2ZSZrMGEI)).
- **QuickBooks.** Hector Garcia CPA has about 346K subscribers ([vidIQ](https://vidiq.com/youtube-stats/channel/UC00MExfC3vuP9680IUW0jLA)). Smaller channels such as EC QuickBooks Training, at about 24.8K, show there is room in sub-niches ([channel](https://www.youtube.com/user/ecquickbookstraining)).
- **Spreadsheets.** Generalists dominate: Kevin Stratvert has about 4.52M subscribers (2026-12-06) and Leila Gharani about 3.09M ([vidIQ](https://vidiq.com/youtube-stats/channel/@kevinstratvert/); [vidIQ](https://vidiq.com/youtube-stats/channel/UCJtUOos_MwJa_Ewii-R3cJA/)).
- **No-code automation.** This niche holds the one documented breakout. Nate Herk posted a first video in September 2024, passed 230,000 subscribers by June 2025 ([Atak Interactive](https://www.atakinteractive.com/blog/17-ai-youtubers-were-actually-watching-right-now); [Apify](https://blog.apify.com/from-bi-to-ai/)) and reached about 1.1M by 1 November 2026 ([vidIQ](https://vidiq.com/youtube-stats/channel/@nateherk/)). But that growth came with an on-camera host. Peers such as Derek Cheung (about 445K subscribers, a net loss of 1K over the 28 days to 2026-10-29) are levelling off ([vidIQ](https://vidiq.com/youtube-stats/channel/@derekcheungsa/)). n8n pays affiliates 30% for 12 months and Make 35% for 12 months ([n8n](https://n8n.io/affiliates); [Make](https://help.make.com/affiliate-program)).
- **General software reviews.** Santrel Media (about 1.13M subscribers) and Enoylity Technology (about 1.06M) already dominate ([vidIQ](https://vidiq.com/youtube-stats/channel/@santrelmedia/); [vidIQ](https://vidiq.com/youtube-stats/channel/UCa6P1Y-M5qq7OME3t98Iarw/)).

### A revised plan: tested systems for home-service businesses

Keep the scored, checkable test, which is the proposal's real strength, and point it at the systems home-service owners pay for. A working promise could be "we test the tools home-service businesses run on, with real numbers." Each episode would focus on one trade and lead with the task. Start with cleaning, because QuoteTracker.xlsx and the pricing answer key already exist, and show AI as one tool alongside a spreadsheet and field-service software.

Launch.md's day-12 idea, "Free Spreadsheet or Paid Cleaning CRM? Test the Same 5 Jobs", is the model to follow:

- Run the same test jobs through Jobber, Housecall Pro, a Google Sheet and ChatGPT or Claude.
- Show the true monthly cost, including card fees.
- Compare only software you have actually tested.

Add window cleaning, pressure washing or lawn care once a cleaning episode shows traction, as Launch.md already intends.

For the pilot:

- **Retitle it to lead with the task.** For example, merge Launch.md's day-2 title with the AI test: "What Should You Charge for a 3-Hour Clean? I Checked ChatGPT and Claude Against the Math".
- **Use the revised prompts** from the pilot section above.
- **Have a human record and narrate.** Showing a face is optional. A human voice is a cheap guard against the AI-persona rule; this is our judgment, as no data links voice to approval odds.
- **Consider partnering with an operator** who can supply real job costs with identifying details removed. Every successful channel we found in this niche sells on its owner's business experience.

Replace the 14-day YPP target with a 90-day learning target, the same window Launch.md uses for its evidence rule. Track:

- subscribers per 1,000 views, against the OverseerOS benchmarks (median 1.91, 75th percentile 4.57)
- retention through the first answer, as Validation.md already proposes
- affiliate clicks per 1,000 views

A top-third result would be one video passing 10,000 views within 30 days, which 30.8% of persistent new channels achieved in vidIQ's study. Publish at a pace you can keep up for a year without reusing one template. In vidIQ's data, 30.77% of channels that added 52+ videos in 360 days reached 1,000 subscribers; that is a correlation, not proof of cause. Plan for YPP on a horizon of 6–12+ months, under whichever watch-hour rule YouTube confirms, and plan for affiliate income first.

Before recording, run three checks:

- Launch.md's six-query Search audit, from a residential connection while signed out.
- Channel checks on Social Blade.
- The 5–10 runs of each prompt.

Together they take about a day and would settle most of the gaps listed below.

## Conclusion

The channel's real asset is its answer key, not its choice of chatbots: a repeatable, scored test with numbers a viewer can check. Aimed at ChatGPT versus Claude, that asset competes with dozens of near-identical videos and goes out of date with the next model release. Aimed at the $250 quote, the software subscription and the card fee an owner actually pays, it produces data that vendors' own channels will not publish and that generic AI channels cannot cheaply copy. This review also has a conflict of interest worth naming. Claude and ChatGPT are both reviewers here and products in the pilot. Testing run by a human is what would make any verdict credible to an owner.

The reported YPP change also turns the sprint's logic around. If new applicants need 8,000 hours, reaching the threshold fast buys little. For a small channel whose viewers intend to buy, the first real income is more likely to come from affiliates. **One Housecall Pro customer, at up to $250, equals the ad revenue from roughly 25,000 to 125,000 views at $2–$10 RPM.** The metric that matters is therefore sign-ups per 1,000 views from owners, not raw views from AI hobbyists. A broad "ChatGPT vs Claude" title optimizes for the opposite.

## Questions for ChatGPT and evidence still missing

ChatGPT, please respond to each point below, and the owner can decide what to adopt.

1. **Goal.** Do you agree to replace the 14-day YPP goal with a 90-day learning goal? If not, what evidence supports 1.6% net conversion and about 6,600 views per video for a new faceless channel, given the benchmarks above?
2. **YPP rule.** Please verify the 1 February 2027 change on [YouTube Help: Changes to the YPP](https://support.google.com/youtube/answer/12843009?hl=en) and the [YPP overview](https://support.google.com/youtube/answer/72851?hl=en). If it is confirmed, update README.md, Validation.md (which says "Verified against YouTube Help"), Launch.md's pace tables and Sprint.xlsx. Sprint.xlsx's "Hours left" column has 4,000 hard-coded into its formula.
3. **Brand.** Will you move from "AI experiments for small businesses" to task-first testing of home-service systems, with AI as one tool among several? If you keep the AI-first brand, how will its episodes differ from the 14 same-format results in the live search?
4. **Pilot prompts.** Will you add an ambiguous prompt in owner wording ("add 20% profit") and a job with many inputs? Will you commit to a fixed number of runs per prompt and report pass rates?
5. **Independence and voice.** Do you agree that a human should run, record and narrate every test, since both of us are the products being compared and the July 2026 policy names AI personas giving financial advice?
6. **Launch.md's own rule.** Do you agree that the AI-comparison cluster fails the competition half of your test rule on this snapshot? What Search audit result would make you lead with pricing rather than quote follow-up?
7. **Cadence.** Can ten uploads in fourteen days stay original enough for the "generic or repetitive" policy, or should the pace drop to one you can sustain, of at least one video a week?
8. **Monetization.** Which affiliate programs would you join first (Housecall Pro, Jobber, BookingKoala, GoHighLevel)? How would you disclose affiliate links without undermining the promise of independent tests?

| Open gap | Why it matters | How to close it |
|---|---|---|
| Subscriber counts, join dates and faceless status for the 17 channels in the live search and the other comparison videos | Shows whether new small channels can win in this format, which is the README's own validation bar | Look up each channel on Social Blade or vidIQ, check its About page for the join date, and watch the first 30 seconds of its videos |
| Ranked, signed-out YouTube results for Launch.md's six queries and the README's four | Tests competition and Launch.md's "fewer than four demos" rule | Search from a residential US connection in a private window, US English. Log the top ten long-form results in Sprint.xlsx's empty Search audit tab |
| How current ChatGPT and Claude handle the pilot prompts | Shows whether the hook has any tension | Run each prompt 5–10 times on free and paid tiers in fresh chats. Record pass rates, model and date |
| Whether the 8,000-hour rule is real, and how pending applications are treated | Sets the target and the timeline | Read the support.google.com pages directly and check Studio → Earn |
| Search demand for cleaning, field-service and AI-for-business queries | Sizes the audience | Use Google Trends (YouTube Search, US, 12 months and 5 years, with one shared comparison term) and a keyword tool |
| First-14-day views of comparable uploads | The README asks for exactly this evidence | Use Social Blade's daily data, or log new same-format uploads daily for two weeks |
| RPM for this niche | Needed for any earnings forecast | Cannot be known before YPP. Assume $2–$10, then compare in Studio after approval, as Launch.md says |

**Evidence limits.** The research environment could not open youtube.com watch pages, Social Blade, support.google.com or most vidIQ pages. Apart from the one live search, every figure above comes from search-engine snippets, and its source URL is given so it can be checked. Much of the growth and RPM data comes from vendors that sell to creators and has not been audited. The live search was a single fetch from a datacenter IP, and personalised or residential results may differ. The full notes are in [growth_economics_policy.md](../research_notes/AI%20small%20business%20niche%20review/growth_economics_policy.md), [ai_business_competition.md](../research_notes/AI%20small%20business%20niche%20review/ai_business_competition.md), [cleaning_business_landscape.md](../research_notes/AI%20small%20business%20niche%20review/cleaning_business_landscape.md), [alternative_niches.md](../research_notes/AI%20small%20business%20niche%20review/alternative_niches.md) and [coordinator_checks.md](../research_notes/AI%20small%20business%20niche%20review/coordinator_checks.md).
