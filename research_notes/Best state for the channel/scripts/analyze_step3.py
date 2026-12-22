#!/usr/bin/env python3
"""Step 3: one-state channels in ten states. 'blind' lists the channels to sort, without views. No network access."""
import csv, os, random, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze as z, one_state as o
from step3 import SEARCHES
from analyze_stage import wilson, pct
med, goal = o.med, o.goal; A = z.read('3'); C = {**o.C, **{c: v for c, v in A.items() if c not in o.C}}; fresh = set(A) - set(o.C) - z.before('3')
P = os.path.join(z.OUT, 'one_state_blind.csv'); mk = {r['channel_id']: r['makeable'] for r in csv.DictReader(open(P))} if os.path.exists(P) else {}
G = {s: [v for v in C.values() if v['share'].get(s, 0) >= 0.4 and len(v['by'][s]) >= 3 and not v['prior']] for s in SEARCHES}
if __name__ == '__main__':
    if sys.argv[1:] == ['blind']:
        L = [(s, v) for s in G for v in G[s] if v['id'] not in mk]; random.Random(3).shuffle(L); L.sort(key=lambda x: x[0])
        for s, v in L:
            t = [r['title'] for r in v['rows']]; k = len(t); print(f"{v['id']} | {s} | {med([r['min'] for r in v['rows']]):.0f}m | {v['name']} | {t[0][:58]} / {t[k // 3][:58]} / {t[2 * k // 3][:58]} | ")
        sys.exit()
    good = lambda s, v: med([r['views'] for r in v['by'][s]]) >= 1000; Y = {s: [v for v in G[s] if mk.get(v['id']) == 'yes'] for s in G}
    f = [(s, v) for s in Y for v in Y[s] if v['id'] in fresh]; avg = sum(good(s, v) for s, v in f) / max(len(f), 1); print(f"channels found only in step 3: {len(f)}, average of the ten states {avg:.0%}\n")
    print('state | typically at 1,000+, all found | found only in step 3 | new at 800 subs and 3,200 hours | second month | any video at 10,000+ | middle channel')
    for s in sorted(Y, key=lambda s: -wilson(sum(good(s, v) for v in Y[s]), len(Y[s]))[0]):
        x = Y[s]; q = [v for v in x if v['id'] in fresh]; n = [v for v in x if v['new']]; m = [v for v in n if v['oldest'] > 31]; c = 'not checked' if len(q) < 4 else 'holds' if sum(good(s, v) for v in q) / len(q) >= avg else 'does not hold'
        print(f"{s:12} | {pct(sum(good(s, v) for v in x), len(x)):31} | {sum(good(s, v) for v in q)} of {len(q)} {c:13} | {sum(map(goal, n)):>2} of {len(n):>2} | {sum(map(goal, m))} of {len(m):>2} | {sum(v['best'] >= 10000 for v in x):>2} | {med([med([r['views'] for r in v['by'][s]]) for v in x]):>7,.0f}")
    if 'list' in sys.argv:
        for s in sys.argv[2:]:
            print('\n##', s)
            for v in sorted(Y[s], key=lambda v: -med([r['views'] for r in v['by'][s]])):
                b = sorted(v['by'][s], key=lambda r: -r['views'])[:2]; print(f"{'*' if v['new'] and goal(v) else ' '} {med([r['views'] for r in v['by'][s]]):>7,.0f} | {v['subs']:>6,.0f} subs | {v['oldest'] or 0:>4}d | {len(v['rows']):>2} vids | {med([r['min'] for r in v['rows']]):>3.0f}m | {v['name'][:24]:24} | " + ' / '.join(f"{r['views']:,.0f} {r['title'][:72]}" for r in b))
