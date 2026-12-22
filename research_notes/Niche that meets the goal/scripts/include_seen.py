#!/usr/bin/env python3
"""Fairness check: the same goals with channels read in earlier rounds put back in. Leaving them out hurts niches that were searched
heavily before. The added channels were sorted blind like the rest.

    include_seen.py blind | join | all"""
import csv, os, random, shutil, sys, tempfile
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze_fresh as f
f.seen = lambda: set(); C, _ = f.fresh(); a = f.a; ok = lambda c, n: c in C and C[c]['usable'] and n in C[c]['niches'] and C[c]['min'] >= 20
FOUR = ['Places and hidden towns', 'Court and police cases', 'Unsolved mysteries and cults', 'Animals and nature']
mk = {}
for p in (os.path.join(f.LAST, 'makeable_blind.csv'), os.path.join(f.OUT, 'makeable_blind.csv'), os.path.join(f.OUT, 'makeable_blind_seen.csv')):
    if os.path.exists(p): mk.update({r['channel_id']: r['makeable'] for r in csv.DictReader(open(p))})
NEW = {n: [C[c] for c in f.week.get(n, ()) if ok(c, n) and C[c]['new'] and not C[c]['prior']] for n in f.SEARCHES}
OLD = {n: a.lasting([C[c] for c in f.week.get(n, ()) if ok(c, n)]) for n in f.SEARCHES}
FOL = {n: [C[c] for c in f.follow.get(n, ()) if ok(c, n) and C[c]['start'] <= 1095] for n in f.SEARCHES}
JP = os.path.join(f.OUT, 'join_button_seen.csv'); arg = (sys.argv[1:] or [''])[0]
if arg == 'blind':
    L = {v['id']: (n, v) for n in FOUR for v in OLD[n] + FOL[n] if v['id'] not in mk}; L = list(L.values()); random.Random(5).shuffle(L); L.sort(key=lambda x: x[0])
    for n, v in L: t = [r['title'] for r in v['rows']]; k = len(t); print(f"{v['id']} | {n[:9]} | {v['min']}m | {v['name']} | {t[0][:62]} / {t[k // 3][:62]} / {t[2 * k // 3][:62]} | ")
    sys.exit()
if arg == 'join':
    f.C, f.OLD, keep = C, {n: OLD[n] for n in FOUR}, f.OUT; tmp = tempfile.mkdtemp(); f.OUT = tmp; f.join(); os.replace(shutil.copy(os.path.join(tmp, 'join_button.csv'), JP + '.tmp'), JP); sys.exit()
J = {r['channel_id']: r['join_button_shown'] for r in csv.DictReader(open(JP))}
print(f"channels {len(C)}; earlier channels put back in\n")
for n in FOUR:
    x, o, l = NEW[n], OLD[n], FOL[n]; yes = lambda v: mk.get(v['id']) == 'yes'; o2 = [v for v in o if yes(v)]; l2 = [v for v in l if yes(v)]; j = [v for v in o if J.get(v['id']) in ('yes', 'no')]; j2 = [v for v in j if yes(v)]; good = [v for v in o if f.up(v)]; z = [v for v in x if v['oldest'] > 31]
    T = [('1 starts fast', sum(map(f.goal, x)), len(x), .2), ('2 keeps its views', sum(map(f.up, o2)), len(o2), .5), ('3 lasts', sum(map(f.up, l2)), len(l2), .4), ('4 gets paid', sum(J[v['id']] == 'yes' for v in j), len(j), .25), ('5 you can make it', sum(map(yes, good)), len(good), .5)]
    r = [b >= 12 and k / b >= m for _, k, b, m in T]; print(f"## {n}: {sum(r)} of 5")
    for (lab, k, b, m), q in zip(T, r): print(f"   {'PASS' if q else 'fail'} {lab:18} {a.pct(k, b):34} mark {m:.0%}")
    print(f"        Join button on matchable channels only: {a.pct(sum(J[v['id']] == 'yes' for v in j2), len(j2))} | second month: {a.pct(sum(map(f.goal, z)), len(z))} | full 1,000 and 4,000: {a.pct(sum(v['both'] for v in x), len(x))} | any video over 1,000 views {sum(v['best'] >= 1000 for v in x)} | follow-up stopped {sum(not v['recent'] for v in l2)} | typical {a.med([v['typical'] for v in o2]):,} | unsorted {sum(v['id'] not in mk for v in o + l)}\n")
if arg == 'all':
    print('the rest, all channels: starts fast | keeps its views | lasts')
    for n in f.SEARCHES:
        if n not in FOUR: print(f"   {n:36} {a.pct(sum(map(f.goal, NEW[n])), len(NEW[n])):30} | {a.pct(sum(map(f.up, OLD[n])), len(OLD[n])):30} | {a.pct(sum(map(f.up, FOL[n])), len(FOL[n]))}")
