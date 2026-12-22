#!/usr/bin/env python3
"""Score the states by the rule in README.md. No network access.

    python3 analyze.py 1            # all 50 states
    python3 analyze.py 2            # the finalists, on channels not read before
    python3 analyze.py list Texas   # the channels and videos behind one state (both stages)"""
import json, os, statistics as st, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT); sys.path[:0] = [HERE, os.path.join(NOTES, 'Niche that lasts', 'scripts')]
from analyze_stage import load, age_low, wilson, pct
import states
med = lambda x: st.median(x) if x else 0
def read(stage):
    C = {}
    for c, v in load(os.path.join(OUT, f'stage{stage}_channels.jsonl')).items():
        if not v['loaded'] or not v['rows'] or not v['english']: continue
        v['by'] = {}
        for r in v['rows']:
            s = states.state(r['title']); age = age_low(r['age'])
            if s and states.counts(r['title']) and r['min'] >= 15 and age is not None and 7 <= age <= 365: v['by'].setdefault(s, []).append(r)
        v['share'] = {s: sum(states.state(r['title']) == s for r in v['rows']) / len(v['rows']) for s in v['by']}
        if v['by']: C[c] = v
    return C
def before(stage):
    """Channels read before this stage: every earlier round, plus this comparison's earlier stages."""
    s = set(); later = {f'stage{i}_channels.jsonl' for i in range(int(stage), 9)}
    for root, _, fs in os.walk(NOTES):
        for f in fs:
            if f.endswith('.jsonl') and 'channel' in f and not (os.path.abspath(root) == OUT and f in later): s |= {json.loads(l).get('channel_id') for l in open(os.path.join(root, f))}
    return s
def score(C, names):
    R = {}
    for s in names:
        small = [v for v in C.values() if s in v['by'] and v['subs'] < 20000]; k = sum(med([r['views'] for r in v['by'][s]]) >= 1000 for v in small); h = sum(max(r['views'] for r in v['by'][s]) >= 10000 for v in small)
        pull = [med([r['views'] for r in v['by'][s]]) / m for v in C.values() if s in v['by'] and len(v['by']) >= 3 and (m := med([r['views'] for l in v['by'].values() for r in l])) > 0]
        R[s] = dict(n=len(small), k=k, h=h, odds=wilson(k, len(small))[0], hits=wilson(h, len(small))[0], pull=med(pull), np=len(pull), crowd=sum(v['share'][s] >= 0.4 for v in small), won=sum(v['share'][s] >= 0.4 and med([r['views'] for r in v['by'][s]]) >= 1000 for v in small), typical=med([med([r['views'] for r in v['by'][s]]) for v in small]))
    ok = [s for s in names if R[s]['n'] >= 8 and R[s]['np'] >= 4]
    for m in ('odds', 'hits', 'pull'):
        for i, s in enumerate(sorted(ok, key=lambda s: -R[s][m]), 1): R[s]['r_' + m] = i
    for s in ok: R[s]['score'] = (R[s]['r_odds'] + R[s]['r_hits'] + R[s]['r_pull']) / 3
    return R, ok
def table(R, ok):
    print(f"{'state':15} {'score':>5} | {'odds: small channels typically at 1,000+':42} | {'hits: any at 10,000+':34} | {'pull':>5} (channels) | mostly this state: channels, of them at 1,000+ | middle small channel")
    for s in sorted(R, key=lambda s: R[s].get('score', 999)):
        r = R[s]; print(f"{s:15} {r.get('score', 0) or '-':>5.4} | {pct(r['k'], r['n']):42} | {pct(r['h'], r['n']):34} | {r['pull']:5.2f} ({r['np']:>2})       | {r['crowd']:>3}, {r['won']:>2} | {r['typical']:>7,.0f}")
if __name__ == '__main__':
    if sys.argv[1] == 'list':
        C = read('1')
        if os.path.exists(os.path.join(OUT, 'stage2_channels.jsonl')): C.update(read('2'))
        s = sys.argv[2]
        for v in sorted([v for v in C.values() if s in v['by']], key=lambda v: -med([r['views'] for r in v['by'][s]])):
            b = max(v['by'][s], key=lambda r: r['views']); print(f"{med([r['views'] for r in v['by'][s]]):>9,.0f} on {len(v['by'][s]):>2} | {v['subs']:>8,.0f} subs | {v['share'][s]:4.0%} this state | oldest listed {v['oldest'] or 0:>4}d | {len(v['rows']):>2} vids | {v['name'][:26]:26} | {b['views']:>9,.0f} {b['title'][:88]}")
        sys.exit()
    C = read(sys.argv[1]); names = states.STATES
    if sys.argv[1] == '2':
        from finalists import SEARCHES
        names = list(SEARCHES); old = before('2'); n = len(C); C = {c: v for c, v in C.items() if c not in old}; print(f'{n - len(C)} channels read before and left out')
    print(f"channels with a video that counts: {len(C)} | videos {sum(len(l) for v in C.values() for l in v['by'].values()):,}\n"); R, ok = score(C, names); table(R, ok)
