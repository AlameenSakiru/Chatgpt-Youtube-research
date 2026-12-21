#!/usr/bin/env python3
"""Rebuild every number in reports/WWII Casebook setup review.md from the raw files. No network access needed.

    python3 analyze_review.py

Reads
  ../../Cross niche new channel study/channel_snapshots.jsonl      first snapshot (2026-12-20)
  ../../Cross niche new channel study/history_new_channels.csv     labels from the first study
  ../../Cross niche new channel study/history_new_channel_videos.csv
  ../../Cross niche new channel study/niche_channels.csv
  ../channel_snapshots_day2.jsonl                                  the same 218 channels about 20 hours later
  ../search_results_uploaded_today.csv                             four searches with YouTube's "today" filter, newest first
  ../channel_snapshots_uploaded_today.jsonl                        the 48 channels behind the World War 2 videos in those searches
Writes day2_channels.csv, day2_videos.csv, uploaded_today_new_channels.csv and topic_check.csv next to the raw files.

Definitions are the ones in the first study (see its scripts/reanalyze.py): new channel = fewer than 30 long videos listed
and oldest upload at most 59 days old; passed both = 1,000+ subscribers, 4,000+ conservatively estimated hours and no
prior-audience flag; World War 2 channel = half or more of titles match WAR; testimony style = 30%+ of titles match PERSP.
View counts above 1,000 are rounded by YouTube ("4.5 thousand views"), so one-day gains are approximate.
"""
import collections, csv, json, math, os, re, statistics as st, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.dirname(HERE)
STUDY = os.path.join(os.path.dirname(DATA), 'Cross niche new channel study')

def num(s):
    if not s: return 0
    s = s.lower().replace(',', '')
    if s.startswith('no '): return 0
    m = re.search(r'([\d.]+)\s*(thousand|million|billion|k|m|b)?', s)
    if not m: return 0
    return int(round(float(m.group(1)) * {'thousand': 1e3, 'k': 1e3, 'million': 1e6, 'm': 1e6, 'billion': 1e9, 'b': 1e9}.get(m.group(2), 1)))
def mins(s):
    p = [int(x) for x in re.findall(r'\d+', s or '')]
    if not p or ':' not in (s or ''): return 0
    while len(p) < 3: p = [0] + p
    return p[0] * 60 + p[1] + p[2] / 60
def age_low(s):
    """Lower bound in days for YouTube's relative label ("17 hours ago" -> 0.7, "3 weeks ago" -> 21)."""
    m = re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year)', (s or '').lower())
    if not m: return None
    n, u = int(m.group(1)), m.group(2)
    return {'second': 0, 'minute': 0, 'hour': n / 24, 'day': n, 'week': n * 7, 'month': n * 30, 'year': n * 365}[u]
def age_high(s):
    """Upper bound in days, as in the first study ("3 weeks ago" -> 27)."""
    m = re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year)', (s or '').lower())
    if not m: return None
    n, u = int(m.group(1)), m.group(2)
    return {'second': 1, 'minute': 1, 'hour': 1, 'day': n, 'week': n * 7 + 6, 'month': n * 30 + 29, 'year': n * 365 + 364}[u]
def watch_min(m): return min(m * (0.20 if m <= 20 else 0.10 if m <= 60 else 0.05), 15)
def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (max(0, (c - h) / d), min(1, (c + h) / d))
def pct(k, n): lo, hi = wilson(k, n); return f"{k} of {n} ({100 * k / n if n else 0:.0f}%, 95% {100 * lo:.0f}-{100 * hi:.0f})"
def ts(s): return dt.datetime.strptime(s, '%Y-%m-%d %H:%M')
def med(x): return int(st.median(x)) if x else 0
def quart(x):
    x = sorted(x); n = len(x)
    return f"n={n} median {med(x):,}, quartiles {x[n // 4]:,}-{x[(3 * n) // 4]:,}, range {min(x):,}-{max(x):,}" if x else 'n=0'

