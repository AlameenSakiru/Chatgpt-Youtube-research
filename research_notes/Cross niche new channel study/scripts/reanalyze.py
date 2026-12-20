#!/usr/bin/env python3
"""Rebuild the headline tables of the cross-niche study from the two raw files in this folder's parent:
search_results.csv and channel_snapshots.jsonl. No network access needed.

    python3 reanalyze.py

Definitions (same as the report):
- week sample   = channels found by a search with YouTube's "this week" upload filter (not sorted by views)
- English       = the channel's latest titles are almost all ASCII and contain common English words
- new channel   = fewer than 30 long videos listed (so the whole upload history is visible) and oldest upload at most 59 days old
- very new      = same, oldest upload at most 20 days old
- hours         = views x assumed minutes watched: 20% of length up to 20 min, 10% for 20-60 min, 5% above, capped at 15 min per view
- prior audience= subscribers above 5% of the views listed (too many subscribers for the views shown)
- passed both   = 1,000+ subscribers, 4,000+ estimated hours, and no prior-audience flag
"""
import csv, json, math, os, re, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.dirname(HERE)

def num(s):
    if not s: return None
    s = s.lower().replace(',', '')
    if s.startswith('no '): return 0
    m = re.search(r'([\d.]+)\s*(thousand|million|billion|k|m|b)?', s)
    if not m: return None
    return int(float(m.group(1)) * {'thousand': 1e3, 'k': 1e3, 'million': 1e6, 'm': 1e6, 'billion': 1e9, 'b': 1e9}.get(m.group(2), 1))
def secs(s):
    if not s or ':' not in s: return None
    p = [int(x) for x in s.split(':')]
    return p[-1] + 60 * p[-2] + (3600 * p[-3] if len(p) > 2 else 0)
def age_days(s):
    """Upper bound in days for YouTube's relative label ("3 weeks ago" -> 27)."""
    if not s: return None
    m = re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year)', s.lower())
    if not m: return None
    n, u = int(m.group(1)), m.group(2)
    return {'second': 1, 'minute': 1, 'hour': 1, 'day': n, 'week': n * 7 + 6, 'month': n * 30 + 29, 'year': n * 365 + 364}[u]
def watch_min(length_s):
    if not length_s: return 0
    m = length_s / 60
    return min(m * (0.20 if m <= 20 else 0.10 if m <= 60 else 0.05), 15)
def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (max(0, (c - h) / d), min(1, (c + h) / d))

chans = {}
for line in open(os.path.join(DATA, 'channel_snapshots.jsonl')):
    d = json.loads(line)
    rows = [{'views': num(u['views']) or 0, 'age': age_days(u['age']), 'len': secs(u['length']), 'title': u['title']} for u in d['uploads']]
    subs = num(d['subscribers']); listed = len(rows)
    ages = [r['age'] for r in rows if r['age'] is not None]
    oldest = max(ages) if ages else None
    views = sum(r['views'] for r in rows)
    hours = round(sum(r['views'] * watch_min(r['len']) for r in rows) / 60)
    complete = 0 < listed < 30
    lens = [r['len'] for r in rows if r['len']]
    t = ' '.join(r['title'] for r in rows[:10]); letters = [ch for ch in t if ch.isalpha()]
    words = set(re.findall(r"[a-z']+", t.lower()))
    english = bool(letters) and sum(ch.isascii() for ch in letters) / len(letters) > 0.97 and \
        len(words & {'the', 'of', 'and', 'to', 'in', 'a', 'is', 'you', 'how', 'why', 'what', 'that', 'for', 'with', 'this'}) >= 3
    prior = bool(subs and views and subs > 0.05 * views)
    chans[d['channel_id']] = {'name': d['channel'], 'subs': subs or 0, 'listed': listed, 'oldest': oldest, 'views': views, 'hours': hours, 'rows': rows,
        'english': english, 'new': bool(complete and oldest is not None and oldest <= 59), 'very_new': bool(complete and oldest is not None and oldest <= 20),
        'best': max([r['views'] for r in rows], default=0), 'median_len': st.median(lens) / 60 if lens else None,
        'both': bool(subs and subs >= 1000 and hours >= 4000 and not prior)}

