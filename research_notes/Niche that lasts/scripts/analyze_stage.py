#!/usr/bin/env python3
"""Apply the tests in README.md to stage 1 or stage 2. No network access.

    python3 analyze_stage.py 1
    python3 analyze_stage.py 2"""
import csv, datetime as dt, json, math, os, re, statistics as st, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.dirname(HERE); NOTES = os.path.dirname(DATA); sys.path.insert(0, HERE)
from niches import NEW, OLD, FICTION
WORDS = {**{n: rx for n, (qs, rx) in NEW.items()}, **OLD}
ns = {}; exec(open(os.path.join(NOTES, 'Niche reconfirmation', 'scripts', 'analyze_recheck.py')).read().split('day1 = load(')[0].replace('HERE = os.path.dirname(os.path.abspath(__file__))', f"HERE = {os.path.join(NOTES, 'Niche reconfirmation', 'scripts')!r}"), ns)
load, num, age_low = ns['load'], ns['num'], ns['age_low']
med = lambda v: int(st.median(v)) if v else 0
def wilson(k, n):
    if not n: return 0, 1
    z = 1.96; p = k / n; c = p + z * z / 2 / n; h = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n); return (c - h) / (1 + z * z / n), (c + h) / (1 + z * z / n)
def pct(k, n): lo, hi = wilson(k, n); return f"{k} of {n} ({100 * k / n:.0f}%, 95% {100 * lo:.0f}-{100 * hi:.0f})" if n else '0 of 0'
iso = lambda s: dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
def clock(s): return dt.datetime.strptime(s[:16], '%Y-%m-%d %H:%M').replace(tzinfo=dt.timezone.utc)
def read(stage):
    p = os.path.join(DATA, f'stage{stage}_channels.jsonl'); base = load(p); out = {}
    for line in open(p):
        d = json.loads(line); c = d['channel_id']
        if not d['loaded'] or not d['uploads'] or c not in base: continue
        v = dict(base[c]); t = [r['title'] for r in v['rows']]
        if not t: continue
        v['niches'] = [n for n in d['niches'] if sum(bool(WORDS[n].search(x)) for x in t) / len(t) >= 0.3]
        v['fiction'] = sum(bool(FICTION.search(x)) for x in t) / len(t) >= 0.3
        f = d.get('feed'); v['feed'] = f; long = [r for r in v['rows'] if r['min'] >= 4]
        v['account'] = (clock(f['fetched_utc']) - iso(f['created'])).days if f and f['created'] else None
        oldest = age_low(v['rows'][-1]['age']) or 0; start = oldest
        if len(v['rows']) >= 30: start = max(oldest, oldest * max(num(d['videos'] or ''), 30) / len(v['rows']))
        v['start'] = min(start, v['account']) if v['account'] is not None else start
        page = [r['views'] for r in long if 2 <= (age_low(r['age']) or 0) <= 30]
        fd = [u['views'] for u in f['uploads'] if not u['short'] and 2 <= (clock(f['fetched_utc']) - iso(u['published'])).total_seconds() / 86400 <= 30] if f else []
        v['recent'] = fd if len(fd) >= len(page) else page
        v['typical'] = med(v['recent']) if len(v['recent']) >= 3 else None
        v['older'] = 120 <= v['start'] <= 1095
        v['usable'] = v['english'] and not v['fiction'] and bool(v['niches'])
        out[c] = v
    return out
def lasting(vs): return [v for v in vs if v['usable'] and v['older'] and v['typical'] is not None]
def starters(vs): return [v for v in vs if v['usable'] and v['new'] and not v['prior']]
def table(C, names):
    rows = []
    for n in names:
        x = [v for v in C.values() if n in v['niches']]; l = lasting(x); s = starters(x); k = sum(v['typical'] >= 1000 for v in l)
        rows.append((wilson(k, len(l))[0] if l else 0, n, x, l, s, k))
    rows.sort(key=lambda r: (-r[0], r[1])); print(f"{'niche':40} {'older channels typically at 1,000+':36} {'at 10,000+':>10} {'typical':>9} | new channels past both lines")
    for lo, n, x, l, s, k in rows: print(f"{n:40} {pct(k, len(l)):36} {sum(v['typical'] >= 10000 for v in l):>10} {med([v['typical'] for v in l]):>9,} | {pct(sum(v['both'] for v in s), len(s))}")
    return rows
