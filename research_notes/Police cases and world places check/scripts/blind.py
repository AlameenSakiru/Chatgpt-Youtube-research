#!/usr/bin/env python3
"""List the channels still to be sorted as faceless or not: no views, no subscribers, no Join status, random order within an option.
Only channels that can enter a test are listed: new ones, ones that may have begun four or more months ago, and follow-up channels."""
import random, sys
import common as k
mk = k.faceless(); C, NEW, FOL = k.members(); L = {}
for o in k.lanes.SEARCHES:
    fol = {v['id'] for v in FOL[o]}
    for v in NEW[o] + FOL[o]:
        gap = len(v['rows']) < 30 and 60 <= (k.age_low(v['rows'][-1]['age']) or 0) < 120          # began two to four months ago: in no test
        if v['id'] in mk or (v['id'] not in fol and (gap or (v['new'] and v['prior']))): continue
        L[v['id']] = (o, v)
L = sorted(L.values(), key=lambda x: x[1]['id']); random.Random(23).shuffle(L); L.sort(key=lambda x: x[0])
for o, v in L:
    t = [r['title'] for r in v['rows']]; print(f"{v['id']} | {o} | {v['length']:.0f}m | {' '.join(v['name'].split())} | {' '.join(t[0].split())[:60]} / {' '.join(t[len(t) // 2].split())[:45]}")
