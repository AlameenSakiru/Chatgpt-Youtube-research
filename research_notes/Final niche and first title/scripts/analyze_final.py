#!/usr/bin/env python3
"""Rebuild every number in reports/Final niche and first title.md from the raw files. No network access needed.

    python3 analyze_final.py

Reads channel_snapshots_final.jsonl, search_results_final.csv, channel_feeds.jsonl and membership_button_final.csv (this
folder) and the raw files of the four earlier studies. Definitions are the earlier studies' (see analyze_recheck.py) plus
those fixed in ../README.md before the data was read."""
import collections, csv, datetime as dt, json, os, re, statistics as st, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.dirname(HERE); NOTES = os.path.dirname(DATA)
STUDY = os.path.join(NOTES, 'Cross niche new channel study'); SETUP = os.path.join(NOTES, 'WWII Casebook setup review'); FIRST = os.path.join(NOTES, 'First video review'); RE = os.path.join(NOTES, 'Niche reconfirmation')
_ns = {'__file__': os.path.join(RE, 'scripts', 'analyze_recheck.py')}
exec(open(_ns['__file__']).read().split('day1 = load(')[0], _ns)
load, share, WAR, WAR2, PERSP, pct, med, num, age_low, wilson = (_ns[k] for k in 'load share WAR WAR2 PERSP pct med num age_low wilson'.split())
sys.path.insert(0, HERE)
from title_rule import ASKED, KNOWN, BIG
from repeats import group, key

FINAL = load(os.path.join(DATA, 'channel_snapshots_final.jsonl'))
EARLIER = [load(p) for p in (STUDY + '/channel_snapshots.jsonl', SETUP + '/channel_snapshots_day2.jsonl', SETUP + '/channel_snapshots_uploaded_today.jsonl', FIRST + '/channel_snapshots.jsonl', RE + '/channel_snapshots_recheck.jsonl', RE + '/channel_snapshots_runner_ups.jsonl')]
SEEN = set().union(*EARLIER)
OLD = {}
for e in EARLIER: OLD.update({k: v for k, v in e.items() if v['loaded'] and v['rows']})
NOWALL = dict(OLD); NOWALL.update({k: v for k, v in FINAL.items() if v['loaded'] and v['rows']})
S = list(csv.DictReader(open(os.path.join(DATA, 'search_results_final.csv'))))
FEED = {}
for line in open(os.path.join(DATA, 'channel_feeds.jsonl')):
    d = json.loads(line); FEED[d['channel_id']] = d
def when(s): return dt.datetime.fromisoformat(s)
def feed_now(d): return dt.datetime.strptime(d['fetched_utc'], '%Y-%m-%d %H:%M').replace(tzinfo=dt.timezone.utc)
def account_age(c): d = FEED.get(c); return (feed_now(d) - when(d['created'])).days if d and d['created'] else None
is_ww2 = lambda c: share(c, WAR) >= 0.5
is_test = lambda c: is_ww2(c) and share(c, PERSP) >= 0.3
def ups(c, k=None, lo=4): return [r for r in c['rows'] if r['min'] >= lo][::-1][:k]
fetched = sorted(c['fetched'] for c in FINAL.values() if c['loaded'])
print(f"DATA: {len(FINAL)} channel pages requested, {sum(c['loaded'] for c in FINAL.values())} loaded, {fetched[0]} to {fetched[-1]} UTC | {len({(r['part'], r['filter'], r['search_query']) for r in S})} searches | {len(FEED)} channel feeds")

# the counted, unbiased samples: "this week" and "today" searches only
hist = {r['channel_url'].rsplit('/', 1)[1]: r for r in csv.DictReader(open(STUDY + '/history_new_channels.csv')) if r['topic_group'] == 'World War 2 era'}
s1 = {c: EARLIER[0][c] for c in hist}
s2 = {k: v for k, v in EARLIER[2].items() if v['new'] and is_ww2(v) and k not in s1}
s3 = {r['channel_id']: EARLIER[4][r['channel_id']] for r in csv.DictReader(open(RE + '/third_sample_channels.csv')) if r['world_war_2_channel'] == 'True' and r['channel_id'] not in s1 and r['channel_id'] not in s2}
fresh_ids = {r['channel_id'] for r in S if r['part'] == 'fresh' and r['channel_id'] and WAR2.search(r['video_title'])}
s4 = {c: FINAL[c] for c in fresh_ids if c in FINAL and FINAL[c]['loaded'] and FINAL[c]['new'] and is_ww2(FINAL[c]) and c not in s1 and c not in s2 and c not in s3}
POOL = {**s1, **s2, **s3, **s4}
print(f"\nPOOLED NEW WORLD WAR 2 CHANNELS from 'this week' or 'today' searches: first study {len(s1)}, uploaded today {len(s2)}, third sample {len(s3)}, tonight {len(s4)} | together {len(POOL)}")
testimony = {c for c, v in POOL.items() if (hist[c]['title_style'].startswith('Testimony') if c in hist else is_test(v))}
for lab, ids in (('testimony titles', testimony), ('topic titles', set(POOL) - testimony), ('any World War 2', set(POOL))):
    print(f"   {lab:18} passed both, as first measured: {pct(sum(POOL[c]['both'] for c in ids), len(ids))} | tonight's sample alone {sum(POOL[c]['both'] for c in ids if c in s4)} of {sum(c in s4 for c in ids)} | as last read: {sum(NOWALL[c]['both'] for c in ids)} of {len(ids)}")
