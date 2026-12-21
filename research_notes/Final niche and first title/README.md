# Evidence for the final niche decision and first title

## Decision rule, written before any of this data was collected (committed 21 December 2026, 23:41 UTC; the first page was fetched at 23:42)

The question is whether to commit to World War 2 testimony as the channel. Six tests, each with its pass mark fixed in advance.

| # | Test | Pass mark |
|---|---|---|
| 1 | Against other niches: share of new channels that passed both lines, sampled the same way, best format against best format | No other niche or format with 10 or more new channels beats testimony by a clear margin |
| 2 | First uploads: new testimony channels with a 10,000-view video among their first three uploads | 25% or more |
| 3 | Durability: testimony channels older than two months, median views of their uploads from the last 30 days | 1,000 or more on at least half of the channels |
| 4 | Not fading: videos one to three days old on tracked testimony channels that have 1,000 views | 25% or more |
| 5 | Payment: small channels with this kind of title that YouTube has accepted into its Partner Program | At least three |
| 6 | Enforcement: tracked World War 2 channels removed by YouTube | One at most |

- **Go** if tests 1, 2 and 3 pass and at least two of 4, 5 and 6 pass.
- **No-go** if test 1 or test 3 fails.
- **Go with a changed plan** in any other case.

### Definitions fixed before any other-niche channel page was read (committed 21 December 2026, just after the searches began)

- **Clear margin (test 1):** a pass rate at least 10 percentage points above the pooled testimony rate, on 10 or more new English channels. If the 95% ranges overlap, the report says so.
- **Format (test 1):** a channel counts as using a format when 30% or more of its listed titles match it. The formats are the same for every niche and are listed in `scripts/analyze_final.py`: testimony, why or real reason, how, numbered list, then and now or what happened to, secret or truth, full documentary, comparison, speaking to "you". Channels are also split by typical length: under 8 minutes, 8 to 20, 20 to 60, over 60.
- **Sampling (tests 1 and 2):** only channels found by "uploaded this week" or "uploaded today" searches count. Channels found in "top of the month" or "top of the year" results are already winners and would flatter the numbers.
- **Older than two months (test 3):** the account was created more than 61 days before the reading, or the oldest listed upload is two months old or more. Channels found in top results and channels found in "this week" results are shown apart.
- **Title rule:** `scripts/title_rule.py` was fixed in commit `49fde89`. It is tested only on channels that were not in any earlier file.