MAP1 = {'Stoicism and psychology': 'Psychology explainers', 'AI model tests': 'AI news and model tests', 'Software tutorials': 'AI at work tutorials'}
week = {}; lanes = {}
for r in csv.DictReader(open(os.path.join(DATA, 'search_results.csv'))):
    if r['filter'] != 'uploaded this week' or not r['channel_id']: continue
    if r['pass'] == 'pass 3':
        if int(r['position']) <= 25: lanes.setdefault(r['niche_or_lane'].replace('History lane: ', ''), {})[r['channel_id']] = 1
    elif r['pass'] == 'pass 1' or int(r['position']) <= 25:
        week.setdefault(MAP1.get(r['niche_or_lane'], r['niche_or_lane']), {})[r['channel_id']] = 1

def line(label, cs, only_new=False):
    new = [c for c in cs if c['new']]; k = sum(c['both'] for c in new); n = len(new); lo, hi = wilson(k, n)
    med = int(st.median([c['views'] for c in new])) if new else 0
    print(f"{label:50} " + ('' if only_new else f"english {len(cs):>3} | ") + f"new {n:>3} | passed both {k:>2} ({100 * k / n if n else 0:4.1f}%, 95% {100 * lo:2.0f}-{100 * hi:2.0f}) | "
          f"new with a 10k+ video {sum(c['best'] >= 10000 for c in new):>2} | median views of a new channel {med:,}")

print('1. NICHES (week sample, English channels)')
for niche, ids in sorted(week.items(), key=lambda kv: -sum(chans[i]['both'] and chans[i]['new'] and chans[i]['english'] for i in kv[1] if i in chans) /
                         max(1, sum(chans[i]['new'] and chans[i]['english'] for i in kv[1] if i in chans))):
    line(niche, [chans[i] for i in ids if i in chans and chans[i]['english']])
u = {i for ids in week.values() for i in ids if i in chans and chans[i]['english']}
line('ALL NICHES, each channel counted once', [chans[i] for i in u])

print('\n2. HISTORY LANES (week sample, English channels)')
for lane, ids in lanes.items():
    line(lane, [chans[i] for i in ids if i in chans and chans[i]['english']])

WAR = re.compile(r"ww2|wwii|world war|german|hitler|nazi|reich|luftwaffe|u-boat|panzer|wehrmacht|\bss\b|gestapo|nuremberg|d-day|normandy|stalingrad|pearl harbor|pacific|japan|marines|soviet|red army|eastern front|pow\b|g\.?i\.?s?\b|1939|194\d|göring|goring|speer|rommel|himmler|auschwitz|holocaust|churchill|eisenhower|patton", re.I)
PERSP = re.compile(r"they asked|what .{3,70}(said|told|wrote|admitted|revealed|privately|confessed|heard|saw|thought|cabled|feared)\b|(couldn.t|could not|refused to) (understand|believe|figure)|terrified of|feared most|really thought|actually reacted|thought of american|shocked (the )?(germans|japanese)|made no sense to|through (german|japanese|soviet|enemy) eyes|when they (didn.t|thought no one)", re.I)
pool = dict(week.get('History documentary', {}))
for ids in lanes.values(): pool.update(ids)
hist = [chans[i] for i in pool if i in chans and chans[i]['english']]
def share(c, rx): return sum(bool(rx.search(r['title'])) for r in c['rows']) / len(c['rows'])
ww2 = [c for c in hist if c['new'] and share(c, WAR) >= 0.5]; other = [c for c in hist if c['new'] and share(c, WAR) < 0.5]
print('\n3. ALL HISTORY SEARCHES POOLED (new English channels only, each counted once)')
line('All history', [c for c in hist if c['new']], only_new=True)
line('World War 2 era (half or more of titles)', ww2, only_new=True)
line('  ...with testimony or other-side titles (30%+)', [c for c in ww2 if share(c, PERSP) >= 0.3], only_new=True)
line('  ...with ordinary topic titles', [c for c in ww2 if share(c, PERSP) < 0.3], only_new=True)
line('  ...1-5 uploads so far', [c for c in ww2 if c['listed'] <= 5], only_new=True)
line('  ...6-12 uploads so far', [c for c in ww2 if 6 <= c['listed'] <= 12], only_new=True)
line('  ...13+ uploads so far', [c for c in ww2 if c['listed'] >= 13], only_new=True)
line('  ...first upload within about 20 days', [c for c in ww2 if c['very_new']], only_new=True)
line('Other history', other, only_new=True)
