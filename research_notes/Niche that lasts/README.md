# Evidence for the search for a niche that lasts

## Decision rule, written before any of this data was collected

The last round failed World War 2 testimony because its older channels lose their views. This round starts from that question: in which niches do channels still get views months after they began?

**Stage 1, the screen.** About forty niches, three to five "uploaded this week" searches each. The niches are ranked by the lower end of the 95% range of test 1. The five best with at least eight older channels go on, unless a look at their lasting channels shows that a faceless channel could not make the videos. World War 2 goes on as a control. Stage 1 numbers do not count towards the decision, because the finalists are chosen on them.

**Stage 2, the confirmation.** New searches, and only channels that were not read in stage 1 or in any earlier round.

| # | Test | Pass mark |
|---|---|---|
| 1 | Lasting: older channels whose typical (median) long upload from the last 30 days has 1,000 or more views | 50% or more, on at least 15 channels |
| 2 | Follow-up: channels behind a video posted 4 to 12 months ago that still upload and still typically get 1,000 or more views. Channels that stopped count as failures | 40% or more, on at least 15 channels |
| 3 | Payment: older channels with 1,000 or more subscribers that show a Join button | 25% or more, and at least five channels |
| 4 | Makeable: lasting channels a faceless creator could match without owning footage, a face, or special access, read by hand | At least five |
| 5 | Start: new channels past 1,000 subscribers and 4,000 estimated hours, stages 1 and 2 together | At least 6%, the average of the sixteen niches in the last round |

- **Go** if tests 1, 2, 3 and 4 pass. If test 5 fails, the answer is "go, but expect a slow start".
- **No-go** for a niche that fails test 1 or test 2.
- **Unproven** in any other case, including too few channels.
- If more than one niche passes, the one with the higher lower end on test 1 wins.

### Definitions

- **Older channel:** began uploading about 4 to 36 months ago, any size. The start is the oldest listed long upload if fewer than 30 are listed. Otherwise it is estimated as the time span of the 30 listed uploads times total videos divided by 30, and never earlier than the account's creation date.
- **New channel:** fewer than 30 long videos listed, the oldest 59 days old or less.
- **In the niche:** at least 30% of listed titles match the niche's words in `scripts/niches.py`. This keeps out channels that a search returned by accident.
- **Left out everywhere:** channels not in English, and channels where 30% or more of titles are fictional drama (billionaire romance, "full movie" and similar).
- **Long upload:** four minutes or more. A video counts once it is two days old. At least three are needed in the last 30 days.
- **Join button:** shows YouTube has accepted the channel for payment. A missing button shows nothing.
- Views and dates come from the channel page or the channel's public feed, whichever covers more of the last 30 days.

## Added after stage 1, before any stage 2 page was read

**The finalists.** By the lower end of the 95% range, among niches with at least eight older channels: AI news and model tests, space and science, animals and nature, medieval and royal history, archaeology and lost civilisations, and true crime. The last two tie for fifth place, so both go on. Health and the body ranked third and is left out: five of its six lasting channels are doctors on camera. Geopolitics had only seven older channels after the top-up, and most are Indian news channels or television pundits.

**The top-up.** After the first pass, every niche with fewer than eight older channels got the same two extra searches (`scripts/topup.py`).

**Test 1b, a stricter reading of test 1.** Stage 1 showed that some lasting channels belong to television networks, companies, or presenters and experts on camera. A new faceless channel cannot copy those. So a finalist must also reach 50% on test 1 counting only channels a faceless creator could match, with at least 10 of them. I sort the channels by name, titles, length and description, **without seeing views or subscribers**, and save the sorting before the numbers are joined.

## Stage 2 top-up, written before its pages were read

The first stage 2 pass left most niches short of 15 channels on the follow-up test. Space and science had already failed test 1 on 28 fresh channels (39%), so it stops there. Every other finalist and the control get the same 13 extra searches (`TOPUP2` in `scripts/stage2.py`). After that I stop, whatever the numbers say.


## Result

Printed in full in `results.txt`. All numbers are stage 2, except test 5, which uses both stages as the rule says.

