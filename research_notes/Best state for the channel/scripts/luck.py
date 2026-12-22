#!/usr/bin/env python3
"""Is a state's score real or luck? Splits the channels into two random halves and compares the states' scores. Then asks whether one-state
channels differ between states more than chance would give (Alaska left out: its channels are mostly people filming their own lives)."""
import os, random, statistics as st, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import one_state as o
med = o.med; random.seed(1); C = {**o.z.read('2'), **o.z.read('1')}; r = []
for t in range(200):
    a, b = {}, {}
    for c, v in C.items(): (a if random.random() < .5 else b)[c] = v
    A, _ = o.z.score(a, o.states.STATES); B, _ = o.z.score(b, o.states.STATES); q = [s for s in o.states.STATES if A[s]['n'] >= 8 and B[s]['n'] >= 8]; r.append(st.correlation([A[s]['k'] / A[s]['n'] for s in q], [B[s]['k'] / B[s]['n'] for s in q]))
print('Odds, 50 states, two random halves, 200 splits: middle correlation', round(st.median(r), 2))
X = [(s, med([x['views'] for x in v['by'][s]]) >= 1000) for lo, s, l, k, n, m in o.rows() if s != 'Alaska' and len(l) >= 5 for v in l]
def chi(X):
    p = sum(b for _, b in X) / len(X); d = {}
    for s, b in X: d.setdefault(s, []).append(b)
    return sum((sum(v) - p * len(v)) ** 2 / (len(v) * p * (1 - p)) for v in d.values())
c = chi(X); S = [s for s, _ in X]; B = [b for _, b in X]; n = 0
for _ in range(2000): random.shuffle(B); n += chi(list(zip(S, B))) >= c
print(f'one-state channels: {len(X)} channels, permutation p = {(n + 1) / 2001:.3f}')
