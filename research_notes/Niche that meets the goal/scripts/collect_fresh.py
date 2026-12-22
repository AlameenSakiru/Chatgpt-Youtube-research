#!/usr/bin/env python3
"""Collect the fresh test: stage3.SEARCHES, each channel's page and, for channels in a candidate niche, the public feed.

    COHORT_DIR=/some/cache python3 collect_fresh.py            # writes fresh_channels.jsonl and fresh_searches.csv
    COHORT_DIR=/some/cache python3 collect_fresh.py reverse    # optional helper: fills the cache from the other end, writes nothing
    COHORT_DIR=/some/cache python3 collect_fresh.py nofeed     # pages only, for when YouTube's feed service is down; run again without it later"""
import csv, html, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT); BASE = os.environ['COHORT_DIR']; os.makedirs(BASE + '/feed', exist_ok=True)
sys.path[:0] = [HERE, os.path.join(NOTES, 'Niche that lasts', 'scripts'), os.path.join(NOTES, 'Cross niche new channel study', 'scripts')]
import collect_pass1 as cohort
from stage3 import SEARCHES, WORDS, WEEK, YEAR
LABEL = {WEEK: 'this week, 20+ minutes, newest first', YEAR: 'this year, 20+ minutes, by relevance'}; helper = sys.argv[1:] == ['reverse']; nofeed = 'nofeed' in sys.argv[1:] or helper
jobs = [(n, q, sp) for n, s in SEARCHES.items() for k, sp in (('week', WEEK), ('year', YEAR)) for q in s[k]]
with ThreadPoolExecutor(4) as ex: found = list(ex.map(lambda j: cohort.search(j[1], j[2]), jobs))
members = {}
for (n, q, sp), rows in zip(jobs, found):
    for r in rows:
        if r['channel_id']: members.setdefault(r['channel_id'], set()).add(n)
print('[plan]', len(jobs), 'searches |', len(members), 'channels', flush=True)
def feed(c):
    if nofeed and not os.path.exists(f'{BASE}/feed/{c}.xml'): return None
    p = f'{BASE}/feed/{c}.xml'
    for attempt in range(1 if nofeed else 3):
        if nofeed or os.path.exists(p) and b'<feed' in open(p, 'rb').read(600): break
        subprocess.run(['curl', '-sS', '-m', '30', '-o', p, f'https://www.youtube.com/feeds/videos.xml?channel_id={c}']); time.sleep(0.9 + 4 * attempt)
    x = open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''
    if '<feed' not in x: return None
    m = re.search(r'<published>([^<]+)', x); vids = []
    for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
        g = lambda rx: (re.search(rx, e, re.S) or [None, ''])[1]
        vids.append({'video_id': g(r'<yt:videoId>([^<]+)'), 'published': g(r'<published>([^<]+)'), 'views': int(g(r'views="(\d+)"') or 0), 'title': html.unescape(g(r'<title>([^<]*)')), 'short': '/shorts/' in e,
                     'description_start': html.unescape(g(r'<media:description>(.*?)</media:description>'))[:300]})
    return {'created': m.group(1) if m else '', 'fetched_utc': time.strftime('%Y-%m-%d %H:%M', time.gmtime(os.path.getmtime(p))), 'uploads': vids}
def one(c):
    d = cohort.channel(c); t = [r[3] for r in d['rows']] if d else []
    return c, d, feed(c) if t and any(sum(bool(WORDS[n].search(x)) for x in t) / len(t) >= 0.3 for n in members[c]) else None
ids = list(members)[::-1] if helper else list(members)
with ThreadPoolExecutor(2 if helper else 5) as ex, open(os.devnull if helper else os.path.join(OUT, 'fresh_channels.jsonl'), 'w') as f:
    for n, (c, d, fd) in enumerate(ex.map(one, ids), 1):
        f.write(json.dumps({'channel_id': c, 'niches': sorted(members[c]), 'loaded': bool(d), 'channel': d and d['channel'], 'subscribers': d and d['subs'], 'videos': d and d['videos'], 'fetched_utc': d and d['fetched'],
                            'uploads': [{'views': r[0], 'age': r[1], 'length': r[2], 'title': r[3]} for r in d['rows']] if d else [], 'feed': fd}, ensure_ascii=False) + '\n')
        if n % 100 == 0: print(f'[chan {n}/{len(ids)}]', flush=True)
if not helper:
    with open(os.path.join(OUT, 'fresh_searches.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['niche', 'filter', 'search_query', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id'])
        for (nn, q, sp), rows in zip(jobs, found):
            for i, r in enumerate(rows, 1): w.writerow([nn, LABEL[sp], q, i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id']])
print('[done]', len(ids), flush=True)
