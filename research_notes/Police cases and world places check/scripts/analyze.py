#!/usr/bin/env python3
"""Apply the rule in README.md to both options. No network access.

    python3 analyze.py           # the tests, the verdicts and the pick
    python3 analyze.py list      # also the channels behind K, L and P"""
import collections, csv, os, re, sys
import common as k
from common import pct, med
mk = k.faceless(); F = k.feeds(); C, NEW, FOL = k.members(); done = set()
for l in list(NEW.values()) + list(FOL.values()):
    for v in l:
        if v['id'] not in done: k.timing(v, F.get(v['id'])); done.add(v['id'])
jp = os.path.join(k.OUT, 'join_button.csv'); J = {r['channel_id']: r['join_button_shown'] for r in csv.DictReader(open(jp))} if os.path.exists(jp) else {}
face = lambda v: mk.get(v['id']) == 'yes'; goal = lambda v: v['subs'] >= 800 and v['hours'] >= 3200; up = lambda v: bool(v['recent']) and med(v['recent']) >= 1000; jr = lambda v: J.get(v['id']) in ('yes', 'no')
def verdict(kk, n, mark): return 'not shown' if n < 12 else 'PASS' if kk / n >= mark else 'FAIL'
sp = os.path.join(k.OUT, 'new_sample.csv'); SAMPLE = {r['channel_id'] for r in csv.DictReader(open(sp))} if os.path.exists(sp) else set()
def sets(new, fol, sampled=False):
    cf = [v for v in new if face(v)]
    return dict(S=[v for v in cf if v['new'] and not v['prior'] and (not sampled or v['id'] in SAMPLE)], K=[v for v in cf if v['older'] and v['typical'] is not None], L=[v for v in fol if face(v) and v['start'] <= 1095], P=[v for v in cf if v['older'] and v['subs'] >= 1000 and jr(v)], cf=cf)
def score(X):
    vids = [x for v in X['cf'] for x in v['fresh3']]
    return dict(S=(sum(map(goal, X['S'])), len(X['S']), .20), K=(sum(v['typical'] >= 1000 for v in X['K']), len(X['K']), .50), L=(sum(map(up, X['L'])), len(X['L']), .40), P=(sum(J[v['id']] == 'yes' for v in X['P']), len(X['P']), .25), F=(sum(x >= 1000 for x in vids), len(vids), .25))
