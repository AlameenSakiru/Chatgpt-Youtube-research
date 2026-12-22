#!/usr/bin/env python3
"""Apply the rule in README.md. No network access.

    python3 analyze.py              # the tests and the verdict
    python3 analyze.py list         # also the channels behind tests K, L and P"""
import collections, csv, os, sys
import common as k
from common import pct, wilson, med
mk = k.faceless(); F = k.feeds(); C = k.census(); FU = {c: v for c, v in k.followup().items() if v['one']}
for d in (C, FU):
    for c, v in d.items(): k.timing(v, F.get(c))
jp = os.path.join(k.OUT, 'join_button.csv'); J = {r['channel_id']: r['join_button_shown'] for r in csv.DictReader(open(jp))} if os.path.exists(jp) else {}
face = lambda v: mk.get(v['id']) == 'yes'; goal = lambda v: v['subs'] >= 800 and v['hours'] >= 3200; up = lambda v: bool(v['recent']) and med(v['recent']) >= 1000
def verdict(kk, n, mark): return 'not shown (under 12 channels)' if n < 12 else 'PASS' if kk / n >= mark else 'FAIL'
ALL = {**FU, **C}; cf = [v for v in C.values() if face(v)]
print(f"one-state channels in the 50-state count: {len(C)} | faceless: {len(cf)} | not faceless: {sum(mk.get(c) == 'no' for c in C)} | unsorted: {sum(c not in mk for c in C)} | with a feed: {sum(v['account'] is not None for v in C.values())}")
print(f"follow-up: channels behind a video 4 to 12 months old: {len(k.followup())} with a video that counts | one-state: {len(FU)} | faceless: {sum(map(face, FU.values()))} | unsorted: {sum(c not in mk for c in FU)}\n")
R = {}
x = [v for v in cf if v['new'] and not v['prior']]; z = [v for v in x if v['oldest'] > 31]; R['S'] = (sum(map(goal, x)), len(x), .20)
print(f"S starts fast         {pct(*R['S'][:2]):34} mark 20%  {verdict(*R['S'])}\n      second month only: {pct(sum(map(goal, z)), len(z))} | full 1,000 and 4,000: {pct(sum(v['both'] for v in x), len(x))} | any video over 1,000 views: {sum(v['best'] >= 1000 for v in x)}")
x = [v for v in cf if v['older'] and v['typical'] is not None]; R['K'] = (sum(v['typical'] >= 1000 for v in x), len(x), .50); KX = x
u = [v for v in ALL.values() if face(v) and v['older'] and v['typical'] is not None]
print(f"K keeps its views     {pct(*R['K'][:2]):34} mark 50%  {verdict(*R['K'])}\n      with follow-up channels added (these favour winners): {pct(sum(v['typical'] >= 1000 for v in u), len(u))} | middle channel's typical video: {med([v['typical'] for v in x]):,.0f} | at 10,000+: {sum(v['typical'] >= 10000 for v in x)}")
x = [v for v in FU.values() if face(v) and v['start'] <= 1095]; R['L'] = (sum(map(up, x)), len(x), .40); LX = x
print(f"L lasts               {pct(*R['L'][:2]):34} mark 40%  {verdict(*R['L'])}\n      stopped: {sum(not v['recent'] for v in x)} | still posting but under 1,000: {sum(bool(v['recent']) and not up(v) for v in x)}")
x = [v for v in cf if v['older'] and v['subs'] >= 1000 and J.get(v['id']) in ('yes', 'no')]; R['P'] = (sum(J[v['id']] == 'yes' for v in x), len(x), .25); PX = x
u = [v for v in ALL.values() if face(v) and v['older'] and v['subs'] >= 1000 and J.get(v['id']) in ('yes', 'no')]; a = [v for v in ALL.values() if face(v) and v['subs'] >= 1000 and J.get(v['id']) in ('yes', 'no')]
print(f"P gets paid           {pct(*R['P'][:2]):34} mark 25%  {verdict(*R['P'])}\n      with follow-up channels added: {pct(sum(J[v['id']] == 'yes' for v in u), len(u))} | every faceless one-state channel with 1,000+ subscribers, any age: {pct(sum(J[v['id']] == 'yes' for v in a), len(a))} | pages that did not load: {sum(j.startswith('page') for j in J.values())} | control: {J.get('UCsXVk37bltHxD1rDPwtNM8Q')}")
vids = [x for v in cf for x in v['fresh3']]; ch = [med(v['fresh3']) for v in cf if v['fresh3']]; R['F'] = (sum(x >= 1000 for x in vids), len(vids), .25)
print(f"F new uploads         {pct(*R['F'][:2]):34} mark 25%  {'PASS' if vids and R['F'][0] / R['F'][1] >= .25 else 'FAIL'}\n      by channel (its middle upload of the last 1 to 3 days at 1,000+): {pct(sum(x >= 1000 for x in ch), len(ch))}")
p, q, r = (verdict(*R[t]) for t in 'KLP')
print('\nVERDICT:', 'Reconfirmed' if p == q == r == 'PASS' else 'Not reconfirmed: K or L fails' if 'FAIL' in (p, q) else 'Still not shown: too few channels for K or L' if 'not shown' in p + q else 'Reconfirmed as a way to start only: payment for this style is not shown')
lp = os.path.join(k.OUT, 'last_round_join.csv')
if os.path.exists(lp) and J:
    last = list(csv.DictReader(open(lp))); ids = {r['channel_id'] for r in last}; new = [v for v in PX if v['id'] not in ids]; a, b = sum(r['join_button_shown'] == 'yes' for r in last), sum(J[v['id']] == 'yes' for v in new)
    print(f"\nThe niche as a whole, faceless channels only: last round {a} of {len(last)}, this round's older one-state channels {b} of {len(new)}, together {pct(a + b, len(last) + len(new))}  mark 25%  {verdict(a + b, len(last) + len(new), .25)}")
