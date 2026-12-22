#!/usr/bin/env python3
"""List the new channels (under 30 long videos, oldest 59 days old or less) that discovery found, best first. No network access."""
import os, sys
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
sys.path.insert(0, os.path.join(NOTES, 'Niche that lasts', 'scripts'))
from analyze_stage import load, med, FICTION
C = load(os.path.join(OUT, 'discovery_channels.jsonl')); goal = lambda v: v['subs'] >= 800 and v['hours'] >= 3200
E = [v for v in C.values() if v['loaded'] and v['rows'] and v['english']]; S = [v for v in E if v['new']]
drama = lambda v: sum(bool(FICTION.search(r['title'])) for r in v['rows']) / len(v['rows']) >= 0.3
print('channels', len(C), '| English', len(E), '| new', len(S), '| new without a likely earlier audience', sum(not v['prior'] for v in S), '| at 80% of the goal', sum(goal(v) and not v['prior'] and not drama(v) for v in S), '\n')
for v in sorted([v for v in S if goal(v) and not v['prior'] and not drama(v)], key=lambda v: -v['hours']):
    t = [r['title'] for r in v['rows']]; print(f"{v['subs']:>7,.0f} subs | {v['hours']:>9,.0f} h | {med([r['min'] for r in v['rows']]):>3} min | {len(t):>2} vids | {v['oldest']:>2}d | {v['name'][:26]} | {t[0][:70]} / {t[len(t) // 2][:70]}")