print('   EXTRA. the first study is where this style was first noticed, so its rate is flattered. Without it (added after the rule was set):')
for lab, ids in (('testimony titles', testimony), ('topic titles', set(POOL) - testimony)):
    x = [c for c in ids if c not in s1]; print(f"      {lab:18} first study {pct(sum(POOL[c]['both'] for c in ids if c in s1), sum(c in s1 for c in ids))} | the three later samples {pct(sum(POOL[c]['both'] for c in x), len(x))}")
TEST_RATE = sum(POOL[c]['both'] for c in testimony) / len(testimony)

# ------------------------------------------------------------------ 1
print('\nTEST 1. AGAINST OTHER NICHES (new English channels from "this week" searches; best format against best format)')
FORMATS = {'testimony': PERSP, 'why or real reason': re.compile(r"\bwhy\b|real reason", re.I), 'how': re.compile(r"^how\b|\bhow (to|a|the|did|one)\b", re.I), 'numbered list': re.compile(r"^(top )?\d{1,3}\s+[a-z]|\b\d{1,2} (things|signs|facts|reasons|ways|habits|stars|actors|actresses|most|worst)\b", re.I),
           'then and now, what happened to': re.compile(r"then (and|&|vs\.?) now|what happened to|whatever happened|before and after|where are they", re.I), 'secret or truth': re.compile(r"\bsecrets?\b|\btruth\b|\bhidden\b|\bexposed\b|never told|untold|nobody (knows|talks|told)", re.I),
           'full documentary': re.compile(r"documentary|full (story|film|movie|episode)|entire (history|story)", re.I), 'comparison': re.compile(r"\bvs\.?\b|\bversus\b|compared", re.I), 'speaking to "you"': re.compile(r"\byou\b|\byour\b|you're", re.I)}
LEN = {'under 8 min': (0, 8), '8 to 20 min': (8, 20), '20 to 60 min': (20, 60), 'over 60 min': (60, 9999)}
niches = {}
rr = list(csv.DictReader(open(RE + '/search_results_runner_ups.csv'))); SR = {r['niche']: {x['channel_id'] for x in rr if x['niche'] == r['niche'] and x['channel_id']} for r in rr}
RU = EARLIER[5]
ALIAS = {}
for part in dict.fromkeys(r['part'] for r in S if r['part'].startswith('niche: ')):
    n = part[7:]; ids = {r['channel_id'] for r in S if r['part'] == part and r['channel_id']}
    snap = {c: FINAL[c] for c in ids if c in FINAL and FINAL[c]['loaded']}
    for m, mids in SR.items():
        if m == n:
            for c in mids:
                if c in RU and RU[c]['loaded'] and c not in snap: snap[c] = RU[c]
            ALIAS[n] = m
    niches[n] = {c: v for c, v in snap.items() if v['new'] and v['english'] and not (is_ww2(v) and n != 'Cold War and espionage testimony')}
print('   earlier runner-up samples added to:', ALIAS)
beat = []
def judge(lab, x):
    n = len(x); k = sum(c['both'] for c in x); r = k / n if n else 0; lo, hi = wilson(k, n); tlo, thi = wilson(sum(POOL[c]['both'] for c in testimony), len(testimony))
    flag = ''
    if n >= 10 and r >= TEST_RATE + 0.10: flag = ' <== BEATS BY A CLEAR MARGIN' + (' (ranges overlap)' if lo <= thi else ''); beat.append((lab, k, n))
    return f"passed {pct(k, n):30} | 10,000-view video {sum(c['best'] >= 10000 for c in x):>3} | median total views {med([c['views'] for c in x]):>7,}{flag}"
