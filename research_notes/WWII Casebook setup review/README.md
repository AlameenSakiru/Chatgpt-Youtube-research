# Evidence for the WWII Casebook setup review

Raw data and scripts behind `reports/WWII Casebook setup review.md`. Collected on 21 December 2026 from signed-out YouTube pages.

To rebuild every number in the report, with no network access:

    python3 scripts/analyze_review.py

It reads the files below and the first study's files in `../Cross niche new channel study/`.

## Raw files

| File | What it holds |
|---|---|
| `channel_snapshots_day2.jsonl` | The `/videos` page of 218 channels, fetched 20 to 21 hours after the first snapshot: all 179 new history channels from the first study, 14 World War 2 channels added by name, and the 25 new small-business AI channels. Same format as the first study's `channel_snapshots.jsonl`. |
| `search_results_uploaded_today.csv` | Four searches with YouTube's "today" upload filter, newest first. 80 rows. |
| `channel_snapshots_uploaded_today.jsonl` | The `/videos` page of the 48 channels behind the World War 2 videos in those searches. |
| `handle_check.csv` | HTTP status of the proposed handle pages and two control handles. 404 means no channel uses the handle. |

## Files the script writes

| File | What it holds |
|---|---|
| `day2_channels.csv` | One row per channel: subscribers and views on both days, the one-day gain, uploads since the first snapshot. |
| `day2_videos.csv` | One row per video in the second snapshot, matched to the first: views and age label on both days. |
| `uploaded_today_new_channels.csv` | The 30 new channels in today's sample, with the first study's labels applied. |
| `topic_check.csv` | Every collected video that matches one of the planned topics, with views and channel. |

## Scripts

| Script | Purpose | Network |
|---|---|---|
| `scripts/analyze_review.py` | Rebuilds the report's numbers and the four output files. | No |
| `scripts/collect_day2.py` | Fetches the second snapshot. | Yes |
| `scripts/collect_uploaded_today.py` | Runs the four "today" searches and fetches the channels behind them. | Yes |

The two collection scripts reuse `collect_pass1.py` from the first study.

## Notes on method

- Definitions match the first study: a new channel lists fewer than 30 long videos and its oldest upload is at most 59 days old; "passed both" means 1,000+ subscribers, 4,000+ conservatively estimated watch hours and no prior-audience flag.
- Videos are matched between the two days on title and length, then on length alone, because some channels change titles.
- A video counts as uploaded since the first snapshot when it has no match and its age label is in hours or minutes.
- YouTube rounds view counts above 1,000 ("4.5 thousand views"), so one-day gains for large videos are approximate.
- Upload order is the reverse of the page order. Uploads under 4 minutes are ignored in the first-uploads analysis, because some channels opened with short placeholder videos.

## Similar channel names found on 21 December 2026

A YouTube channel search for "WWII Casebook", "WW2 Casebook" and "Casebook history" returned no channel with the proposed name. The closest names were HISTORY CASEBOOK (@HistoryCasebook, 584 subscribers), The History Casebook, The Historical Casebook (4), The Casebook (@TheCasebookDocs, 49), Old Casebook (275), The Silent Casebook (151), The Fireside Casebook (1,800) and Ghost Casebook (46,800). These came from a one-off search and are not saved as a file.
