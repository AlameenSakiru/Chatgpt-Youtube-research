#!/usr/bin/env python3
"""Apply the rule in README.md to the fresh test.

    python3 analyze_fresh.py blind     # channels to sort by hand: no views, no subscribers, random order
    COHORT_DIR=/some/cache python3 analyze_fresh.py join     # Join button check, needs the network; writes join_button.csv
    python3 analyze_fresh.py           # the results"""
import csv, json, os, random, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT); LAST = os.path.join(NOTES, 'Niche that lasts')
sys.path[:0] = [HERE, os.path.join(LAST, 'scripts')]
import analyze_stage as a
from stage3 import SEARCHES, WORDS
def seen():
    s = set()
    for root, _, fs in os.walk(NOTES):
        for f in fs:
            if f.endswith('.jsonl') and (f.startswith('channel_snapshots') or f in ('stage1_channels.jsonl', 'stage2_channels.jsonl', 'discovery_channels.jsonl')):
                s |= {json.loads(l)['channel_id'] for l in open(os.path.join(root, f))}
    return s
def fresh():
    tmp = tempfile.mkdtemp(); os.symlink(os.path.join(OUT, 'fresh_channels.jsonl'), os.path.join(tmp, 'stage3_channels.jsonl'))
    a.DATA, keep = tmp, a.DATA; a.WORDS, words = WORDS, a.WORDS; C = a.read('3'); a.DATA = keep; a.WORDS = words
    old = seen(); C = {c: v for c, v in C.items() if c not in old}
    for v in C.values(): v['min'] = a.med([r['min'] for r in v['rows']])
    return C, len(old)
C, nold = fresh(); week, follow = {}, {}
for r in csv.DictReader(open(os.path.join(OUT, 'fresh_searches.csv'))):
    if r['filter'].startswith('this week'): week.setdefault(r['niche'], set()).add(r['channel_id'])
    else:
        m = re.search(r'(\d+)\s*mo', r['age_label'])
        if m and 4 <= int(m.group(1)) <= 12: follow.setdefault(r['niche'], set()).add(r['channel_id'])
ok = lambda c, n: c in C and C[c]['usable'] and n in C[c]['niches'] and C[c]['min'] >= 20
NEW = {n: [C[c] for c in week.get(n, ()) if ok(c, n) and C[c]['new'] and not C[c]['prior']] for n in SEARCHES}
OLD = {n: a.lasting([C[c] for c in week.get(n, ()) if ok(c, n)]) for n in SEARCHES}
FOL = {n: [C[c] for c in follow.get(n, ()) if ok(c, n) and C[c]['start'] <= 1095] for n in SEARCHES}
up = lambda v: bool(v['recent']) and a.med(v['recent']) >= 1000
goal = lambda v: v['subs'] >= 800 and v['hours'] >= 3200
P = os.path.join(OUT, 'makeable_blind.csv'); mk = {r['channel_id']: r['makeable'] for r in csv.DictReader(open(P))} if os.path.exists(P) else {}
def blind():
    L = {v['id']: (n, v) for n in SEARCHES for v in OLD[n] + FOL[n] if v['id'] not in mk}; L = list(L.values()); random.Random(11).shuffle(L); L.sort(key=lambda x: x[0])
    for n, v in L:
        t = [r['title'] for r in v['rows']]; k = len(t); d = next((u['description_start'] for u in (v['feed'] or {'uploads': []})['uploads'] if u['description_start']), '').replace('\n', ' ')
        print(f"{v['id']} | {n[:9]} | {v['min']}m | {v['name']} | {t[0][:62]} / {t[k // 3][:62]} / {t[2 * k // 3][:62]} | {d[:110]}")
