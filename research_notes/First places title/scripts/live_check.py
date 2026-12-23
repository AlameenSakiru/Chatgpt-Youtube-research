#!/usr/bin/env python3
"""Live check of the confirmed places. Needs www.youtube.com. Results are cached in COHORT_DIR.

    COHORT_DIR=/some/cache python3 live_check.py            # two newest-first searches a place, this month, 20+ minutes
    COHORT_DIR=/some/cache python3 live_check.py title "My exact title" ...   # is the exact title already in use?"""
import csv, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
sys.path[:0] = [os.path.join(NOTES, 'Niche that lasts', 'scripts'), os.path.join(NOTES, 'Cross niche new channel study', 'scripts')]
from analyze_stage import num
import collect_pass1 as cohort
MONTH, ANY = 'CAISBggEEAEYAg==', 'EgIQAQ=='            # this month, 20+ minutes, newest first; videos only, by relevance
PLACES = ['North Korea', 'India', 'Amazon', 'Burundi', 'Tajikistan']
def days(label):
    m = re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year|s|min|h|d|w|mo|y)', (label or '').lower())
    if not m: return None
    n, u = int(m.group(1)), m.group(2); return n * {'second': 0, 's': 0, 'minute': 0, 'min': 0, 'hour': 1 / 24, 'h': 1 / 24, 'day': 1, 'd': 1, 'week': 7, 'w': 7, 'month': 30, 'mo': 30, 'year': 365, 'y': 365}[u]
norm = lambda t: re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()
if sys.argv[1:2] == ['title']:
    out = []
    for t in sys.argv[2:]:
        rows = cohort.search(t, ANY); same = [r for r in rows if norm(r['title']) == norm(t)]; near = [r for r in rows if norm(t)[:28] in norm(r['title'])]
        print(f"\n\"{t}\": {len(rows)} results | same title word for word: {len(same)} | same first words: {len(near)}"); [print('     ', r['views'], '|', r['age'], '|', r['channel'][:22], '|', r['title'][:95]) for r in rows[:6]]
        out += [[t, len(same), i, r['title'], r['channel'], r['views'], r['age'], r['id']] for i, r in enumerate(rows, 1)]
    with open(os.path.join(OUT, 'title_checks.csv'), 'w', newline='') as f: w = csv.writer(f); w.writerow(['my_title', 'same_word_for_word', 'position', 'video_title', 'channel', 'views', 'age_label', 'video_id']); w.writerows(out)
    sys.exit()
jobs = [(p, q.format(p)) for p in PLACES for q in ('how people live in {}', 'living in {}')]
with ThreadPoolExecutor(3) as ex: got = list(ex.map(lambda j: cohort.search(j[1], MONTH), jobs))
with open(os.path.join(OUT, 'live_searches.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['place', 'search_query', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id', 'names_the_place'])
    for (p, q), rows in zip(jobs, got):
        for i, r in enumerate(rows, 1): w.writerow([p, q, i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id'], bool(re.search(p, r['title'], re.I))])
print('place | videos found this month that name it | two or more days old | of those at 1,000+ views | at 10,000+ | middle views | verdict (40% at 1,000+)')
for p in PLACES:
    seen = {}
    for (pp, q), rows in zip(jobs, got):
        if pp == p:
            for r in rows:
                if re.search(p, r['title'], re.I): seen[r['id']] = r
    old = [r for r in seen.values() if (days(r['age']) or 0) >= 2]; v = sorted(num(r['views']) for r in old); k = sum(x >= 1000 for x in v)
    print(f"{p:12} | {len(seen):>3} | {len(old):>3} | {k:>3} ({k / max(len(old), 1):.0%}) | {sum(x >= 10000 for x in v):>3} | {v[len(v) // 2] if v else 0:>8,} | {'PASS' if old and k / len(old) >= .4 else 'FAIL'}")
if 'list' in sys.argv:
    for p in PLACES[:3]:
        print(f'\n## {p}: videos this month naming it, newest first')
        rows = {r['id']: r for (pp, q), rs in zip(jobs, got) if pp == p for r in rs if re.search(p, r['title'], re.I)}
        for r in sorted(rows.values(), key=lambda r: days(r['age']) or 0)[:22]: print(f"   {r['views']:>16} | {r['age']:>12} | {r['length']:>8} | {r['channel'][:22]:22} | {r['title'][:100]}")