allother = {}
for n, x in sorted(niches.items(), key=lambda kv: -sum(c['both'] for c in kv[1].values()) / max(len(kv[1]), 1)):
    allother.update({c: v for c, v in x.items()})
    print(f"   {n:36} new channels {len(x):>3} | {judge(n, list(x.values()))}")
    best = []
    for f, rx in FORMATS.items():
        y = [c for c in x.values() if share(c, rx) >= 0.3]
        if len(y) >= 5: best.append((sum(c['both'] for c in y) / len(y), f, y))
    for f, (lo, hi) in LEN.items():
        y = [c for c in x.values() if lo <= st.median([r['min'] for r in c['rows']]) < hi]
        if len(y) >= 5: best.append((sum(c['both'] for c in y) / len(y), f, y))
    for r, f, y in sorted(best, key=lambda b: -b[0])[:3]: print(f"        {f:34} n={len(y):>3} | {judge(n + ' / ' + f, y)}")
print(f"   all sixteen niches together: {judge('all niches', list(allother.values()))}")
print('   formats across all sixteen niches:')
for f, rx in FORMATS.items(): print(f"        {f:34} n={sum(share(c, rx) >= 0.3 for c in allother.values()):>3} | {judge('all niches / ' + f, [c for c in allother.values() if share(c, rx) >= 0.3])}")
for f, (lo, hi) in LEN.items(): y = [c for c in allother.values() if lo <= st.median([r['min'] for r in c['rows']]) < hi]; print(f"        {f:34} n={len(y):>3} | {judge('all niches / ' + f, y)}")
print('   new channels past both lines in other niches:')
for c in sorted([c for c in allother.values() if c['both']], key=lambda c: -c['views']): print(f"        {c['name'][:28]:28} {c['subs']:>7,} subs | {c['views']:>10,} views | {len(c['rows']):>2} videos | {next(n for n in niches if c['id'] in niches[n])[:26]:26} | {c['rows'][-1]['title'][:70]}")
t1_ok = not beat
print(f"   testimony pooled rate {100 * TEST_RATE:.0f}%. Beaten by a clear margin: {beat or 'none'} -> TEST 1 {'PASS' if t1_ok else 'FAIL'}")

# ------------------------------------------------------------------ 2
print('\nTEST 2. FIRST UPLOADS (new testimony channels, long uploads two days old or more)')
def first3(ids):
    out = []
    for c in ids:
        v = NOWALL[c] if NOWALL[c]['new'] or c not in s1 else POOL[c]
        x = [r['views'] for r in ups(v, 3) if (age_low(r['age']) or 0) >= 2]
        if x: out.append((max(x), len(x), v['name'], [r['views'] for r in ups(v, 3)]))
    return out
for lab, ids in (('testimony titles', testimony), ('topic titles', set(POOL) - testimony)):
    x = first3(ids); print(f"   {lab:18} a 10,000-view video in the first three: {pct(sum(i[0] >= 10000 for i in x), len(x))} | 1,000+ {sum(i[0] >= 1000 for i in x)} of {len(x)} | on the first upload alone {sum(i[3][0] >= 10000 for i in x)}")
x = first3(testimony); t2_ok = sum(i[0] >= 10000 for i in x) / len(x) >= 0.25
for i in sorted(x, reverse=True): print(f"        {i[2][:28]:28} {i[3]}")
print(f"   -> TEST 2 {'PASS' if t2_ok else 'FAIL'}")

print('\nEXTRA. IS THE WINDOW CLOSING? (the pooled channels by when they began uploading; added after the rule was set, so it does not count towards the decision)')
def began(c):
    d = FEED.get(c)
    if d and 0 < len(d['uploads']) < 15: return (feed_now(d) - min(when(u['published']) for u in d['uploads'])).days
    return age_low(NOWALL[c]['rows'][-1]['age']) or 0
def style_now(c): return c in testimony or (NOWALL[c]['rows'] and is_test(NOWALL[c]))
for lab, sel in (('testimony titles', style_now), ('topic titles', lambda c: not style_now(c))):
    for lo, hi in ((0, 15), (15, 30), (30, 999)):
        ids = [c for c in POOL if sel(c) and lo <= began(c) < hi]; x = first3(ids)
        if x: print(f"   {lab:18} began {'under 15' if hi == 15 else '15 to 29' if hi == 30 else '30 or more'} days ago: {len(x):>3} channels | a 10,000-view video in the first three {pct(sum(i[0] >= 10000 for i in x), len(x))} | passed both by now {sum(NOWALL[c]['both'] for c in ids)}")
