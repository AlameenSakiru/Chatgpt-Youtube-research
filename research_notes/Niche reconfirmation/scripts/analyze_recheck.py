#!/usr/bin/env python3
"""Rebuild every number in reports/Niche reconfirmation.md from the raw files. No network access needed.

    python3 analyze_recheck.py

Reads
  ../channel_snapshots_recheck.jsonl                                 third reading, 21 December 2026, about 25 hours after the first
  ../search_results_recheck.csv                                      ten new searches, each run two ways
  ../channel_snapshots_runner_ups.jsonl, ../search_results_runner_ups.csv   a fresh sample for four runner-up niches
  ../membership_button.csv                                           which World War 2 channels show a Join button
  ../../Cross niche new channel study/channel_snapshots.jsonl        first reading (20 December)
  ../../Cross niche new channel study/history_new_channels.csv       labels from the first study
  ../../Cross niche new channel study/niche_channels.csv
  ../../WWII Casebook setup review/channel_snapshots_day2.jsonl      second reading (21 December, early morning)
  ../../WWII Casebook setup review/channel_snapshots_uploaded_today.jsonl
  ../../WWII Casebook setup review/search_results_uploaded_today.csv
Writes recheck_channels.csv, recheck_niches.csv and third_sample_channels.csv next to the raw files.

Definitions are the first study's: new channel = fewer than 30 long videos listed and oldest upload at most 59 days old;
passed both = 1,000+ subscribers, 4,000+ conservatively estimated hours and no prior-audience flag; World War 2 channel =
half or more of titles match WAR; testimony style = 30%+ of titles match PERSP. A channel's group is fixed at its first
reading. YouTube rounds view counts above 1,000 on channel pages, so one-day gains are approximate.

Counting rule when samples are pooled: a channel is left out of a later sample only if an earlier sample already counted it
(it is in history_new_channels.csv, or it was a new channel in this morning's uploaded-today sample). The setup review left
out every channel that appeared anywhere in the first study's pages, including channels found only in "top of the month"
searches or added by name. Section 4 prints both versions.
"""
import collections, csv, json, math, os, re, statistics as st, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.dirname(HERE); NOTES = os.path.dirname(DATA)
STUDY = os.path.join(NOTES, 'Cross niche new channel study'); SETUP = os.path.join(NOTES, 'WWII Casebook setup review')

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
    m = re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year)', (s or '').lower())
    if not m: return None
    n, u = int(m.group(1)), m.group(2)
    return {'second': 0, 'minute': 0, 'hour': n / 24, 'day': n, 'week': n * 7, 'month': n * 30, 'year': n * 365}[u]
def age_high(s):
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

WAR = re.compile(r"ww2|wwii|world war|german|hitler|nazi|reich|luftwaffe|u-boat|panzer|wehrmacht|\bss\b|gestapo|nuremberg|d-day|normandy|stalingrad|pearl harbor|pacific|japan|marines|soviet|red army|eastern front|pow\b|g\.?i\.?s?\b|1939|194\d|göring|goring|speer|rommel|himmler|auschwitz|holocaust|churchill|eisenhower|patton", re.I)
WAR2 = re.compile(WAR.pattern + r"|bastogne|bismarck|manstein|guderian|peiper", re.I)
MODERN = re.compile(r"putin|nato|merkel|trump|ukraine|bloomberg", re.I)
PERSP = re.compile(r"they asked|what .{3,70}(said|told|wrote|admitted|revealed|privately|confessed|heard|saw|thought|cabled|feared)\b|(couldn.t|could not|refused to) (understand|believe|figure)|terrified of|feared most|really thought|actually reacted|thought of american|shocked (the )?(germans|japanese)|made no sense to|through (german|japanese|soviet|enemy) eyes|when they (didn.t|thought no one)", re.I)

