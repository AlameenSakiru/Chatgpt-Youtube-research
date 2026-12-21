# Evidence for the archive footage report

Files behind `reports/Archive footage and source rights.md`, collected on 21 December 2026.

| File | What it holds |
|---|---|
| `channel_descriptions.csv` | The channel description of 101 World War 2 channels: the 57 from the second snapshot and the 48 behind today's uploads, less overlaps and one failed fetch. Columns: channel, subscribers, sample, description, fetch time, link. |
| `footage_log_template.csv` | A blank log for the channel: one row per clip, photograph or quotation, with the archive record and the restriction text. The three rows in it are placeholders. |
| `scripts/summarize_descriptions.py` | Rebuilds the counts in the report from `channel_descriptions.csv`. No network access needed. |
| `scripts/collect_channel_descriptions.py` | Fetches the descriptions from YouTube. Needs network access. |

The counts use keyword matching, so they show what channels say about themselves, not what their videos contain.

The rights findings in the report come from web searches. The archives' own sites could not be opened from this environment, so each finding rests on a search summary of the page linked in the report's source list.