WAR = re.compile(r"ww2|wwii|world war|german|hitler|nazi|reich|luftwaffe|u-boat|panzer|wehrmacht|\bss\b|gestapo|nuremberg|d-day|normandy|stalingrad|pearl harbor|pacific|japan|marines|soviet|red army|eastern front|pow\b|g\.?i\.?s?\b|1939|194\d|göring|goring|speer|rommel|himmler|auschwitz|holocaust|churchill|eisenhower|patton", re.I)
PERSP = re.compile(r"they asked|what .{3,70}(said|told|wrote|admitted|revealed|privately|confessed|heard|saw|thought|cabled|feared)\b|(couldn.t|could not|refused to) (understand|believe|figure)|terrified of|feared most|really thought|actually reacted|thought of american|shocked (the )?(germans|japanese)|made no sense to|through (german|japanese|soviet|enemy) eyes|when they (didn.t|thought no one)", re.I)

def load(path):
    out = {}
    for line in open(path):
        d = json.loads(line)
        rows = [{'views': num(u['views']), 'age': u['age'], 'length': u['length'], 'min': mins(u['length']), 'title': u['title']} for u in d['uploads']]
        subs = num(d['subscribers']); views = sum(r['views'] for r in rows)
        hours = sum(r['views'] * watch_min(r['min']) for r in rows) / 60
        ages = [age_high(r['age']) for r in rows if age_high(r['age']) is not None]
        oldest = max(ages) if ages else None
        prior = bool(subs and views and subs > 0.05 * views)
        out[d['channel_id']] = dict(id=d['channel_id'], name=d['channel'], subs=subs, rows=rows, views=views, hours=hours, oldest=oldest, fetched=d['fetched_utc'],
            videos=d['videos'], new=bool(0 < len(rows) < 30 and oldest is not None and oldest <= 59), best=max([r['views'] for r in rows], default=0),
            both=bool(subs >= 1000 and hours >= 4000 and not prior))
    return out
def share(c, rx): return sum(bool(rx.search(r['title'])) for r in c['rows']) / len(c['rows']) if c['rows'] else 0

day1 = load(os.path.join(STUDY, 'channel_snapshots.jsonl'))
day2 = load(os.path.join(DATA, 'channel_snapshots_day2.jsonl'))
today = load(os.path.join(DATA, 'channel_snapshots_uploaded_today.jsonl'))
hist = {r['channel_url'].rsplit('/', 1)[1]: r for r in csv.DictReader(open(os.path.join(STUDY, 'history_new_channels.csv')))}
ai = {r['channel_url'].rsplit('/', 1)[1] for r in csv.DictReader(open(os.path.join(STUDY, 'niche_channels.csv'))) if r['niche'] == 'AI tools for business' and r['new_channel'] == 'True'}
def group(cid):
    if cid in hist:
        h = hist[cid]
        if h['topic_group'] == 'World War 2 era': return 'WW2 testimony style' if h['title_style'].startswith('Testimony') else 'WW2 topic titles'
        return 'Other history'
    return 'AI for small business' if cid in ai else 'WW2 channels added by name'
GROUPS = ['WW2 testimony style', 'WW2 topic titles', 'Other history', 'AI for small business', 'WW2 channels added by name']
WW = ('WW2 testimony style', 'WW2 topic titles', 'WW2 channels added by name')

