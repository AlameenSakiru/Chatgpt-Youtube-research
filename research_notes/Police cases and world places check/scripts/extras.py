#!/usr/bin/env python3
"""Descriptive checks after the tests were read. None of this changes the pick."""
import contextlib, io, math, sys
with contextlib.redirect_stdout(io.StringIO()):
    import analyze as a
    R, X = {}, {}
    for o in a.k.lanes.SEARCHES: X[o] = a.sets(a.NEW[o], a.FOL[o], o == 'police'); R[o] = a.score(X[o])
k, pct, med, goal, up, J = a.k, a.pct, a.med, a.goal, a.up, a.J
def fisher(a1, b1, c1, d1):
    n = a1 + b1 + c1 + d1; r = a1 + b1; kk = a1 + c1; P = lambda x: math.comb(r, x) * math.comb(n - r, kk - x) / math.comb(n, kk); return sum(P(x) for x in range(max(0, kk - n + r), min(r, kk) + 1) if P(x) <= P(a1) * (1 + 1e-9))
z = {o: [v for v in X[o]['S'] if v['oldest'] > 31] for o in X}; g = {o: sum(map(goal, z[o])) for o in X}
print(f"1. Second month, at 80% of the numbers: police {g['police']} of {len(z['police'])}, world {g['world']} of {len(z['world'])}, Fisher p = {fisher(g['police'], len(z['police']) - g['police'], g['world'], len(z['world']) - g['world']):.4f}; one US state this morning 32 of 175")
for t, lab in (('K', 'keeps its views'), ('L', 'lasts'), ('P', 'gets paid')):
    (a1, n1, _), (a2, n2, _) = R['police'][t], R['world'][t]; print(f"   {lab}: police {a1} of {n1} against world {a2} of {n2}, Fisher p = {fisher(a1, n1 - a1, a2, n2 - a2):.2f}")
print('\n2. Small samples of the last round against the full count now (same options)')
print('   police and court cases: keeps its views 14 of 26 then, 55 of 127 now | lasts 22 of 32 then, 53 of 139 now | Join 8 of 18 then, 20 of 84 now | starts fast 26 of 108 then, 27 of 149 now')
print('   world places:           keeps its views 15 of 19 then, 41 of 82 now  | lasts 12 of 21 then, 35 of 85 now  | Join 5 of 15 then, 13 of 60 now | starts fast 5 of 53 then, 20 of 218 now')
print('\n3. World places, what the channels that keep their views do (faceless, 4 to 36 months old)')
ok = [v for v in X['world']['K'] if v['typical'] >= 1000]; no = [v for v in X['world']['K'] if v['typical'] < 1000]
for lab, x in (('keep their views', ok), ('do not', no)): print(f"   {lab:17} {len(x):>3} channels | middle length {med([v['length'] for v in x]):.0f} min | middle uploads in 30 days {med([len(v['recent']) for v in x]):.0f} | middle subscribers {med([v['subs'] for v in x]):,.0f}")
print('   by length, keeps its views:', ' | '.join(f"{lab} {sum(v['typical'] >= 1000 for v in x)} of {len(x)}" for lab, x in ((lab, [v for v in X['world']['K'] if lo <= v['length'] < hi]) for lab, lo, hi in (('under 30 min', 0, 30), ('30 to 60 min', 30, 60), ('60 min or more', 60, 9999)))))
print('   by length, new channels at 80%:', ' | '.join(f"{lab} {sum(map(goal, x))} of {len(x)}" for lab, x in ((lab, [v for v in X['world']['S'] if lo <= v['length'] < hi]) for lab, lo, hi in (('under 30 min', 0, 30), ('30 to 60 min', 30, 60), ('60 min or more', 60, 9999)))))
print('\n4. World places: new channels at 80% of the numbers')
for v in sorted((v for v in X['world']['S'] if goal(v)), key=lambda v: -v['hours']): b = max(v['rows'], key=lambda r: r['views']); print(f"   {v['name'][:26]:26} {v['subs']:>7,.0f} subs | {v['hours']:>9,.0f} h | {len(v['rows']):>2} videos | {v['length']:>4.0f} min | best {b['views']:>9,.0f} {b['title'][:70]}")
print('\n5. Share of faceless channels on accounts made in the last 90 days:', ' | '.join(f"{k.lanes.NAMES[o]} {sum(v['account'] is not None and v['account'] <= 90 for v in X[o]['cf'])} of {sum(v['account'] is not None for v in X[o]['cf'])}" for o in X), '| one US state 276 of 566')
print('\n6. Join on accounts made in the last 90 days, 1,000+ subscribers:', ' | '.join(f"{k.lanes.NAMES[o]} {sum(J.get(v['id']) == 'yes' for v in x)} of {len(x)}" for o in X for x in [[v for v in X[o]['cf'] if v['account'] is not None and v['account'] <= 90 and v['subs'] >= 1000 and a.jr(v)]]))
