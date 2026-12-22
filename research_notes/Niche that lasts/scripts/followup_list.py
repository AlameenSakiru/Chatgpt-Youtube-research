#!/usr/bin/env python3
"""List every channel behind the follow-up test, for a check by hand. Usage: followup_list.py "Niche" ... """
import csv, json, os, re, sys
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from analyze_stage import read, med, NOTES, DATA
earlier = set(read('1'))
for root, _, fs in os.walk(NOTES):
    if os.path.abspath(root) == DATA: continue
    for f in fs:
        if f.startswith('channel_snapshots') and f.endswith('.jsonl'): earlier |= {json.loads(l)['channel_id'] for l in open(os.path.join(root, f))}
C = {c: v for c, v in read('2').items() if c not in earlier}; old = {}
for r in csv.DictReader(open(os.path.join(DATA, 'stage2_searches.csv'))):
    m = re.search(r'(\d+)\s*mo', r['age_label'])
    if r['filter'].startswith('uploaded this year') and m and 4 <= int(m.group(1)) <= 12: old.setdefault(r['niche'], set()).add(r['channel_id'])
for n in sys.argv[1:]:
    y = [C[c] for c in old.get(n, ()) if c in C and C[c]['english'] and not C[c]['fiction'] and n in C[c]['niches'] and C[c]['start'] <= 1095]
    print(f'\n## {n}: {len(y)}')
    for v in sorted(y, key=lambda v: -(med(v['recent']) if v['recent'] else -1)):
        t = [r['title'] for r in v['rows']]; s = 'stopped' if not v['recent'] else f"{med(v['recent']):,}"
        print(f"{s:>9} | {len(v['recent']):>2} | {v['subs']:>9,.0f} | last upload {v['rows'][0]['age']:>12} | {v['name'][:28]} | {t[0][:58]} / {t[len(t) // 2][:58]}")
if not sys.argv[1:]:
    print('Follow-up split by size today. "Took off" means 5,000 or more subscribers. Drawn after the results were in, so descriptive only.')
    print('niche | all | took off: still at 1,000+ | took off, stopped | smaller: still at 1,000+ | smaller, stopped')
    for n in sorted(old):
        y = [C[c] for c in old[n] if c in C and C[c]['english'] and not C[c]['fiction'] and n in C[c]['niches'] and C[c]['start'] <= 1095]
        ok = lambda v: bool(v['recent']) and med(v['recent']) >= 1000
        b = [v for v in y if v['subs'] >= 5000]; s = [v for v in y if v['subs'] < 5000]
        print(f"{n:36} | {sum(map(ok, y)):>2} of {len(y):>2} | {sum(map(ok, b)):>2} of {len(b):>2} | {sum(not v['recent'] for v in b):>2} | {sum(map(ok, s))} of {len(s):>2} | {sum(not v['recent'] for v in s)}")