# ---------------------------------------------------------------- 1. one day later
chans, vids = [], []
for cid, b in day2.items():
    a = day1[cid]; gap = (ts(b['fetched']) - ts(a['fetched'])).total_seconds() / 3600
    left = list(a['rows']); pairs = []
    for r in b['rows']:                                   # match on title and length, then on length alone (titles get changed)
        o = next((x for x in left if x['title'] == r['title'] and x['length'] == r['length']), None)
        if o: left.remove(o)
        pairs.append([r, o])
    for p in pairs:
        if p[1] is None and not re.search(r'second|minute|hour', p[0]['age']):
            o = next((x for x in left if x['length'] == p[0]['length']), None)
            if o: left.remove(o); p[1] = o
    gain = 0; fresh = 0
    for r, o in pairs:
        is_new = o is None and bool(re.search(r'second|minute|hour', r['age']))
        if o is not None: gain += r['views'] - o['views']
        elif is_new: gain += r['views']; fresh += 1
        vids.append(dict(channel_id=cid, channel=b['name'], group=group(cid), subscribers_day1=a['subs'], video_title=r['title'], length=r['length'], length_min=round(r['min'], 1),
            age_label_day1=o['age'] if o else '', views_day1=o['views'] if o else '', age_label_day2=r['age'], views_day2=r['views'], uploaded_since_day1=is_new, hours_between=round(gap, 1)))
    chans.append(dict(channel_id=cid, channel=b['name'], group=group(cid), hours_between=round(gap, 1), subscribers_day1=a['subs'], subscribers_day2=b['subs'],
        subscriber_gain=b['subs'] - a['subs'], view_gain=gain, view_gain_per_24h=int(gain * 24 / gap), uploads_since_day1=fresh,
        passed_both_day1=a['both'] and a['new'], passed_both_day2=b['both'] and b['new'], fetched_day1=a['fetched'], fetched_day2=b['fetched']))
gaps = [c['hours_between'] for c in chans]
print(f"1. ONE DAY LATER: {len(chans)} channels fetched again, {min(gaps)}-{max(gaps)} hours after the first snapshot (median {st.median(gaps)})")
for g in GROUPS:
    x = [c for c in chans if c['group'] == g]; v = [c['view_gain_per_24h'] for c in x]
    print(f"  {g:28} n={len(x):>3} | median views per day {med(v):>6,} | 10,000+ a day {sum(i >= 10000 for i in v):>2} | under 100 a day {sum(i < 100 for i in v):>3} | "
          f"1,000+ subs {sum(c['subscribers_day1'] >= 1000 for c in x)} -> {sum(c['subscribers_day2'] >= 1000 for c in x)} | passed both {sum(c['passed_both_day1'] for c in x)} -> {sum(c['passed_both_day2'] for c in x)}")
for c in chans:
    if c['passed_both_day2'] and not c['passed_both_day1']: print(f"     newly past both lines: {c['channel']} ({c['group']}) subs {c['subscribers_day1']:,} -> {c['subscribers_day2']:,}")
print('  the World War 2 channels that passed both lines in the first study, one day on:')
passers = [c for c in chans if c['channel_id'] in hist and hist[c['channel_id']]['topic_group'] == 'World War 2 era' and hist[c['channel_id']]['passed_both'] == 'True']
for c in sorted(passers, key=lambda c: -c['view_gain']):
    print(f"     {c['channel'][:26]:26} {c['group'][:19]:19} subs {c['subscribers_day1']:>6,} -> {c['subscribers_day2']:>6,} ({c['subscriber_gain']:+,}) | views +{c['view_gain']:,} in {c['hours_between']} h | uploaded since: {c['uploads_since_day1']}")
tp = [c for c in passers if c['group'] == 'WW2 testimony style']
print(f"     six testimony passers: median gain per 24h {med([c['view_gain_per_24h'] for c in tp]):,} views and {med([c['subscriber_gain'] * 24 / c['hours_between'] for c in tp])} subscribers; "
      f"range {min(c['view_gain'] for c in tp):,}-{max(c['view_gain'] for c in tp):,} views, {min(c['subscriber_gain'] for c in tp)}-{max(c['subscriber_gain'] for c in tp)} subscribers in the gap")

# ---------------------------------------------------------------- 2. how fast videos move
print('\n2. HOW FAST VIDEOS MOVE')
new = [v for v in vids if v['uploaded_since_day1'] and v['length_min'] >= 4]
print('  videos uploaded since the first snapshot (2 to 21 hours old), views so far:')
for lab, g in (('World War 2 channels', WW), ('Other history', ('Other history',)), ('AI for small business', ('AI for small business',))):
    for big in (True, False):
        x = [v['views_day2'] for v in new if v['group'] in g and (v['subscribers_day1'] >= 1000) == big]
        print(f"     {lab:22} {'1,000+ subscribers' if big else 'under 1,000 subscribers':24} {quart(x)} | 1,000+ views: {sum(i >= 1000 for i in x)} | under 300: {sum(i < 300 for i in x)}")
