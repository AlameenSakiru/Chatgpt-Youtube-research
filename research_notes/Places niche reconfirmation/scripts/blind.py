#!/usr/bin/env python3
"""List the one-state channels still to be sorted as faceless or not: no views, no subscribers, no Join status, random order within a state."""
import random
import common as k
mk = k.faceless(); C = {**k.census(), **{c: v for c, v in k.followup().items() if v['one']}}
L = [v for v in C.values() if v['id'] not in mk]; random.Random(17).shuffle(L); L.sort(key=lambda v: v['state'])
for v in L:
    t = [r['title'] for r in v['rows']]; n = len(t); print(f"{v['id']} | {v['state']} | {v['length']:.0f}m | {v['name']} | {t[0][:62]} / {t[n // 2][:62]}")