def load(path):
    out = {}
    for line in open(path):
        d = json.loads(line)
        if d.get('loaded') is False: out[d['channel_id']] = dict(id=d['channel_id'], loaded=False, http=d.get('http_status', ''), notice=d.get('notice', ''), rows=[], why=d.get('fetched_because', [])); continue
        rows = [{'views': num(u['views']), 'age': u['age'], 'length': u['length'], 'min': mins(u['length']), 'title': u['title']} for u in d['uploads']]
        subs = num(d['subscribers']); views = sum(r['views'] for r in rows)
        hours = sum(r['views'] * watch_min(r['min']) for r in rows) / 60
        ages = [age_high(r['age']) for r in rows if age_high(r['age']) is not None]
        oldest = max(ages) if ages else None
        prior = bool(subs and views and subs > 0.05 * views)
        t = ' '.join(r['title'] for r in rows[:10]); letters = [ch for ch in t if ch.isalpha()]; words = set(re.findall(r"[a-z']+", t.lower()))
        english = bool(letters) and sum(ch.isascii() for ch in letters) / len(letters) > 0.97 and len(words & {'the', 'of', 'and', 'to', 'in', 'a', 'is', 'you', 'how', 'why', 'what', 'that', 'for', 'with', 'this'}) >= 3
        out[d['channel_id']] = dict(id=d['channel_id'], loaded=True, name=d['channel'], subs=subs, rows=rows, views=views, hours=hours, oldest=oldest, fetched=d['fetched_utc'], prior=prior, english=english, niche=d.get('niche', ''),
            new=bool(0 < len(rows) < 30 and oldest is not None and oldest <= 59), best=max([r['views'] for r in rows], default=0),
            both=bool(subs >= 1000 and hours >= 4000 and not prior), http=d.get('http_status', ''), notice=d.get('notice', ''), why=d.get('fetched_because', []))
    return out
def share(c, rx): return sum(bool(rx.search(r['title'])) for r in c['rows']) / len(c['rows']) if c['rows'] else 0
def growth(a, b):
    """Views gained between two readings of one channel: matched videos' change plus the views of uploads made in between."""
    left = list(a['rows']); pairs = []
    for r in b['rows']:
        o = next((x for x in left if x['title'] == r['title'] and x['length'] == r['length']), None)
        if o: left.remove(o)
        pairs.append([r, o])
    for p in pairs:
        if p[1] is None and not re.search(r'second|minute|hour', p[0]['age']):
            o = next((x for x in left if x['length'] == p[0]['length']), None)
            if o: left.remove(o); p[1] = o
    gain = 0; fresh = 0
    for r, o in pairs:
        if o is not None: gain += r['views'] - o['views']
        elif re.search(r'second|minute|hour', r['age']) or (age_low(r['age']) or 9) <= 1: gain += r['views']; fresh += 1
    gap = (ts(b['fetched']) - ts(a['fetched'])).total_seconds() / 3600
    return gain, fresh, gap, pairs

day1 = load(os.path.join(STUDY, 'channel_snapshots.jsonl'))
day2 = load(os.path.join(SETUP, 'channel_snapshots_day2.jsonl'))
today = load(os.path.join(SETUP, 'channel_snapshots_uploaded_today.jsonl'))
day3 = load(os.path.join(DATA, 'channel_snapshots_recheck.jsonl'))
hist = {r['channel_url'].rsplit('/', 1)[1]: r for r in csv.DictReader(open(os.path.join(STUDY, 'history_new_channels.csv')))}
niche = {}
for r in csv.DictReader(open(os.path.join(STUDY, 'niche_channels.csv'))):
    if r['new_channel'] == 'True': niche.setdefault(r['channel_url'].rsplit('/', 1)[1], r['niche'])
def hgroup(cid):
    h = hist[cid]
    if h['topic_group'] == 'World War 2 era': return 'World War 2, testimony titles' if h['title_style'].startswith('Testimony') else 'World War 2, topic titles'
    return 'Other history'
t3 = sorted(c['fetched'] for c in day3.values() if c['loaded'])
print(f"THIRD READING: {len(day3)} channel pages requested, {sum(c['loaded'] for c in day3.values())} loaded, fetched {t3[0]} to {t3[-1]} UTC")

# ---------------------------------------------------------------- 1. are the channels still there?
print('\n1. ARE THE CHANNELS STILL THERE?')
sets = [('First study: new World War 2 channels', [c for c in hist if hist[c]['topic_group'] == 'World War 2 era']),
        ('First study: World War 2 channels that passed both lines', [c for c in hist if hist[c]['topic_group'] == 'World War 2 era' and hist[c]['passed_both'] == 'True']),
        ('First study: other new history channels', [c for c in hist if hist[c]['topic_group'] != 'World War 2 era']),
        ('First study: new channels in the 19 niches', list(niche)),
        ("This morning's uploaded-today sample", list(today)),
        ('All channels read before', sorted(set(hist) | set(niche) | set(today) | set(day2)))]