| Niche | 1 Lasting | 1b Lasting, channels a faceless creator could match | 2 Follow-up | 3 Join button | 5 Start | Verdict by the rule |
|---|---|---|---|---|---|---|
| **Animals and nature** | 32 of 55 (58%) | 21 of 37 (57%) | 19 of 46 (41%) | 14 of 43 (33%) | 10 of 111 (9%) | **Go** |
| Medieval and royal history | 14 of 22 (64%) | 10 of 18 (56%) | 10 of 25 (40%) | 7 of 16 (44%) | 6 of 37 (16%) | Go, second |
| AI news and model tests | 48 of 56 (86%) | 24 of 31 (77%) | 7 of 11 (64%) | 19 of 50 (38%) | 6 of 38 (16%) | Unproven: 11 channels on test 2, 15 needed |
| Archaeology and lost civilisations | 19 of 25 (76%) | 16 of 19 (84%) | 10 of 20 (50%) | 5 of 22 (23%) | 4 of 34 (12%) | Unproven: fails test 3 by one channel |
| True crime | 40 of 54 (74%) | 21 of 29 (72%) | 23 of 33 (70%) | 9 of 48 (19%) | 5 of 59 (8%) | Unproven: fails test 3 |
| Space and science | 11 of 28 (39%) | 10 of 25 (40%) | 7 of 12 | 3 of 18 (17%) | 4 of 64 (6%) | No-go: fails test 1 |
| World War 2 (control) | 14 of 22 (64%) | 12 of 19 (63%) | 13 of 45 (29%) | 3 of 19 (16%) | 12 of 66 (18%) | No-go: fails test 2 |

Test 4 passes for every niche on the sorting: each has at least five lasting channels marked matchable. The sorting used names, titles, lengths and descriptions. No video was watched.

Two niches pass. Animals and nature wins on the rule's tie-break, the lower end of test 1: 45% against 43%.

### How close it was

- Animals and nature passes test 2 by one channel. Without the television, company and children's channels in that list, it is 15 of 38 (39%), one channel short.
- Medieval and royal history sits exactly on the 40% mark.
- One "new" animal channel past both lines, Mr Motive, is a crime channel that matched on the word "predator". Without it, test 5 is 9 of 110 (8%).
- All seven AI channels that pass test 2 are presenters, interview shows or people building things on camera. No faceless one passes it.

### Looked at after the results, so descriptive only

- **Once a channel takes off, does it last?** Follow-up channels with 5,000 or more subscribers today that still upload and typically get 1,000 or more views: animals 19 of 25 (2 stopped), archaeology 10 of 13, true crime 20 of 27, medieval and royal 9 of 15 (6 stopped), World War 2 12 of 29 (13 stopped). Fisher's exact test, animals against World War 2: p = 0.014, not corrected for having looked at seven niches.
- **Lanes inside animals.** Of the new channels, 2 of 47 that are mostly about extinct animals pass both lines, against 8 of 64 for the rest (7 of 63 without Mr Motive).
- **Small channels.** Matchable animal channels with under 10,000 subscribers: 4 of 19 typically reach 1,000 views. Archaeology: 5 of 8.

## Files

| File | What it is |
|---|---|
| `stage1_channels.jsonl`, `stage1_searches.csv` | The screen: 3,006 channels |
| `stage2_channels.jsonl`, `stage2_searches.csv` | The confirmation: 2,520 channels, of which 458 had been read before and are left out |
| `makeable_blind.csv` | Which older channels a faceless creator could match, sorted before views were joined |
| `join_button.csv` | Join button check on 328 older channels |
| `results.txt` | Everything the scripts print |
| `scripts/niches.py`, `topup.py`, `stage2.py` | Search words, fixed before each collection |
| `scripts/collect_stage.py`, `check_join.py` | Collection. These need the network |
| `scripts/analyze_stage.py` | The tests |
| `scripts/list_blind.py` | The list used for the blind sorting |
| `scripts/followup_list.py`, `practical.py`, `lanes.py`, `breakouts.py` | The descriptive checks |
