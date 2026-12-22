#!/usr/bin/env python3
"""Checks made after the tests were read, to see whether the reading is fair. Descriptive only: none of this changes the verdict."""
import collections, contextlib, io, sys
with contextlib.redirect_stdout(io.StringIO()):
    sys.argv = sys.argv[:1]; import analyze as a
k, pct, med, face, goal, up, J = a.k, a.pct, a.med, a.face, a.goal, a.up, a.J
cf = a.cf; jn = lambda x: [v for v in x if v['subs'] >= 1000 and J.get(v['id']) in ('yes', 'no')]; js = lambda x: f"{sum(J[v['id']] == 'yes' for v in jn(x))} of {len(jn(x))}"
print('1. HOW OLD THE ACCOUNTS ARE. Faceless one-state channels whose first listed upload is four months old or less:')
y = [v for v in cf if v['start'] <= 120 and v['account'] is not None]
for lab, f in (('account made in the last 120 days', lambda v: v['account'] <= 120), ('account 4 to 12 months old', lambda v: 120 < v['account'] <= 365), ('account 1 to 5 years old', lambda v: 365 < v['account'] <= 1825), ('account over 5 years old', lambda v: v['account'] > 1825)):
    x = [v for v in y if f(v)]; n = [v for v in x if v['new'] and not v['prior']]
    print(f"   {lab:36} {len(x):>3} channels ({len(x) / len(y):4.0%}) | new ones at 80% of the numbers: {pct(sum(map(goal, n)), len(n)) if n else '-':28} | Join, 1,000+ subscribers: {js(x)}")
print('\n2. WHEN THE CHANNELS BEGAN POSTING (first upload), and how they do now. These are channels still posting this month.')
for lab, lo, hi in (('under 1 month', 0, 30), ('1 to 2 months', 31, 60), ('2 to 3 months', 61, 90), ('3 to 4 months', 91, 119.9), ('4 to 6 months', 120, 182), ('6 to 12 months', 183, 365), ('1 to 3 years', 366, 1095), ('over 3 years', 1096, 10 ** 6)):
    x = [v for v in cf if lo <= v['start'] <= hi]; t = [v for v in x if v['typical'] is not None]
    print(f"   {lab:15} {len(x):>3} channels | typical upload at 1,000+: {pct(sum(v['typical'] >= 1000 for v in t), len(t)) if t else '-':32} | middle typical {med([v['typical'] for v in t]):>7,.0f} | Join, 1,000+ subscribers: {js(x)}")
print('\n3. FOLLOW-UP, split by size today (5,000 subscribers or more = the channel took off)')
for lab, f in (('took off', lambda v: v['subs'] >= 5000), ('smaller', lambda v: v['subs'] < 5000)):
    x = [v for v in a.LX if f(v)]; print(f"   {lab:9} still at 1,000+: {pct(sum(map(up, x)), len(x))} | stopped {sum(not v['recent'] for v in x)} | posting but under 1,000: {sum(bool(v['recent']) and not up(v) for v in x)}")
print('   the same split in earlier rounds, took off: animals 19 of 25, true crime 20 of 27, archaeology 10 of 13, royal history 9 of 15, World War 2 12 of 29')
print('\n4. CHANNELS WITH A JOIN BUTTON WHOSE VIEWS HAVE FALLEN (typical upload under 1,000)')
for v in sorted([v for v in a.ALL.values() if face(v) and J.get(v['id']) == 'yes' and v['typical'] is not None and v['typical'] < 1000], key=lambda v: -v['subs']): print(f"   {v['name'][:26]:26} {v['state']:12} {v['subs']:>7,.0f} subscribers | typical upload {v['typical']:>5,.0f} views | {len(v['recent'])} uploads in 30 days")
print('\n5. MINNESOTA, the state picked earlier: every faceless one-state channel')
for v in sorted([v for v in cf if v['state'] == 'Minnesota'], key=lambda v: -(v['typical'] or 0)): print(f"   {v['name'][:26]:26} {v['subs']:>6,.0f} subs | began {v['start'] / 30.4:4.1f} months ago | account {v['account'] / 30.4:5.0f} months old | typical {v['typical'] or 0:>7,.0f} | Join {J.get(v['id'], '-')}")
print('\n6. STATES WITH THE MOST FACELESS ONE-STATE CHANNELS'); c = collections.Counter(v['state'] for v in cf); print('   ' + ', '.join(f'{s} {n}' for s, n in c.most_common(12)), '| fewest:', ', '.join(f'{s} {n}' for s, n in c.most_common()[-6:]))
x = [v for v in cf if v['new'] and not v['prior']]; print('\n7. NEW CHANNELS AT 80% OF THE NUMBERS, by video length:', ' | '.join(f"{lab} {sum(map(goal, z))} of {len(z)}" for lab, z in (('under 20 min', [v for v in x if v['length'] < 20]), ('20 to 30 min', [v for v in x if 20 <= v['length'] < 30]), ('30 min or more', [v for v in x if v['length'] >= 30]))))