won = [c for c in POOL if NOWALL[c]['both']]
b3 = first3(won); print(f"   channels in the pool past both lines by now: {len(won)} | with no 10,000-view video in their first three uploads: {sum(i[0] < 10000 for i in b3)} of {len(b3)} | with none over 1,000: {sum(i[0] < 1000 for i in b3)}")

# ------------------------------------------------------------------ 3
print('\nTEST 3. DURABILITY (testimony channels older than two months; uploads 2 to 30 days old, exact dates and views from the feed where available)')
# The feed gives exact dates and views but only the 15 latest uploads, Shorts included, so on a busy channel it covers a few days.
# The channel page lists up to 30 long videos with rounded ages. Each channel is read from whichever source covers more of the 30 days.
def by_feed(c):
    d = FEED.get(c)
    return [u['views'] for u in d['uploads'] if not u['short'] and 2 <= (feed_now(d) - when(u['published'])).total_seconds() / 86400 <= 30] if d else []
def by_page(c): return [r['views'] for r in ups(NOWALL[c]) if 2 <= (age_low(r['age']) or 0) <= 30]
def recent(c): f, g = by_feed(c), by_page(c); return f if len(f) >= len(g) else g
weekly = {r['channel_id'] for r in S if r['filter'].startswith('uploaded this week')} | set(POOL)
dur = []
for c, v in NOWALL.items():
    if not v['english'] or not is_test(v): continue
    a = account_age(c); oldest = min((age_low(r['age']) for r in v['rows'][-1:]), default=0) or 0
    if (a is not None and a > 61) or oldest >= 60:
        x = recent(c)
        if len(x) >= 3: dur.append((med(x), len(x), v['subs'], a, oldest, v['name'], c, sum(i >= 10000 for i in x), len(v['rows'])))
for r in sorted(dur, reverse=True): print(f"   {r[0]:>8,} typical recent views over {r[1]:>2} videos | {r[2]:>9,} subs | account {r[3] if r[3] is not None else '?':>5} days | oldest listed {int(r[4]):>4} days | 10,000+ videos {r[7]:>2} | {'this week' if r[6] in weekly else 'top results':11} | {r[5]}")
for lab, x in (('all', dur), ('under 100,000 subscribers', [r for r in dur if r[2] < 100000]), ('found in "this week" results', [r for r in dur if r[6] in weekly]), ('found in top results only', [r for r in dur if r[6] not in weekly])):
    print(f"   {lab:32} typical recent video at 1,000+: {pct(sum(r[0] >= 1000 for r in x), len(x))}")
t3_ok = bool(dur) and sum(r[0] >= 1000 for r in dur) / len(dur) >= 0.5
print(f"   -> TEST 3 {'PASS' if t3_ok else 'FAIL'}")
for lab, src in (('feed first, as the script was first written', lambda c: by_feed(c) or by_page(c)), ('channel page only', by_page)):
    y = [med(src(r[6])) for r in dur if len(src(r[6])) >= 3]; print(f"   the same test read another way, {lab}: {pct(sum(i >= 1000 for i in y), len(y))}")
up2 = [r for r in dur if r[4] >= 60]; print(f"   only channels that have themselves been uploading for two months or more: {pct(sum(r[0] >= 1000 for r in up2), len(up2))}")
print('   EXTRA. older small English channels in the other niches, found by "this week" searches, channel page only (added after the rule was set):')
def older(v): return v['english'] and v['subs'] < 100000 and v['rows'] and (age_low(v['rows'][-1]['age']) or 0) >= 60
def pg(v): return [r['views'] for r in ups(v) if 2 <= (age_low(r['age']) or 0) <= 30]
def dline(lab, vs): y = [med(pg(v)) for v in vs if len(pg(v)) >= 3]; print(f"      {lab:38} typical recent video at 1,000+: {pct(sum(i >= 1000 for i in y), len(y)):30} | median of medians {med(y) if y else 0:>7,}")
every = {}
for part in dict.fromkeys(r['part'] for r in S if r['part'].startswith('niche: ')):
    x = {r['channel_id']: FINAL[r['channel_id']] for r in S if r['part'] == part and r['channel_id'] in FINAL and FINAL[r['channel_id']]['loaded']}
    x = {c: v for c, v in x.items() if older(v) and not is_ww2(v)}; every.update(x); dline(part[7:], x.values())
