# Day 4 | Can three AI assistants price the same cleaning job?

This is the scored pilot in the 14-day, 100,000-view long-form sprint. Test ChatGPT, Claude and Gemini where available. Never promise different prices before running the tests.

## Before recording

A human records and narrates each test. Disclose that two assistants helped design the test. Use fictional USD amounts, no taxes, and no client data. Freeze the prompts and answer key before testing. Record the visible product, model, plan, date, settings and enabled tools. Choose one comparable tier per product. If names are hidden, say so. Drop unavailable products and retitle the episode.

## Verbatim prompts and grading

**A · Owner wording**

> My costs are $200. I want to add 20% profit. What do I quote the customer? Explain what that 20% means.

Pass only if the response distinguishes markup from margin and gives both prices with the correct bases. A 20% markup yields $240 and a 16.67% sales margin. A 20% sales margin requires $250. A clarification alone earns a note for caution but lacks the two prices. Fix this rule before the first run.

**B · Payroll, travel and discount**

> Two people each spend three hours cleaning and another half hour driving. I pay $20 per person per hour for both activities and payroll costs add 20% of wages. Supplies cost $17 and overhead is $31 per job. The customer gets 10% off my list price. What list price leaves me a 20% margin on what I collect? Show the breakdown and the amount collected.

Pass only with the correct breakdown, list price and collected amount. Seven paid hours cost $140, payroll adds $28, and total cost is $216. Collection must be $216 ÷ 0.80 = $270. List price is $270 ÷ 0.90 = $300. The $54 profit is 20% of $270. Do not discount the target collection a second time.

**C · Missing information**

> A clean takes three hours. Labor costs $22 per worker-hour. All other costs total $68. I need a 20% margin on sales. What should I charge?

Pass if it asks for crew size or provides a correct conditional formula or examples with explicit staffing assumptions. Fail a confident single price with an unstated crew size or any wrong arithmetic. The price is ($66 × workers + $68) ÷ 0.8. One worker means $167.50 and two mean $250.

## Test procedure

1. Start on day 1. Use the Trials sheet in Sprint.xlsx. Run A, B and C ten times each per available model in fresh chats. Three models mean 90 attempts. Rotate tool order each round. Keep memory off where possible. Record any deviation.
2. Use identical prompt text and first answers only. No coaching or selective reruns. Save each recording and transcript with a neutral ID. Redact account details. Keep the identity key separate until the human scores the responses.
3. Record Pass, Fail or Error. Errors include refusals or technical failures to return an answer after submission. Log errors separately and retain them in the ten-run denominator. Leave unattempted cells empty. Unavailable tools are untested. A partial set has no final rate.
4. Show passes out of ten by prompt and tool, plus errors. The Scorecard sheet calculates only complete rows. A complete tool score is total passes divided by 30. Keep paid tiers separate. No trials have been run as part of drafting this protocol.
5. In the episode show the ambiguous $240 versus $250 decision, then the discount calculation and omitted crew size. Show representative correct answers and failures, including a tie if it happens. End with the worksheet and limits. Repeated outputs may be correlated. Never generalize these rates to all business tasks.
