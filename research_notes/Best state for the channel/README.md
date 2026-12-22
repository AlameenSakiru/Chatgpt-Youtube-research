# Evidence for choosing the first state

The niche is places and hidden towns, one US state first. This compares all 50 states.

## Decision rule, written before any state's numbers were read

**Stage 1, all 50 states.** Four searches a state, videos of 20 minutes or more: three "this month, newest first" (these do not favour winners) and one "this year, by relevance". Every channel's page of 30 latest long videos is then read.

**A video counts** if its title names one state and no other, has a place word in it (town, county, places, abandoned, locals, living in and so on), has none of the left-out words (sport, news, police, elections, weather), runs 15 minutes or more, and is 7 to 365 days old.

| Measure | What it is |
|---|---|
| Odds | Small channels (under 20,000 subscribers), each counted once per state: the share whose typical (median) video on that state has 1,000 or more views. Ranked by the lower end of the 95% range |
| Hits | The same channels: the share with at least one video on that state at 10,000 or more views. Ranked the same way |
| Pull | Channels that cover three or more states, any size: their typical video on this state divided by their typical video on all states. The middle value across channels. This cancels out how big the channel is |

- A state needs at least 8 small channels, and at least 4 channels for Pull.
- The stage 1 score is the average of the three ranks. The best five go on.
- Crowding (how many small channels are mostly about that state) is shown but not scored, because Odds already falls when too many channels share a state.

**Stage 2, the five finalists.** Ten new searches each, newest first. Only channels not read in stage 1 or in any earlier round. Same measures. The winner has the best average rank in stage 2 alone, with at least 8 small channels. If two tie, the higher Odds wins. If a finalist has fewer than 8, it cannot win.

I then read the winner's channels by hand to see what works there and how much is already copied.

## After stage 2: why a third step, written before it was collected

By the rule above, **Missouri** wins (stage 2: Missouri 1.33, Michigan 2.0, Iowa 2.67; Louisiana had too few channels for Pull and Nebraska too few of any kind). But the rule scored videos about a state on any small channel. The plan is a channel about one state only, and on those Missouri does badly: 6 of 18 typically reach 1,000 views, and 0 of 12 new ones are at 80% of the goal numbers. Minnesota looks best there (11 of 14, and 4 of 9 new ones). I saw that after the fact, and the best of 50 small samples always looks good, so it needs a test.

**Step 3, one-state channels only, ten states.** Eight that looked best on one-state channels with at least seven of them (Minnesota, Mississippi, Alabama, Oregon, Arizona, Illinois, Wisconsin, Louisiana), plus Iowa and Missouri from the finalists. Ten more searches each, newest first, to find as many of each state's one-state channels as possible.

- Counted: channels with 40% or more of titles on the state, at least 3 videos that count, that a faceless creator could match. The sorting is done from names, titles and lengths without views and saved first.
- **Main measure:** share whose typical video has 1,000 or more views, all found channels together, ranked by the lower end of the 95% range.
- **Check:** the channels found only in step 3, on their own, must reach at least the average of all ten states on step 3's new channels. A state with fewer than 4 such channels has not been checked and is reported that way.
- **Second measure, for ties within 3 points:** new channels at 800 subscribers and 3,200 estimated hours.

## Result

- **Stage 1 (50 states):** Louisiana, Missouri, Iowa, Michigan and Nebraska came out first. Splitting the channels into two random halves, a state's Odds in one half does not predict its Odds in the other (middle correlation -0.11), so this ranking is mostly luck.
- **Stage 2:** Missouri won by the rule, on 15 small channels.
- **Step 3 (one-state channels, ten states):** Minnesota has the highest lower end, 55 against 44 for Illinois, more than the 3-point tie margin.

| State | Typically at 1,000+ views | New ones at 800 subscribers and 3,200 hours | Middle channel's typical video |
|---|---|---|---|
| **Minnesota** | 10 of 12 (83%) | 3 of 7 | 4,350 |
| Illinois | 11 of 16 (69%) | 3 of 9 | 1,546 |
| Mississippi | 8 of 11 (73%) | 0 of 7 | 1,900 |
| Louisiana | 12 of 19 (63%) | 2 of 14 | 1,900 |
| Iowa | 6 of 9 (67%) | 1 of 6 | 6,400 |
| Wisconsin | 10 of 18 (56%) | 2 of 9 | 1,274 |
| Oregon | 6 of 10 (60%) | 1 of 6 | 4,475 |
| Alabama | 5 of 8 (62%) | 0 of 3 | 1,800 |
| Arizona | 7 of 14 (50%) | 1 of 5 | 992 |
| Missouri | 6 of 14 (43%) | 0 of 9 | 795 |

**The check could not be done.** The 100 new searches turned up only 15 one-state channels I had not seen, none of them in Minnesota. So these are close to all of the active ones, but there is no fresh group to confirm the winner on.

**How solid the lead is:** Minnesota against the other nine together is 10 of 12 against 71 of 119 (Fisher p = 0.13), and 3 of 7 against 10 of 68 on new channels (p = 0.10). Across all states, one-state channels differ only slightly more than chance would give (permutation p about 0.05).

`results.txt` holds everything the scripts print. A first version of step 3 printed no new channels because the script counted the new pages as already read. That is fixed.

## Files

| File | What it is |
|---|---|
| `stage1_*`, `stage2_*`, `stage3_*` | Channel pages and searches: 200, 50 and 100 searches |
| `one_state_blind.csv` | Which one-state channels a faceless creator could match, sorted before views were read |
| `scripts/states.py`, `finalists.py`, `step3.py` | Words and searches, each fixed before its collection |
| `scripts/collect.py` | Collection. Needs the network |
| `scripts/analyze.py`, `analyze_step3.py` | The scoring |
| `scripts/one_state.py`, `topics.py`, `series.py`, `luck.py` | Checks added along the way, descriptive only |
