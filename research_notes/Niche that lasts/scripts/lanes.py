#!/usr/bin/env python3
"""Lanes inside animals and nature, both stages. Descriptive only: the lanes were drawn after the results were in."""
import csv, os, re, sys
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from analyze_stage import read, lasting, starters, med, pct, DATA
N = 'Animals and nature'; mk = {r['channel_id']: r['makeable'] for r in csv.DictReader(open(os.path.join(DATA, 'makeable_blind.csv')))}
C = {**read('2'), **read('1')}; X = [v for v in C.values() if N in v['niches']]
R = {'extinct and prehistoric': r'extinct|prehistor|dinosaur|ice age|megalodon|mammoth|jurassic|cretaceous|t\.? ?rex|paleo|permian|fossil|million years|neanderthal',
     'ocean': r'ocean|sea\b|seas\b|marine|deep|reef|shark|whale|orca|underwater|mariana|coral', 'land wildlife': r'lion|tiger|elephant|wolf|wolves|bear|snake|savann|africa|jungle|predator|wildlife'}
share = lambda v, rx: sum(bool(re.search(rx, r['title'], re.I)) for r in v['rows']) / len(v['rows'])
J = {r['channel_id']: r['join_button_shown'] for r in csv.DictReader(open(os.path.join(DATA, 'join_button.csv')))}
def lane(v): s = {k: share(v, rx) for k, rx in R.items()}; k = max(s, key=s.get); return k if s[k] >= 0.4 else 'mixed'
for k in list(R) + ['mixed']:
    L = [v for v in lasting(X) if lane(v) == k and mk.get(v['id']) != 'no']; S = [v for v in starters(X) if lane(v) == k]; y = [v for v in L if v['start'] <= 365]; j = [v for v in L if v['subs'] >= 1000 and v['id'] in J]
    print(f"{k:24} older, not marked unmatchable, at 1,000+: {pct(sum(v['typical'] >= 1000 for v in L), len(L)):30} | under a year {sum(v['typical'] >= 1000 for v in y)} of {len(y)} | Join {sum(J[v['id']] == 'yes' for v in j)} of {len(j)} | new past both {sum(v['both'] for v in S)} of {len(S)}")
    for m, lab in ((60, 'an hour or longer'), (0, 'under an hour')):
        z = [v for v in L if (med([r['min'] for r in v['rows']]) >= 60) == bool(m)]; print(f"      {lab:18} {sum(v['typical'] >= 1000 for v in z)} of {len(z)}")
print('\nnew channels past both lines:')
for v in starters(X):
    if v['both']: print('  ', v['name'], '|', lane(v), '|', f"{v['subs']:,.0f} subs | {med([r['min'] for r in v['rows']])} min | {len(v['rows'])} videos | about {v['start']:.0f} days |", v['rows'][0]['title'][:80])
S = starters(X); E = [v for v in S if share(v, R['extinct and prehistoric']) >= 0.4]; O = [v for v in S if v not in E]
for lab, z in (('mostly extinct animals', E), ('the rest', O)):
    b = [max(r['views'] for r in v['rows']) for v in z]; print(f"new channels, {lab}: {len(z)} | best video at 1,000+ {sum(i >= 1000 for i in b)} | at 10,000+ {sum(i >= 10000 for i in b)} | past both lines {sum(v['both'] for v in z)}")
