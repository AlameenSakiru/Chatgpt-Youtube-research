#!/usr/bin/env python3
"""Collect one stage: the searches, each channel's page (30 latest long videos) and, for channels that belong to a niche, the
public feed (account creation date, exact dates and views of the 15 latest uploads).

    COHORT_DIR=/some/cache python3 collect_stage.py 1     # screen: niches.NEW, plus last round's pages for niches.OLD
    COHORT_DIR=/some/cache python3 collect_stage.py 2     # confirmation: stage2.SEARCHES

Needs www.youtube.com. Pages are cached, so a second run only fetches what is missing. Four requests at a time, with pauses.
Writes stageN_channels.jsonl and stageN_searches.csv."""
import csv, html, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
os.environ.setdefault('COHORT_DIR', os.path.join(HERE, 'cohort_lasting')); BASE = os.environ['COHORT_DIR']; os.makedirs(BASE + '/feed', exist_ok=True)
sys.path[:0] = [HERE, os.path.join(NOTES, 'Cross niche new channel study', 'scripts')]
import collect_pass1 as cohort
from niches import NEW, OLD, FICTION
WEEK, YEAR = 'CAISBAgDEAE=', 'EgQIBRAB'   # uploaded this week, newest first; uploaded this year, by relevance
LABEL = {WEEK: 'uploaded this week', YEAR: 'uploaded this year, by relevance'}
stage = sys.argv[1]
if stage == '1':
    from topup import TOPUP
    PLAN = {n: [(q, WEEK) for q in qs] for n, (qs, rx) in NEW.items()}
    for n, qs in TOPUP.items(): PLAN.setdefault(n, []).extend((q, WEEK) for q in qs)
else:
    from stage2 import SEARCHES
    PLAN = {n: [(q, WEEK) for q in s['week']] + [(q, YEAR) for q in s['year']] for n, s in SEARCHES.items()}
WORDS = {**{n: rx for n, (qs, rx) in NEW.items()}, **OLD}
members = {}; jobs = [(n, q, sp) for n, l in PLAN.items() for q, sp in l]
with ThreadPoolExecutor(3) as ex: found = list(ex.map(lambda j: cohort.search(j[1], j[2]), jobs))
for (n, q, sp), rows in zip(jobs, found):
    print(f'[search] {n} | {LABEL[sp]} | {q} -> {len(rows)}', flush=True)
    for r in rows:
        if r['channel_id']: members.setdefault(r['channel_id'], set()).add(n)
old_pages = {}
if stage == '1':
    LAST = os.path.join(NOTES, 'Final niche and first title', 'channel_snapshots_final.jsonl')
    for line in open(LAST):
        d = json.loads(line); ns = {w[7:] for w in d['fetched_because'] if w.startswith('niche: ')} & set(OLD)
        if d['loaded'] and ns:
            members.setdefault(d['channel_id'], set()).update(ns)
            old_pages[d['channel_id']] = {'id': d['channel_id'], 'channel': d['channel'], 'subs': d['subscribers'], 'videos': d['videos'], 'fetched': d['fetched_utc'], 'rows': [[u['views'], u['age'], u['length'], u['title']] for u in d['uploads']]}
print('[plan]', len(jobs), 'searches |', len(members), 'channels |', len(old_pages), 'pages from the last round', flush=True)
def fits(d, ns):
    t = [r[3] for r in d['rows']]
    return bool(t) and sum(bool(FICTION.search(x)) for x in t) / len(t) < 0.3 and any(sum(bool(WORDS[n].search(x)) for x in t) / len(t) >= 0.3 for n in ns)
def feed(c):
    p = f'{BASE}/feed/{c}.xml'
    for attempt in range(3):
        if os.path.exists(p) and b'<feed' in open(p, 'rb').read(600): break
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
    d = old_pages.get(c) or cohort.channel(c)
    if not d: return c, None, None
    return c, d, feed(c) if fits(d, members[c]) else None
n = 0
with ThreadPoolExecutor(4) as ex, open(os.path.join(OUT, f'stage{stage}_channels.jsonl'), 'w') as f:
    for c, d, fd in ex.map(one, sorted(members, key=lambda c: c in old_pages)):
        n += 1
        f.write(json.dumps({'channel_id': c, 'niches': sorted(members[c]), 'loaded': bool(d), 'channel': d and d['channel'], 'subscribers': d and d['subs'], 'videos': d and d['videos'], 'fetched_utc': d and d['fetched'],
                            'uploads': [{'views': r[0], 'age': r[1], 'length': r[2], 'title': r[3]} for r in d['rows']] if d else [], 'feed': fd}, ensure_ascii=False) + '\n')
        if n % 50 == 0: print(f'[chan {n}/{len(members)}]', flush=True); f.flush()
with open(os.path.join(OUT, f'stage{stage}_searches.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['niche', 'filter', 'search_query', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id'])
    for (nn, q, sp), rows in zip(jobs, found):
        for i, r in enumerate(rows, 1): w.writerow([nn, LABEL[sp], q, i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id']])
print('[done]', n, 'channels', flush=True)
