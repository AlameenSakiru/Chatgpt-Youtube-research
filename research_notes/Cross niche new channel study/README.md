# Evidence for the cross-niche new channel study

Collected by Claude on 2026-12-20 for [reports/Cross niche new channel study.md](../../reports/Cross%20niche%20new%20channel%20study.md). No Nexlev tools were used. Every number in the report can be rebuilt from the two raw files with one script:

```bash
python3 "research_notes/Cross niche new channel study/scripts/reanalyze.py"
```

## Raw data

- `search_results.csv`: 2,631 results from 120 signed-out YouTube searches (hl=en, gl=US). The `filter` column says whether the search used "uploaded this week" (mixed order, includes videos with almost no views) or "top this month by views".
- `channel_snapshots.jsonl`: one line per channel, 1,556 channels. Subscriber count, video count, and up to 30 of the most recent long videos with views, age label and length, exactly as YouTube displayed them.

## Tables built from the raw data

- `niche_summary.csv` and `niche_channels.csv`: the 19 niches. One row per niche, and one row per English channel found by a this-week search (691 channels, a few appear under two niches).
- `history_lanes.csv`: the 16 lanes inside history, with both the this-week sample and who owns the month's top results.
- `history_pooled_summary.csv`: all 21 history searches pooled, split by World War 2 or not, title style, video length and number of uploads.
- `history_new_channels.csv`: the 179 new English history channels behind that table, with the topic and title-style label each one was given. Check these labels by hand if a number looks off.
- `history_new_channel_videos.csv`: every listed video from those 179 channels (2,020 rows), oldest first.

## Scripts

- `scripts/collect_pass1.py`, `collect_pass2.py`, `collect_pass3.py`: the collectors, as run. They cache every page, so a rerun only fetches what is missing. A rerun on another day will return different channels.
- `scripts/reanalyze.py`: rebuilds the headline tables from the raw files. The definitions used (new channel, passed both, English, estimated hours) are written at the top of that file.

## Limits

- Each page was fetched once, signed out, from a cloud datacenter IP. A signed-in or residential viewer can see different results.
- Channels come from YouTube search, so channels YouTube chose not to show are missing. That makes pass rates look better than reality in every niche. Compare niches with each other rather than reading any rate as an absolute.
- "New" means the whole upload history was visible (under 30 long videos) and the oldest upload was at most 59 days old. Channel creation dates were not available, so a channel that deleted old videos would look new.
- Ages are YouTube's relative labels ("3 weeks ago"), stored as the upper bound in days.
- Watch hours are estimated from views and length with a deliberately low assumption. They were not measured.
- Monetization status, thumbnails, audience retention and traffic sources were not visible. Watch pages were not opened.
- Topic and title-style labels come from keyword rules in `reanalyze.py`. A few channels are mislabeled.
