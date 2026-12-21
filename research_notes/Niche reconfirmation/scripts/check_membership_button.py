#!/usr/bin/env python3
"""Does a channel's page show a "Join" (channel membership) button to a signed-out visitor?

YouTube offers channel memberships only to channels in its Partner Program, so a Join button shows the channel has been
accepted. No Join button shows nothing: many accepted channels never turn memberships on.

Checks every World War 2 channel in the third reading with 500 or more subscribers, plus two controls.
Needs network access to www.youtube.com. Pages are kept in COHORT_DIR/home (default ./cohort_recheck/home).
Writes membership_button.csv next to the raw files."""
import csv, json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
BASE = os.environ.get('COHORT_DIR') or os.path.join(HERE, 'cohort_recheck'); os.makedirs(BASE + '/home', exist_ok=True)
WAR = re.compile(r"ww2|wwii|world war|german|hitler|nazi|reich|luftwaffe|u-boat|panzer|wehrmacht|\bss\b|gestapo|nuremberg|d-day|normandy|stalingrad|pearl harbor|pacific|japan|marines|soviet|red army|eastern front|pow\b|g\.?i\.?s?\b|1939|194\d|göring|goring|speer|rommel|himmler|auschwitz|holocaust|churchill|eisenhower|patton", re.I)
CONTROLS = {'UCsXVk37bltHxD1rDPwtNM8Q': 'control: large channel known to offer memberships'}
def num(s):
    m = re.search(r'([\d.]+)\s*(thousand|million|billion|k|m|b)?', (s or '').lower().replace(',', ''))
    return int(round(float(m.group(1)) * {'thousand': 1e3, 'k': 1e3, 'million': 1e6, 'm': 1e6, 'billion': 1e9, 'b': 1e9}.get(m.group(2), 1))) if m else 0
def page(cid):
    path = f'{BASE}/home/{cid}.html'
    if not os.path.exists(path):
        subprocess.run(['curl', '-sS', '-L', '-m', '40', '-H', 'Accept-Language: en-US,en;q=0.9', '-o', path, f'https://www.youtube.com/channel/{cid}?hl=en&gl=US']); time.sleep(1.6)
    h = open(path, encoding='utf-8', errors='replace').read()
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', h, re.S) or re.search(r'<script[^>]*id="[^"]*initial-data[^"]*"[^>]*>(.*?)</script>', h, re.S)
    return json.loads(m.group(1)) if m else None
todo = dict(CONTROLS)
for line in open(os.path.join(OUT, 'channel_snapshots_recheck.jsonl')):
    d = json.loads(line)
    if not d.get('loaded') or not d['uploads']: continue
    if num(d['subscribers']) >= 500 and sum(bool(WAR.search(u['title'])) for u in d['uploads']) / len(d['uploads']) >= 0.5: todo.setdefault(d['channel_id'], '')
rows = []
for cid, note in todo.items():
    d = page(cid)
    if not d: rows.append([cid, '', '', 'page did not load', note]); continue
    head = json.dumps(d.get('header', {})); name = (d.get('metadata', {}).get('channelMetadataRenderer', {}) or {}).get('title', '')
    subs = re.search(r'"([\d.,]+ ?(?:thousand|million|billion|[KMB])?) subscribers?', head)
    join = bool(re.search(r'"title": "Join"', head)) or 'sponsorships' in head
    rows.append([cid, name, num(subs.group(1)) if subs else '', 'yes' if join else 'no', note])
with open(os.path.join(OUT, 'membership_button.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['channel_id', 'channel', 'subscribers', 'join_button_shown', 'note']); w.writerows(rows)
yes = [r for r in rows if r[3] == 'yes' and not r[4]]
print(f"checked {len(rows)} | controls {len(CONTROLS)} | World War 2 channels with a Join button: {len(yes)} of {sum(1 for r in rows if not r[4] and r[3] in ('yes', 'no'))}")
for r in rows:
    if r[3] != 'no': print('  ', r[3], '|', r[1], '|', r[2], '|', r[4])
