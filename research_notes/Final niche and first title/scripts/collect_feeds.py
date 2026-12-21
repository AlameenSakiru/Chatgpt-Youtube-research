#!/usr/bin/env python3
"""YouTube's public channel feed (feeds/videos.xml) for every World War 2 channel read so far: the channel's exact creation
date and, for its 15 latest uploads, the exact publish time and view count.

Needs network access to www.youtube.com. Raw feeds go to COHORT_DIR/feed (default ./cohort_final/feed). Writes
channel_feeds.jsonl next to the other raw files. Run it again after collect_final.py to pick up new channels."""
import html, json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
BASE = os.environ.get('COHORT_DIR') or os.path.join(HERE, 'cohort_final'); os.makedirs(BASE + '/feed', exist_ok=True)
WAR = re.compile(r"ww2|wwii|world war|german|hitler|nazi|reich|luftwaffe|u-boat|panzer|wehrmacht|\bss\b|gestapo|nuremberg|d-day|normandy|stalingrad|pearl harbor|pacific|japan|marines|soviet|red army|eastern front|pow\b|g\.?i\.?s?\b|1939|194\d|göring|goring|speer|rommel|himmler|auschwitz|holocaust|churchill|eisenhower|patton", re.I)
FILES = [NOTES + '/' + f for f in ('Cross niche new channel study/channel_snapshots.jsonl', 'WWII Casebook setup review/channel_snapshots_uploaded_today.jsonl', 'First video review/channel_snapshots.jsonl',
         'Niche reconfirmation/channel_snapshots_recheck.jsonl', 'Final niche and first title/channel_snapshots_final.jsonl')]
def subs(s):
    m = re.search(r'([\d.]+)\s*(thousand|million|billion|k|m|b)?', (s or '').lower().replace(',', ''))
    return float(m.group(1)) * {'thousand': 1e3, 'k': 1e3, 'million': 1e6, 'm': 1e6, 'billion': 1e9, 'b': 1e9}.get(m.group(2), 1) if m else 0
ids = {}
for f in FILES:
    if not os.path.exists(f): continue
    for line in open(f):
        d = json.loads(line)
        if d.get('loaded') is False or not d.get('uploads'): continue
        if sum(bool(WAR.search(u['title'])) for u in d['uploads']) / len(d['uploads']) >= 0.5 and subs(d['subscribers']) < 100000: ids[d['channel_id']] = d['channel']
print('[plan]', len(ids), flush=True)
def fetch(c):
    p = f'{BASE}/feed/{c}.xml'
    if not os.path.exists(p) or os.path.getsize(p) < 200:
        for attempt in range(3):
            subprocess.run(['curl', '-sS', '-m', '30', '-o', p, f'https://www.youtube.com/feeds/videos.xml?channel_id={c}']); time.sleep(0.9)
            if os.path.exists(p) and b'<feed' in open(p, 'rb').read(600): break
            time.sleep(5)
    return open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''
ok = 0
with open(os.path.join(OUT, 'channel_feeds.jsonl'), 'w') as f:
    for i, (c, name) in enumerate(ids.items(), 1):
        x = fetch(c); m = re.search(r'<published>([^<]+)', x)
        if '<feed' not in x: print('no feed', name, c, flush=True); continue
        ok += 1; p = f'{BASE}/feed/{c}.xml'; vids = []
        for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
            g = lambda rx: (re.search(rx, e, re.S) or [None, ''])[1]
            vids.append({'video_id': g(r'<yt:videoId>([^<]+)'), 'published': g(r'<published>([^<]+)'), 'views': int(g(r'views="(\d+)"') or 0), 'title': html.unescape(g(r'<title>([^<]*)')), 'short': '/shorts/' in e,
                         'description_start': html.unescape(g(r'<media:description>(.*?)</media:description>'))[:300]})
        f.write(json.dumps({'channel_id': c, 'channel': name, 'created': m.group(1) if m else '', 'fetched_utc': time.strftime('%Y-%m-%d %H:%M', time.gmtime(os.path.getmtime(p))), 'uploads': vids}, ensure_ascii=False) + '\n')
        if i % 50 == 0: print(f'[feed {i}/{len(ids)}]', flush=True)
print('[done]', ok, 'feeds', flush=True)
