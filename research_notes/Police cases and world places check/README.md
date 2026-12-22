# Evidence for the check of police cases and world places

The one-state plan failed its recheck. Two options were left: police and court cases, and places done as "how people live in…" documentaries about many places. Neither had been through the strict check. This runs it on both, so the three can be compared on equal terms.

## Decision rule, written before any search was run

The tests and marks are the ones the one-state plan was held to this morning. All are on channels a faceless creator could match, sorted by hand from names, lengths and titles without views, subscribers or Join status, and saved before those are joined.

| Test | What is counted | Mark |
|---|---|---|
| K Keeps its views | Channels that began 4 to 36 months ago and still post: typical (median) long upload of the last 30 days at 1,000 or more views | 50% or more |
| L Lasts | Channels behind a video posted 4 to 12 months ago, found by "this year, by relevance" searches: still uploading and still typically at 1,000 or more views. Stopped counts as a failure | 40% or more |
| P Gets paid | Channels that began 4 to 36 months ago with 1,000 or more subscribers: a Join button | 25% or more |
| S Starts fast | New channels (under 30 long videos, oldest 59 days or less, no earlier audience) at 800 subscribers and 3,200 estimated hours | 20% or more |
| F New uploads still get views | Long uploads 1 to 3 days old with 1,000 or more views | 25% or more |

Each test needs at least 12 channels. K, P, S and F use channels found by newest-first searches. L uses the by-relevance searches.

**Searches** (`scripts/lanes.py`), all limited to videos of 20 minutes or more:

- Police and court cases: 150 newest-first searches this month (ten styles, each with 15 states) plus the last round's 36. Follow-up: 60 by-relevance searches plus the last round's 20.
- World places: 100 newest-first searches this month (two phrases, each with 50 places) plus the last round's 36. Follow-up: 50 by-relevance searches plus the last round's 20.

**In the option:** English, not fiction, and 40% or more of the listed titles match the option's words. For world places, no single US state may be named in 40% or more of the titles (those are one-state channels).

**The pick**

- An option **passes** if K, L and P all pass.
- If only one passes, it is the pick. If both pass, the one with the higher S wins; within 3 points, the higher L.
- If neither passes, the pick is the one that passes more of K, L and P, then the higher L. The report must say plainly that it is not proven.
- The one-state result stands as measured this morning (K pass, L fail, P fail) and is shown beside them.
- If police and court cases is the pick, the report must also show which styles carry the result and give rules for where footage may come from. The owner asked that this channel never put their other channel at risk.

### Changes made before any result was read

- **Police and court cases has too many new channels to sort all by hand** (612). Every channel that can enter K, L or P was sorted. For S, a random 150 of the new channels were sorted (`new_sample.csv`), and S is computed on those. F is computed on the sorted channels. World places was sorted in full.
- The lists were shown in a random order that a rerun does not reproduce exactly. The saved sorting in `faceless_blind.csv` is what the tests use.
- A script error stopped the first search run before any search was made. A second error mis-numbered the police sorting file; it was rebuilt from the same decisions before any number was read.

### Seen before this rule was written

The last round's smaller samples: police and court cases 26 of 108 new channels at 80% of the numbers, 14 of 26 older faceless channels at 1,000 or more views, 22 of 32 in the follow-up, Join on 8 of 18 faceless channels. World places: 5 of 53, 15 of 19, 12 of 21 and 5 of 15.

Definitions of "began", "typical upload" and "Join button" are those of `Places niche reconfirmation/README.md`.

## Result

360 new searches, 3,685 channel pages, feeds for 1,920 channels, Join pages for 764 (5 did not load; the control channel showed its button). 1,140 channels sorted by hand. Printed in full in `results.txt`; the channels behind K, L and P are in `channels_behind_the_tests.txt`.

| Option | K Keeps its views (50%) | L Lasts (40%) | P Gets paid (25%) | S Starts fast (20%) | F New uploads (25%) |
|---|---|---|---|---|---|
| World places | 41 of 82 (50%) pass | 35 of 85 (41%) pass | 13 of 60 (22%) fail | 20 of 218 (9%) fail | 123 of 424 (29%) pass |
| One US state (this morning) | 27 of 53 (51%) pass | 19 of 55 (35%) fail | 5 of 37 (14%) fail | 41 of 306 (13%) fail | 152 of 485 (31%) pass |
| Police and court cases | 55 of 127 (43%) fail | 53 of 139 (38%) fail | 20 of 84 (24%) fail | 27 of 149 (18%) fail | 292 of 1,074 (27%) pass |

**Pick by the rule: world places.** Neither option passes K, L and P. World places passes two of them and police and court cases none, so it is the pick, and it is not proven.

### How much the gaps mean (`scripts/extras.py`, descriptive)

- Police and court cases against world places: K p = 0.39, L p = 0.67, P p = 0.84 (Fisher's exact test). These gaps could be chance. World places passes K with exactly half and L by one channel.
- The fast start is different: in their second month 20 of 62 new police and court channels were at 80% of the numbers, against 10 of 107 for world places (p = 0.0003) and 32 of 175 for one US state.
- Channels that took off (5,000 or more subscribers) and still typically get 1,000 or more views: world places 29 of 42, police and court cases 51 of 77, one US state 16 of 26.
- The last round's small samples were too kind to both options. Police and court cases: lasts 22 of 32 then, 53 of 139 now; Join 8 of 18 then, 20 of 84 now. World places: keeps its views 15 of 19 then, 41 of 82 now. The new searches name a state or a place, so they reach further down into small channels.
- Faceless channels on accounts made in the last 90 days: police and court cases 218 of 525, world places 184 of 379, one US state 276 of 566.
- World places channels that keep their views: middle length 41 minutes, 22 uploads in 30 days. New channels at 80% of the numbers by length: 4 of 74 under 30 minutes, 8 of 119 at 30 to 60 minutes, 8 of 25 at 60 minutes or more.

### Limits

- A Join button is a weak sign of payment, and no option reached the mark.
- For police and court cases, S rests on a random 150 of 612 new channels.
- Sorting was from names and titles. No video was watched.
- Everything was read on one day.

## Files

| File | What it is |
|---|---|
| `searches.csv` | 360 searches |
| `channels.jsonl` | 3,685 channel pages |
| `feeds.jsonl` | Public feeds of 1,920 channels: account date and latest uploads |
| `faceless_blind.csv`, `new_sample.csv` | 1,140 channels sorted as faceless or not before any number was joined, and the random sample of new police and court channels |
| `join_button.csv` | Join button on 764 channels with 1,000 or more subscribers |
| `results.txt`, `channels_behind_the_tests.txt` | Everything the scripts print |
| `scripts/lanes.py` | Searches and words, fixed first |
| `scripts/common.py`, `collect.py`, `blind.py`, `blind_police.py` | Reading, collection (needs the network) and the lists used for sorting |
| `scripts/analyze.py`, `extras.py` | The tests, the pick and the descriptive checks |