print('  fastest starts seen (World War 2 channels):')
for v in sorted([v for v in new if v['group'] in WW], key=lambda v: -v['views_day2'])[:6]:
    print(f"     {v['views_day2']:>7,} views at {v['age_label_day2']:13} | {v['channel'][:22]:22} ({v['subscribers_day1']:,} subs) | {v['video_title'][:80]}")
young = [v for v in vids if v['group'] in WW and v['views_day1'] != '' and v['length_min'] >= 4 and re.search(r'hour|minute', v['age_label_day1'])]
for v in sorted(young, key=lambda v: -(v['views_day2'] - v['views_day1']))[:6]:
    print(f"     {v['views_day1']:>7,} at {v['age_label_day1']:12} -> {v['views_day2']:>7,} at {v['age_label_day2']:12} | {v['channel'][:22]:22} ({v['subscribers_day1']:,} subs) | {v['video_title'][:60]}")
print('  World War 2 videos that were 1 to 3 days old at the first snapshot, by views then:')
x = [v for v in vids if v['group'] in WW and v['views_day1'] != '' and v['length_min'] >= 4 and age_low(v['age_label_day1']) in (1, 2, 3)]
for lo, hi, lab in ((0, 100, 'under 100'), (100, 1000, '100-999'), (1000, 10000, '1,000-9,999'), (10000, 10 ** 9, '10,000+')):
    y = [v['views_day2'] - v['views_day1'] for v in x if lo <= v['views_day1'] < hi]
    print(f"     {lab:12} n={len(y):>3} | median gain next day {med(y):>6,} | gained 1,000+: {sum(i >= 1000 for i in y):>2} | gained 10,000+: {sum(i >= 10000 for i in y)}")
print('  videos 3+ days old with under 1,000 views at the first snapshot (did any wake up?):')
for lab, g in (('World War 2 channels', WW), ('Other history', ('Other history',))):
    y = [v['views_day2'] - v['views_day1'] for v in vids if v['group'] in g and v['views_day1'] != '' and v['length_min'] >= 4 and (age_low(v['age_label_day1']) or 0) >= 3 and v['views_day1'] < 1000]
    print(f"     {lab:22} n={len(y):>4} | gained 500+ in the day: {sum(i >= 500 for i in y)} | gained 100+: {sum(i >= 100 for i in y)}")
tot = collections.Counter()
for v in vids:
    if v['group'] in WW and v['subscribers_day1'] >= 1000 and v['length_min'] >= 4:
        if v['uploaded_since_day1']: tot['first day'] += v['views_day2']
        elif v['views_day1'] != '':
            a = age_low(v['age_label_day1']) or 0
            tot['1-3 days old' if a <= 3 else '4-7 days old' if a <= 7 else '8-14 days old' if a <= 14 else 'older than 2 weeks'] += max(v['views_day2'] - v['views_day1'], 0)
s = sum(tot.values())
print('  where one day of views came from, World War 2 channels with 1,000+ subscribers: ' + ', '.join(f"{k} {100 * tot[k] / s:.0f}%" for k in ['first day', '1-3 days old', '4-7 days old', '8-14 days old', 'older than 2 weeks']))

# ---------------------------------------------------------------- 3. how a channel's first uploads predict the rest (first snapshot)
print('\n3. FIRST UPLOADS (first snapshot, new World War 2 channels; uploads under 4 minutes ignored; view counts are as of the snapshot)')
seqs = {}
for cid, h in hist.items():
    if h['topic_group'] != 'World War 2 era': continue
    rows = [r for r in day1[cid]['rows'] if r['min'] >= 4][::-1]          # the page lists newest first
    if rows: seqs[cid] = [r['views'] for r in rows]