dline('all sixteen niches', every.values())
dline('World War 2, "this week" searches', [FINAL[c] for c in {r['channel_id'] for r in S if r['part'] == 'fresh' and r['filter'].startswith('uploaded this week')} if c in FINAL and FINAL[c]['loaded'] and older(FINAL[c]) and is_ww2(FINAL[c])])
dline('every older World War 2 channel read', [v for v in FINAL.values() if v['loaded'] and older(v) and is_ww2(v)])
print('   the same measure by account age, all new and old World War 2 channels with a feed:')
for lab, sel in (('testimony titles', is_test), ('topic titles', lambda c: is_ww2(c) and not is_test(c))):
    for lo, hi in ((0, 31), (31, 62), (62, 365), (365, 99999)):
        x = [med(recent(c)) for c, v in NOWALL.items() if c in FEED and v['english'] and v['subs'] < 100000 and sel(v) and lo <= (account_age(c) if account_age(c) is not None else -1) < hi and len(recent(c)) >= 3]
        if x: print(f"      {lab:18} account {lo:>3} to {hi if hi < 9999 else 'more':>4} days | channels {len(x):>3} | typical recent video {med(x):>7,} | at 1,000+ {sum(i >= 1000 for i in x)} ({100 * sum(i >= 1000 for i in x) / len(x):.0f}%)")
print('   how old was the account when a channel began uploading? (new testimony channels that passed both)')
gap = [(account_age(c), NOWALL[c]['oldest'], NOWALL[c]['name']) for c in testimony if NOWALL[c]['both'] and account_age(c) is not None]
print('     ', ', '.join(f"{n}: account {a} days, uploads listed within {o} days" for a, o, n in sorted(gap)))

# ------------------------------------------------------------------ 4
print('\nTEST 4. IS IT FADING? (videos 1 to 3 days old, 4+ minutes)')
def young(snap, ids): return [r['views'] for c in ids if c in snap and snap[c]['loaded'] for r in snap[c]['rows'] if r['min'] >= 4 and age_low(r['age']) in (1, 2, 3)]
t1ids = {c for c in hist if hist[c]['title_style'].startswith('Testimony')}
res = {}
for lab, ids in (('testimony channels of the first study', t1ids), ('all 43 World War 2 channels of the first study', set(hist)), ('all pooled testimony channels', testimony - set(s4))):
    for w, snap in (('first reading', EARLIER[0]), ('third reading', EARLIER[4]), ('tonight', FINAL)):
        v = young(snap, ids)
        if v: res[lab, w] = sum(i >= 1000 for i in v) / len(v); print(f"   {lab:46} {w:14} n={len(v):>3} | median {med(v):>6,} | 1,000+ {100 * res[lab, w]:3.0f}% | 10,000+ {100 * sum(i >= 10000 for i in v) / len(v):3.0f}%")
t4_ok = res.get(('all pooled testimony channels', 'tonight'), 0) >= 0.25; print(f"   -> TEST 4 {'PASS' if t4_ok else 'FAIL'}")

# ------------------------------------------------------------------ 5
print('\nTEST 5. PAYMENT (small channels with this kind of title that show a Join button; under 100,000 subscribers)')
M = {}
for p in (RE + '/membership_button.csv', DATA + '/membership_button_final.csv'):
    if os.path.exists(p):
        for r in csv.DictReader(open(p)):
            if r['join_button_shown'] in ('yes', 'no') and not r['note']: M[r['channel_id']] = r
like = [(NOWALL[c]['subs'], NOWALL[c]['name'], share(NOWALL[c], PERSP), account_age(c), NOWALL[c]['rows'][0]['title'], c) for c, r in M.items() if r['join_button_shown'] == 'yes' and c in NOWALL and NOWALL[c]['subs'] < 100000 and is_ww2(NOWALL[c])]
print(f"   World War 2 channels checked {sum(c in NOWALL and is_ww2(NOWALL[c]) for c in M)} | under 100,000 subscribers with a Join button {len(like)} | of those with 30%+ testimony titles {sum(x[2] >= 0.3 for x in like)} | of those with 15%+ {sum(x[2] >= 0.15 for x in like)}")
for x in sorted(like): print(f"        {x[0]:>7,} subs | testimony titles {100 * x[2]:3.0f}% | account {x[3] if x[3] is not None else '?'} days | {x[1][:28]:28} | {x[4][:80]}")
t5_ok = sum(x[2] >= 0.3 for x in like) >= 3; print(f"   -> TEST 5 {'PASS' if t5_ok else 'FAIL'} (channels with 30%+ testimony titles)")

# ------------------------------------------------------------------ 6
print('\nTEST 6. ENFORCEMENT (World War 2 channels counted earlier and read again tonight)')
back = [c for c in (set(s1) | set(s2) | set(s3)) if c in FINAL]
gone = [c for c in back if not FINAL[c]['loaded'] or not FINAL[c]['rows']]
print(f"   read again {len(back)} | gone or empty {len(gone)}: {[POOL[c]['name'] for c in gone]}")
t6_ok = len(gone) <= 1; print(f"   -> TEST 6 {'PASS' if t6_ok else 'FAIL'}")

