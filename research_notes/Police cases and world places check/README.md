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