first = [next(i + 1 for i, x in enumerate(s) if x >= 10000) for s in seqs.values() if max(s) >= 10000]
print(f"  channels with a 10,000-view video: {len(first)} | it was upload 1 for {sum(k <= 1 for k in first)}, within 3 uploads for {sum(k <= 3 for k in first)}, within 4 for {sum(k <= 4 for k in first)}, within 7 for {sum(k <= 7 for k in first)}")
four = {c: s for c, s in seqs.items() if len(s) >= 4}
for lab, keep in (('one of the first three uploads has 1,000+ views', lambda s: max(s[:3]) >= 1000), ('first three uploads all under 1,000 views', lambda s: max(s[:3]) < 1000)):
    x = [c for c, s in four.items() if keep(s)]
    print(f"  {lab:46} {len(x):>2} channels | have a 10,000-view video: {sum(max(four[c]) >= 10000 for c in x):>2} | passed both: {sum(hist[c]['passed_both'] == 'True' for c in x)}")
print('  uploads in order, oldest first, for channels that passed both:')
for c, s in seqs.items():
    if hist[c]['passed_both'] == 'True': print(f"     {day1[c]['name'][:26]:26} {s[:10]}")

# ---------------------------------------------------------------- 4. length and titles (first snapshot)
print('\n4. LENGTH AND TITLES (first snapshot; World War 2 videos from new history channels, 4+ minutes long, 2+ days old)')
V = []
for r in csv.DictReader(open(os.path.join(STUDY, 'history_new_channel_videos.csv'))):
    a = age_low(r['age_label'])
    if r['ww2_title'] == 'True' and float(r['length_min']) >= 4 and a is not None and a >= 2:
        V.append(dict(v=int(r['views']), m=float(r['length_min']), t=r['video_title'], ch=r['channel'], testimony=r['testimony_title'] == 'True'))
def band(lab, x): print(f"     {lab:30} n={len(x):>3} from {len({r['ch'] for r in x}):>2} channels | median {med([r['v'] for r in x]):>6,} | 10,000+: {100 * sum(r['v'] >= 10000 for r in x) / len(x):3.0f}% | 100,000+: {100 * sum(r['v'] >= 100000 for r in x) / len(x):3.0f}%") if x else None
for name, pool in (('testimony-style titles', [r for r in V if r['testimony']]), ('all World War 2 titles', V)):
    print('  ' + name)
    for lab, lo, hi in (('under 12 minutes', 4, 12), ('12-18 minutes', 12, 18), ('18-30 minutes', 18, 30), ('30-60 minutes', 30, 60), ('60+ minutes', 60, 9999)):
        band(lab, [r for r in pool if lo <= r['m'] < hi])
print('  by words in the title')
for lab, rx in (('Rundstedt', 'rundstedt'), ('Göring', 'g[öo]ring'), ('Speer', 'speer'), ('Nuremberg', 'nuremberg'), ('fuel or oil', r'\b(fuel|oil)\b'), ('"They asked"', 'they asked'),
                ('American(s)', 'american'), ('secret / recorded / listening', 'secret|record|listening')):
    band(lab, [r for r in V if re.search(rx, r['t'], re.I)])

# ---------------------------------------------------------------- 5. channels that uploaded a World War 2 video today
print('\n5. UPLOADED TODAY (four searches with the "today" filter, newest first)')
MODERN = re.compile(r"putin|nato|merkel|trump|ukraine|bloomberg", re.I)
WAR2 = re.compile(WAR.pattern + r"|bastogne|bismarck|manstein|guderian|peiper", re.I)
tv = {}
for r in csv.DictReader(open(os.path.join(DATA, 'search_results_uploaded_today.csv'))):
    if r['channel_id'] and WAR2.search(r['video_title']) and not MODERN.search(r['video_title']): tv.setdefault(r['video_id'], r)
