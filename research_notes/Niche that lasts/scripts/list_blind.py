#!/usr/bin/env python3
"""List stage 2's older channels for sorting by hand, with no views and no subscriber counts, in a random order.
The sorting goes into makeable_blind.csv: yes if a new faceless creator could make this kind of video from free, licensed or
self-made material; no if it depends on a presenter or expert on camera, a company or television network, footage filmed by the
owner, or other people's footage."""
import json, os, random, sys
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from analyze_stage import read, lasting, med, NOTES, DATA
earlier = set(read('1'))
for root, _, fs in os.walk(NOTES):
    if os.path.abspath(root) == DATA: continue
    for f in fs:
        if f.startswith('channel_snapshots') and f.endswith('.jsonl'): earlier |= {json.loads(l)['channel_id'] for l in open(os.path.join(root, f))}
C = read('2'); L = [v for v in lasting(C.values()) if v['id'] not in earlier]; random.Random(7).shuffle(L); L.sort(key=lambda v: v['niches'][0])
for v in L:
    t = [r['title'] for r in v['rows']]; k = len(t); f = v['feed'] or {'uploads': []}; d = next((u['description_start'] for u in f['uploads'] if u['description_start']), '').replace('\n', ' ')
    print(f"{v['id']} | {'/'.join(n[:9] for n in v['niches'])} | {med([r['min'] for r in v['rows']])}m | {v['name']} | {t[0][:70]} / {t[k // 3][:70]} / {t[2 * k // 3][:70]} | {d[:150]}")