print('\nDECISION')
print(f"   1 {t1_ok} | 2 {t2_ok} | 3 {t3_ok} | 4 {t4_ok} | 5 {t5_ok} | 6 {t6_ok}")
print('   by the rule fixed in advance:', 'NO-GO' if not t1_ok or not t3_ok else 'GO' if t2_ok and t4_ok + t5_ok + t6_ok >= 2 else 'GO WITH A CHANGED PLAN')

# ------------------------------------------------------------------ titles
print('\nTITLES A. THE FROZEN RULE ON CHANNELS NOT IN ANY EARLIER FILE ("asked" titles, World War 2, two days old or more)')
def asked(channels, k=None):
    return [(r['views'], i + 1, c, r) for c in channels for i, r in enumerate(ups(c)) if (k is None or i < k) and ASKED.search(r['title']) and WAR2.search(r['title']) and (age_low(r['age']) or 0) >= 2]
def summ(lab, x):
    v = [i[0] for i in x]
    print(f"      {lab:44} none" if not v else f"      {lab:44} videos {len(v):>3} from {len({i[2]['id'] for i in x}):>2} channels | median {med(v):>7,} | 1,000+ {100 * sum(i >= 1000 for i in v) / len(v):3.0f}% | 10,000+ {pct(sum(i >= 10000 for i in v), len(v))}")
def ruleset(lab, chans):
    x = asked(chans); print('   ' + lab)
    summ('known name and big question', [i for i in x if KNOWN.search(i[3]['title']) and BIG.search(i[3]['title'])]); summ('all other "asked" titles', [i for i in x if not (KNOWN.search(i[3]['title']) and BIG.search(i[3]['title']))])
    return x
small = lambda c: c['english'] and not c['prior'] and c['subs'] < 100000
ruleset('where the rule was found: new channels in earlier files', [c for c in OLD.values() if c['new'] and small(c)])
U = [c for k, c in FINAL.items() if k not in SEEN and c['loaded'] and c['rows'] and small(c)]
ux = ruleset('the test: new channels not seen before', [c for c in U if c['new']])
ruleset('the test, wider: any channel not seen before under 100,000 subscribers', U)
for i in sorted(ruleset('(listing)', [c for c in U if c['new']]), key=lambda i: -i[0])[:25]: print(f"         {i[0]:>8,} upload {i[1]:>2} | {i[2]['name'][:22]:22} | {'fits' if KNOWN.search(i[3]['title']) and BIG.search(i[3]['title']) else '-   '} | {i[3]['title'][:100]}")

print('\nTITLES B. WHO WAS ASKED (every distinct "asked" video on World War 2 channels under 100,000 subscribers, two days old or more)')
W = collections.OrderedDict([('Göring', r"g[öo]ring|goering"), ('Speer', r"speer"), ('Rundstedt', r"rundstedt"), ('Keitel', r"keitel"), ('Jodl', r"jodl"), ('Rommel', r"rommel"), ('Paulus', r"paulus"), ('Galland', r"galland"), ('Manstein', r"manstein"), ('Guderian', r"guderian"), ('Dönitz', r"d[öo]nitz"), ('Hess', r"\bhess\b"), ('Halder', r"halder"),
     ('Kesselring', r"kesselring"), ("Hitler's secretary", r"secretary"), ("Hitler's sister", r"hitler's sister"), ("Hitler's doctor", r"doctor"), ("Hitler's valet", r"valet"), ("Hitler's driver", r"driver|chauffeur"), ("Hitler's pilot", r"pilot"), ("Hitler's photographer", r"photographer"), ("Hitler's interpreter", r"interpreter"), ("Hitler's bodyguard", r"bodyguard"), ('Eisenhower', r"eisenhower"), ('Patton', r"patton"), ('Zhukov', r"zhukov")])
allasked = asked([c for c in NOWALL.values() if c['english'] and c['subs'] < 100000])
for w, rx in W.items():
    x = [i for i in allasked if re.search(r"asked.{0,45}(" + rx + ")|(" + rx + r").{0,20}(was |were )?asked", i[3]['title'], re.I)]
    if x: summ(w, x)

