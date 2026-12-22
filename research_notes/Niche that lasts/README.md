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

