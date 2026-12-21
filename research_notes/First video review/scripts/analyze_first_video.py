#!/usr/bin/env python3
"""Rebuild every number in reports/First video review.md from the raw files. No network access needed.

    python3 analyze_first_video.py

Reads
  ../search_results_live.csv        7 searches x 3 filters on signed-out YouTube, 2026-12-21 (exact view counts)
  ../channel_snapshots.jsonl        the /videos page of 37 channels behind the videos that matter (rounded view counts)
  ../../WWII Casebook setup review/day2_videos.csv   the two earlier snapshots ChatGPT quoted
Writes title_families.csv next to the raw files: one row per video in the three title groups the report compares.

Search pages show exact view counts; channel pages round above 1,000 ("146 thousand views"). When a video appears in
both, the search figure is used. Videos under 3 minutes (Shorts, clips, placeholders) are left out of every count.
"""
import collections, csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.dirname(HERE)
REVIEW = os.path.join(os.path.dirname(DATA), 'WWII Casebook setup review')

def num(s):
    if not s: return 0
    s = s.lower().replace(',', '')
    if s.startswith('no '): return 0
    m = re.search(r'([\d.]+)\s*(thousand|million|billion|k|m|b)?\b', s)
    if not m: return 0
    return int(round(float(m.group(1)) * {'thousand': 1e3, 'k': 1e3, 'million': 1e6, 'm': 1e6, 'billion': 1e9, 'b': 1e9}.get(m.group(2), 1)))
def mins(s):
    p = [int(x) for x in re.findall(r'\d+', s or '')]
    if not p or ':' not in (s or ''): return 0
    while len(p) < 3: p = [0] + p
    return p[0] * 60 + p[1] + p[2] / 60
def age_days(s):
    """Lower bound in days for a relative label ("11d ago", "2 weeks ago", "1mo ago")."""
    m = re.search(r'(\d+)\s*(mo|y|w|d|h|min|second|minute|hour|day|week|month|year)', (s or '').lower())
    if not m: return None
    return int(m.group(1)) * {'second': 0, 'min': 0, 'minute': 0, 'h': 1 / 24, 'hour': 1 / 24, 'd': 1, 'day': 1, 'w': 7, 'week': 7,
                              'mo': 30, 'month': 30, 'y': 365, 'year': 365}[m.group(2)]
