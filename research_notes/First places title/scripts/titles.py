#!/usr/bin/env python3
"""Which places, wordings and hooks beat a channel's own middle video. Found on half A, checked on half B. No network access.

    python3 titles.py            # the tables
    python3 titles.py place Iceland ...   # the videos behind a place"""
import hashlib, os, re, statistics as st, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); NOTES = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, os.path.join(NOTES, 'Police cases and world places check', 'scripts'))
import common as k
med = lambda x: st.median(x) if x else 0
STATES = k.states.STATES
US = STATES + ['Puerto Rico', 'Guam', 'American Samoa', 'Tutuila', 'Saipan', 'Virgin Islands', 'Appalachia', 'Texas']
WORLD = """Afghanistan Albania Algeria Andorra Angola Argentina Armenia Australia Austria Azerbaijan Bahamas Bahrain Bangladesh Barbados Belarus Belgium Belize Benin Bhutan Bolivia Bosnia Botswana Brazil Brunei Bulgaria
Burkina Faso|Burundi|Cambodia|Cameroon|Canada|Cape Verde|Chad|Chile|China|Colombia|Comoros|Congo|Costa Rica|Croatia|Cuba|Cyprus|Czech Republic|Denmark|Djibouti|Dominican Republic|Ecuador|Egypt|El Salvador|Eritrea|Estonia|Eswatini|Ethiopia|Fiji|Finland|France|Gabon|Gambia|Germany|Ghana|Greece|Grenada|Guatemala|Guyana|Haiti|Honduras|Hungary|Iceland|India|Indonesia|Iran|Iraq|Ireland|Israel|Italy|Jamaica|Japan|Jordan|Kazakhstan|Kenya|Kiribati|Kosovo|Kuwait|Kyrgyzstan|Laos|Latvia|Lebanon|Lesotho|Liberia|Libya|Liechtenstein|Lithuania|Luxembourg|Madagascar|Malawi|Malaysia|Maldives|Mali|Malta|Mauritania|Mauritius|Mexico|Moldova|Monaco|Mongolia|Montenegro|Morocco|Mozambique|Myanmar|Namibia|Nauru|Nepal|Netherlands|New Zealand|Nicaragua|Niger|Nigeria|North Korea|North Macedonia|Norway|Oman|Pakistan|Palau|Panama|Papua New Guinea|Paraguay|Peru|Philippines|Poland|Portugal|Qatar|Romania|Russia|Rwanda|Samoa|San Marino|Saudi Arabia|Senegal|Serbia|Seychelles|Sierra Leone|Singapore|Slovakia|Slovenia|Somalia|Somaliland|South Africa|South Korea|South Sudan|Spain|Sri Lanka|Sudan|Suriname|Sweden|Switzerland|Syria|Taiwan|Tajikistan|Tanzania|Thailand|Timor-Leste|Togo|Tonga|Tunisia|Turkey|Turkmenistan|Tuvalu|Uganda|Ukraine|United Arab Emirates|Uruguay|Uzbekistan|Vanuatu|Vatican|Venezuela|Vietnam|Yemen|Zambia|Zimbabwe|
Greenland|Siberia|Svalbard|Faroe Islands|Patagonia|Tibet|Lapland|Yakutia|Yakutsk|Oymyakon|Norilsk|Chukotka|Kamchatka|Scotland|England|Wales|Tasmania|Sicily|Sardinia|Bali|Borneo|Sumatra|Socotra|Tristan da Cunha|Nunavut|Yukon|Newfoundland|Antarctica|Amazon|Sahara|Himalayas|Ladakh|Hong Kong|Dubai|Tokyo|Bermuda|Zanzibar|Falkland Islands|Easter Island|Galapagos|Coober Pedy|Dharavi|Arctic""".replace('\n', '|')
WORLD = [w.strip() for part in WORLD.split('|') for w in ([part] if ' ' in part.strip() and '|' not in part and len(part.split()) <= 3 else part.split()) if w.strip()]
FIX = {'Burkina': 'Burkina Faso', 'Faso': None, 'Costa': 'Costa Rica', 'Rica': None}
NAMES = sorted(set(US + [n for n in WORLD if n not in ('Faso', 'Rica', 'Burkina', 'Costa')] + ['Burkina Faso', 'Costa Rica']), key=len, reverse=True)
RX = [(n, re.compile(r'(?<![A-Za-z])' + re.escape(n) + r"(?![a-z])", re.I)) for n in NAMES]
SAME = {'Tutuila': 'American Samoa', 'Yakutsk': 'Yakutia', 'Oymyakon': 'Yakutia'}
def places(title):
    t = title; out = []
    for n, rx in RX:
        if rx.search(t): out.append(SAME.get(n, n)); t = rx.sub(' ', t)
    return sorted(set(out))
WORDING = [('How people live in…', r"how (the |\w+ )?(people|families|nomads|locals|\d[\d,.]* (million )?people) (really |actually |still )?(live|survive)"), ('Living in…', r"\bliving (in|on|at)\b"), ('Real life in…', r"real life (in|on)"),
           ('This is life in…', r"this is (real )?life (in|on)|what life is (really |actually )?like"), ('Life in…', r"\blife (in|on|inside)\b"), ('Unseen, Wonders of, Inside…', r"unseen|wonders of|\binside\b|impossible places"),
           ('PLACE first, then a line', r"^[^a-z]{3,32}\s*[:|–—-]")]
