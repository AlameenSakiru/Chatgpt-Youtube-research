# Evidence for the niche reconfirmation

Raw data and scripts behind `reports/Niche reconfirmation.md`. Collected on 21 December 2026 between 10:12 and 10:49 UTC from signed-out YouTube pages.

To rebuild every number in the report, with no network access:

    python3 scripts/analyze_recheck.py

It reads the files below, plus the first study's files in `../Cross niche new channel study/` and this morning's files in `../WWII Casebook setup review/`.

## Raw files

| File | What it holds |
|---|---|
| `channel_snapshots_recheck.jsonl` | The `/videos` page of 630 channels. `fetched_because` says why each was read: it was a new channel in the first study, it was in this morning's uploaded-today sample, it was in the first-video review, or it appeared in the ten new searches. `notice` holds any message YouTube shows in place of the channel. |
| `search_results_recheck.csv` | Ten World War 2 searches that no earlier sample used, each run two ways: uploaded this week with newest first, and this month sorted by views. 364 rows. Two of the month searches returned 1 and 3 results. |
| `channel_snapshots_runner_ups.jsonl` | The `/videos` page of the 207 channels found by the runner-up searches. |
| `search_results_runner_ups.csv` | Three new "this week" searches for each of four runner-up niches: AI news and model tests, true crime, psychology explainers, old Hollywood and celebrity. 240 rows. |
| `membership_button.csv` | Whether the home page of each World War 2 channel with 500 or more subscribers shows a Join button, plus one control channel that is known to offer memberships. 85 rows. |

## Files the script writes

| File | What it holds |
|---|---|
| `recheck_channels.csv` | One row for each of the 376 new channels from the first study that still list videos: subscribers at each reading, views gained, and the gain scaled to 24 hours. |
| `recheck_niches.csv` | The one-day growth table by niche and by history group. |
| `third_sample_channels.csv` | The 79 new channels behind World War 2 videos in the ten "this week" searches, with labels and whether an earlier sample had counted them. |

## Scripts

| Script | Purpose | Network |
|---|---|---|
| `scripts/analyze_recheck.py` | Rebuilds the report's numbers and the three output files. | No |
| `scripts/collect_recheck.py` | Runs the ten searches and fetches the 630 channel pages. | Yes |
| `scripts/collect_runner_ups.py` | Runs the twelve runner-up searches and fetches their channels. | Yes |
| `scripts/check_membership_button.py` | Fetches channel home pages and looks for the Join button. | Yes |

The collection scripts reuse `collect_pass1.py` from the first study. They keep fetched pages in `scripts/cohort_recheck/`, which is not committed.

## Notes on method

- Definitions match the first study. A new channel lists fewer than 30 long videos and its oldest upload is at most 59 days old. "Passed both" means 1,000+ subscribers, 4,000+ conservatively estimated watch hours and no prior-audience flag. A World War 2 channel has half or more of its titles matching the war word list. Testimony titles means 30% or more match the testimony pattern.
- A channel's group is fixed at its first reading.
- One-day growth is the change in views of each video matched between the two readings, plus the views of videos uploaded in between. Videos are matched on title and length, then on length alone.
- The list of fastest-growing channels leaves out channels flagged as bringing an audience with them: subscribers above 5% of the views listed.
- **Counting rule when samples are pooled.** A channel is left out of a later sample only if an earlier sample had already counted it. The setup review used a wider rule: it left out any channel that appeared anywhere in the first study's pages. The script prints this morning's figures under both rules, and they are the same: 1 of 4 and 2 of 19. Under the wider rule the third sample would lose three World War 2 channels, two of them passes, and the pooled figures would be 7 of 22 and 14 of 96.
- The ten searches are read two ways. As a repeat of the first study, every new channel they found counts. For the pooled figure, only channels that no earlier sample had counted are added.
- The runner-up comparison applies no topic filter to any niche, World War 2 included. It counts new channels whose recent titles are in English, by the first study's rule.
- A Join button appears only on channels that YouTube has accepted into its Partner Program and that have turned memberships on. A missing button shows nothing.

## Not saved as files

- Seven web searches on YouTube's policies, on enforcement news and on the membership rules. The pages they led to are listed under Sources in the report.
- The channel pages themselves. The collection scripts fetch them again when run.
