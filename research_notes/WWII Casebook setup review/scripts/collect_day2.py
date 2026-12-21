#!/usr/bin/env python3
"""Second snapshot: fetch the /videos page again for every new history channel in the first study (World War 2 testimony
channels first), 14 World War 2 channels added by name, and the 25 new 'AI tools for business' channels.
Needs network access to www.youtube.com. Output goes to COHORT_DIR (default: ./cohort_day2), one JSON per channel."""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); STUDY = os.path.join(HERE, '..', '..', 'Cross niche new channel study')
sys.path.insert(0, os.path.join(STUDY, 'scripts'))
os.environ.setdefault('COHORT_DIR', os.path.join(HERE, 'cohort_day2'))
import collect_pass1 as cohort
os.makedirs(cohort.BASE + '/chan', exist_ok=True)
EXTRA = {'Axis Testimony', 'Hindsight Command', 'The WWII History Room', 'The Other Side of WW2', 'Devil Dog Files', 'Legacy of Steel', 'Iron Hull Crews',
         'Long After The Guns', 'The Real War Reels', 'Deep War History', 'The Real Archive', 'Wild_History', 'Behind the Rifle', 'Camp USA Files'}
rows = list(csv.DictReader(open(os.path.join(STUDY, 'history_new_channels.csv'))))
rows.sort(key=lambda r: (r['topic_group'] != 'World War 2 era', not r['title_style'].startswith('Testimony')))
ids = [r['channel_url'].rsplit('/', 1)[1] for r in rows]
for line in open(os.path.join(STUDY, 'channel_snapshots.jsonl')):
    d = json.loads(line)
    if d['channel'].strip() in EXTRA and d['channel_id'] not in ids: ids.append(d['channel_id'])
for r in csv.DictReader(open(os.path.join(STUDY, 'niche_channels.csv'))):
    cid = r['channel_url'].rsplit('/', 1)[1]
    if r['niche'] == 'AI tools for business' and r['new_channel'] == 'True' and cid not in ids: ids.append(cid)
print('[plan]', len(ids), flush=True)
for i, cid in enumerate(ids, 1):
    d = cohort.channel(cid)
    if not d: print('FAIL', cid, flush=True)
    elif i % 20 == 0: print(f"[chan {i}/{len(ids)}] {d['channel']} subs={d['subs']}", flush=True)
print('[done]')