def wording(title): return next((n for n, rx in WORDING if re.search(rx, title, re.I if not rx.startswith('^') else 0)), 'other')
HOOKS = {'a number (people, money, degrees)': r"\d", 'a superlative (most, coldest, poorest…)': r"\b(most|coldest|hottest|poorest|richest|happiest|strangest|largest|smallest|deadliest|safest|driest|loneliest|harshest|toughest|emptiest|least)\b",
         'why or how question': r"\bwhy\b|\bhow (do|does|did|can|could)\b", 'hidden, secret, never see, truth': r"hidden|secret|forbidden|never see|nobody|no one|untold|truth|really|reality|isn.t what",
         'no roads, no sun, without…': r"\bno (roads?|airports?|sun|trees|cars|electricity|internet|crime|army|rivers?|shops?|doctors?)\b|without", 'survive, extreme, harsh, dangerous': r"surviv|extreme|harsh|danger|frozen|brutal|deadl",
         'isolated, remote, edge of the world': r"isolat|remote|edge of|end of the|forgotten|cut off|lonel", 'women as bait (not for use)': r"\bwomen\b|\bwives\b|\bgirls\b|beautiful women"}
half = lambda c: 'A' if int(hashlib.md5(c.encode()).hexdigest(), 16) % 2 == 0 else 'B'
def load():
    mk = k.faceless(); C, NEW, FOL = k.members(); out = {}
    for v in NEW['world'] + FOL['world']:
        if mk.get(v['id']) != 'yes' or v['id'] in out: continue
        vids = [r for r in v['rows'] if r['min'] >= 15 and 7 <= (k.age_low(r['age']) or 0) <= 365]
        if len(vids) < 6: continue
        base = med([r['views'] for r in vids])
        if base <= 0: continue
        v['vids'] = [dict(r, lift=r['views'] / base, places=places(r['title']), wording=wording(r['title']), hooks=[h for h, rx in HOOKS.items() if re.search(rx, r['title'], re.I)]) for r in vids]; v['half'] = half(v['id']); out[v['id']] = v
    return out
def table(C, key, which, minA):
    """key(video) -> list of groups. Returns rows sorted by half-A middle lift."""
    per = {}
    for v in C.values():
        g = {}
        for r in v['vids']:
            for name in key(r): g.setdefault(name, []).append(r)
        for name, rs in g.items(): per.setdefault(name, []).append((v, med([r['lift'] for r in rs]), max(r['views'] for r in rs)))
    rows = []
    for name, l in per.items():
        s = {h: [x for x in l if h in ('all', x[0]['half'])] for h in ('A', 'B', 'all')}
        rows.append((name, {h: (len(x), med([y[1] for y in x]), sum(y[1] > 1 for y in x), sum(y[2] >= 10000 and y[0]['subs'] < 20000 for y in x), sum(y[0]['subs'] < 20000 for y in x)) for h, x in s.items()}))
    rows = [r for r in rows if r[1]['A'][0] >= minA]; rows.sort(key=lambda r: -r[1]['A'][1]); return rows
def show(title, rows, top=None):
    print(f"\n{title}\n{'':38} half A: channels, middle lift, beat own middle | half B: same | all: same | small channels with one at 10,000+")
    for name, s in rows[:top]:
        f = lambda h: f"{s[h][0]:>3}, {s[h][1]:4.2f}x, {s[h][2]:>3}"; print(f"   {name[:35]:35} {f('A')} | {f('B')} | {f('all')} | {s['all'][3]} of {s['all'][4]}")
if __name__ == '__main__':
    C = load()
    if sys.argv[1:2] == ['place']:
        for p in sys.argv[2:]:
            print(f'\n## {p}'); L = [(r, v) for v in C.values() for r in v['vids'] if r['places'] == [p]]
            for r, v in sorted(L, key=lambda x: -x[0]['views'])[:14]: print(f"   {r['views']:>9,.0f} | {r['lift']:5.1f}x | {v['subs']:>7,.0f} subs | {r['min']:>3.0f} min | {r['age']:>13} | half {v['half']} | {v['name'][:20]:20} | {r['title'][:95]}")
        sys.exit()
    n = sum(len(v['vids']) for v in C.values()); one = sum(len(r['places']) == 1 for v in C.values() for r in v['vids'])
    print(f"channels {len(C)} (half A {sum(v['half'] == 'A' for v in C.values())}, half B {sum(v['half'] == 'B' for v in C.values())}) | videos {n:,} | naming exactly one place {one:,}")
    P = table(C, lambda r: r['places'] if len(r['places']) == 1 else [], 'place', 8); show('PLACES (named by 8+ channels in half A), best in half A first', P, 25)
    show('WORDING (15+ channels in half A)', table(C, lambda r: [r['wording']], 'wording', 15)); show('HOOKS (15+ channels in half A)', table(C, lambda r: r['hooks'], 'hook', 15))
    show('AMERICAN PLACES against the rest', table(C, lambda r: (['an American state or territory'] if r['places'][0] in US else ['another place']) if len(r['places']) == 1 else [], 'us', 5))
    top5 = P[:5]; print('\nThe five best places in half A, and whether half B confirms them (middle lift above 1 on 5+ channels):')
    for name, s in top5: print(f"   {name:18} half A {s['A'][1]:.2f}x on {s['A'][0]} | half B {s['B'][1]:.2f}x on {s['B'][0]} -> {'CONFIRMED' if s['B'][0] >= 5 and s['B'][1] > 1 else 'not confirmed'}")
