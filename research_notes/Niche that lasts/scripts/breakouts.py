#!/usr/bin/env python3
"""Animal videos that broke out on small channels: 20,000+ views, at least five times the channel's own middle video, under 50,000 subscribers."""
import os, re, sys
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from analyze_stage import read, med
C = {**read('2'), **read('1')}; out = []; allv = []
for v in C.values():
    if 'Animals and nature' not in v['niches'] or not v['english'] or v['fiction'] or v['subs'] >= 50000 or v['start'] > 1095: continue
    L = [r for r in v['rows'] if r['min'] >= 4]; m = med([r['views'] for r in L])
    for r in L:
        allv.append((r, v))
        if r['views'] >= 20000 and r['views'] >= 5 * max(m, 1): out.append((r['views'], r['views'] / max(m, 1), r, v))
out.sort(key=lambda x: -x[0]); print('channels', len({v['id'] for _, v in allv}), '| long videos', len(allv), '| breakouts', len(out), 'on', len({v['id'] for *_, v in out}), 'channels\n')
for a, b, r, v in out[:60]: print(f"{a:>10,} | {b:>6,.0f}x | {v['subs']:>7,.0f} subs | {r['min']:>4.0f} min | {r['age']:>12} | {v['name'][:22]} | {r['title'][:105]}")
P = {'extinct or prehistoric animal': r'extinct|prehistor|dinosaur|ice age|megalodon|mammoth|jurassic|cretaceous|permian|million years', 'starts "Every" or has "explained"': r'^every\b|explained', 'starts "Why" or "How"': r'^(why|how)\b', 'starts with a number': r'^(top )?\d+\b', '"Nothing about … is normal"': r'nothing about', 'you': r'\byou(r)?\b', 'sleep': r'sleep|relax'}
print('\nshare of long videos with 20,000+ views, by title pattern (each channel counted once per pattern: its best such video)')
for k, rx in P.items():
    by = {}
    for r, v in allv:
        if re.search(rx, r['title'], re.I): by[v['id']] = max(by.get(v['id'], 0), r['views'])
    print(f"   {k:36} channels {len(by):>3} | best such video at 20,000+: {sum(x >= 20000 for x in by.values()):>3} ({100 * sum(x >= 20000 for x in by.values()) / max(len(by), 1):.0f}%)")
