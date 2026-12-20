#!/usr/bin/env python3
"""Cross-niche cohort of YouTube channels from signed-out search pages.
For each niche: two 'top this month by views' searches and one 'this week' search,
then each channel's /videos tab (subs, video count, up to 30 recent long-form uploads).
Everything is cached under cohort/ so reruns only fetch what is missing."""
import sys, re, json, subprocess, urllib.parse, time, os, hashlib

BASE = os.environ.get('COHORT_DIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cohort_data')   # cache folder
os.makedirs(BASE + '/search', exist_ok=True); os.makedirs(BASE + '/chan', exist_ok=True)
TOP = 'CAMSBAgEEAE='   # this month, videos, sorted by view count
NEW = 'CAISBAgDEAE='   # this week, videos (mixed order, includes low-view uploads)
PER_NICHE = int(os.environ.get('PER_NICHE', '40'))

NICHES = {
 'AI tools for business':      (['AI tools for small business', 'ChatGPT tutorial for beginners'], 'AI for small business'),
 'AI model tests':             (['GPT-6.3 Astra vs', 'AI model comparison test'], 'Astra vs Fable'),
 'Household budgeting':        (['how Japanese save money', 'frugal living tips'], 'frugal living'),
 'Personal finance':           (['how to invest for beginners 2027', 'passive income ideas 2027'], 'investing for beginners'),
 'Sleep history':              (['boring history for sleep', 'history to fall asleep to'], 'boring history for sleep'),
 'Scary stories':              (['true scary stories', 'horror stories to fall asleep to'], 'true scary stories'),
 'True crime':                 (['true crime documentary', 'cold case solved documentary'], 'true crime documentary'),
 'History documentary':        (['history documentary', 'ww2 documentary'], 'history documentary'),
 'Geopolitics and economy':    (['economy collapse explained', 'geopolitics explained'], 'geopolitics explained'),
 'Stoicism and psychology':    (['stoicism', 'psychology of people who'], 'stoicism'),
 'Advice for seniors':         (['seniors over 60 health tips', 'advice for elderly'], 'over 60 health tips'),
 'Home cleaning':              (['how to clean house professionally', 'cleaning business tips'], 'house cleaning tips'),
 'Bible stories':              (['bible stories explained', 'book of enoch explained'], 'bible stories explained'),
 'Space and science':          (['space documentary', 'what if universe'], 'space documentary'),
 'Business documentaries':     (['how company collapsed documentary', 'business rise and fall'], 'rise and fall of company'),
 'Old Hollywood and celebrity':(['old hollywood stars documentary', 'celebrity life story documentary'], 'old hollywood stars'),
 'Mythology':                  (['greek mythology explained', 'mythology stories'], 'mythology explained'),
 'Software tutorials':         (['excel tutorial', 'notion tutorial 2027'], 'excel tutorial'),
 'Reddit stories':             (['reddit stories', 'best reddit revenge stories'], 'reddit stories'),
}

def get(url):
    r = subprocess.run(['curl', '-sS', '-L', '-m', '40', '-H', 'Accept-Language: en-US,en;q=0.9', url], capture_output=True)
    html = r.stdout.decode('utf-8', 'replace')
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', html, re.S)
    return json.loads(m.group(1)) if m else None

def txt(o):
    if not o: return ''
    if isinstance(o, str): return o
    return o.get('simpleText') or o.get('content') or ''.join(r.get('text', '') for r in o.get('runs', []))

def search(q, sp):
    path = f"{BASE}/search/{hashlib.md5((q + sp).encode()).hexdigest()[:12]}.json"
    if os.path.exists(path): return json.load(open(path))['rows']
    data = None
    for attempt in range(3):
        data = get('https://www.youtube.com/results?search_query=' + urllib.parse.quote_plus(q) + '&hl=en&gl=US&sp=' + urllib.parse.quote(sp))
        if data: break
        time.sleep(15 * (attempt + 1))
    rows = []
    def walk(o):
        if isinstance(o, dict):
            if 'videoRenderer' in o:
                v = o['videoRenderer']; ch = ''
                try: ch = v['ownerText']['runs'][0]['navigationEndpoint']['browseEndpoint']['browseId']
                except Exception: pass
                rows.append({'id': v.get('videoId'), 'title': txt(v.get('title')), 'channel': txt(v.get('ownerText')).split('\n')[0], 'channel_id': ch,
                             'views': txt(v.get('viewCountText')), 'age': txt(v.get('publishedTimeText')), 'length': txt(v.get('lengthText'))})
                return
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    if data: walk(data)
    json.dump({'query': q, 'sp': sp, 'fetched': time.strftime('%Y-%m-%d %H:%M'), 'ok': bool(data), 'rows': rows}, open(path, 'w'))
    time.sleep(1.5)
    return rows

