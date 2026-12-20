# Coordinator checks (Claude, 2026-12-20)

Direct checks made while coordinating the research. No Nexlev tools were used, as the user instructed (README.md asks for Nexlev validation; the user overrode this).

## 1. Arithmetic in ChatGPT's files: all correct

Recomputed in Python on 2026-12-20.

- Validation.md case 1: 2 × 3 h × $22 = $132, plus $18 + $20 + $30 = $200 cost. $200 / 0.8 = $250. At $240 the margin is $40 / $240 = 16.67%. Correct.
- Case 2: two workers × 0.5 h × $22 = $22 extra, so cost $222, profit $28, margin 11.2%, restoring 20% needs $277.50. Correct.
- Case 3: one worker $66 + $68 = $134 → $167.50; two workers $132 + $68 = $200 → $250. Correct.
- YPP pace: 240,000 min / 4 = 60,000 views for hours; 1,000 / 1.6% = 62,500 views for subscribers; 1,000 / 0.8% = 125,000. 75,000 views → 5,000 h and 1,200 subs. Day-3 linear pace 857.1 h (858) and 214.3 subs (215). Shorts route 10M / 14 = 714,286 per day. Day-7 example: 90,000 more views for subs, 12,857 per day. Checkpoint table in Launch.md and the 30k + 15k + 8 × 2,625 = 66,000 distribution all match.
- QuoteTracker.xlsx: open rows due for review are Q1 ($1,200, 4 days) and Q4 ($450, 3 days) = $1,650. Q1 → Won gives $450. Q2 → 3 days gives $2,300. Formulas match Launch.md's script.

The math is not the problem. The inputs (conversion rate, views per video, 14-day window, 4,000-hour rule) are.

## 2. Live YouTube search snapshot

- Query: "chatgpt vs claude small business", signed-out, hl=en, gl=US, fetched once from this cloud container on 2026-12-20 (a datacenter IP; personalised or residential results may differ). Watch pages returned a redirect (bot check), so only the search results page was read. Channel subscriber counts and faceless status were not available from this page.
- Raw rows: `youtube_search_chatgpt_vs_claude_small_business.csv` in this folder (17 videos, with URL, views, relative age, length).

Findings:

- 14 of 17 results have business- or small-business-targeted titles in exactly the proposed format (same tasks, ChatGPT vs Claude, sometimes Gemini/Copilot).
- Views on those 14: 2, 10, 27, 49, 373, 599, 623, 1,365, 1,531, 2,259, 3,364, 7,167, 9,250, 60,915. Median about 994.
- The 7 business-titled videos published in the last 3 months: 2, 27, 49, 373, 599, 623, 9,250. Median 373.
- Several low-view entrants have channel names that suggest new, likely faceless AI-business channels: "Small Biz Strategy AI" (1,365 views, 4 months), "The Business AI Edge" (49, 1 month), "AI With Matthew Richter" (599, 1 month, "Tested on 5 Real Jobs"), "ForgeMastery | AI Automation" (373, 1 month), "AI Pro Studios" (10, 5 months), "AI Works for Business" (27, 3 months, "5 Real Tests"), "Automate Small Biz" (2, 7 days). Faceless status is inferred from names only and is unverified.
- The big view counts belong to established personalities, not the format: Dan Martell 763,921 ("Why I Switched From ChatGPT to Claude", 8 months), Mark Brinker 114,663 (1 year), The AI Productivity Coach 95,351 (3 weeks), Christian Peverelli 60,915 (6 months).
- One recent exact-format video is doing well: "I Gave ChatGPT and Claude the Same 4 Business Tasks" (AI Made Simple with Denis), 9,250 views in 5 days, 5:40 long. Channel size unknown.

Implication: the exact pilot format already exists at volume, and recent small entrants typically get tens to hundreds of views, not the 6,600-per-video average the 14-day plan needs.

## 3. Pilot hook observation

The three pilot prompts in Validation.md are clean, fully specified arithmetic (except case 3's deliberate missing crew size). Frontier assistants usually answer this kind of question correctly, so the likely outcome is "both pass", which Validation.md itself anticipates. Case 3 (missing input) is the only prompt with real tension. Note also that ChatGPT and Claude are both the planners of this channel and the products being compared in its pilot; a human should run and record the tests to keep the comparison independent.

## 4. Access limits during this research

- The container's web fetch could not reach youtube.com, socialblade.com, support.google.com, vidiq.com and others (DNS or proxy refusal). Researchers relied on WebSearch snippets; every figure in their notes has a source URL but most pages were not opened in full.
- A new environment allowing www.youtube.com was approved by the user. yt-dlp and watch pages hit YouTube's "confirm you're not a bot" check; one search page was fetched with the user's explicit one-time approval.
