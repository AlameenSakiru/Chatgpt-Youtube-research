#!/usr/bin/env python3
"""Third reading, about 25 hours after the first study.

1. Ten new searches that no earlier sample used, each run two ways: "this week, newest first" and "this month, by views".
2. The /videos page of every channel in the "this week" results, and of every channel behind a World War 2 video in the
   "this month" results.
3. The /videos page, again, of every new channel in the first study (all 19 niches and all 16 history lanes), the 14 World War 2
   channels added by name, the 48 channels from the "uploaded today" sample and the 37 channels from the first-video review.

Needs network access to www.youtube.com. Output goes to COHORT_DIR (default: ./cohort_recheck): search/*.json, chan/*.json, plan.json.
Reuses collect_pass1.py from the first study. World War 2 channels are fetched first."""
import csv, json, os, re, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); NOTES = os.path.dirname(os.path.dirname(HERE))
STUDY = os.path.join(NOTES, 'Cross niche new channel study'); SETUP = os.path.join(NOTES, 'WWII Casebook setup review'); FIRST = os.path.join(NOTES, 'First video review')
sys.path.insert(0, os.path.join(STUDY, 'scripts'))
os.environ.setdefault('COHORT_DIR', os.path.join(HERE, 'cohort_recheck'))
import collect_pass1 as cohort
os.makedirs(cohort.BASE + '/search', exist_ok=True); os.makedirs(cohort.BASE + '/chan', exist_ok=True)

QUERIES = ['they asked ww2', 'what japanese soldiers said about americans ww2', 'german pows in america ww2', 'nuremberg trials testimony',
           'what the germans really thought ww2', 'ww2 veterans testimony what they saw', "hitler's inner circle what they said",
           'german officers secretly recorded ww2', 'eastern front ww2 documentary', 'world war 2 untold stories']
WAR = re.compile(r"ww2|wwii|world war|german|hitler|nazi|reich|luftwaffe|u-boat|panzer|wehrmacht|\bss\b|gestapo|nuremberg|d-day|normandy|stalingrad|pearl harbor|pacific|japan|marines|soviet|red army|eastern front|pow\b|g\.?i\.?s?\b|1939|194\d|göring|goring|speer|rommel|himmler|auschwitz|holocaust|churchill|eisenhower|patton|bastogne|bismarck|manstein|guderian|peiper", re.I)
MODERN = re.compile(r"putin|nato|merkel|trump|ukraine|bloomberg", re.I)

def jl(path): return [json.loads(l) for l in open(path)]
def cid(url): return url.rsplit('/', 1)[1]
plan = {'new_search': [], 'first_study_ww2': [], 'named_ww2': [], 'uploaded_today_sample': [], 'first_video_review': [], 'first_study_other_history': [], 'first_study_other_niches': []}
for q in QUERIES:
    for mode, sp in (('week', cohort.NEW), ('month', cohort.TOP)):
        rows = cohort.search(q, sp); print(f'[search] {mode} | {q} -> {len(rows)}', flush=True); time.sleep(2)
        for r in rows:
            on_topic = bool(WAR.search(r['title']) and not MODERN.search(r['title']))
            if r['channel_id'] and (on_topic or mode == 'week') and r['channel_id'] not in plan['new_search']: plan['new_search'].append(r['channel_id'])
hist = list(csv.DictReader(open(os.path.join(STUDY, 'history_new_channels.csv'))))
hist.sort(key=lambda r: not r['title_style'].startswith('Testimony'))
plan['first_study_ww2'] = [cid(r['channel_url']) for r in hist if r['topic_group'] == 'World War 2 era']
plan['first_study_other_history'] = [cid(r['channel_url']) for r in hist if r['topic_group'] != 'World War 2 era']
EXTRA = {'Axis Testimony', 'Hindsight Command', 'The WWII History Room', 'The Other Side of WW2', 'Devil Dog Files', 'Legacy of Steel', 'Iron Hull Crews',
         'Long After The Guns', 'The Real War Reels', 'Deep War History', 'The Real Archive', 'Wild_History', 'Behind the Rifle', 'Camp USA Files'}