by = collections.defaultdict(list)
for r in tv.values(): by[r['channel_id']].append(num(r['views']))
print(f"  World War 2 videos uploaded in the last day: {len(tv)} from {len(by)} channels")
tn = [c for c in today.values() if c['new']]
tviews = sorted(max(by[c['id']]) for c in tn)
print(f"  new channels among them: {len(tn)} | under 100 subscribers: {sum(c['subs'] < 100 for c in tn)} | 100-999: {sum(100 <= c['subs'] < 1000 for c in tn)} | 1,000+: {sum(c['subs'] >= 1000 for c in tn)}")
print(f"  views of today's video on those new channels: median {med(tviews)} | under 100: {sum(v < 100 for v in tviews)} | under 300: {sum(v < 300 for v in tviews)} | 1,000+: {sum(v >= 1000 for v in tviews)} | list {tviews}")
for c in tn:
    c['ww2'] = share(c, WAR) >= 0.5; c['testimony'] = c['ww2'] and share(c, PERSP) >= 0.3
for lab, x in (('all new channels', tn), ('World War 2 channels', [c for c in tn if c['ww2']]), ('...testimony style', [c for c in tn if c['testimony']]), ('not seen in the first study', [c for c in tn if c['id'] not in day1])):
    print(f"     {lab:28} passed both {pct(sum(c['both'] for c in x), len(x))} | have a 10,000-view video: {sum(c['best'] >= 10000 for c in x)} | under 1,000 views in total: {sum(c['views'] < 1000 for c in x)} | median total views {med([c['views'] for c in x]):,}")
for c in sorted(tn, key=lambda c: -c['views'])[:8]:
    s = [r['views'] for r in c['rows'] if r['min'] >= 4][::-1]
    print(f"     {c['name'][:24]:24} subs {c['subs']:>5,} | {len(c['rows'])} videos, oldest within {c['oldest']} days | views {c['views']:>9,} | passed both {c['both']} | first uploads {s[:6]}")

# ---------------------------------------------------------------- 6. both samples together
print('\n6. BOTH SAMPLES TOGETHER (new World War 2 channels, each counted once; first-study labels kept for channels in both)')
ids1 = {c for c, h in hist.items() if h['topic_group'] == 'World War 2 era'}
t1 = {c for c in ids1 if hist[c]['title_style'].startswith('Testimony')}
p1 = {c for c in ids1 if hist[c]['passed_both'] == 'True'}
ids2 = {c['id'] for c in tn if c['ww2'] and c['id'] not in day1}
t2 = {c['id'] for c in tn if c['testimony'] and c['id'] not in day1}
p2 = {c['id'] for c in tn if c['both'] and c['id'] not in day1}
print(f"  World War 2 channels: first study {pct(len(p1), len(ids1))} | today's sample, not seen before {pct(len(p2 & ids2), len(ids2))} | together {pct(len(p1) + len(p2 & ids2), len(ids1) + len(ids2))}")
print(f"  testimony style:      first study {pct(len(p1 & t1), len(t1))} | today's sample, not seen before {pct(len(p2 & t2), len(t2))} | together {pct(len(p1 & t1) + len(p2 & t2), len(t1) + len(t2))}")

# ---------------------------------------------------------------- 7. are the planned videos already on YouTube?
print('\n7. PLANNED TOPICS AGAINST EVERY TITLE COLLECTED (all three snapshots)')
seen = {}
for snap in (day1, day2, today):
    for c in snap.values():
        for r in c['rows']:
            k = (c['id'], r['title'])
            if k not in seen or r['views'] > seen[k]['views']: seen[k] = dict(views=r['views'], age=r['age'], length=r['length'], channel=c['name'], subs=c['subs'], title=r['title'])
