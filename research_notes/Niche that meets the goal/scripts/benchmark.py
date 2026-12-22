#!/usr/bin/env python3
"""The last round's niches on the same five goals: its fresh channels (stage 2), typical video of 20 minutes or more. These numbers were
partly known when the goals were written, and the searches were not limited to long videos, so this is a benchmark and not a test."""
import csv, json, os, re, sys
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); NOTES = os.path.dirname(os.path.dirname(HERE)); LAST = os.path.join(NOTES, 'Niche that lasts'); sys.path.insert(0, os.path.join(LAST, 'scripts'))
import analyze_stage as a
rd = lambda f: list(csv.DictReader(open(os.path.join(LAST, f)))); mk = {r['channel_id']: r['makeable'] for r in rd('makeable_blind.csv')}; J = {r['channel_id']: r['join_button_shown'] for r in rd('join_button.csv')}
early = set(a.read('1')); C = {c: v for c, v in a.read('2').items() if c not in early}; week, fol = {}, {}
for r in rd('stage2_searches.csv'):
    if r['filter'].startswith('uploaded this week'): week.setdefault(r['niche'], set()).add(r['channel_id'])
    else:
        m = re.search(r'(\d+)\s*mo', r['age_label'])
        if m and 4 <= int(m.group(1)) <= 12: fol.setdefault(r['niche'], set()).add(r['channel_id'])
up = lambda v: bool(v['recent']) and a.med(v['recent']) >= 1000; goal = lambda v: v['subs'] >= 800 and v['hours'] >= 3200
for floor in (20, 0):
    print(f"\nTypical video {floor}+ minutes\nniche | starts fast | keeps its views, matchable | lasts, all channels | Join")
    for n in week:
        ok = lambda c: c in C and C[c]['usable'] and n in C[c]['niches'] and a.med([r['min'] for r in C[c]['rows']]) >= floor
        x = a.starters([C[c] for c in week[n] if ok(c)]); o = a.lasting([C[c] for c in week[n] if ok(c)]); m = [v for v in o if mk.get(v['id']) == 'yes']; f = [C[c] for c in fol.get(n, ()) if ok(c) and C[c]['start'] <= 1095]; j = [v for v in o if v['subs'] >= 1000 and v['id'] in J]
        s = lambda k, b: a.pct(k, b).split(',')[0] + ')'
        print(f"{n:36} | {s(sum(map(goal, x)), len(x)):18} | {s(sum(map(up, m)), len(m)):18} | {s(sum(map(up, f)), len(f)):18} | {s(sum(J[v['id']] == 'yes' for v in j), len(j))}")
