#!/usr/bin/env python3
"""Checks made after the rule was applied. Descriptive: none of them changes the pick. No network access."""
import csv, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import titles as t
k, med = t.k, t.med
try: num = k.num
except AttributeError:
    sys.path.insert(0, os.path.join(t.NOTES, 'Niche that lasts', 'scripts')); from analyze_stage import num
C = t.load(); PICKS = ['North Korea', 'India', 'Amazon', 'Burundi', 'Tajikistan']; one = lambda r: r['places'] if len(r['places']) == 1 else []
print('1. The same test the other way round: best five on half B (8+ channels there), checked on half A')
P = t.table(C, one, 'place', 0)
for n, s in sorted((x for x in P if x[1]['B'][0] >= 8), key=lambda x: -x[1]['B'][1])[:5]: print(f"   {n:14} half B {s['B'][1]:.2f}x on {s['B'][0]:>2} | half A {s['A'][1]:.2f}x on {s['A'][0]:>2} -> {'confirmed' if s['A'][0] >= 5 and s['A'][1] > 1 else 'not confirmed'}")
print('\n2. New channels only (first listed video 59 days old or less): the place against the channel\'s own middle video')
for p in PICKS + ['Yakutia', 'Siberia']:
    x = [rs for rs in ([r for r in v['vids'] if r['places'] == [p]] for v in C.values() if v['new']) if rs]; l = [med([r['lift'] for r in rs]) for rs in x]
    print(f"   {p:12} new channels with one: {len(x):>2} | beat own middle: {sum(i > 1 for i in l):>2} | middle lift {med(l):.2f}x | middle views of those videos {med([r['views'] for rs in x for r in rs]):>8,.0f} | best at 10,000+: {sum(max(r['views'] for r in rs) >= 10000 for rs in x)}")
print('\n3. Is it a wave? Share of videos on the place posted in the last 60 days (all videos here are 7 to 365 days old)')
age = lambda r: k.age_low(r['age']) or 0; allv = [r for v in C.values() for r in v['vids'] if len(r['places']) == 1]
print(f"   all places   {sum(age(r) <= 60 for r in allv):>5} of {len(allv):>5} ({sum(age(r) <= 60 for r in allv) / len(allv):.0%})")
for p in PICKS: x = [r for r in allv if r['places'] == [p]]; print(f"   {p:12} {sum(age(r) <= 60 for r in x):>5} of {len(x):>5} ({sum(age(r) <= 60 for r in x) / len(x):.0%})")
def days(label):
    m = re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year|s|min|h|d|w|mo|y)', (label or '').lower())
    if not m: return None
    return int(m.group(1)) * {'second': 0, 's': 0, 'minute': 0, 'min': 0, 'hour': 1 / 24, 'h': 1 / 24, 'day': 1, 'd': 1, 'week': 7, 'w': 7, 'month': 30, 'mo': 30, 'year': 365, 'y': 365}[m.group(2)]
Wd = k.lanes.WORDS['world']; DOC = re.compile((Wd.pattern if hasattr(Wd, 'pattern') else Wd) + '|documentary', re.I); live = list(csv.DictReader(open(os.path.join(OUT, 'live_searches.csv'))))
print('\n4. Live check again, counting only look-alike videos (title uses the niche\'s words, names the place as a whole word) that are 2+ days old')
print('   place        | as the rule counts: at 1,000+ | look-alikes only: at 1,000+ | at 10,000+ | middle views')
for p in PICKS:
    rx = re.compile(r'(?<![A-Za-z])' + re.escape(p) + r'(?![a-z])', re.I); seen = {r['video_id']: r for r in live if r['place'] == p}
    a = [num(r['views']) for r in seen.values() if re.search(p, r['video_title'], re.I) and (days(r['age_label']) or 0) >= 2]; b = sorted(num(r['views']) for r in seen.values() if rx.search(r['video_title']) and DOC.search(r['video_title']) and (days(r['age_label']) or 0) >= 2)
    print(f"   {p:12} | {sum(x >= 1000 for x in a):>2} of {len(a):>2} ({sum(x >= 1000 for x in a) / max(len(a), 1):.0%}) | {sum(x >= 1000 for x in b):>2} of {len(b):>2} ({sum(x >= 1000 for x in b) / max(len(b), 1):.0%}) | {sum(x >= 10000 for x in b):>2} | {b[len(b) // 2] if b else 0:>7,}")
print('\n5. Copies: the same title used by more than one channel this month (first 45 letters the same)')
norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip(); g = {}
for r in {r['video_id']: r for r in live}.values(): g.setdefault(norm(r['video_title'])[:45], {})[r['channel_id']] = r
for key, d in sorted(g.items(), key=lambda x: -max(num(r['views']) for r in x[1].values())):
    if len(d) >= 2: print(f"   \"{key}…\": " + ' | '.join(f"{num(r['views']):,} ({r['age_label']})" for r in sorted(d.values(), key=lambda r: -num(r['views']))))