def join():
    B = os.environ['COHORT_DIR']; os.makedirs(B + '/home', exist_ok=True); ctl = 'UCsXVk37bltHxD1rDPwtNM8Q'; todo = sorted({v['id'] for l in OLD.values() for v in l if v['subs'] >= 1000})
    def page(c):
        p = f'{B}/home/{c}.html'
        if not os.path.exists(p): subprocess.run(['curl', '-sS', '-L', '-m', '40', '-H', 'Accept-Language: en-US,en;q=0.9', '-o', p, f'https://www.youtube.com/channel/{c}?hl=en&gl=US']); time.sleep(1.2)
        h = open(p, encoding='utf-8', errors='replace').read(); m = re.search(r'var ytInitialData = (\{.*?\});</script>', h, re.S) or re.search(r'<script[^>]*id="[^"]*initial-data[^"]*"[^>]*>(.*?)</script>', h, re.S)
        if not m: return c, 'page did not load'
        head = json.dumps(json.loads(m.group(1)).get('header', {})); return c, 'yes' if re.search(r'"title": "Join"', head) or 'sponsorships' in head else 'no'
    with ThreadPoolExecutor(5) as ex: res = list(ex.map(page, [ctl] + todo))
    with open(os.path.join(OUT, 'join_button.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['channel_id', 'channel', 'subscribers', 'join_button_shown'])
        for c, j in res: w.writerow([c, 'control: Kurzgesagt' if c == ctl else C[c]['name'], '' if c == ctl else int(C[c]['subs']), j])
    print('checked', len(todo), '| Join', sum(j == 'yes' for _, j in res[1:]), '| did not load', sum(j.startswith('page') for _, j in res), '| control', res[0][1])
def report():
    J = {r['channel_id']: r['join_button_shown'] for r in csv.DictReader(open(os.path.join(OUT, 'join_button.csv')))}
    print(f'fresh channels {len(C)}, after leaving out any of the {nold} read before; typical video 20 minutes or more\n'); rank = []
    for n in SEARCHES:
        x, o, f = NEW[n], OLD[n], FOL[n]; o2 = [v for v in o if mk.get(v['id']) == 'yes']; f2 = [v for v in f if mk.get(v['id']) == 'yes']; j = [v for v in o if v['subs'] >= 1000 and J.get(v['id']) in ('yes', 'no')]; good = [v for v in o if up(v)]; gm = [v for v in good if mk.get(v['id']) == 'yes']
        T = [(sum(map(goal, x)), len(x), .20), (sum(map(up, o2)), len(o2), .50), (sum(map(up, f2)), len(f2), .40), (sum(J[v['id']] == 'yes' for v in j), len(j), .25)]
        r = [b >= 12 and k / b >= m for k, b, m in T] + [len(gm) >= 5 and len(gm) / max(len(good), 1) >= .5]; lo = a.wilson(*T[0][:2])[0] + a.wilson(*T[1][:2])[0]
        rank.append((r[0] and sum(r) >= 4, sum(r), lo, n)); z = [v for v in x if v['oldest'] > 31]
        print(f"## {n}: {sum(r)} of 5{'  MEETS THE GOAL' if rank[-1][0] else ''}")
        for lab, (k, b, m), q in zip(('1 starts fast', '2 keeps its views', '3 lasts', '4 gets paid'), T, r): print(f"   {'PASS' if q else 'short' if b < 12 else 'fail':5} {lab:18} {a.pct(k, b):34} mark {m:.0%}")
        print(f"   {'PASS' if r[4] else 'fail':5} {'5 you can make it':18} {len(gm)} of {len(good)} lasting channels are matchable")
        print(f"         new channels 32 to 59 days old at 80% of the numbers: {a.pct(sum(map(goal, z)), len(z))} | full 1,000 and 4,000: {a.pct(sum(v['both'] for v in x), len(x))} | any video over 1,000 views: {sum(v['best'] >= 1000 for v in x)} | typical view count, matchable older: {a.med([v['typical'] for v in o2]):,} | follow-up stopped: {sum(not v['recent'] for v in f2)}\n")
    print('ranking:'); [print('  ', 'meets' if g else 'no   ', s, f'{l:.2f}', n) for g, s, l, n in sorted(rank, reverse=True)]
if __name__ == '__main__': {'blind': blind, 'join': join}.get((sys.argv[1:] or [''])[0], report)()
