#!/usr/bin/env python3
"""Channels that are mostly about one state (40% or more of titles), both stages plus the places channels from the last round.
Not part of the rule: added after it had named a winner, because it is the closest match to the plan."""
import json, os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze as z, states
from analyze_stage import wilson, pct, load, age_low
LAST = os.path.join(z.NOTES, 'Niche that meets the goal', 'fresh_channels.jsonl')
def extra():
    import shutil, tempfile
    t = tempfile.mkdtemp(); os.symlink(LAST, os.path.join(t, 'stage9_channels.jsonl')); keep = z.OUT; z.OUT = t; C = z.read('9'); z.OUT = keep; return C
C = {**extra(), **z.read('2'), **z.read('1')}; med = z.med
goal = lambda v: v['subs'] >= 800 and v['hours'] >= 3200
def rows():
    out = []
    for s in states.STATES:
        x = [v for v in C.values() if v['share'].get(s, 0) >= 0.4 and not v['prior']]; k = sum(med([r['views'] for r in v['by'][s]]) >= 1000 for v in x); n = [v for v in x if v['new']]; m = [v for v in n if v['oldest'] > 31]
        out.append((wilson(k, len(x))[0] if x else 0, s, x, k, n, m))
    return sorted(out, reverse=True)
if __name__ == '__main__':
    R = rows(); print('state | one-state channels typically at 1,000+ | new ones at 800 subs and 3,200 hours | of those in their second month | middle channel')
    for lo, s, x, k, n, m in R:
        if len(x) >= 5: print(f"{s:15} | {pct(k, len(x)):30} | {sum(map(goal, n)):>2} of {len(n):>2} | {sum(map(goal, m))} of {len(m):>2} | {med([med([r['views'] for r in v['by'][s]]) for v in x]):>7,.0f}")
    a = [v for r in R for v in r[2]]; n = [v for v in a if v['new']]; m = [v for v in n if v['oldest'] > 31]; print(f"{'all states':15} | {pct(sum(r[3] for r in R), len(a)):30} | {sum(map(goal, n)):>2} of {len(n)} | {sum(map(goal, m))} of {len(m)}")
    print('\nPull with both stages together: how often a channel\'s video on this state beats its own middle video')
    P = []
    for s in states.STATES:
        q = [med([r['views'] for r in v['by'][s]]) / t for v in C.values() if s in v['by'] and len(v['by']) >= 3 and (t := med([r['views'] for l in v['by'].values() for r in l])) > 0]; w = sum(i > 1 for i in q); l = sum(i < 1 for i in q); P.append((wilson(w, w + l)[0], s, w, w + l, med(q)))
    for lo, s, w, t, q in sorted(P, reverse=True)[:12]: print(f"   {s:15} {pct(w, t):32} middle ratio {q:.2f}")
    old = [v for v in a if v['oldest'] and v['oldest'] >= 119]; print('\none-state channels about four months old or more:', len(old))
    for v in sorted(old, key=lambda v: -v['subs']):
        s = max(v['share'], key=v['share'].get); print(f"   {s:14} {v['name'][:26]:26} {v['subs']:>8,.0f} subs | typical {med([r['views'] for r in v['by'][s]]):>7,.0f} | oldest listed {v['oldest']}d | newest {v['rows'][0]['age']}")
