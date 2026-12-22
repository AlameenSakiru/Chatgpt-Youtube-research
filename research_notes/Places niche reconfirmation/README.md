# Evidence for the reconfirmation of places and hidden towns

The owner asked for the niche to be reconfirmed. The pick being checked: long, faceless videos about places and hidden towns, starting with one US state.

## What an audit of the earlier work found, before any new data

- **The parsing is sound.** View counts, lengths and ages are read correctly on test cases. Watch hours are estimated cautiously (2.5 minutes a view for a 25-minute video).
- **The "gets paid" pass was weaker than reported.** The last round passed places on 14 of 46 older channels showing a Join button (30%, mark 25%). That count includes channels with presenters and people filming their own lives. On channels a faceless creator could match it is **7 of 29 (24%)**, just under the mark. The rule as written counted all channels, so the pass stands by the rule, but it should have been flagged.
- **For one-state channels there was no payment evidence at all:** 0 of 2 checked.
- **The fast start for one-state channels was measured on a small sample** (12 of 51, 24%). The wider 50-state count made later the same day gives 42 of 308 (14%) before any sorting.
- A few off-topic channels sit in the places sample (one football channel matched on "Man City"). They are in the "mixed lists" group, not in the one-state or world-tour groups.

## Decision rule, written before any of the new pages was read

All tests are on **one-state channels a faceless creator could match**: one US state named in 40% or more of the titles, sorted by hand from names, lengths and titles without views, subscribers or Join status, and saved before those are joined.

The channels are the 695 one-state channels found in the 50-state comparison, plus channels found by new follow-up searches.

| Test | What is counted | Mark |
|---|---|---|
| S Starts fast | New channels (under 30 long videos, oldest 59 days or less, no earlier audience) at 800 subscribers and 3,200 estimated hours | 20% or more |
| K Keeps its views | Channels that began 4 to 36 months ago and still post: typical (median) long upload of the last 30 days at 1,000 or more views. At least three such uploads | 50% or more |
| L Lasts | Channels behind a video posted 4 to 12 months ago, found by "this year, by relevance" searches: still uploading and still typically at 1,000 or more views. Channels that stopped count as failures | 40% or more |
| P Gets paid | Channels that began 4 to 36 months ago and have 1,000 or more subscribers: a Join button | 25% or more |
| F New uploads still get views | Long uploads 1 to 3 days old with 1,000 or more views | 25% or more |

These are the same marks as the last two rounds. Each test needs at least 12 channels. With fewer it counts as not shown.

- **Reconfirmed:** K, L and P all pass. These are the three things the earlier rounds could not show for one-state channels.
- **Reconfirmed as a way to start only:** K and L pass, P fails or is not shown. Payment for this exact style stays unproven.
- **Not reconfirmed:** K or L fails with enough channels. A fast start that does not last is what ruled out World War 2 testimony.
- **Still not shown:** K or L has too few channels.
- S and F are reported against their marks as warnings. They do not decide, because the last round already had places missing the fast start.
- **The niche as a whole:** "gets paid" is recalculated on faceless channels only, adding this round's channels to the last round's 29. Mark 25%.

### Clarification, added before any result was computed

Follow-up channels are found by relevance searches, which favour channels that did well. So S, K, P and F are judged on the 50-state channels alone, which came from newest-first searches. L is judged on the follow-up channels, as it has to be. The figures with follow-up channels added are shown beside K and P.

### Seen before this rule was written

S and K use pages collected about an hour earlier. I had seen these figures: 42 of 308 new one-state channels at 80% of the numbers (all channels, unsorted); 50 of 88 one-state channels listed as over four months old typically at 1,000 or more views (unsorted, older definition by listed videos only); the ten-state table in the state report. L, P and F are new.

### Definitions