if __name__ == '__main__':
    stage = sys.argv[1]; C = read(stage)
    if stage == '2':
        earlier = set(read('1'))
        for root, _, fs in os.walk(NOTES):
            if os.path.abspath(root) == DATA: continue
            for f in fs:
                if f.startswith('channel_snapshots') and f.endswith('.jsonl'): earlier |= {json.loads(l)['channel_id'] for l in open(os.path.join(root, f))}
        skipped = sum(c in earlier for c in C); C = {c: v for c, v in C.items() if c not in earlier}; print('read before and left out:', skipped)
    print(f"channels {len(C)} | in a niche, English, not fiction {sum(v['usable'] for v in C.values())} | older {len(lasting(C.values()))} | new {len(starters(C.values()))}\n")
    names = sorted({n for v in C.values() for n in v['niches']}); rows = table(C, names)
    allv = list(C.values()); l = lasting(allv); print(f"{'all together':40} {pct(sum(v['typical'] >= 1000 for v in l), len(l)):36} {sum(v['typical'] >= 10000 for v in l):>10} {med([v['typical'] for v in l]):>9,} | {pct(sum(v['both'] for v in starters(allv)), len(starters(allv)))}")
    if stage == '2':
        rev = os.path.join(DATA, 'makeable_blind.csv'); mk = {r['channel_id']: r['makeable'] for r in csv.DictReader(open(rev))} if os.path.exists(rev) else {}
        print('\nTEST 1b. ONLY CHANNELS A FACELESS CREATOR COULD MATCH (sorted without seeing views)')
        for lo, n, x, l, st1, k in rows:
            y = [v for v in l if mk.get(v['id']) == 'yes']; print(f"   {n:38} {pct(sum(v['typical'] >= 1000 for v in y), len(y)):32} | 10,000+ {sum(v['typical'] >= 10000 for v in y):>2} | typical {med([v['typical'] for v in y]):>7,} | not matchable {sum(mk.get(v['id']) == 'no' for v in l)}, unsorted {sum(v['id'] not in mk for v in l)}")
        print('\nTEST 2. FOLLOW-UP (channels under three years old behind a video posted 4 to 12 months ago; "stopped" means no long upload in the last 30 days)')
        old = {}
        for r in csv.DictReader(open(os.path.join(DATA, 'stage2_searches.csv'))):
            m = re.search(r'(\d+)\s*mo', r['age_label'])
            if r['filter'].startswith('uploaded this year') and m and 4 <= int(m.group(1)) <= 12: old.setdefault(r['niche'], set()).add(r['channel_id'])
        for n in names:
            y = [C[c] for c in old.get(n, ()) if c in C and C[c]['english'] and not C[c]['fiction'] and n in C[c]['niches'] and C[c]['start'] <= 1095]
            ok = [v for v in y if v['recent'] and med(v['recent']) >= 1000]; z = [v for v in y if mk.get(v['id']) == 'yes']
            print(f"   {n:38} still uploading and at 1,000+: {pct(len(ok), len(y)):32} | stopped {sum(not v['recent'] for v in y)} | under 1,000 {sum(bool(v['recent']) and med(v['recent']) < 1000 for v in y)}")
        jb = os.path.join(DATA, 'join_button.csv')
        if os.path.exists(jb):
            J = {r['channel_id']: r['join_button_shown'] for r in csv.DictReader(open(jb))}; print('\nTEST 3. PAYMENT (Join button on older channels with 1,000+ subscribers)')
            for lo, n, x, l, st1, k in rows:
                y = [v for v in l if v['subs'] >= 1000 and v['id'] in J]; z = [v for v in y if mk.get(v['id']) == 'yes']
                print(f"   {n:38} {pct(sum(J[v['id']] == 'yes' for v in y), len(y)):32} | matchable channels only {pct(sum(J[v['id']] == 'yes' for v in z), len(z))}")
        first = read('1'); print('\nTEST 5. START (new channels past 1,000 subscribers and 4,000 estimated hours, both stages)')
        for lo, n, x, l, st1, k in rows:
            y = {v['id']: v for v in starters([v for v in list(first.values()) + list(C.values()) if n in v['niches']])}.values(); print(f"   {n:38} {pct(sum(v['both'] for v in y), len(y)):32} | with a 10,000-view video {sum(v['best'] >= 10000 for v in y)}")
    if len(sys.argv) > 2:
        for n in sys.argv[2:]:
            for lo, m, x, l, s, k in rows:
                if m.startswith(n):
                    print(f'\n## {m}: older channels')
                    for v in sorted(l, key=lambda v: -v['typical']): print(f"  {v['typical']:>9,} typical over {len(v['recent']):>2} | {v['subs']:>9,.0f} subs | started ~{v['start'] / 30:4.0f} mo ago | {med([r['min'] for r in v['rows']]):>3}m | {v['name'][:24]:24} | {v['rows'][0]['title'][:62]} / {v['rows'][len(v['rows']) // 2]['title'][:62]}")
