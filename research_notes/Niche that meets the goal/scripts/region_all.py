#!/usr/bin/env python3
"""The one-region lane with earlier channels put back in, and how many new channels get there inside 14 days."""
import contextlib, io, os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()): from include_seen import NEW, OLD, FOL, J, mk, f, a, FOUR
from place_lanes import lane
P = 'Places and hidden towns'; yes = lambda v: mk.get(v['id']) == 'yes'
print('places, everyone included | new at 80% of the numbers | second month | full 1,000 and 4,000 | older matchable at 1,000+ | follow-up matchable at 1,000+ | Join, matchable')
for lab, g in (('one region', lambda v: lane(v).startswith('one ')), ('world tour', lambda v: lane(v) == 'world tour'), ('mixed lists', lambda v: lane(v) == 'mixed lists')):
    x = [v for v in NEW[P] if g(v)]; z = [v for v in x if v['oldest'] > 31]; o = [v for v in OLD[P] if g(v) and yes(v)]; w = [v for v in FOL[P] if g(v) and yes(v)]; j = [v for v in o if J.get(v['id']) in ('yes', 'no')]
    print(f"{lab:12} | {a.pct(sum(map(f.goal, x)), len(x))} | {sum(map(f.goal, z))} of {len(z)} | {sum(v['both'] for v in x)} | {sum(map(f.up, o))} of {len(o)} | {sum(map(f.up, w))} of {len(w)} | {sum(J[v['id']] == 'yes' for v in j)} of {len(j)}")
print('\nnew channels whose first long video is about two weeks old or less')
for n in FOUR + ['all nine niches']:
    x = [v for v in ({v['id']: v for l in NEW.values() for v in l}.values() if n not in NEW else NEW[n]) if v['oldest'] <= 14]; print(f"   {n:36} at 80%: {a.pct(sum(map(f.goal, x)), len(x))}")
    if n in FOUR: [print('        ', v['name'], f"{v['subs']:,.0f} subs, {v['hours']:,.0f} h, {len(v['rows'])} videos, {v['oldest']} days") for v in x if f.goal(v)]
