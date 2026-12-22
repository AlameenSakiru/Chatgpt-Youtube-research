#!/usr/bin/env python3
"""Collect one stage. COHORT_DIR=/some/cache python3 collect.py 1|2|3 [helper]
Needs www.youtube.com. Pages are cached. Writes stageN_channels.jsonl and stageN_searches.csv. 'helper' only fills the cache from the other end."""
import csv, json, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT); sys.path[:0] = [HERE, os.path.join(NOTES, 'Cross niche new channel study', 'scripts')]
import collect_pass1 as cohort, states
stage, helper = sys.argv[1], sys.argv[2:] == ['helper']
if stage == '3': from step3 import SEARCHES
elif stage == '2': from finalists import SEARCHES
else: SEARCHES = states.SEARCHES
LABEL = {states.MONTH: 'this month, 20+ minutes, newest first', states.YEAR: 'this year, 20+ minutes, by relevance', states.WEEK: 'this week, 20+ minutes, newest first'}
jobs = [(s, q, sp) for s, l in SEARCHES.items() for q, sp in l]
with ThreadPoolExecutor(5) as ex: found = list(ex.map(lambda j: cohort.search(j[1], j[2]), jobs))
ids = {}
for (s, q, sp), rows in zip(jobs, found):
    for r in rows:
        if r['channel_id']: ids.setdefault(r['channel_id'], 0)
print('[plan]', len(jobs), 'searches |', len(ids), 'channels |', sum(not r for r in found), 'empty searches', flush=True)
order = list(ids)[::-1] if helper else list(ids)
with ThreadPoolExecutor(3 if helper else 5) as ex, open(os.devnull if helper else os.path.join(OUT, f'stage{stage}_channels.jsonl'), 'w') as f:
    for n, (c, d) in enumerate(ex.map(lambda c: (c, cohort.channel(c)), order), 1):
        f.write(json.dumps({'channel_id': c, 'loaded': bool(d), 'channel': d and d['channel'], 'subscribers': d and d['subs'], 'videos': d and d['videos'], 'fetched_utc': d and d['fetched'],
                            'uploads': [{'views': r[0], 'age': r[1], 'length': r[2], 'title': r[3]} for r in d['rows']] if d else []}, ensure_ascii=False) + '\n')
        if n % 200 == 0: print(f'[chan {n}/{len(order)}]', flush=True)
if not helper:
    with open(os.path.join(OUT, f'stage{stage}_searches.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['state', 'filter', 'search_query', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id'])
        for (s, q, sp), rows in zip(jobs, found):
            for i, r in enumerate(rows, 1): w.writerow([s, LABEL[sp], q, i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id']])
print('[done]', len(order), flush=True)
