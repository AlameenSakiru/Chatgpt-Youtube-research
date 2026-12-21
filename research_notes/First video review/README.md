# Evidence for the first video review

Raw data and scripts behind `reports/First video review.md`. Collected on 21 December 2026, around 07:15 UTC, from signed-out YouTube pages.

To rebuild every number in the report, with no network access:

    python3 scripts/analyze_first_video.py

It reads the two raw files below and `day2_videos.csv` in `../WWII Casebook setup review/`.

## Raw files

| File | What it holds |
|---|---|
| `search_results_live.csv` | Seven searches, each run three ways: by relevance with no date filter, this month sorted by views, and this week. 287 rows, 224 different videos. Three of the 21 pages returned nothing; each has one placeholder row. View counts on search pages are exact. |
| `channel_snapshots.jsonl` | The `/videos` page of 37 channels behind the videos the report compares. Same format as the earlier snapshot files. View counts above 1,000 are rounded by YouTube. |

The seven searches were ChatGPT's proposed title, the shared opening of the two competitor titles, and five searches around the subject: "Göring describes Hitler Nuremberg testimony", "what Hitler was like in private", "Hitler behind closed doors", "Göring Nuremberg cross examination Jackson" and "Göring telephone calls Anschluss Nuremberg".

## File the script writes

| File | What it holds |
|---|---|
| `title_families.csv` | One row per video in the four title groups the report compares: titles that ask what Hitler was like, World War 2 titles with "closed doors", Göring-and-Hitler titles from the last month, and Göring titles from the last two months that lead with the trial. |

## Scripts

| Script | Purpose | Network |
|---|---|---|
| `scripts/analyze_first_video.py` | Rebuilds the report's numbers and `title_families.csv`. | No |
| `scripts/collect_first_video.py` | Runs the searches and fetches the channel pages. Reuses `collect_pass1.py` from the first study. | Yes |

## Notes on method

- A title "asks what Hitler was like" when it matches `what (he|hitler) was (really|actually)? like`. That is a narrow rule. It leaves out close relatives such as "They Asked Göring What Hitler Feared Most".
- A word-for-word copy is a title that is identical to another channel's title once case and punctuation are removed. The video with the most views is treated as the original.
- Videos under 3 minutes are left out of every count. Uploads under 4 minutes are skipped when working out a channel's upload order, as in the earlier review.
- When a video appears on both a search page and a channel page, the exact search figure is used.
- Estimated watch hours use the first study's assumption: 20% of the length for videos up to 20 minutes, 10% from 20 to 60 minutes, 5% above that, capped at 15 minutes a view.
- The channels were chosen by hand after reading the search results. The list is in `collect_first_video.py`.

## Not saved as files

Eight web searches on the Nuremberg record, on the Hoffmann photographs and on YouTube's advertising rules. The pages they led to are listed under Sources in the report. I could not open the transcript pages themselves from this environment, so wording from the trial comes from search summaries.