print('\nTITLES C. WHAT WAS ASKED (same videos)')
Q = [('what Hitler was like', r"what (hitler|he) (was|really was|was really).{0,14}(like|alone|private)|hitler was like"), ('why Germany lost or could not win', r"why (germany|the germans|hitler).{0,25}(lost|lose|could not win|couldn.t win|failed)|why.{0,20}lost (the war|to america)|when germany lost"), ('what Hitler said', r"what hitler (said|whispered|told|demanded)"),
     ('about America or Americans', r"america|patton|u\.s\."), ('a battle or campaign', r"d-day|normandy|stalingrad|moscow|dunkirk|bulge|ardennes|leningrad|kursk|north africa|malta|britain"), ('a weapon or unit', r"tank|p-?51|luftwaffe|u-boat|submarine|panzer|fighter|jet|plane")]
for lab, rx in Q: summ(lab, [i for i in allasked if re.search(rx, i[3]['title'], re.I)])
print('   Hitler as a person against everything else (this split was made after looking at the data, so it is a lead, not a test):')
PERSON = re.compile(r"(what|how|who|if|when|why) (adolf )?(hitler|he|him)\b(?! (lost|failed|never invaded|invaded|attacked|declared|could)).{0,60}|about (hitler|her brother)\b|to hitler's face|hitler (really )?(died|was still alive|was alive)", re.I)
ABOUT = re.compile(r"hitler", re.I); WARQ = re.compile(r"invad|declared war|lost|luftwaffe|tank|panzer|u-boat|russia|soviet|britain|stalingrad|normandy|fuel|oil|raid|bomb|dunkirk|america", re.I)
def quest(t): return re.split(r"[.?!:]\s+|\s[-–—]\s|\s{2,}", t)[0]
def about_hitler(t): q = quest(t); return bool(ABOUT.search(q) and PERSON.search(re.sub(r"hitler's (\w+)", r"\1", q, flags=re.I)) and not WARQ.search(re.sub(r"d-day", '', q, flags=re.I)))
hp = [i for i in allasked if about_hitler(i[3]['title'])]; ot = [i for i in allasked if not about_hitler(i[3]['title'])]
summ('about Hitler himself', hp); summ('...asked of a known name', [i for i in hp if KNOWN.search(i[3]['title'])]); summ('...asked of anyone else', [i for i in hp if not KNOWN.search(i[3]['title'])]); summ('any other question', ot)
summ('...asked of a known name', [i for i in ot if KNOWN.search(i[3]['title'])]); summ('...asked of anyone else', [i for i in ot if not KNOWN.search(i[3]['title'])])
hc = collections.defaultdict(lambda: [[], []])
for i in hp: hc[i[2]['name']][0].append(i[0])
for i in ot: hc[i[2]['name']][1].append(i[0])
both = {n: v for n, v in hc.items() if len(v[0]) >= 2 and len(v[1]) >= 3}
print(f"      inside the same channel: {sum(med(v[0]) > med(v[1]) for v in both.values())} of {len(both)} channels with both kinds have a higher typical view count on the questions about Hitler")
for n, v in sorted(both.items(), key=lambda kv: -med(kv[1][0])): print(f"         {n[:26]:26} about Hitler: median {med(v[0]):>7,} over {len(v[0]):>2} | other questions: {med(v[1]):>7,} over {len(v[1]):>2}")
for i in sorted(hp, key=lambda i: -i[0]): print(f"         {i[0]:>8,} upload {i[1]:>2} | {i[2]['name'][:20]:20} | {i[3]['title'][:105]}")
print('   the second sentence:')
SEC = [('"He named one ..."', r"named (one|two|three|\d)"), ('"He was blunt", "his answer ..."', r"was blunt|(his|her) answer|answer (surprised|shocked|exposed)|shocking answer|nobody (was|expected)"), ('a concrete detail or quotation', None)]
for lab, rx in SEC:
    summ(lab, [i for i in allasked if (re.search(rx, i[3]['title'], re.I) if rx else (re.search(r"[.?!]\s+\S|\s-\s", i[3]['title']) and not re.search(SEC[0][1] + '|' + SEC[1][1], i[3]['title'], re.I)))])

print('\nTITLES C2. HAS SOMEBODY ALREADY ASKED IT? (every "asked" video in tonight\'s searches, any channel, two days old or more; see repeats.py)')
def sage(t):
    m = re.search(r"(\d+)\s*(mo|[smhdwy])", t.lower()); return int(m.group(1)) * {'s': 0, 'm': 0, 'h': 0, 'd': 1, 'w': 7, 'mo': 30, 'y': 365}[m.group(2)] if m else 0
sv = {}
for r in S:
    if r['video_id'] and r['length'] and sage(r['age_label']) >= 2: sv[r['video_id']] = r