gone = {}
for lab, ids in sets:
    ok = [c for c in ids if c in day3 and day3[c]['loaded'] and day3[c]['rows']]
    bad = [c for c in ids if c not in ok]
    for c in bad: gone[c] = day3.get(c, {'http': 'not requested', 'notice': ''})
    print(f"  {lab:58} {len(ids):>3} | still listing videos {len(ok):>3} | not {len(bad)}")
for c, d in gone.items():
    a = day1.get(c) or today.get(c) or day2.get(c)
    print(f"     gone or empty: {a['name'][:30]:30} was {a['subs']:,} subs, {a['views']:,} views | group {hgroup(c) if c in hist else niche.get(c, 'uploaded-today sample')} | http {d.get('http')} | notice: {d.get('notice') or '(none)'}")

# ---------------------------------------------------------------- 2. one day of growth, every niche
print('\n2. ONE DAY OF GROWTH (first reading to third reading, scaled to 24 hours; groups fixed at the first reading)')
chans = []
for cid in sorted(set(hist) | set(niche)):
    a, b = day1[cid], day3.get(cid)
    if not b or not b['loaded'] or not b['rows']: continue
    gain, fresh, gap, _ = growth(a, b)
    chans.append(dict(channel_id=cid, channel=b['name'], niche=niche.get(cid, ''), history_group=hgroup(cid) if cid in hist else '', hours_between=round(gap, 1),
        subscribers_first=a['subs'], subscribers_second=day2[cid]['subs'] if cid in day2 else '', subscribers_third=b['subs'], subscriber_gain=b['subs'] - a['subs'],
        subscriber_gain_per_24h=round((b['subs'] - a['subs']) * 24 / gap, 1), views_listed_first=a['views'], views_listed_third=b['views'], view_gain=gain,
        view_gain_per_24h=int(gain * 24 / gap), uploads_since_first=fresh, likely_prior_audience=a['prior'], passed_both_first=a['both'] and a['new'], passed_both_third=b['both'] and a['new'],
        fetched_first=a['fetched'], fetched_third=b['fetched']))
gaps = [c['hours_between'] for c in chans]
print(f"  {len(chans)} channels read on both days, {min(gaps)} to {max(gaps)} hours apart (median {st.median(gaps)})")
def line(lab, x):
    v = [c['view_gain_per_24h'] for c in x]; s = [c['subscriber_gain_per_24h'] for c in x]
    return dict(group=lab, channels=len(x), median_view_gain_per_24h=med(v), gaining_10000_a_day=sum(i >= 10000 for i in v), share_gaining_10000_a_day=round(sum(i >= 10000 for i in v) / max(len(x), 1), 2), gaining_1000_a_day=sum(i >= 1000 for i in v),
                gaining_under_100_a_day=sum(i < 100 for i in v), median_subscriber_gain_per_24h=round(st.median(s), 1) if s else 0, total_view_gain_per_24h=sum(v),
                passed_both_first=sum(c['passed_both_first'] for c in x), passed_both_third=sum(c['passed_both_third'] for c in x))
table = []
for g in ('World War 2, testimony titles', 'World War 2, topic titles', 'Other history'): table.append(line(g, [c for c in chans if c['history_group'] == g]))
for n in sorted({c['niche'] for c in chans if c['niche']}, key=lambda n: -med([c['view_gain_per_24h'] for c in chans if c['niche'] == n])): table.append(line('Niche: ' + n, [c for c in chans if c['niche'] == n]))
for t in table:
    print(f"  {t['group']:38} n={t['channels']:>3} | median views a day {t['median_view_gain_per_24h']:>6,} | 10,000+ a day {t['gaining_10000_a_day']:>2} ({100 * t['share_gaining_10000_a_day']:3.0f}%) | 1,000+ {t['gaining_1000_a_day']:>2} | under 100 {t['gaining_under_100_a_day']:>3} | "
          f"median subs a day {t['median_subscriber_gain_per_24h']:>5} | passed both {t['passed_both_first']:>2} -> {t['passed_both_third']:>2}")
print('  the 15 new channels that gained most views in the day, any niche (channels that brought an audience with them are left out):')
top = sorted([c for c in chans if not c['likely_prior_audience']], key=lambda c: -c['view_gain_per_24h'])
for c in top[:15]:
    print(f"     +{c['view_gain_per_24h']:>9,} views a day, {c['subscriber_gain_per_24h']:>+7} subs | {c['channel'][:28]:28} {c['subscribers_third']:>7,} subs | {c['history_group'] or c['niche']}")