print(f"  titles indexed: {len(seen):,}")
WAR3 = re.compile(WAR2.pattern + r"|rundstedt|jodl|kesselring|keitel|galland|zhukov|d[öo]nitz|nimitz|heisenberg|russia|kasserine|fort hunt|box 1142", re.I)   # keeps out modern news and true crime
TOPICS = [
 ("ChatGPT video 1: Nimitz and Dönitz at Nuremberg", r"nimitz.*(nuremberg|d[öo]nitz)|d[öo]nitz.*(nuremberg|trial|hanged|sentence)|nuremberg.*(admiral|d[öo]nitz)"),
 ("ChatGPT video 2: Göring and Speer on fuel", r"(g[öo]ring|speer).*(oil|fuel)|(oil|fuel).*(g[öo]ring|speer)"),
 ("Speer on oil, fuel or targets", r"speer.*(oil|fuel|target|vulnerab|lost the war)"),
 ("Göring on the air war", r"g[öo]ring.*(luftwaffe|fighter|mustang|air)|(luftwaffe|air war).*g[öo]ring"),
 ("ChatGPT video 3: generals secretly recorded (Trent Park)", r"trent park|(generals?|pows?|prisoners|soldiers).*(record|bugg|listening|eavesdrop)"),
 ("Rundstedt, any question", r"rundstedt"),
 ("Rundstedt on the Bulge or Ardennes", r"rundstedt.*(bulge|ardennes)|(bulge|ardennes).*rundstedt"),
 ("German atomic scientists (Farm Hall)", r"farm hall|heisenberg|otto hahn|german atomic scientists|hitler's atomic scientists"),
 ("Jodl", r"\bjodl\b"), ("Guderian", r"guderian"), ("Kesselring", r"kesselring"), ("Keitel", r"keitel"), ("Galland", r"galland"),
 ("Rommel on Americans or Kasserine", r"rommel.*(american|kasserine)|kasserine"),
 ("Zhukov", r"zhukov"), ("Fort Hunt / P.O. Box 1142", r"fort hunt|box 1142"),
 ("German prisoners' letters or mail", r"(pow|prisoner|soldier)s?.{0,25}(letters|mail)|(letters|mail).{0,40}(pow|prisoner|german)"),
]
with open(os.path.join(DATA, 'topic_check.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['topic', 'videos_found', 'with_10000_views', 'views', 'age_label', 'length', 'channel', 'channel_subscribers', 'video_title'])
    for name, rx in TOPICS:
        m = sorted([v for v in seen.values() if re.search(rx, v['title'], re.I) and WAR3.search(v['title'])], key=lambda v: -v['views'])
        print(f"  {name:52} {len(m):>2} videos | 10,000+: {sum(v['views'] >= 10000 for v in m):>2} | best {m[0]['views'] if m else 0:>8,}" + (f" | {m[0]['channel']} | {m[0]['title'][:70]}" if m else ''))
        for v in m: w.writerow([name, len(m), sum(x['views'] >= 10000 for x in m), v['views'], v['age'], v['length'], v['channel'], v['subs'], v['title']])
        if not m: w.writerow([name, 0, 0, '', '', '', '', '', ''])
exact = "What Hitler's Generals Said When They Didn't Know Britain Was Recording Them"
norm = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower().replace('’', "'").replace("'", ''))
for v in seen.values():
    if norm(v['title']) == norm(exact): print(f"  exact match for ChatGPT's third title: {v['channel']} | {v['views']:,} views | {v['age']} | {v['length']}")

# ---------------------------------------------------------------- output files
def dump(name, rows):
    with open(os.path.join(DATA, name), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
dump('day2_channels.csv', sorted(chans, key=lambda c: (GROUPS.index(c['group']), -c['view_gain'])))
dump('day2_videos.csv', vids)
dump('uploaded_today_new_channels.csv', [dict(channel=c['name'], subscribers=c['subs'], long_videos_listed=len(c['rows']), videos_on_channel=c['videos'], oldest_upload_within_days=c['oldest'],
    total_views_listed=c['views'], best_video_views=c['best'], est_hours_conservative=int(c['hours']), ww2_channel=c['ww2'], testimony_style=c['testimony'], passed_both=c['both'],
    in_first_study=c['id'] in day1, views_of_todays_video=max(by[c['id']]), channel_url='https://www.youtube.com/channel/' + c['id']) for c in sorted(tn, key=lambda c: -c['views'])])
