#!/usr/bin/env python3
"""Test 3: does the channel show a Join button? It appears only on channels YouTube has accepted for payment, and an accepted
channel can leave it off. Reads the older channels of both stages with 1,000 or more subscribers in the niches named on the command line.

    COHORT_DIR=/some/cache python3 check_join.py "Niche one" "Niche two"

Needs www.youtube.com. Pages are cached in COHORT_DIR/home. Writes join_button.csv."""
import csv, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from analyze_stage import read, lasting, DATA
BASE = os.environ['COHORT_DIR']; os.makedirs(BASE + '/home', exist_ok=True); CONTROL = 'UCsXVk37bltHxD1rDPwtNM8Q'
C = {**read('1'), **read('2')}
todo = [c for c, v in C.items() if v in lasting([v]) and v['subs'] >= 1000 and (not sys.argv[1:] or set(v['niches']) & set(sys.argv[1:]))]
print('[plan]', len(todo), flush=True)
def page(c):
    p = f'{BASE}/home/{c}.html'
    if not os.path.exists(p): subprocess.run(['curl', '-sS', '-L', '-m', '40', '-H', 'Accept-Language: en-US,en;q=0.9', '-o', p, f'https://www.youtube.com/channel/{c}?hl=en&gl=US']); time.sleep(1.5)
    h = open(p, encoding='utf-8', errors='replace').read()
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', h, re.S) or re.search(r'<script[^>]*id="[^"]*initial-data[^"]*"[^>]*>(.*?)</script>', h, re.S)
    if not m: return c, 'page did not load', ''
    d = json.loads(m.group(1)); head = json.dumps(d.get('header', {})); about = (d.get('metadata', {}).get('channelMetadataRenderer', {}) or {}).get('description', '')
    return c, 'yes' if re.search(r'"title": "Join"', head) or 'sponsorships' in head else 'no', about[:600]
with ThreadPoolExecutor(4) as ex: res = list(ex.map(page, [CONTROL] + todo))
with open(os.path.join(DATA, 'join_button.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['channel_id', 'channel', 'subscribers', 'niches', 'join_button_shown', 'description'])
    for c, j, a in res: w.writerow([c, 'control: Kurzgesagt' if c == CONTROL else C[c]['name'], '' if c == CONTROL else int(C[c]['subs']), '' if c == CONTROL else '; '.join(C[c]['niches']), j, a])
print('checked', len(res) - 1, '| Join button', sum(j == 'yes' for _, j, _ in res[1:]), '| did not load', sum(j.startswith('page') for _, j, _ in res), '| control', res[0][1])