print('     left out:', ', '.join(f"{c['channel']} ({c['subscribers_third']:,} subs)" for c in sorted(chans, key=lambda c: -c['view_gain_per_24h'])[:25] if c['likely_prior_audience']))
for k in (10, 25, 50):
    x = top[:k]; print(f"     of the top {k}: World War 2 testimony {sum(c['history_group'] == 'World War 2, testimony titles' for c in x)}, World War 2 topic {sum(c['history_group'] == 'World War 2, topic titles' for c in x)}, other history {sum(c['history_group'] == 'Other history' for c in x)}, other niches {sum(not c['history_group'] for c in x)}")
print('  newly past both lines since the first reading:')
for c in chans:
    if c['passed_both_third'] and not c['passed_both_first']: print(f"     {c['channel'][:30]:30} {c['history_group'] or c['niche']:30} subs {c['subscribers_first']:,} -> {c['subscribers_third']:,}")
print('  no longer past both lines:', [c['channel'] for c in chans if c['passed_both_first'] and not c['passed_both_third']] or 'none')

# ---------------------------------------------------------------- 3. the channels that had passed
print('\n3. THE WORLD WAR 2 CHANNELS THAT HAD PASSED, ONE DAY ON')
P = [c for c in chans if c['history_group'].startswith('World War 2') and hist[c['channel_id']]['passed_both'] == 'True']
for c in sorted(P, key=lambda c: -c['view_gain_per_24h']):
    print(f"     {c['channel'][:26]:26} {c['history_group'][14:]:16} subs {c['subscribers_first']:>6,} -> {c['subscribers_second'] or 0:>6,} -> {c['subscribers_third']:>6,} | per 24 h: {c['view_gain_per_24h']:>+9,} views, {c['subscriber_gain_per_24h']:>+6} subs | uploads since {c['uploads_since_first']}")
for lab, x in (('all ten', P), ('six with testimony titles', [c for c in P if 'testimony' in c['history_group']])):
    v = [c['view_gain_per_24h'] for c in x]; s = [c['subscriber_gain_per_24h'] for c in x]
    if x: print(f"  {lab}: n={len(x)} | median per 24 h {med(v):,} views and {st.median(s)} subscribers | range {min(v):,} to {max(v):,} views, {min(s)} to {max(s)} subscribers | all gained subscribers: {all(i > 0 for i in s)}")
conv = [1000 * c['subscriber_gain'] / c['view_gain'] for c in P if c['view_gain'] >= 5000]
if conv: print(f"  subscribers gained per 1,000 views gained in the day (passers with 5,000+ views gained): median {st.median(conv):.1f}, range {min(conv):.1f} to {max(conv):.1f}, n={len(conv)}")

# ---------------------------------------------------------------- 4. a third sample of new channels
print('\n4. A THIRD SAMPLE (ten searches not used before, "this week" filter, newest first)')
S = list(csv.DictReader(open(os.path.join(DATA, 'search_results_recheck.csv'))))
week = [r for r in S if r['filter'].startswith('uploaded this week')]; month = [r for r in S if r['filter'].startswith('this month')]
def ww(r): return bool(r['channel_id'] and WAR2.search(r['video_title']) and not MODERN.search(r['video_title']))
wv = {r['video_id']: r for r in week if ww(r)}
wc = sorted({r['channel_id'] for r in wv.values()})
print(f"  results: {len(week)} | different videos {len({r['video_id'] for r in week})} | World War 2 videos {len(wv)} from {len(wc)} channels | their channel pages loaded: {sum(c in day3 and day3[c]['loaded'] for c in wc)}")
views = sorted(num(r['views']) for r in wv.values())
print(f"  views of those videos: median {med(views):,} | under 100: {sum(v < 100 for v in views)} | under 1,000: {sum(v < 1000 for v in views)} | 10,000+: {sum(v >= 10000 for v in views)}")
tn = [c for c in today.values() if c['new']]
for c in tn: c['ww2'] = share(c, WAR) >= 0.5; c['testimony'] = c['ww2'] and share(c, PERSP) >= 0.3
counted_before = set(hist) | {c['id'] for c in tn}
seen_before = counted_before
third = []
for c in wc:
    d = day3.get(c)
    if not d or not d['loaded'] or not d['new']: continue
    d['ww2'] = share(d, WAR) >= 0.5; d['testimony'] = d['ww2'] and share(d, PERSP) >= 0.3; d['seen'] = c in seen_before
    third.append(d)
