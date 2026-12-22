#!/usr/bin/env python3
"""Lanes inside police and court cases, earlier channels included. Descriptive: drawn after the results were in."""
import os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); args = sys.argv[1:]; sys.argv = sys.argv[:1]
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from include_seen import NEW, OLD, FOL, J, mk, f, a
import analyze_fresh
R = {'footage of arrests and patrols': r'bodycam|body cam|karen|entitled|traffic stop|dui\b|welfare check|cops? (find|walk|arrest)|sovereign|drunk|pulled over|arrested', 'interrogations': r'interrogat|has no idea|have no idea|realizes|realises|thinks (he|she|they)|detective|confess', 'courtroom': r'judge|court|sentenc|verdict|trial\b|defendant', 'told stories, cold cases': r'cold case|solved|\bdna\b|\b19[4-9]\d\b|years later|murder of|case of|disappear|killer|murder'}
def lane(v): s = {k: sum(bool(re.search(x, r['title'], re.I)) for r in v['rows']) / len(v['rows']) for k, x in R.items()}; k = next((k for k in list(R)[:3] if s[k] >= 0.4), None); return k or ('told stories, cold cases' if s['told stories, cold cases'] >= 0.3 else 'other')
P = 'Court and police cases'; p = lambda k, b: a.pct(k, b).replace(', 95%', ',')
print('lane | new at 80% of the numbers | older matchable at 1,000+ | follow-up matchable at 1,000+ | Join, matchable')
for l in list(R) + ['other']:
    x = [v for v in NEW[P] if lane(v) == l]; o = [v for v in OLD[P] if lane(v) == l and mk.get(v['id']) == 'yes']; w = [v for v in FOL[P] if lane(v) == l and mk.get(v['id']) == 'yes']; j = [v for v in o if J.get(v['id']) in ('yes', 'no')]
    print(f"{l:32} | {p(sum(map(f.goal, x)), len(x)):24} | {p(sum(map(f.up, o)), len(o)):24} | {p(sum(map(f.up, w)), len(w)):24} | {sum(J[v['id']] == 'yes' for v in j)} of {len(j)}")
if 'list' in args:
    for lab, x in (('NEW at 80%', [v for v in NEW[P] if f.goal(v)]), ('OLDER matchable at 1,000+', [v for v in OLD[P] if mk.get(v['id']) == 'yes' and f.up(v)])):
        print('\n' + lab)
        for v in sorted(x, key=lambda v: (lane(v), -v['subs'])): print(f"  {lane(v)[:14]:14} | {v['subs']:>8,.0f} | typical {v['typical'] or 0:>8,.0f} | {v['min']:>3}m | {len(v['recent']):>2}/30d | {v['start'] / 30.4:4.0f} mo | Join {J.get(v['id'], '-'):3} | {v['name'][:26]:26} | {max(v['rows'], key=lambda r: r['views'])['title'][:85]}")