- **Began:** the oldest listed long upload if fewer than 30 are listed. Otherwise the span of the 30 listed uploads times total videos divided by 30. Never earlier than the account's creation date from the channel's public feed.
- **Typical upload:** views from the channel page or the feed, whichever covers more of the last 30 days. A video counts once it is two days old.
- **Follow-up searches:** the three "newest first" phrases of the 50-state comparison, now run as "this year, by relevance", plus the 50 by-relevance searches already on disk. 200 in all.
- **Join button:** shows YouTube has accepted the channel for payment. A missing button proves nothing on its own.

## Result

Printed in full in `results.txt`. 656 one-state channels from the 50-state count, 566 of them faceless. 150 new follow-up searches plus 50 on disk found 505 channels behind videos 4 to 12 months old; 93 are one-state and 59 faceless. Feeds loaded for all 706 channels. Join pages: 270 checked, 3 did not load, the control channel showed its button.

| Test | Mark | Result | |
|---|---|---|---|
| K Keeps its views | 50% | 27 of 53 (51%) | Pass |
| L Lasts | 40% | 19 of 55 (35%) | **Fail** |
| P Gets paid | 25% | 5 of 37 (14%) | **Fail** |
| S Starts fast | 20% | 41 of 306 (13%) | Fail |
| F New uploads still get views | 25% | 152 of 485 (31%) | Pass |

**Verdict by the rule: not reconfirmed.** L fails with enough channels, and P fails as well.

**The niche as a whole, "gets paid" on faceless channels only:** last round 7 of 29, this round's older one-state channels 5 of 35, together 12 of 64 (19%). Fail. With payment read this way, places meets three of the five goals of the last round, not four.

### Checks made after the tests were read (`scripts/extras.py`), descriptive only

- **L fails mostly on channels that never took off.** Follow-up channels with 5,000 or more subscribers today: 16 of 26 still typically get 1,000 or more views, and 2 stopped. Smaller ones: 3 of 29. The same split in earlier rounds: animals 19 of 25, true crime 20 of 27, royal history 9 of 15, World War 2 12 of 29.
- **A rush of new channels.** 276 of the 566 faceless one-state channels are on accounts created in the last 90 days.
- **Old accounts.** Of 501 channels whose first listed upload is four months old or less, 80 (16%) run on accounts more than five years old. Join buttons on those with 1,000 or more subscribers: 6 of 28. On accounts made in the last 120 days: 1 of 79.
- **Six channels with a Join button now typically get under 1,000 views**, among them one with 22,700 subscribers.
- **Minnesota:** all 13 faceless Minnesota channels began posting in the last two to three months. The one Join button is on an account 11 years old.
- **Length:** new channels at 80% of the numbers: 3 of 34 under 20 minutes, 30 of 225 at 20 to 30 minutes, 8 of 47 at 30 minutes or more.

### Limits

- A Join button is a weak sign. Channels can be paid without one, and new channels need time to be accepted. P failing means payment is not shown, not that YouTube refuses these channels.
- Follow-up searches for state phrases reach smaller channels than the same searches did for broad niches, which lowers L here compared with other niches.
- Channels were sorted as faceless from names, lengths and titles. No video was watched.
- All of this was read on one day.

## Files

| File | What it is |
|---|---|
| `faceless_blind.csv` | 558 one-state channels sorted as faceless or not, saved before any number was joined |
| `followup_searches.csv`, `followup_channels.jsonl` | 200 by-relevance searches and the pages of 505 channels behind videos 4 to 12 months old |
| `feeds.jsonl` | Public feeds of 706 channels: account date and latest uploads |
| `join_button.csv` | Join button on 270 one-state channels with 1,000 or more subscribers |
| `last_round_join.csv` | The last round's 29 faceless places channels with a Join reading |
| `results.txt` | Everything the scripts print |
| `scripts/common.py`, `collect.py`, `blind.py` | Reading, collection (needs the network) and the list used for sorting |
| `scripts/analyze.py` | The tests and the verdict |
| `scripts/extras.py`, `last_round.py` | Descriptive checks |
