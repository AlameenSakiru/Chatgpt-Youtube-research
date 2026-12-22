# Evidence for the search for a niche that meets the goal

The owner asked for a comparison of niches, and for a different one that meets at least 80% of the goal.

## What "80% of the goal" means here

The goal, as given over this project: 1,000 subscribers and 4,000 watch hours quickly, on a channel that lasts, gets paid, shows no face and posts only long videos for an English-speaking, mostly US audience.

Two readings, both checked:

- **The numbers:** a new channel at 80% of both lines, so 800 subscribers and 3,200 estimated watch hours.
- **The whole goal:** a niche that meets at least four of the five goals below.

## What earlier data showed (5,251 channels from the last round)

- 103 of 929 new channels were at 80% of both lines (11%).
- Length matters as much as topic. Leaving out AI news, new channels whose typical video is under 12 minutes got there 3% of the time (10 of 291). At 20 minutes or more it was 19% (63 of 332).
- Older channels show the same pattern. 28% of those under 12 minutes still get 1,000 or more views a video, against 73% at 20 minutes or more.

This is a pattern, not proof that length causes it.

## Discovery

`scripts/discover.py` searched 40 general words with no topic, for videos of 20 minutes or more, most viewed this week and this month. It read 1,135 channels. This is a list of winners, so it says nothing about odds. It was used only to find candidates I had not thought of. It added two: everyday life in the past, and places and hidden towns.

## Decision rule, written before any of the fresh pages was read

**Candidates:** the two from discovery, and six from the last round that looked best at 80% of the numbers and have not failed a fresh test. World War 2 is out (it failed the last two rounds). AI news is out because the channels that last there have a presenter. Personal finance, retirement and health are out because YouTube refuses payment to AI personas on those subjects.

**Sample:** 20 new searches per candidate, limited to videos of 20 minutes or more. Only channels in English, at least 30% on topic, not fiction, with a typical (median) video of 20 minutes or more, and **not read in any earlier round or in discovery**.

| # | Goal | Test | Mark |
|---|---|---|---|
| 1 | Starts fast | New channels (under 30 long videos, oldest 59 days or less) at 800 subscribers and 3,200 estimated hours, from the "uploaded this week, newest first" searches only, which do not favour winners | 20% or more |
| 2 | Keeps its views | Older channels (4 to 36 months) a faceless creator could match, typical upload of the last 30 days at 1,000 or more views, same searches | 50% or more |
| 3 | Lasts | Matchable channels under three years old behind a video posted 4 to 12 months ago, still uploading and still typically at 1,000 or more views | 40% or more |
| 4 | Gets paid | Older channels with 1,000 or more subscribers that show a Join button | 25% or more |
| 5 | You can make it | Of the older channels that keep their views, the share a faceless creator could match | 50% or more, and at least five channels |

- A niche **meets the goal** if it passes at least four of the five (80%) **and** goal 1 is one of them.
- Each of goals 1 to 4 needs at least 12 channels. With fewer, that goal counts as not shown, which is the same as not met.
- If more than one meets the goal, the one with the most goals wins. A tie goes to the higher sum of the lower 95% ends on goals 1 and 2.
- If none does, I say so and report the closest.
- "Matchable" is sorted by hand from names, titles, lengths and descriptions, without views or subscribers, and committed before the numbers are joined.
- Animals and nature, the last round's pick, is compared using its fresh channels from that round at 20 minutes or more. Those numbers were already known, so it is a benchmark, not a candidate.

## Stopping early, and the top-up

The first pass left most goals short of 12 channels. Goal 1 is required, so I read that one alone, for all eight. Everyday life in the past (0 of 50), survival and disasters (0 of 33), archaeology (0 of 22), medieval and royal history (2 of 32) and trains (1 of 19) stop there. The other three get 36 extra searches each (`TOPUP3` in `scripts/stage3.py`), written before goals 2 to 5 were read for anyone. After that I stop, whatever the numbers say.

YouTube's public feed service was returning errors during this collection, so the exact account dates and upload dates used in the last round are missing for most channels. Ages and views come from the channel page instead.

## Head to head with animals and nature, written before its pages were read