def channel(cid):
    path = f"{BASE}/chan/{cid}.json"
    if os.path.exists(path): return json.load(open(path))
    data = None
    for attempt in range(2):
        data = get(f'https://www.youtube.com/channel/{cid}/videos?hl=en&gl=US')
        if data: break
        time.sleep(20)
    if not data:
        return None
    name = (data.get('metadata', {}).get('channelMetadataRenderer', {}) or {}).get('title', '?')
    blob = json.dumps(data.get('header', {}))
    subs = re.search(r'"([\d.,]+ ?(?:thousand|million|billion|[KMB])?) subscribers?', blob)
    vids = re.search(r'subscribers?, ([\d.,]+ ?(?:thousand|million|[KM])?) videos?"', blob) or re.search(r'"([\d.,]+ ?(?:thousand|million|[KM])?) videos?"', blob)
    rows = []
    def walk(o):
        if isinstance(o, dict):
            if 'lockupViewModel' in o:
                v = o['lockupViewModel']; b = json.dumps(v)
                title = txt(v.get('metadata', {}).get('lockupMetadataViewModel', {}).get('title'))
                labels = re.findall(r'"accessibilityLabel": "([^"]+)"', b)
                views = next((p for p in labels if 'view' in p), ''); age = next((p for p in labels if ' ago' in p), '')
                length = next(iter(re.findall(r'"text": "([\d:]+)"', b)), '')
                rows.append([views, age, length, title]); return
            if 'videoRenderer' in o or 'gridVideoRenderer' in o:
                v = o.get('videoRenderer') or o.get('gridVideoRenderer')
                rows.append([txt(v.get('viewCountText')), txt(v.get('publishedTimeText')), txt(v.get('lengthText')), txt(v.get('title'))]); return
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(data.get('contents', {}))
    d = {'channel': name, 'id': cid, 'subs': subs.group(1) if subs else None, 'videos': vids.group(1) if vids else None,
         'fetched': time.strftime('%Y-%m-%d %H:%M'), 'rows': rows}
    json.dump(d, open(path, 'w'))
    time.sleep(1.6)
    return d

if __name__ == '__main__':
    plan = {}
    for niche, (tops, new) in NICHES.items():
        order = []
        for mode, q, sp in [('new', new, NEW)] + [('top', t, TOP) for t in tops]:
            rows = search(q, sp)
            print(f'[search] {niche} | {mode} | {q} -> {len(rows)}', flush=True)
            for r in rows:
                if r['channel_id'] and r['channel_id'] not in order: order.append(r['channel_id'])
        plan[niche] = order[:PER_NICHE]
    json.dump(plan, open(BASE + '/plan.json', 'w'))
    todo = []
    for niche, ids in plan.items():
        for c in ids:
            if c not in todo: todo.append(c)
    print(f'[plan] {len(todo)} unique channels', flush=True)
    fails = 0
    for i, c in enumerate(todo, 1):
        cached = os.path.exists(f"{BASE}/chan/{c}.json")
        d = channel(c)
        if d is None:
            fails += 1; print(f'[chan {i}/{len(todo)}] FAIL {c} (consecutive {fails})', flush=True)
            if fails >= 6: print('[stop] too many consecutive failures', flush=True); break
            time.sleep(30); continue
        fails = 0
        if i % 25 == 0 or not cached and i <= 3: print(f'[chan {i}/{len(todo)}] {d["channel"]} subs={d["subs"]} listed={len(d["rows"])}', flush=True)
    print('[done]', flush=True)