fresh3 = [d for d in third if not d['seen']]
print(f"  new channels among them: {len(third)} | not counted in either earlier sample: {len(fresh3)} | of those, in the first study's pages for another reason: {sum(d['id'] in day1 for d in fresh3)}")
print('  (a) the ten searches as a repeat of the first study: every new channel they found')
print(f"     first study, for comparison: World War 2 channels passed {pct(sum(hist[c]['passed_both'] == 'True' for c in hist if hist[c]['topic_group'] == 'World War 2 era'), sum(hist[c]['topic_group'] == 'World War 2 era' for c in hist))} | testimony titles {pct(sum(hist[c]['passed_both'] == 'True' for c in hist if hist[c]['topic_group'] == 'World War 2 era' and hist[c]['title_style'].startswith('Testimony')), sum(hist[c]['topic_group'] == 'World War 2 era' and hist[c]['title_style'].startswith('Testimony') for c in hist))}")
for lab, x in (('all new channels', third), ('...World War 2 channels', [d for d in third if d['ww2']]), ('......testimony titles', [d for d in third if d['testimony']]), ('......topic titles', [d for d in third if d['ww2'] and not d['testimony']])):
    print(f"     {lab:26} passed both {pct(sum(d['both'] for d in x), len(x))} | have a 10,000-view video {sum(d['best'] >= 10000 for d in x)} | under 1,000 views in total {sum(d['views'] < 1000 for d in x)} | median total views {med([d['views'] for d in x]):,}")
print('  (b) only the channels no earlier sample had counted')
for lab, x in (('not counted before', fresh3), ('...World War 2 channels', [d for d in fresh3 if d['ww2']]), ('......testimony titles', [d for d in fresh3 if d['testimony']]), ('......topic titles', [d for d in fresh3 if d['ww2'] and not d['testimony']])):
    print(f"     {lab:26} passed both {pct(sum(d['both'] for d in x), len(x))} | 1,000+ subs {sum(d['subs'] >= 1000 for d in x)} | have a 10,000-view video {sum(d['best'] >= 10000 for d in x)} | under 1,000 views in total {sum(d['views'] < 1000 for d in x)} | median total views {med([d['views'] for d in x]):,}")
for d in sorted(fresh3, key=lambda d: -d['views']):
    s = [r['views'] for r in d['rows'] if r['min'] >= 4][::-1]
    print(f"     {d['name'][:26]:26} {'testimony' if d['testimony'] else 'ww2 topic' if d['ww2'] else 'not ww2':9} subs {d['subs']:>6,} | {len(d['rows']):>2} videos, oldest within {d['oldest']:>2} days | views {d['views']:>9,} | passed {str(d['both']):5} | first uploads {s[:5]}")