LAB = {'K': 'K keeps its views', 'L': 'L lasts', 'P': 'P gets paid', 'S': 'S starts fast', 'F': 'F new uploads'}
ONE = dict(K=(27, 53, .5), L=(19, 55, .4), P=(5, 37, .25), S=(41, 306, .2), F=(152, 485, .25))            # the one-state recheck, from Places niche reconfirmation/results.txt
if __name__ == '__main__':
    R, X = {}, {}
    for o in k.lanes.SEARCHES:
        X[o] = sets(NEW[o], FOL[o], o == 'police'); R[o] = score(X[o]); need = {v['id'] for t in 'SKLP' for v in (X[o][t] if t != 'P' else X[o]['P'])}
        uns = sum(v['id'] not in mk for v in NEW[o] + FOL[o] if (v['new'] and not v['prior'] and (o != 'police' or v['id'] in SAMPLE)) or (v['older'] and (v['typical'] is not None or v['subs'] >= 1000)) or v in FOL[o])
        print(f"## {k.lanes.NAMES[o]}: in the option {len({v['id'] for v in NEW[o] + FOL[o]})} channels | found newest-first {len(NEW[o])}, faceless {len(X[o]['cf'])} | follow-up {len(FOL[o])} | with a feed {sum(v['account'] is not None for v in NEW[o] + FOL[o])} | unsorted but needed {uns}")
        for t in 'KLPSF': print(f"   {LAB[t]:18} {pct(*R[o][t][:2]):34} mark {R[o][t][2]:.0%}  {verdict(*R[o][t])}")
        z = [v for v in X[o]['S'] if v['oldest'] > 31]; lt = [v for v in X[o]['L'] if v['subs'] >= 5000]; ja = [v for v in X[o]['cf'] if v['subs'] >= 1000 and jr(v)]
        print(f"      S second month only: {pct(sum(map(goal, z)), len(z))} | full 1,000 and 4,000: {pct(sum(v['both'] for v in X[o]['S']), len(X[o]['S']))}\n      K middle channel's typical video: {med([v['typical'] for v in X[o]['K']]):,.0f}\n      L stopped: {sum(not v['recent'] for v in X[o]['L'])}, posting but under 1,000: {sum(bool(v['recent']) and not up(v) for v in X[o]['L'])} | took off (5,000+ subscribers): {pct(sum(map(up, lt)), len(lt))}\n      P any age, 1,000+ subscribers: {pct(sum(J[v['id']] == 'yes' for v in ja), len(ja))}\n")
    print('## One US state (measured this morning)'); [print(f"   {LAB[t]:18} {pct(*ONE[t][:2]):34} mark {ONE[t][2]:.0%}  {verdict(*ONE[t])}") for t in 'KLPSF']
    ok = {o: [verdict(*R[o][t]) == 'PASS' for t in 'KLP'] for o in R}; full = [o for o in R if all(ok[o])]; rate = lambda o, t: R[o][t][0] / max(R[o][t][1], 1)
    if len(full) == 1: pick, why = full[0], 'the only option that passes K, L and P'
    elif len(full) == 2:
        a, b = sorted(full, key=lambda o: -rate(o, 'S')); pick = a if rate(a, 'S') - rate(b, 'S') > .03 else max(full, key=lambda o: rate(o, 'L')); why = 'both pass K, L and P; ' + ('faster start' if rate(a, 'S') - rate(b, 'S') > .03 else 'starts within 3 points, so the one that lasts better')
    else: pick = max(R, key=lambda o: (sum(ok[o]), rate(o, 'L'))); why = 'NEITHER passes K, L and P: this is the one that passes more of them, then lasts better. Not proven'
    print(f"\nPICK BY THE RULE: {k.lanes.NAMES[pick]} ({why})\n")
    if J: print('pages that did not load:', sum(j.startswith('page') for j in J.values()), '| control:', J.get('UCsXVk37bltHxD1rDPwtNM8Q'))
    SUB = {'footage of arrests and patrols': r'bodycam|body cam|karen|entitled|traffic stop|dui\b|welfare check|cops? (find|walk|arrest)|sovereign|drunk|pulled over|arrested', 'interrogations': r'interrogat|has no idea|have no idea|realizes|realises|thinks (he|she|they)|detective|confess', 'courtroom': r'judge|court|sentenc|verdict|trial\b|defendant', 'told stories, cold cases': r'cold case|solved|\bdna\b|\b19[4-9]\d\b|years later|murder of|case of|disappear|killer|murder'}
    def style(v):
        s = {n: sum(bool(re.search(x, r['title'], re.I)) for r in v['rows']) / len(v['rows']) for n, x in SUB.items()}; n = next((n for n in list(SUB)[:3] if s[n] >= 0.4), None); return n or ('told stories, cold cases' if s['told stories, cold cases'] >= 0.3 else 'other')
    print('\nPolice and court cases by style (descriptive): starts fast | keeps its views | lasts | Join')
    for n in list(SUB) + ['other']:
        g = lambda t: [v for v in X['police'][t] if style(v) == n]; print(f"   {n:32} {sum(map(goal, g('S')))} of {len(g('S')):>3} | {sum(v['typical'] >= 1000 for v in g('K'))} of {len(g('K')):>2} | {sum(map(up, g('L')))} of {len(g('L')):>2} | {sum(J[v['id']] == 'yes' for v in g('P'))} of {len(g('P'))}")
    tour = re.compile(r"living in|how people (really |actually )?live|(real )?life in", re.I); kind = lambda v: 'how people live' if sum(bool(tour.search(r['title'])) for r in v['rows']) / len(v['rows']) >= 0.4 else 'scenery and other 4K films'
    print('\nWorld places by style (descriptive): starts fast | keeps its views | lasts | Join')
    for n in ('how people live', 'scenery and other 4K films'):
        g = lambda t: [v for v in X['world'][t] if kind(v) == n]; print(f"   {n:32} {sum(map(goal, g('S')))} of {len(g('S')):>3} | {sum(v['typical'] >= 1000 for v in g('K'))} of {len(g('K')):>2} | {sum(map(up, g('L')))} of {len(g('L')):>2} | {sum(J[v['id']] == 'yes' for v in g('P'))} of {len(g('P'))}")
    print('\nHow old the accounts are, faceless channels found newest-first with a feed: channels | typical upload at 1,000+ | Join among 1,000+ subscribers')
    for o in R:
        print('  ', k.lanes.NAMES[o])
        for lab, lo, hi in (('last 90 days', 0, 90), ('91 days to 12 months', 91, 365), ('1 to 5 years', 366, 1825), ('over 5 years', 1826, 10 ** 6)):
            x = [v for v in X[o]['cf'] if v['account'] is not None and lo <= v['account'] <= hi]; t = [v for v in x if v['typical'] is not None]; j = [v for v in x if v['subs'] >= 1000 and jr(v)]
            print(f"      {lab:22} {len(x):>4} | {pct(sum(v['typical'] >= 1000 for v in t), len(t)) if t else '-':32} | {sum(J[v['id']] == 'yes' for v in j)} of {len(j)}")
    if sys.argv[1:] == ['list']:
        row = lambda v: f"{v['name'][:30]:30} | {v['subs']:>9,.0f} subs | began {v['start'] / 30.4:5.1f} mo ago | typical {v['typical'] if v['typical'] is not None else 0:>9,.0f} | {len(v['recent']):>2} uploads in 30 d | {v['length']:>4.0f} min | Join {J.get(v['id'], '-')}"
        for o in R:
            for t in 'KLP': print(f"\n## {k.lanes.NAMES[o]} — {LAB[t]}"); [print('  ', row(v)) for v in sorted(X[o][t], key=lambda v: -(v['typical'] or 0))]