print('\nWhen the faceless one-state channels were created (account date from the public feed), and how they do now')
B = collections.OrderedDict((lab, []) for lab in ('last 30 days', '31 to 60 days', '61 to 90 days', '91 to 120 days', '4 to 12 months', 'over a year')); band = lambda a: 'last 30 days' if a <= 30 else '31 to 60 days' if a <= 60 else '61 to 90 days' if a <= 90 else '91 to 120 days' if a <= 120 else '4 to 12 months' if a <= 365 else 'over a year'
for v in cf:
    if v['account'] is not None: B[band(v['account'])].append(v)
for lab, x in B.items():
    t = [v for v in x if v['typical'] is not None]; j = [v for v in x if v['subs'] >= 1000 and J.get(v['id']) in ('yes', 'no')]
    print(f"   {lab:15} {len(x):>4} channels | typical upload at 1,000+: {pct(sum(v['typical'] >= 1000 for v in t), len(t)) if t else '-':32} | 1,000+ subscribers: {sum(v['subs'] >= 1000 for v in x):>3} | Join: {sum(J[v['id']] == 'yes' for v in j)} of {len(j)}")
print('\nJoin button by size, faceless one-state channels of any age')
for lo, hi in ((1000, 3000), (3000, 10000), (10000, 30000), (30000, 10 ** 9)):
    j = [v for v in ALL.values() if face(v) and lo <= v['subs'] < hi and J.get(v['id']) in ('yes', 'no')]; print(f"   {lo:>6,} to {hi:>13,} subscribers: {pct(sum(J[v['id']] == 'yes' for v in j), len(j)) if j else '-'}")
if sys.argv[1:] == ['list']:
    row = lambda v: f"{v['state'][:13]:13} | {v['name'][:28]:28} | {v['subs']:>8,.0f} subs | began {v['start'] / 30.4:5.1f} mo ago | account {('%.0f mo' % (v['account'] / 30.4)) if v['account'] is not None else '?':>6} | typical {v['typical'] if v['typical'] is not None else 0:>8,.0f} | {len(v['recent']):>2} uploads in 30 d | Join {J.get(v['id'], '-')}"
    for lab, x in (('K: older channels that still post', KX), ('L: follow-up', LX), ('P: channels showing a Join button, any age', [v for v in ALL.values() if face(v) and J.get(v['id']) == 'yes'])):
        print(f'\n## {lab}'); [print('  ', row(v)) for v in sorted(x, key=lambda v: -(v['typical'] or 0))]