with open(os.path.join(DATA, 'third_sample_channels.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['channel_id', 'channel', 'seen_in_an_earlier_sample', 'world_war_2_channel', 'testimony_titles', 'subscribers', 'long_videos_listed', 'first_upload_within_days', 'total_views_listed', 'best_video_views', 'est_hours_conservative', 'passed_both', 'channel_url'])
    for d in sorted(third, key=lambda d: -d['views']): w.writerow([d['id'], d['name'], d['seen'], d['ww2'], d['testimony'], d['subs'], len(d['rows']), d['oldest'], d['views'], d['best'], int(d['hours']), d['both'], 'https://www.youtube.com/channel/' + d['id']])

print('  all three samples together (new World War 2 channels, each counted once in the sample that found it first):')
ids1 = {c for c, h in hist.items() if h['topic_group'] == 'World War 2 era'}; t1 = {c for c in ids1 if hist[c]['title_style'].startswith('Testimony')}; p1 = {c for c in ids1 if hist[c]['passed_both'] == 'True'}
old2 = [c for c in tn if c['id'] not in day1]
print(f"     the setup review's rule for this morning's sample (not in any first-study page): testimony {sum(c['both'] for c in old2 if c['testimony'])} of {sum(c['testimony'] for c in old2)}, any World War 2 {sum(c['both'] for c in old2 if c['ww2'])} of {sum(c['ww2'] for c in old2)}")
ids2 = {c['id'] for c in tn if c['ww2'] and c['id'] not in hist}; t2 = {c['id'] for c in tn if c['testimony'] and c['id'] not in hist}; p2 = {c['id'] for c in tn if c['both'] and c['id'] not in hist}
ids3 = {d['id'] for d in fresh3 if d['ww2']}; t3s = {d['id'] for d in fresh3 if d['testimony']}; p3 = {d['id'] for d in fresh3 if d['both']}
def now_passed(c):
    b = day3.get(c)
    return bool(b and b['loaded'] and b['both'])
for lab, a, b, c in (('testimony titles', t1, t2, t3s), ('any World War 2 titles', ids1, ids2, ids3)):
    k = len(a & p1) + len(b & p2) + len(c & p3); n = len(a) + len(b) + len(c)
    print(f"     {lab:24} first study {len(a & p1)} of {len(a)} | this morning {len(b & p2)} of {len(b)} | third sample {len(c & p3)} of {len(c)} | together, as first measured: {pct(k, n)} | as of the third reading: {pct(sum(now_passed(x) for x in a | b | c), n)}")
for c in sorted((ids1 | ids2) - p1 - p2):
    if now_passed(c): print(f"     passed since it was first measured: {day3[c]['name']} ({day3[c]['subs']:,} subs)")
first_c = {c: day1[c] for c in ids1}; second_c = {c['id']: c for c in tn if c['id'] in ids2}; third_c = {d['id']: d for d in fresh3 if d['ww2']}
print('  the same three samples, cut other ways (each channel as first measured):')
for lab, keep in (('has a 10,000-view video', lambda c: c['best'] >= 10000), ('500+ subscribers', lambda c: c['subs'] >= 500), ('under 1,000 views in total', lambda c: c['views'] < 1000)):
    print(f"     {lab:28} first study {sum(keep(c) for c in first_c.values())} of {len(first_c)} | this morning {sum(keep(c) for c in second_c.values())} of {len(second_c)} | third sample {sum(keep(c) for c in third_c.values())} of {len(third_c)}")
print('  only channels whose first upload is at least two weeks old (they have had time):')
for lab, pool in (('first study', first_c), ('this morning', second_c), ('third sample', third_c), ('all three', {**first_c, **second_c, **third_c})):
    x = [c for c in pool.values() if c['oldest'] >= 14]; t = [c for c in x if c['id'] in t1 | t2 | t3s]
    print(f"     {lab:14} any World War 2 titles: passed {pct(sum(c['both'] for c in x), len(x))} | testimony titles: passed {sum(c['both'] for c in t)} of {len(t)}")
print('  channels under two weeks old in all three samples:', pct(sum(c['both'] for c in {**first_c, **second_c, **third_c}.values() if c['oldest'] < 14), sum(c['oldest'] < 14 for c in {**first_c, **second_c, **third_c}.values())))
print('  the third-upload check on the two fresh samples (new World War 2 channels with 4+ uploads of 4+ minutes, not in the first study):')
seq = {c['id']: [r['views'] for r in c['rows'] if r['min'] >= 4][::-1] for c in list(second_c.values()) + list(third_c.values())}
four = {c: s for c, s in seq.items() if len(s) >= 4}; allc = {**second_c, **third_c}
for lab, keep in (('one of the first three uploads has 1,000+ views', lambda s: max(s[:3]) >= 1000), ('first three uploads all under 1,000 views', lambda s: max(s[:3]) < 1000)):
    x = [c for c, s in four.items() if keep(s)]
    print(f"     {lab:46} {len(x):>2} channels | have a 10,000-view video {sum(max(four[c]) >= 10000 for c in x):>2} | 500+ subscribers {sum(allc[c]['subs'] >= 500 for c in x):>2} | passed both {sum(allc[c]['both'] for c in x)}")
    for c in x:
        if allc[c]['both'] and max(four[c][:3]) < 1000: print(f"        the exception: {allc[c]['name']} | {allc[c]['subs']:,} subs | first uploads {four[c][:8]} | first upload within {allc[c]['oldest']} days")
print('  fresh channels closest to the line (not in the first study, 500 to 999 subscribers):')
for c in sorted(allc.values(), key=lambda c: -c['subs']):
    if 500 <= c['subs'] < 1000: print(f"     {c['name'][:28]:28} {c['subs']:>4} subs | {c['views']:>8,} views | est. hours {int(c['hours']):>6,} | first upload within {c['oldest']} days | {len(c['rows'])} videos | subs per 1,000 views {1000 * c['subs'] / max(c['views'], 1):.1f}")

# ---------------------------------------------------------------- 5. is the run fading?
print('\n5. IS THE RUN FADING?')
def young(snap, ids, rx=None):
    out = []
    for c in ids:
        d = snap.get(c)
        if not d or not d.get('loaded', True): continue
        out += [r['views'] for r in d['rows'] if r['min'] >= 4 and age_low(r['age']) in (1, 2, 3) and (rx is None or rx.search(r['title']))]
    return out
for lab, ids in (('43 new World War 2 channels', ids1), ('13 with testimony titles', t1)):
    for when, snap in (('first reading', day1), ('third reading', day3)):
        v = young(snap, ids)
        print(f"  videos 1 to 3 days old on the {lab:28} at the {when:14} n={len(v):>3} | median {med(v):>6,} | 1,000+: {100 * sum(i >= 1000 for i in v) / max(len(v), 1):3.0f}% | 10,000+: {100 * sum(i >= 10000 for i in v) / max(len(v), 1):3.0f}%")
print('  testimony-titled World War 2 videos on every new World War 2 channel read today, by age (third reading):')
allnew = [day3[c] for c in (ids1 | ids2 | ids3) if c in day3 and day3[c]['loaded']]
for lab, lo, hi in (('2 to 3 days', 2, 3), ('4 to 7 days', 4, 7), ('8 to 14 days', 8, 14), ('2 to 4 weeks', 15, 29), ('1 month or more', 30, 999)):
    rows = [(r['views'], d['id']) for d in allnew for r in d['rows'] if r['min'] >= 4 and PERSP.search(r['title']) and WAR.search(r['title']) and age_low(r['age']) is not None and lo <= age_low(r['age']) <= hi]
    v = [r[0] for r in rows]
    if v: print(f"     {lab:16} n={len(v):>3} from {len({r[1] for r in rows}):>2} channels | median {med(v):>6,} | 1,000+: {100 * sum(i >= 1000 for i in v) / len(v):3.0f}% | 10,000+: {100 * sum(i >= 10000 for i in v) / len(v):3.0f}%")

# ---------------------------------------------------------------- 6. who holds the month's top results
print('\n6. THIS MONTH\'S TOP RESULTS BY VIEWS (ten new searches): how many come from channels under two months old')
tot = collections.Counter()
for q in dict.fromkeys(r['search_query'] for r in month):
    rows = [r for r in month if r['search_query'] == q and ww(r)]
    known = [r for r in rows if r['channel_id'] in day3 and day3[r['channel_id']]['loaded']]
    new = sum(day3[r['channel_id']]['new'] for r in known); small = sum(day3[r['channel_id']]['subs'] < 10000 for r in known)
    tot.update(rows=len(known), new=new, small=small)
    print(f"  {q:48} World War 2 results {len(rows):>2} | from new channels {new:>2} | from channels under 10,000 subs {small:>2} | median views {med([num(r['views']) for r in rows]):>9,}")
print(f"  all ten: {tot['new']} of {tot['rows']} from new channels ({100 * tot['new'] / max(tot['rows'], 1):.0f}%), {tot['small']} from channels under 10,000 subscribers")

# ---------------------------------------------------------------- 7. this morning's uploads, a few hours on
print("\n7. THIS MORNING'S UPLOADS, A FEW HOURS ON (new channels in the uploaded-today sample)")
tv = {}
for r in csv.DictReader(open(os.path.join(SETUP, 'search_results_uploaded_today.csv'))):
    if r['channel_id'] and WAR2.search(r['video_title']) and not MODERN.search(r['video_title']): tv.setdefault(r['video_id'], r)
rowsf = []
for r in tv.values():
    a = today.get(r['channel_id']); b = day3.get(r['channel_id'])
    if not a or not a['new'] or not b or not b['loaded']: continue
    m = next((x for x in b['rows'] if x['title'] == r['video_title']), None)
    if m: rowsf.append((num(r['views']), m['views'], (ts(b['fetched']) - ts(r['fetched_utc'])).total_seconds() / 3600, a['subs'], b['name'], r['video_title']))
if rowsf:
    print(f"  videos matched: {len(rowsf)}, read again {min(x[2] for x in rowsf):.1f} to {max(x[2] for x in rowsf):.1f} hours later")
    print(f"  under 100 views this morning: {sum(x[0] < 100 for x in rowsf)} | of those, 1,000+ now: {sum(x[0] < 100 and x[1] >= 1000 for x in rowsf)} | still under 100: {sum(x[0] < 100 and x[1] < 100 for x in rowsf)}")
    print(f"  1,000+ views now: {sum(x[1] >= 1000 for x in rowsf)} | median now {med([x[1] for x in rowsf])}")
    for x in sorted(rowsf, key=lambda x: -(x[1] - x[0]))[:5]: print(f"     {x[0]:>6,} -> {x[1]:>6,} in {x[2]:.1f} h | {x[4][:22]:22} ({x[3]:,} subs) | {x[5][:70]}")

# ---------------------------------------------------------------- 8. which channels has YouTube accepted?
print('\n8. THE JOIN BUTTON (YouTube offers memberships only to channels in its Partner Program; World War 2 channels with 500+ subscribers)')
M = [r for r in csv.DictReader(open(os.path.join(DATA, 'membership_button.csv'))) if not r['note'] and r['join_button_shown'] in ('yes', 'no')]
for r in M:
    c = day3[r['channel_id']]; r['new'] = c['new']; r['both'] = c['both']; r['subs'] = c['subs']; r['style'] = share(c, PERSP)
newm = [r for r in M if r['new']]; old = [r for r in M if not r['new']]
print(f"  channels checked: {len(M)} | new channels: {len(newm)}, with a Join button: {sum(r['join_button_shown'] == 'yes' for r in newm)} | of the {sum(r['both'] for r in newm)} new ones past both lines: {sum(r['join_button_shown'] == 'yes' and r['both'] for r in newm)}")
print(f"  older channels or channels with 30+ videos: {len(old)}, with a Join button: {sum(r['join_button_shown'] == 'yes' for r in old)}")
for r in sorted(old, key=lambda r: r['subs']):
    if r['join_button_shown'] == 'yes': print(f"     {r['channel'][:28]:28} {r['subs']:>9,} subs | first listed upload within {day3[r['channel_id']]['oldest']} days | {len(day3[r['channel_id']]['rows'])} videos listed")

# ---------------------------------------------------------------- 9. the runner-up niches, sampled the same way
print('\n9. RUNNER-UP NICHES, SAMPLED THE SAME WAY (fresh "this week" searches, newest first; new English channels; no filter on topic)')
R = load(os.path.join(DATA, 'channel_snapshots_runner_ups.jsonl'))
RS = list(csv.DictReader(open(os.path.join(DATA, 'search_results_runner_ups.csv'))))
first = {r['niche']: r for r in csv.DictReader(open(os.path.join(STUDY, 'niche_summary.csv')))}
def fresh_line(lab, ids, snap, searches, ref=''):
    found = [snap[c] for c in ids if c in snap and snap[c]['loaded']]
    x = [c for c in found if c['english'] and c['new']]; v = [c['views'] for c in x]; y = [c for c in x if c['id'] not in counted_before and c['id'] not in niche]
    print(f"  {lab:30} {searches:>2} searches | channels {len(found):>3} | new and English {len(x):>2} | passed both {pct(sum(c['both'] for c in x), len(x)):28} | 10,000-view video {sum(c['best'] >= 10000 for c in x):>2} | "
          f"under 1,000 views in total {sum(i < 1000 for i in v):>2} | median total views {med(v):>6,} | not counted before: passed {sum(c['both'] for c in y)} of {len(y)}{ref}")
    return x
ww_ids = list(dict.fromkeys(r['channel_id'] for r in week if r['channel_id']))
fresh_line('World War 2 (ten searches)', ww_ids, day3, 10, ' | first study, history niche: 11 of 27')
for n in dict.fromkeys(r['niche'] for r in RS):
    x = fresh_line(n, list(dict.fromkeys(r['channel_id'] for r in RS if r['niche'] == n and r['channel_id'])), R, len({r['search_query'] for r in RS if r['niche'] == n}), f" | first study: {first[n]['new_both']} of {first[n]['new']}")
    for c in sorted(x, key=lambda c: -c['views'])[:4]: print(f"        {c['name'][:28]:28} {c['subs']:>6,} subs | {c['views']:>9,} views | passed {str(c['both']):5} | subs per 1,000 views {1000 * c['subs'] / max(c['views'], 1):4.1f} | {c['rows'][0]['title'][:60]}")

with open(os.path.join(DATA, 'recheck_channels.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(chans[0])); w.writeheader(); w.writerows(sorted(chans, key=lambda c: -c['view_gain_per_24h']))
with open(os.path.join(DATA, 'recheck_niches.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(table[0])); w.writeheader(); w.writerows(table)
print('\nwrote recheck_channels.csv, recheck_niches.csv and third_sample_channels.csv')