plan['named_ww2'] = [d['channel_id'] for d in jl(os.path.join(STUDY, 'channel_snapshots.jsonl')) if d['channel'].strip() in EXTRA]
plan['uploaded_today_sample'] = [d['channel_id'] for d in jl(os.path.join(SETUP, 'channel_snapshots_uploaded_today.jsonl'))]
plan['first_video_review'] = [d['channel_id'] for d in jl(os.path.join(FIRST, 'channel_snapshots.jsonl'))]
plan['first_study_other_niches'] = [cid(r['channel_url']) for r in csv.DictReader(open(os.path.join(STUDY, 'niche_channels.csv'))) if r['new_channel'] == 'True']
json.dump(plan, open(cohort.BASE + '/plan.json', 'w'))
ids = []
for k in ('first_study_ww2', 'named_ww2', 'uploaded_today_sample', 'first_video_review', 'new_search', 'first_study_other_niches', 'first_study_other_history'):
    for c in plan[k]:
        if c not in ids: ids.append(c)
print('[plan]', {k: len(v) for k, v in plan.items()}, 'unique', len(ids), flush=True)
fails = []
for i, c in enumerate(ids, 1):
    d = cohort.channel(c)
    if not d: fails.append(c); print('FAIL', c, flush=True)
    elif i % 25 == 0: print(f"[chan {i}/{len(ids)}] {d['channel']} subs={d['subs']}", flush=True)
print('[fetched] fails', len(fails), flush=True)

# ---- what became of the channels that did not load: the HTTP status of the channel page and any notice YouTube shows on it
import subprocess
def probe(c):
    r = subprocess.run(['curl', '-sS', '-L', '-m', '40', '-H', 'Accept-Language: en-US,en;q=0.9', '-w', '\n%{http_code}', f'https://www.youtube.com/channel/{c}/videos?hl=en&gl=US'], capture_output=True)
    body = r.stdout.decode('utf-8', 'replace'); code = body.rsplit('\n', 1)[-1]
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', body, re.S); notice = ''
    if m:
        try: notice = ' | '.join(cohort.txt(a.get('alertRenderer', {}).get('text')) for a in json.loads(m.group(1)).get('alerts', []))
        except Exception: pass
    time.sleep(2); return code, notice
status_path = cohort.BASE + '/status.json'
status = json.load(open(status_path)) if os.path.exists(status_path) else {}
for c in ids:
    f = f"{cohort.BASE}/chan/{c}.json"; d = json.load(open(f)) if os.path.exists(f) else None
    if (d is None or not d['rows']) and c not in status:
        code, notice = probe(c); status[c] = {'http': code, 'notice': notice}; print('[probe]', c, code, notice[:80], flush=True)
json.dump(status, open(status_path, 'w'))

# ---- write the raw files next to the report's other evidence
OUT = os.path.dirname(HERE); why = {}
for k, v in plan.items():
    for c in v: why.setdefault(c, []).append(k)
with open(os.path.join(OUT, 'channel_snapshots_recheck.jsonl'), 'w') as f:
    for c in ids:
        p = f"{cohort.BASE}/chan/{c}.json"; d = json.load(open(p)) if os.path.exists(p) else None
        row = {'channel_id': c, 'fetched_because': why[c], 'loaded': bool(d), 'http_status': status.get(c, {}).get('http', ''), 'notice': status.get(c, {}).get('notice', '')}
        if d: row.update({'channel': d['channel'], 'subscribers': d['subs'], 'videos': d['videos'], 'fetched_utc': d['fetched'],
                          'uploads': [{'views': r[0], 'age': r[1], 'length': r[2], 'title': r[3]} for r in d['rows']]})
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
import hashlib
with open(os.path.join(OUT, 'search_results_recheck.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['filter', 'search_query', 'fetched_utc', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id'])
    for q in QUERIES:
        for mode, sp in (('uploaded this week, newest first', cohort.NEW), ('this month, by views', cohort.TOP)):
            d = json.load(open(f"{cohort.BASE}/search/{hashlib.md5((q + sp).encode()).hexdigest()[:12]}.json"))
            for i, r in enumerate(d['rows'], 1): w.writerow([mode, q, d['fetched'], i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id']])
            if not d['rows']: w.writerow([mode, q, d['fetched'], 0, '(no results returned)', '', '', '', '', '', ''])
print('[done] wrote channel_snapshots_recheck.jsonl and search_results_recheck.csv', flush=True)