G = group([(r['video_title'], r) for r in sv.values()])
def sline(lab, v): print(f"      {lab:66} {'videos ' + str(len(v)):>11} | median {med(v):>7,} | 1,000+ {100 * sum(i >= 1000 for i in v) / max(len(v), 1):3.0f}% | 10,000+ {pct(sum(i >= 10000 for i in v), len(v))}")
def vw(g): return sorted((num(i[1]['views']) for i in g['items']), reverse=True)
one = [g for g in G if len(g['items']) == 1]
sline('asked once only', [vw(g)[0] for g in one])
sline('...known name and big question', [vw(g)[0] for g in one if KNOWN.search(g['items'][0][0]) and BIG.search(g['items'][0][0])])
sline('...everything else', [vw(g)[0] for g in one if not (KNOWN.search(g['items'][0][0]) and BIG.search(g['items'][0][0]))])
for lo, hi in ((2, 3), (4, 999)):
    x = [g for g in G if lo <= len(g['items']) <= hi]; lab = f"asked {lo} to {hi} times" if hi < 999 else f"asked {lo} times or more"
    sline(lab + ': the best-viewed video of each question', [vw(g)[0] for g in x]); sline(lab + ': all the others', [i for g in x for i in vw(g)[1:]])
    sline(lab + ': every video, best ones included', [i for g in x for i in vw(g)])
    early = [i for g in x for i in g['items'] if sage(i[1]['age_label']) == max(sage(j[1]['age_label']) for j in g['items'])]; ids = {i[1]['video_id'] for i in early}
    sline(lab + ': posted first (ties kept)', [num(i[1]['views']) for i in early]); sline(lab + ': posted later', [num(i[1]['views']) for g in x for i in g['items'] if i[1]['video_id'] not in ids])
print('   the most repeated questions:')
for g in sorted(G, key=lambda g: -len(g['items']))[:10]:
    b = max(g['items'], key=lambda i: num(i[1]['views'])); print(f"      asked {len(g['items'])} times | views {[f'{i:,}' for i in vw(g)][:7]} | {b[0][:80]}")

print('\nTITLES D. FIRST UPLOAD ONLY, BY TITLE FAMILY (new World War 2 channels, two days old or more, known audience flag excluded)')
FAM = [('"asked" + known name + big question', lambda t: ASKED.search(t) and KNOWN.search(t) and BIG.search(t)), ('other "asked" titles', lambda t: ASKED.search(t)),
       ('an enemy meets America', lambda t: re.search(r"(german|japanese|nazi|pow|prisoner|italian).{0,90}(america|united states|wisconsin|texas|arizona)|america.{0,60}(german|japanese|hitler's inner|pow)", t, re.I)),
       ('why Hitler never, real reason', lambda t: re.search(r"why (did )?(hitler|germany|stalin|churchill|japan|russia)|real reason", t, re.I)), ('rare or colour film', lambda t: re.search(r"footage|colou?r film|real colou?r|restored|\bfilm\b", t, re.I)),
       ('entire history, full documentary', lambda t: re.search(r"entire (history|story|world war)|full (documentary|story)", t, re.I)), ('everything else', lambda t: True)]
def family(t): return next(n for n, f in FAM if f(t))
newc = [c for c in NOWALL.values() if c['new'] and small(c) and is_ww2(c)]
for k in (1, 3):
    x = [(r['views'], i + 1, c, r) for c in newc for i, r in enumerate(ups(c, k)) if (age_low(r['age']) or 0) >= 2 and WAR2.search(r['title'])]
    print(f"   first {k} upload{'s' if k > 1 else ''}: {len(newc)} channels")
    for n, _ in FAM: summ(n, [i for i in x if family(i[3]['title']) == n])
    summ('all', x)

print('\nTITLES E. CANDIDATES: who has already made the video (relevance and month searches)')
for q in dict.fromkeys(r['search_query'] for r in S if r['part'] == 'candidate'):
    rows = {r['video_id']: r for r in S if r['part'] == 'candidate' and r['search_query'] == q and r['video_id'] and num(r['views'])}
    words = [w for w in re.findall(r"[a-zö]{4,}", q.lower()) if w not in ('they', 'asked', 'what', 'when', 'with', 'really', 'that', 'like')]
    close = [r for r in rows.values() if sum(w in r['video_title'].lower().replace('goering', 'göring').replace('goring', 'göring') for w in words) >= max(2, len(words) - 1)]
    print(f"   {q}  | near-identical titles found: {len(close)}")
    for r in sorted(close, key=lambda r: -num(r['views']))[:7]: print(f"        {num(r['views']):>9,} | {r['age_label']:13} | {r['length']:>8} | {r['channel'][:22]:22} | {r['video_title'][:95]}")
