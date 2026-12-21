#!/usr/bin/env python3
"""The Join button again, for World War 2 channels not checked in the reconfirmation. A Join button shows YouTube has accepted
the channel into its Partner Program; a missing one shows nothing. Channels with 500+ subscribers and half or more war titles.

Reads channel_snapshots_final.jsonl (or, before it exists, the page cache). Needs www.youtube.com. Pages go to COHORT_DIR/home."""
import csv, glob, json, os, re, subprocess, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
BASE = os.environ.get('COHORT_DIR') or os.path.join(HERE, 'cohort_final'); os.makedirs(BASE + '/home', exist_ok=True)
src = open(os.path.join(NOTES, 'Niche reconfirmation', 'scripts', 'check_membership_button.py')).read()
ns = {'__file__': __file__}; exec('import re\n' + re.search(r'WAR = .*?\n', src).group(0) + src[src.index('def num('):src.index('def page(')], ns); WAR, num = ns['WAR'], ns['num']
done = {r['channel_id'] for r in csv.DictReader(open(os.path.join(NOTES, 'Niche reconfirmation', 'membership_button.csv')))}
chans = {}
p = os.path.join(OUT, 'channel_snapshots_final.jsonl')
if os.path.exists(p):
    for line in open(p):
        d = json.loads(line)
        if d.get('loaded') and d['uploads']: chans[d['channel_id']] = (d['channel'], num(d['subscribers']), [u['title'] for u in d['uploads']])
else:
    for f in glob.glob(BASE + '/chan/*.json'):
        d = json.load(open(f))
        if d['rows']: chans[d['id']] = (d['channel'], num(d['subs']), [r[3] for r in d['rows']])
todo = [c for c, (n, s, t) in chans.items() if c not in done and 500 <= s < 1000000 and sum(bool(WAR.search(x)) for x in t) / len(t) >= 0.5]
CONTROL = 'UCsXVk37bltHxD1rDPwtNM8Q'
print('[plan]', len(todo), flush=True)
def page(cid):
    path = f'{BASE}/home/{cid}.html'
    if not os.path.exists(path): subprocess.run(['curl', '-sS', '-L', '-m', '40', '-H', 'Accept-Language: en-US,en;q=0.9', '-o', path, f'https://www.youtube.com/channel/{cid}?hl=en&gl=US']); time.sleep(1.5)
    h = open(path, encoding='utf-8', errors='replace').read()
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', h, re.S) or re.search(r'<script[^>]*id="[^"]*initial-data[^"]*"[^>]*>(.*?)</script>', h, re.S)
    return cid, json.loads(m.group(1)) if m else None
rows = []
with ThreadPoolExecutor(2) as ex:
    for cid, d in ex.map(page, [CONTROL] + todo):
        note = 'control: large channel known to offer memberships' if cid == CONTROL else ''
        if not d: rows.append([cid, chans.get(cid, ('',))[0], '', 'page did not load', note]); continue
        head = json.dumps(d.get('header', {})); name = (d.get('metadata', {}).get('channelMetadataRenderer', {}) or {}).get('title', '')
        rows.append([cid, name, chans[cid][1] if cid in chans else '', 'yes' if re.search(r'"title": "Join"', head) or 'sponsorships' in head else 'no', note])
with open(os.path.join(OUT, 'membership_button_final.csv'), 'w', newline='') as f: w = csv.writer(f); w.writerow(['channel_id', 'channel', 'subscribers', 'join_button_shown', 'note']); w.writerows(rows)
print('checked', len(rows), '| Join button:', sum(r[3] == 'yes' and not r[4] for r in rows), '| did not load:', sum(r[3].startswith('page') for r in rows), '| control:', rows[0][3])
