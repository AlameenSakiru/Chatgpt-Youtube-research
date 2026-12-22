#!/usr/bin/env python3
"""Lanes inside places and hidden towns. The idea came from the first 14 'this week' searches; the 22 top-up searches are the check.
One region: a single state, province or country is named in 40% or more of the titles.
World tour: not one region, and 40% or more of the titles say 'living in', 'how people live', '4K', 'unseen' and the like."""
import csv, os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analyze_fresh import C, NEW, OLD, FOL, OUT, SEARCHES, a, goal, up, mk
from stage3 import TOPUP3
P = 'Places and hidden towns'; J = {r['channel_id']: r['join_button_shown'] for r in csv.DictReader(open(os.path.join(OUT, 'join_button.csv')))}
STATES = 'Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|New Hampshire|New Jersey|New Mexico|New York|North Carolina|South Carolina|North Dakota|South Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|Rhode Island|Tennessee|Texas|Texan|Utah|Vermont|Virginia|Washington|Wisconsin|Wyoming|Appalachia'.split('|')
OTHER = 'Alberta|Manitoba|Ontario|Saskatchewan|British Columbia|Newfoundland|Canad|South Africa|Ireland|Irish|Scotland|Scottish|England|Wales|Australia|Tasmania|New Zealand|Mexico|Colombia|Singapore|Zimbabwe|Kenya|Philippine|India'.split('|')
def region(v):
    t = [r['title'] for r in v['rows']]; s = {x: sum(bool(re.search(r'\b' + x, y)) for y in t) / len(t) for x in STATES + OTHER}; k = max(s, key=s.get); return k if s[k] >= 0.4 else ''
TOUR = re.compile(r"living in|how people (really |actually )?live|(real )?life in|\b4k\b|\b8k\b|unseen|impossible places|travel documentary", re.I)
def lane(v): return ('one US state' if region(v) in STATES else 'one other region') if region(v) else 'world tour' if sum(bool(TOUR.search(r['title'])) for r in v['rows']) / len(v['rows']) >= 0.4 else 'mixed lists'
if __name__ == '__main__':
    top = set(TOPUP3[P][0]); first = {r['channel_id'] for r in csv.DictReader(open(os.path.join(OUT, 'fresh_searches.csv'))) if r['niche'] == P and r['filter'].startswith('this week') and r['search_query'] not in top}
    for lab, x in (('first searches (where the idea came from)', [v for v in NEW[P] if v['id'] in first]), ('top-up searches (the check)', [v for v in NEW[P] if v['id'] not in first])):
        print(f'\n{lab}: new channels at 80% of the numbers')
        for l in ('one US state', 'one other region', 'world tour', 'mixed lists'):
            y = [v for v in x if lane(v) == l]; z = [v for v in y if v['oldest'] > 31]; print(f"   {l:18} {a.pct(sum(map(goal, y)), len(y)):32} | 32-59 days old {sum(map(goal, z))} of {len(z)} | any video over 1,000 views {sum(v['best'] >= 1000 for v in y)}")
    print('\nolder channels a faceless creator could match, still at 1,000+ | follow-up still at 1,000+ (stopped) | Join button')
    for l in ('one US state', 'one other region', 'world tour', 'mixed lists'):
        o = [v for v in OLD[P] if mk.get(v['id']) == 'yes' and lane(v) == l]; f = [v for v in FOL[P] if mk.get(v['id']) == 'yes' and lane(v) == l]; j = [v for v in OLD[P] if lane(v) == l and v['subs'] >= 1000 and v['id'] in J and mk.get(v['id']) == 'yes']
        print(f"   {l:18} {sum(map(up, o))} of {len(o)} | {sum(map(up, f))} of {len(f)} ({sum(not v['recent'] for v in f)} stopped) | {sum(J[v['id']] == 'yes' for v in j)} of {len(j)}")
    if 'list' in sys.argv:
        for v in sorted({v['id']: v for v in NEW[P] + OLD[P] + FOL[P] if region(v) and mk.get(v['id']) != 'no'}.values(), key=lambda v: -(v['typical'] or v['best'])):
            print(f"{'*' if v['new'] and goal(v) else ' '} {'new' if v['new'] else 'old'} | {region(v):14} | {v['subs']:>8,.0f} | typical {v['typical'] or 0:>7,.0f} | best {v['best']:>9,.0f} | {v['min']:>3}m | {len(v['recent']):>2}/30d | {v['start']/30.4:4.0f} mo | {v['name'][:24]:24} | {max(v['rows'], key=lambda r: r['views'])['title'][:80]}")