def norm(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()

# ---------- load ----------
chans = {}
for line in open(os.path.join(DATA, 'channel_snapshots.jsonl')):
    c = json.loads(line); chans[c['channel_id']] = c
videos = {}                                   # (channel_id, normalised title) -> record
for r in csv.DictReader(open(os.path.join(DATA, 'search_results_live.csv'))):
    if not r['video_id']: continue
    videos[(r['channel_id'], norm(r['video_title']))] = dict(channel_id=r['channel_id'], channel=r['channel'].split(' and ')[0].strip(),
        title=r['video_title'].strip(), views=num(r['views']), age=r['age_label'], length=r['length'], source='search page (exact)')
for cid, c in chans.items():
    for u in c['uploads']:
        k = (cid, norm(u['title']))
        if k not in videos:
            videos[k] = dict(channel_id=cid, channel=c['channel'].strip(), title=u['title'].strip(), views=num(u['views']), age=u['age'],
                             length=u['length'], source='channel page (rounded)')
long = [v for v in videos.values() if mins(v['length']) >= 3]
def subs(v): return (chans.get(v['channel_id']) or {}).get('subscribers') or ''
def line(v): return f"  {v['views']:>9,}  {v['age'][:13]:13} {v['length']:>8}  {v['channel'][:24]:24} {subs(v):>14} subs | {v['title'][:100]}"
def table(sel):
    for v in sorted(sel, key=lambda v: -v['views']): print(line(v))
def counts(sel): return f"{len(sel)} videos, {sum(v['views'] >= 10000 for v in sel)} with 10,000+ views, {sum(v['views'] < 1000 for v in sel)} under 1,000"
print(f"{len(videos)} videos collected ({len(long)} of 3+ minutes) from {len(chans)} channel pages and the search pages\n")

# ---------- 1. ChatGPT's figures ----------
print("1. ChatGPT's two competitor figures, in the 20 and 21 December snapshots and in today's search")
for r in csv.DictReader(open(os.path.join(REVIEW, 'day2_videos.csv'))):
    if re.search(r'g[öo]ring what hitler was like', r['video_title'], re.I):
        live = [v for v in long if norm(v['title']) == norm(r['video_title']) and v['channel'].strip() == r['channel'].strip()]
        print(f"  {r['channel'].strip():24} {int(r['views_day1']):>8,} -> {int(r['views_day2']):>8,} -> {live[0]['views'] if live else 0:>8,} (live)  {r['length']:>8}  {r['video_title'][:70]}")

# ---------- 2. is the proposed title taken? ----------
PROPOSED = 'What Hitler Was Like Behind Closed Doors, According to Hermann Göring'
same = [v for v in videos.values() if norm(v['title']) == norm(PROPOSED)]
print(f"\n2. Videos already using ChatGPT's exact title: {len(same)}")

# ---------- 3. the 'what Hitler was like' title family ----------
FAMILY = re.compile(r"what (he|hitler) was (really |actually )?like", re.I)
fam = [v for v in long if FAMILY.search(v['title'])]
print(f"\n3. Titles asking what Hitler was like: {counts(fam)}")
table(fam)
by_title = collections.defaultdict(list)
for v in fam: by_title[norm(v['title'])].append(v)
copies = []
for t, vs in by_title.items():
    if len({v['channel_id'] for v in vs}) > 1:
        top = max(vs, key=lambda v: v['views']); copies += [v for v in vs if v is not top]
print(f"   Word-for-word copies of another channel's title: {len(copies)}; views {sorted(v['views'] for v in copies)}")
originals = [v for v in fam if v not in copies]
print(f"   Leaving the copies out: {counts(originals)}")
print(f"   Witnesses in the 10,000+ videos: {len({norm(v['title']) for v in originals if v['views'] >= 10000})} different titles from {len({v['channel_id'] for v in originals if v['views'] >= 10000})} channels")
short = [v for v in originals if mins(v['length']) < 20]; longer = [v for v in originals if mins(v['length']) >= 20]
print(f"   Under 20 minutes: {counts(short)}; views {sorted((v['views'] for v in short), reverse=True)}")
print(f"   20 minutes or more: {counts(longer)}; views {sorted((v['views'] for v in longer), reverse=True)}")

# ---------- 4. 'behind closed doors' ----------
DOORS = re.compile(r"closed doors", re.I); WAR = re.compile(r"hitler|nazi|g[öo]ring|goering|reich|nuremberg|stalin|berghof|wwii|ww2", re.I)
doors = [v for v in long if DOORS.search(v['title']) and WAR.search(v['title'])]
print(f"\n4. World War 2 titles with 'closed doors': {counts(doors)}")
table(doors)

# ---------- 5. Göring talking about Hitler as an opening video ----------
print("\n5. Channels that opened with a Göring-on-Hitler video (upload order, oldest first; placeholders under 4 minutes skipped)")
GH = re.compile(r"g[öo]ring.*hitler", re.I); ASKED_ABOUT_HITLER = re.compile(r"g[öo]ring what hitler", re.I)
for cid, c in chans.items():
    ups = [u for u in c['uploads'][::-1] if mins(u['length']) >= 4]
    for i, u in enumerate(ups[:2], 1):
        if ASKED_ABOUT_HITLER.search(u['title']):
            print(f"  {c['channel'].strip():22} {c['subscribers']:>14} subs, {len(ups)} uploads | upload {i}: {num(u['views']):>8,} views, {u['length']}, {u['age']} | {u['title'][:75]}")
gh_all = [v for v in long if GH.search(v['title']) and (age_days(v['age']) or 999) <= 31]
print(f"   All Göring-and-Hitler titles from the last month in the data: {counts(gh_all)}")

# ---------- 6. short videos on the two channels that use this frame most ----------
print("\n6. New channels that publish 8 to 20 minute videos in this style")
for name in ('WWII Answered', 'Iron Vault'):
    c = next(c for c in chans.values() if c['channel'].strip() == name)
    ups = [u for u in c['uploads'] if mins(u['length']) >= 4]
    L = sorted(mins(u['length']) for u in ups); V = [num(u['views']) for u in ups]
    hours = sum(num(u['views']) * min(15, mins(u['length']) * (0.20 if mins(u['length']) <= 20 else 0.10 if mins(u['length']) <= 60 else 0.05)) / 60 for u in ups)
    print(f"  {name:14} {c['subscribers']:>13} subs | {len(ups)} uploads, {L[0]:.0f} to {L[-1]:.0f} min (median {L[len(L) // 2]:.0f}), oldest '{c['uploads'][-1]['age']}' | "
          f"{sum(V):,} views | {sum(v >= 10000 for v in V)} with 10,000+ | est. {hours:,.0f} hours | {num(c['subscribers']) / sum(V) * 1000:.1f} subs per 1,000 views")
sec = [v for v in originals if re.search(r'secretary', v['title'], re.I)]
print("   Same witness, two lengths:"); table(sec)

# ---------- 7. courtroom packaging ----------
COURT = re.compile(r"nuremberg|on the stand|cross-?exam|testimony|documents|courtroom|trial", re.I); GO = re.compile(r"g[öo]ring|goering", re.I)
court = [v for v in long if GO.search(v['title']) and COURT.search(v['title']) and (age_days(v['age']) or 999) <= 60]
print(f"\n7. Göring titles from the last two months that lead with the trial itself: {counts(court)}")
table(court)

# ---------- 8. what the hit channels uploaded next ----------
print("\n8. Upload order on the two channels (oldest first), views")
for name in ('WWII Answered', 'Iron Vault'):
    c = next(c for c in chans.values() if c['channel'].strip() == name)
    ups = [u for u in c['uploads'][::-1] if mins(u['length']) >= 4]
    asked = [u for u in ups if re.search(r"asked", u['title'], re.I)]
    print(f"  {name}: {len(asked)} of {len(ups)} titles use 'asked'; of those {sum(num(u['views']) >= 10000 for u in asked)} have 10,000+; "
          f"other titles: {sum(num(u['views']) >= 10000 for u in ups if u not in asked)} of {len(ups) - len(asked)}")

# ---------- output ----------
with open(os.path.join(DATA, 'title_families.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['group', 'video_title', 'channel', 'channel_subscribers', 'views', 'age_label', 'length', 'word_for_word_copy', 'view_count_source', 'channel_url'])
    for group, sel in (("asks what Hitler was like", fam), ("has 'closed doors'", doors), ("Göring and Hitler, last month", gh_all), ("Göring, leads with the trial, last two months", court)):
        for v in sorted(sel, key=lambda v: -v['views']):
            w.writerow([group, v['title'], v['channel'], subs(v), v['views'], v['age'], v['length'], 'yes' if v in copies else '', v['source'],
                        'https://www.youtube.com/channel/' + v['channel_id'] if v['channel_id'] else ''])
print("\nwrote title_families.csv")
