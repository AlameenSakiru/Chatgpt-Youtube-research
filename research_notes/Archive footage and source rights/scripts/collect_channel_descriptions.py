#!/usr/bin/env python3
"""Fetch the channel description of every World War 2 channel in the second snapshot and in the uploaded-today sample.
Needs network access to www.youtube.com. Writes one JSON per channel to ./about/ (channel_id, channel, description, fetched)."""
import csv, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); NOTES = os.path.join(HERE, '..', '..')
sys.path.insert(0, os.path.join(NOTES, 'Cross niche new channel study', 'scripts'))
import collect_pass1 as cohort
REVIEW = os.path.join(NOTES, 'WWII Casebook setup review'); OUT = os.path.join(HERE, 'about'); os.makedirs(OUT, exist_ok=True)
ids = {}
for r in csv.DictReader(open(os.path.join(REVIEW, 'day2_channels.csv'))):
    if r['group'].startswith('WW2'): ids[r['channel_id']] = r['channel']
for line in open(os.path.join(REVIEW, 'channel_snapshots_uploaded_today.jsonl')):
    d = json.loads(line); ids.setdefault(d['channel_id'], d['channel'])
print('[plan]', len(ids), flush=True)
for cid, name in ids.items():
    path = os.path.join(OUT, cid + '.json')
    if os.path.exists(path): continue
    data = cohort.get(f'https://www.youtube.com/channel/{cid}/about?hl=en&gl=US')
    if not data: print('FAIL', cid, name, flush=True); time.sleep(10); continue
    m = data.get('metadata', {}).get('channelMetadataRenderer', {}) or {}
    json.dump(dict(channel_id=cid, channel=m.get('title') or name, description=m.get('description', ''), fetched=time.strftime('%Y-%m-%d %H:%M')), open(path, 'w'))
    time.sleep(1.5)
print('[done]')