After the top-up, places and hidden towns came out first with four of five goals, missing goal 1. To compare it fairly with the last round's pick, animals and nature gets the same number and kind of searches (36 newest first, 20 by relevance, 20 minutes or more) and the same marks.

## Fairness check, added after the strict results were read

The rule leaves out every channel read in an earlier round. True crime and animals had been searched heavily before, so this removed many of their steadiest channels: 16 of the 46 older police and court channels and 20 of the 70 for animals, against 5 of 55 for places. With them put back, police and court cases does much better. `scripts/include_seen.py` repeats the goals for the four niches still being compared with nobody left out. The 45 added channels were sorted blind and saved first. Both versions are reported. This one was not planned, but it is the fairer estimate of what this week's newest-first searches contain.

## Result

Strict = the rule as written. Fair = the same marks with earlier channels put back in. Printed in full in `results.txt`.

| Niche | Strict | Fair | 1 Starts fast | 2 Keeps its views | 3 Lasts | 4 Join button | 5 Lasting channels that are matchable |
|---|---|---|---|---|---|---|---|
| Places and hidden towns | 4 of 5 | 4 of 5 | 20 of 155 (13%) | 23 of 37 (62%) | 22 of 48 (46%) | 14 of 46 (30%) | 23 of 40 (58%) |
| Police and court cases | 2 of 5 | 4 of 5 | 26 of 108 (24%) | 14 of 26 (54%) | 22 of 32 (69%) | 12 of 37 (32%) | 14 of 30 (47%) |
| Unsolved mysteries and cults | 1 of 5 | 4 of 5 | 7 of 47 (15%) | 12 of 17 (71%) | 9 of 13 (69%) | 10 of 27 (37%) | 12 of 24 (50%) |
| Animals and nature | 2 of 5 | 2 of 5 | 16 of 147 (11%) | 22 of 52 (42%) | 21 of 31 (68%) | 6 of 55 (11%) | 22 of 35 (63%) |

The columns show the fair version. By the strict rule **no niche meets the goal**, because goal 1 is required and only police and court cases passes it, with two goals in all. In the fair version police and court cases is the only one that meets it.

The recommendation is still places and hidden towns, one region first. That is a judgement and not the rule's output. The reasons: it is the only niche at four of five both ways, its one-region lane starts about as fast as police and court cases, and it does not depend on other people's footage.

### The one-region lane

A single state, province or country named in 40% or more of the titles. I saw the pattern in the first 14 searches (7 of 29, against 4 of 46 for the rest) and checked it on the 22 top-up searches, which I had not looked at: 4 of 21, against 2 of 53. With everyone included it is 12 of 51 (24%), against 8 of 104 for the rest. In the second month it is 7 of 19.

There is little evidence yet that this lane lasts: 4 of 6 older channels, 2 of 5 in the follow-up, and no Join button on the 3 checked. The lasting evidence for the niche comes mostly from world-tour channels (15 of 19 older channels, 12 of 21 in the follow-up, 5 of 15 with a Join button).

### Correction to the last round

The last round put animals and nature first. It mixed newest-first searches with relevance searches, and relevance searches favour channels that are already popular. On newest-first searches alone, limited to 20 minutes or more, animals meets two of five goals.

## Files

| File | What it is |
|---|---|
| `discovery_channels.jsonl`, `discovery_searches.csv` | The open search: 1,135 channels |
| `fresh_channels.jsonl`, `fresh_searches.csv` | The test: 324 searches, 3,902 channels |
| `makeable_blind.csv`, `makeable_blind_seen.csv` | Which channels a faceless creator could match, sorted before views were joined |
| `join_button.csv`, `join_button_seen.csv` | Join button checks, strict and fair |
| `results.txt` | Everything the scripts print |
| `scripts/stage3.py` | Searches and niche words |
| `scripts/discover.py`, `collect_fresh.py` | Collection. These need the network |
| `scripts/analyze_fresh.py`, `counts.py` | The strict test |
| `scripts/include_seen.py` | The fair version |
| `scripts/place_lanes.py`, `region_all.py`, `court_lanes.py`, `benchmark.py`, `analyze_discovery.py` | Descriptive checks |
