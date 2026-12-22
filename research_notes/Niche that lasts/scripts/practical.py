#!/usr/bin/env python3
"""Practical side of the finalists, descriptive only (no pass mark rests on this). Channels a faceless creator could match."""
import csv, os, re, sys
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from analyze_stage import read, lasting, med, pct, DATA
from stage2 import SEARCHES
mk = {r['channel_id']: r['makeable'] for r in csv.DictReader(open(os.path.join(DATA, 'makeable_blind.csv')))}
C = read('2')
print('niche | matchable older | uploads in 30 days (all / lasting) | minutes (lasting) | under 10,000 subs at 1,000+ | under 50,000 subs at 1,000+ | start: under a year old at 1,000+')
for n in SEARCHES:
    L = [v for v in lasting(C.values()) if n in v['niches'] and mk.get(v['id']) == 'yes']; G = [v for v in L if v['typical'] >= 1000]
    s = [v for v in L if v['subs'] < 10000]; m = [v for v in L if v['subs'] < 50000]; y = [v for v in L if v['start'] <= 365]
    f = lambda x: pct(sum(v['typical'] >= 1000 for v in x), len(x)).split(',')[0] + ')'
    print(f"{n:36} | {len(L):>2} | {med([len(v['recent']) for v in L]):.0f} / {med([len(v['recent']) for v in G]):.0f} | {med([med([r['min'] for r in v['rows']]) for v in G]):.0f} | {f(s)} | {f(m)} | {f(y)}")
