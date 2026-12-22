#!/usr/bin/env python3
"""A natural experiment: channel series that post near-identical videos for many states ('Hello Iowa', 'Hello Oregon' ...)."""
import os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze as z, one_state as o, states
C = {**o.C, **z.read('3')}; med = o.med; pat = '|'.join(sorted(states.STATES, key=len, reverse=True)); S = {}
for v in C.values():
    m = re.search(r'\b(' + pat + r')\b', v['name'], re.I)
    if not m: continue
    s = next(x for x in states.STATES if x.lower() == m.group(1).lower()); k = re.sub(r'\W+', ' ', re.sub(m.group(1), '*', v['name'], flags=re.I).replace('*', ' _ ')).strip().lower()
    if v['share'].get(s, 0) >= 0.4: S.setdefault(k, []).append((s, v))
for k, l in sorted(S.items(), key=lambda x: -len({s for s, _ in x[1]})):
    if len({s for s, _ in l}) < 5: continue
    print(f"\n{k.replace('_', '<state>')}: {len(l)} channels, middle {med([med([r['views'] for r in v['by'][s]]) for s, v in l]):,.0f}")
    for s, v in sorted(l, key=lambda x: -med([r['views'] for r in x[1]['by'][x[0]]])): print(f"   {s:15} typical {med([r['views'] for r in v['by'][s]]):>7,.0f} | {v['subs']:>6,.0f} subs | {len(v['rows'])} vids | oldest {v['oldest']}d | newest {v['rows'][0]['age']}")
