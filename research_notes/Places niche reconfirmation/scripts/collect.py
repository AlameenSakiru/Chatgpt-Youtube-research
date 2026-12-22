#!/usr/bin/env python3
"""Collect the reconfirmation evidence. Needs www.youtube.com. Pages are cached in COHORT_DIR.

    COHORT_DIR=/some/cache python3 collect.py followup   # 150 new searches, then the pages of channels behind videos 4 to 12 months old
    COHORT_DIR=/some/cache python3 collect.py feeds      # public feeds of the one-state channels: account date, latest uploads
    COHORT_DIR=/some/cache python3 collect.py join       # Join button on one-state channels with 1,000+ subscribers"""
import csv, html, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
import common as k
sys.path.insert(0, os.path.join(k.NOTES, 'Cross niche new channel study', 'scripts'))
import collect_pass1 as cohort
BASE = os.environ['COHORT_DIR']; part = sys.argv[1]; YEAR = 'EgYIBRABGAI='
PHRASES = ['{} small towns', 'strange places in {}', 'living in {} towns']
if part == 'followup':
    jobs = [(s, p.format(s)) for s in k.states.STATES for p in PHRASES]
    with ThreadPoolExecutor(4) as ex: found = list(ex.map(lambda j: cohort.search(j[1], YEAR), jobs))
    old = [(r['state'], r['search_query'], r) for r in csv.DictReader(open(os.path.join(k.STATE, 'stage1_searches.csv'))) if r['filter'].startswith('this year')]
    ids = []
    with open(os.path.join(k.OUT, 'followup_searches.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['state', 'search_query', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id', 'collected'])
        def keep(s, q, i, t, ch, vw, age, ln, vid, cid, when):
            w.writerow([s, q, i, t, ch, vw, age, ln, vid, cid, when]); m = re.search(r'(\d+)\s*mo', age or '')
            if cid and m and 4 <= int(m.group(1)) <= 12 and cid not in ids: ids.append(cid)
        for (s, q), rows in zip(jobs, found):
            for i, r in enumerate(rows, 1): keep(s, q, i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id'], 'this round')
        for s, q, r in old: keep(s, q, r['position'], r['video_title'], r['channel'], r['views'], r['age_label'], r['length'], r['video_id'], r['channel_id'], 'state comparison, stage 1')
    print('[plan]', len(jobs), 'new searches |', sum(not r for r in found), 'empty |', len(ids), 'channels behind videos 4 to 12 months old', flush=True)
    with ThreadPoolExecutor(5) as ex, open(os.path.join(k.OUT, 'followup_channels.jsonl'), 'w') as f:
        for n, (c, d) in enumerate(ex.map(lambda c: (c, cohort.channel(c)), ids), 1):
            f.write(json.dumps({'channel_id': c, 'loaded': bool(d), 'channel': d and d['channel'], 'subscribers': d and d['subs'], 'videos': d and d['videos'], 'fetched_utc': d and d['fetched'],
                                'uploads': [{'views': r[0], 'age': r[1], 'length': r[2], 'title': r[3]} for r in d['rows']] if d else []}, ensure_ascii=False) + '\n')
            if n % 200 == 0: print(f'[chan {n}/{len(ids)}]', flush=True)
    print('[done]', len(ids), flush=True)
else:
    C = {**k.census(), **{c: v for c, v in k.followup().items() if v['one']}}
    if part == 'feeds':
        os.makedirs(BASE + '/feed2', exist_ok=True); bad = [0]
        def feed(c):
            p = f'{BASE}/feed2/{c}.xml'
            for attempt in range(3):
                if os.path.exists(p) and b'<feed' in open(p, 'rb').read(600): break
                if bad[0] >= 25: return None                      # the service is refusing: stop asking
                subprocess.run(['curl', '-sS', '-m', '30', '-o', p, f'https://www.youtube.com/feeds/videos.xml?channel_id={c}']); time.sleep(1.0 + 5 * attempt)
                bad[0] = 0 if b'<feed' in open(p, 'rb').read(600) else bad[0] + 1
            x = open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''
            if '<feed' not in x: return None
            m = re.search(r'<published>([^<]+)', x); vids = []
            for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
                g = lambda rx: (re.search(rx, e, re.S) or [None, ''])[1]
                vids.append({'video_id': g(r'<yt:videoId>([^<]+)'), 'published': g(r'<published>([^<]+)'), 'views': int(g(r'views="(\d+)"') or 0), 'title': html.unescape(g(r'<title>([^<]*)')), 'short': '/shorts/' in e})
            return {'channel_id': c, 'created': m.group(1) if m else '', 'fetched_utc': time.strftime('%Y-%m-%d %H:%M', time.gmtime(os.path.getmtime(p))), 'uploads': vids}
        with ThreadPoolExecutor(3) as ex, open(os.path.join(k.OUT, 'feeds.jsonl'), 'w') as f:
            got = 0
            for n, d in enumerate(ex.map(feed, list(C)), 1):
                if d: f.write(json.dumps(d, ensure_ascii=False) + '\n'); got += 1
                if n % 100 == 0: print(f'[feed {n}/{len(C)}] loaded {got}', flush=True)
        print('[done]', got, 'of', len(C), flush=True)
    if part == 'join':
        os.makedirs(BASE + '/home2', exist_ok=True); ctl = 'UCsXVk37bltHxD1rDPwtNM8Q'; todo = sorted(c for c, v in C.items() if v['subs'] >= 1000)
        def page(c):
            p = f'{BASE}/home2/{c}.html'
            if not os.path.exists(p) or os.path.getsize(p) < 50000: subprocess.run(['curl', '-sS', '-L', '-m', '40', '-H', 'Accept-Language: en-US,en;q=0.9', '-o', p, f'https://www.youtube.com/channel/{c}?hl=en&gl=US']); time.sleep(1.2)
            h = open(p, encoding='utf-8', errors='replace').read(); m = re.search(r'var ytInitialData = (\{.*?\});</script>', h, re.S)
            if not m: return c, 'page did not load'
            head = json.dumps(json.loads(m.group(1)).get('header', {})); return c, 'yes' if re.search(r'"title": "Join"', head) or 'sponsorships' in head else 'no'
        with ThreadPoolExecutor(4) as ex: res = list(ex.map(page, [ctl] + todo))
        with open(os.path.join(k.OUT, 'join_button.csv'), 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['channel_id', 'channel', 'subscribers', 'join_button_shown'])
            for c, j in res: w.writerow([c, 'control: Kurzgesagt' if c == ctl else C[c]['name'], '' if c == ctl else int(C[c]['subs']), j])
        print('[done] checked', len(todo), '| Join', sum(j == 'yes' for _, j in res[1:]), '| did not load', sum(j.startswith('page') for _, j in res), '| control', res[0][1], flush=True)
