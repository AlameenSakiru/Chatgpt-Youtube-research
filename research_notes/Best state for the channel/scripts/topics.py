#!/usr/bin/env python3
"""Three descriptive checks on one-state channels in all 50 states: how solid the winner's lead is, how fast this kind of channel is
multiplying, and which topics beat a channel's own middle video."""
import math, os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze_step3 as t, one_state as o, states
from analyze_stage import wilson, pct, age_low
med = o.med; Y = {s: [v for v in t.G[s] if t.mk.get(v['id']) == 'yes'] for s in t.G}; good = lambda s, v: med([r['views'] for r in v['by'][s]]) >= 1000
def fisher(a, b, c, d):
    n = a + b + c + d; r = a + b; k = a + c; P = lambda x: math.comb(r, x) * math.comb(n - r, k - x) / math.comb(n, k); return sum(P(x) for x in range(max(0, k - n + r), min(r, k) + 1) if P(x) <= P(a) * (1 + 1e-9))
W = 'Minnesota'; a = sum(good(W, v) for v in Y[W]); n = len(Y[W]); c = sum(good(s, v) for s in Y if s != W for v in Y[s]); m = sum(len(Y[s]) for s in Y if s != W)
print(f"{W} against the other nine, typically at 1,000+: {a} of {n} against {c} of {m}, Fisher p = {fisher(a, n - a, c, m - c):.2f}")
nw = [v for v in Y[W] if v['new']]; ot = [v for s in Y if s != W for v in Y[s] if v['new']]; g = o.goal; print(f"new channels at 800 subs and 3,200 hours: {sum(map(g, nw))} of {len(nw)} against {sum(map(g, ot))} of {len(ot)}, Fisher p = {fisher(sum(map(g, nw)), len(nw) - sum(map(g, nw)), sum(map(g, ot)), len(ot) - sum(map(g, ot))):.2f}")
A = [(max(v['share'], key=v['share'].get), v) for v in t.C.values() if v['share'] and max(v['share'].values()) >= 0.4 and len(v['by'][max(v['share'], key=v['share'].get)]) >= 1]
print(f"\none-state channels found in all 50 states: {len(A)} | first listed long video under two months old: {sum(v['new'] for _, v in A)} ({sum(v['new'] for _, v in A) / len(A):.0%})")
for lo, hi, lab in ((0, 20, 'about 3 weeks or less'), (21, 59, '3 weeks to 2 months'), (60, 119, '2 to 4 months'), (120, 9999, 'over 4 months')):
    x = [(s, v) for s, v in A if v['oldest'] is not None and lo <= v['oldest'] <= hi and s != 'Alaska']; print(f"   {lab:22} {len(x):>3} channels | typically at 1,000+ {pct(sum(good(s, v) for s, v in x), len(x))}")
T = {'local food (steakhouses, eateries, diners)': r"steakhouse|eater(y|ies)|diner|restaurant|buffet|supper|pizza|burger|seafood|sandwich|foods?\b|baker|bbq|meat market", 'dying, empty or ghost towns': r"dying|ghost town|vanish|empty|disappearing|leaving|fleeing|nobody lives|no one wants|drying up", 'worst, hated or dangerous towns': r"worst|hated|dangerous|ugly|avoid|warn", 'snobbiest or redneck towns': r"snob|redneck", 'forbidden or sealed places': r"forbidden|not allowed|sealed|never enter", 'mob, outlaws and gangsters': r"\bmob\b|mafia|gangster|outlaw|moonshin", 'shops, chains and things that disappeared': r"that disappeared|1970s|1960s|grew up|remember|used to|department store|grocery", 'haunted or creepy places': r"haunt|creep|ghosts?\b(?! town)|cursed", 'cheap or best towns to retire': r"retire|cheap|afford|best places to live|hate crowds|move to|off.grid", 'history of one place or event': r"rise and fall|what happened to|why did|the story|disaster|engineering", 'land laws and rules': r"your own land|laws?\b|illegal|rules"}
print('\ntopics: how often a video beats its own channel\'s middle video (each channel counted once per topic; videos 7+ days old, channels with 6+ videos)')
rows = []
for k, rx in T.items():
    q = []; big = 0
    for s, v in A:
        if s == 'Alaska' or len(v['by'][s]) < 6: continue
        base = med([r['views'] for r in v['by'][s]]); x = [r['views'] for r in v['by'][s] if re.search(rx, r['title'], re.I)]
        if x and base >= 200: q.append(med(x) / base); big += max(x) >= 10000
    w = sum(i > 1 for i in q); l = sum(i < 1 for i in q); rows.append((med(q), k, w, w + l, len(q), big))
for r, k, w, tot, n, big in sorted(rows, reverse=True): print(f"   {k:44} middle lift {r:4.2f}x | beats it on {pct(w, tot):32} | channels with one at 10,000+ {big} of {n}")
print('\nMinnesota, best videos on one-state channels'); L = sorted([(r['views'], r['title'], v['name'], v['subs']) for v in Y[W] for r in v['by'][W]], reverse=True)
for a, b, c, d in L[:16]: print(f"   {a:>8,.0f} | {c[:22]:22} {d:>6,.0f} subs | {b[:95]}")
