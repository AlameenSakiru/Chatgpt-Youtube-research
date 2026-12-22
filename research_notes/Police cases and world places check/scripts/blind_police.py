#!/usr/bin/env python3
"""Police and court cases has too many new channels to sort all by hand. This lists, with no views, subscribers or Join status:
every channel that can enter K, P or L (may have begun four or more months ago and is either still posting or has 1,000 subscribers; or is a
follow-up channel), plus a random 150 of the new channels for S. Writes the sample to new_sample.csv."""
import csv, os, random
import common as k
mk = k.faceless(); C, NEW, FOL = k.members(); o = 'police'; fol = {v['id'] for v in FOL[o]}; L = {}
for v in NEW[o]:
    rows = v['rows']; oldest = k.age_low(rows[-1]['age']) or 0; recent = sum(r['min'] >= 4 and 2 <= (k.age_low(r['age']) or 0) <= 30 for r in rows)
    if (len(rows) >= 30 or 120 <= oldest <= 1095) and (recent >= 3 or v['subs'] >= 1000): L[v['id']] = v
for v in FOL[o]: L[v['id']] = v
new = sorted((v for v in NEW[o] if v['new'] and not v['prior']), key=lambda v: v['id']); sample = random.Random(31).sample(new, min(150, len(new)))
with open(os.path.join(k.OUT, 'new_sample.csv'), 'w', newline='') as f: w = csv.writer(f); w.writerow(['option', 'channel_id']); w.writerows([o, v['id']] for v in sample)
for v in sample: L[v['id']] = v
L = sorted((v for v in L.values() if v['id'] not in mk), key=lambda v: v['id']); random.Random(29).shuffle(L)
for v in L: print(f"{v['id']} | {v['length']:.0f}m | {' '.join(v['name'].split())} | {' '.join(v['rows'][0]['title'].split())[:58]}")   # one channel, one line
