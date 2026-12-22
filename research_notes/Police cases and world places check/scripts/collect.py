#!/usr/bin/env python3
"""Collect the final check. Needs www.youtube.com. Pages are cached in COHORT_DIR.

    COHORT_DIR=/some/cache python3 collect.py search          # 360 searches
    COHORT_DIR=/some/cache python3 collect.py pages [helper]  # channel pages; 'helper' only fills the cache from the other end
    COHORT_DIR=/some/cache python3 collect.py feeds           # public feeds of the channels in each option
    COHORT_DIR=/some/cache python3 collect.py join            # Join button on those with 1,000+ subscribers"""
import csv, html, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
import common as k
sys.path.insert(0, os.path.join(k.NOTES, 'Cross niche new channel study', 'scripts'))
import collect_pass1 as cohort
BASE = os.environ['COHORT_DIR']; part = sys.argv[1]; LABEL = {k.lanes.MONTH: 'this month, 20+ minutes, newest first', k.lanes.YEAR: 'this year, 20+ minutes, by relevance'}
if part == 'search':
    jobs = [(o, q, sp) for o, l in k.lanes.SEARCHES.items() for q, sp in l]
    with ThreadPoolExecutor(5) as ex: got = list(ex.map(lambda j: cohort.search(j[1], j[2]), jobs))
    with open(os.path.join(k.OUT, 'searches.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['option', 'filter', 'search_query', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id'])
        for (o, q, sp), rows in zip(jobs, got):
            for i, r in enumerate(rows, 1): w.writerow([o, LABEL[sp], q, i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id']])
    new, fol = k.found(); print('[done]', len(jobs), 'searches |', sum(not r for r in got), 'empty |', {o: (len(new[o]), len(fol[o])) for o in new}, flush=True)
elif part == 'pages':
    helper = sys.argv[2:] == ['helper']; new, fol = k.found(); ids = sorted(set().union(*new.values(), *fol.values())); order = ids[::-1] if helper else ids
    print('[plan]', len(ids), 'channels', flush=True)
    with ThreadPoolExecutor(3 if helper else 5) as ex, open(os.devnull if helper else os.path.join(k.OUT, 'channels.jsonl'), 'w') as f:
        for n, (c, d) in enumerate(ex.map(lambda c: (c, cohort.channel(c)), order), 1):
            f.write(json.dumps({'channel_id': c, 'loaded': bool(d), 'channel': d and d['channel'], 'subscribers': d and d['subs'], 'videos': d and d['videos'], 'fetched_utc': d and d['fetched'],
                                'uploads': [{'views': r[0], 'age': r[1], 'length': r[2], 'title': r[3]} for r in d['rows']] if d else []}, ensure_ascii=False) + '\n')
            if n % 250 == 0: print(f'[chan {n}/{len(order)}]', flush=True)
    print('[done]', len(order), flush=True)
else:
    C, NEW, FOL = k.members(); T = {v['id']: v for l in list(NEW.values()) + list(FOL.values()) for v in l}
    if part == 'feeds':
        os.makedirs(BASE + '/feed2', exist_ok=True); bad = [0]
        def feed(c):
            p = f'{BASE}/feed2/{c}.xml'
            for attempt in range(3):
                if os.path.exists(p) and b'<feed' in open(p, 'rb').read(600): break
                if bad[0] >= 25: return None                      # the service is refusing: stop asking
                subprocess.run(['curl', '-sS', '-m', '30', '-o', p, f'https://www.youtube.com/feeds/videos.xml?channel_id={c}']); time.sleep(1.0 + 5 * attempt)
                bad[0] = 0 if os.path.exists(p) and b'<feed' in open(p, 'rb').read(600) else bad[0] + 1
            x = open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''
            if '<feed' not in x: return None
            m = re.search(r'<published>([^<]+)', x); vids = []
            for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
                g = lambda rx: (re.search(rx, e, re.S) or [None, ''])[1]
                vids.append({'video_id': g(r'<yt:videoId>([^<]+)'), 'published': g(r'<published>([^<]+)'), 'views': int(g(r'views="(\d+)"') or 0), 'title': html.unescape(g(r'<title>([^<]*)')), 'short': '/shorts/' in e})
            return {'channel_id': c, 'created': m.group(1) if m else '', 'fetched_utc': time.strftime('%Y-%m-%d %H:%M', time.gmtime(os.path.getmtime(p))), 'uploads': vids}
        with ThreadPoolExecutor(3) as ex, open(os.path.join(k.OUT, 'feeds.jsonl'), 'w') as f:
            got = 0
            for n, d in enumerate(ex.map(feed, list(T)), 1):
                if d: f.write(json.dumps(d, ensure_ascii=False) + '\n'); got += 1
                if n % 200 == 0: print(f'[feed {n}/{len(T)}] loaded {got}', flush=True)
        print('[done]', got, 'of', len(T), flush=True)
    if part == 'join':
        os.makedirs(BASE + '/home2', exist_ok=True); ctl = 'UCsXVk37bltHxD1rDPwtNM8Q'; todo = sorted(c for c, v in T.items() if v['subs'] >= 1000)
        def page(c):
            p = f'{BASE}/home2/{c}.html'
            if not os.path.exists(p) or os.path.getsize(p) < 50000: subprocess.run(['curl', '-sS', '-L', '-m', '40', '-H', 'Accept-Language: en-US,en;q=0.9', '-o', p, f'https://www.youtube.com/channel/{c}?hl=en&gl=US']); time.sleep(1.2)
            h = open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''; m = re.search(r'var ytInitialData = (\{.*?\});</script>', h, re.S)
            if not m: return c, 'page did not load'
            head = json.dumps(json.loads(m.group(1)).get('header', {})); return c, 'yes' if re.search(r'"title": "Join"', head) or 'sponsorships' in head else 'no'
        with ThreadPoolExecutor(4) as ex: res = list(ex.map(page, [ctl] + todo))
        with open(os.path.join(k.OUT, 'join_button.csv'), 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['channel_id', 'channel', 'subscribers', 'join_button_shown'])
            for c, j in res: w.writerow([c, 'control: Kurzgesagt' if c == ctl else T[c]['name'], '' if c == ctl else int(T[c]['subs']), j])
        print('[done] checked', len(todo), '| Join', sum(j == 'yes' for _, j in res[1:]), '| did not load', sum(j.startswith('page') for _, j in res), '| control', res[0][1], flush=True)
