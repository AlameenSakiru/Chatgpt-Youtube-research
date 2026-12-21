#!/usr/bin/env python3
"""Data for the final niche decision and the first title. Four parts, in order:

A. witness   who-was-asked searches: which people close to Hitler, or which commanders, draw views in this title style now
B. durable   this year's top results for the format, to find testimony channels older than two months
C. reread    a fourth reading of every new World War 2 channel counted so far
D. niches    more searches in the six runner-up niches, and ten niches never tested, all with the "this week" filter
E. fresh     twelve more World War 2 searches with the "this week" filter, to test title ideas on channels not seen before
F. candidate nine possible first titles, each searched by relevance and by this month's views, to see who already made the video

Then the /videos page of every channel in A, B and D. Needs network access to www.youtube.com. Output goes to COHORT_DIR
(default: ./cohort_final). Reuses collect_pass1.py from the first study."""
import csv, hashlib, json, os, sys, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
STUDY = os.path.join(NOTES, 'Cross niche new channel study')
sys.path.insert(0, os.path.join(STUDY, 'scripts'))
os.environ.setdefault('COHORT_DIR', os.path.join(HERE, 'cohort_final'))
import collect_pass1 as cohort
os.makedirs(cohort.BASE + '/search', exist_ok=True); os.makedirs(cohort.BASE + '/chan', exist_ok=True)
MONTH, WEEK, YEAR, ANY = cohort.TOP, cohort.NEW, 'CAMSBAgFEAE=', ''
LABEL = {MONTH: 'this month, by views', WEEK: 'uploaded this week, newest first', YEAR: 'this year, by views', ANY: 'any time, by relevance'}

CLOSE = ['Göring', 'Speer', "Hitler's secretary", "Hitler's doctor", "Hitler's sister", "Hitler's valet", "Hitler's photographer", "Hitler's interpreter",
         "Hitler's pilot", "Hitler's driver", "Hitler's bodyguard", "Hitler's nephew", 'Eva Braun sister', 'Keitel', 'Jodl', 'Ribbentrop', 'Dönitz', 'Hess', 'Goebbels secretary', "Hitler's cook"]
A = [(f'they asked {w} what Hitler was like', sp) for w in CLOSE for sp in (MONTH, ANY)]
A += [(f'they asked {w} ww2', MONTH) for w in ['Rundstedt', 'Paulus', 'Guderian', 'Halder', 'Manstein', 'Kesselring', 'Rommel', 'Galland', 'Zhukov', 'Yamamoto', 'Eisenhower', 'Patton']]
B = [(q, YEAR) for q in ['they asked ww2', 'what german generals said after the war', 'what german soldiers thought of americans', 'german pows in america ww2', 'what hitler was like',
                         'german generals secretly recorded', 'german officers could not believe americans', 'japanese officers admitted after the war']]
D = {'Psychology explainers': ['psychology of people who live alone', 'signs of a narcissist', 'quiet habits psychology', 'why intelligent people', 'psychology facts about childhood'],
     'Old Hollywood and celebrity': ['classic tv stars', 'hollywood actresses then', 'actor who died alone', '1970s movie cast then and now', 'golden age hollywood scandal'],
     'True crime': ['detective interrogation', 'cold case dna solved', 'killer caught documentary', 'court sentencing reaction', 'disappearance mystery documentary'],
     'Space and science': ['nasa discovery explained', 'black hole documentary', 'voyager spacecraft', 'james webb telescope discovery', 'physics explained documentary'],
     'Business documentaries': ['why brand failed', 'company bankruptcy documentary', 'rise and fall of store', 'billionaire story documentary', 'how company makes money'],
     'AI news and model tests': ['chatgpt vs claude vs gemini', 'openai news', 'ai agents explained', 'google gemini new model', 'ai coding test'],
     'Aviation and air disasters': ['plane crash investigation', 'air disaster documentary', 'fighter jet history documentary'],
     'Ships and sea disasters': ['shipwreck documentary', 'submarine disaster', 'titanic new discovery'],
     'Engineering and megaprojects': ['megaproject documentary', 'how was it built documentary', 'engineering failure explained'],
     'Mafia and organised crime': ['mafia documentary', 'cartel documentary', 'mob boss interview'],
     'Archaeology and lost civilisations': ['archaeology discovery documentary', 'lost civilization documentary', 'ancient mystery explained'],
     'Animals and nature': ['wildlife documentary', 'animal facts explained', 'deep sea creatures documentary'],
     'Geography and maps': ['geography explained', 'why nobody lives in', 'country explained documentary'],
     'Health and the body': ['what happens to your body when', 'doctor explains symptoms', 'nutrition science explained'],
     'Cars and machines': ['classic cars forgotten', 'worst car engines', 'tractor history documentary'],
     'Cold War and espionage testimony': ['they asked kgb officer', 'defector interview cold war', 'cia officer revealed']}
E = [(q, WEEK) for q in ['they asked Göring', 'they asked Speer', 'they asked hitler', 'they asked german general', 'what hitler was really like', 'german pows shocked by america',
                         'ww2 color footage restored', 'entire history of ww2', 'why hitler never invaded', 'hitler documentary', 'luftwaffe documentary', 'nazi officer after the war']]

F = [(q, sp) for q in ['They Asked Göring Why Germany Lost to America', 'They Asked Göring Why Germany Lost the War', 'They Asked Göring When He Knew the War Was Lost',
                       'They Asked Göring What He Thought of America', "They Asked Hitler's Sister What He Was Like", 'They Asked Speer Why Germany Lost the War', 'They Asked Keitel What Hitler Was Like',
                       'What Germans Really Thought When the First Americans Walked In', "They Asked Hitler's Doctors What Was Wrong With Him"] for sp in (ANY, MONTH)]

def cid(url): return url.rsplit('/', 1)[1]
def run(q, sp, part, sink):
    rows = cohort.search(q, sp); print(f'[search] {part} | {LABEL[sp]} | {q} -> {len(rows)}', flush=True); time.sleep(1.5)
    for r in rows:
        if r['channel_id'] and r['channel_id'] not in sink: sink.append(r['channel_id'])
plan = {'witness': [], 'durable': [], 'reread': [], 'fresh': [], 'candidate': []}
for q, sp in A: run(q, sp, 'witness', plan['witness'])
for q, sp in B: run(q, sp, 'durable', plan['durable'])
for q, sp in E: run(q, sp, 'fresh', plan['fresh'])
for q, sp in F: run(q, sp, 'candidate', plan['candidate'])
ww = [cid(r['channel_url']) for r in csv.DictReader(open(os.path.join(STUDY, 'history_new_channels.csv'))) if r['topic_group'] == 'World War 2 era']
ww += [cid(r['channel_url']) for r in csv.DictReader(open(os.path.join(NOTES, 'Niche reconfirmation', 'third_sample_channels.csv'))) if r['world_war_2_channel'] == 'True']
ww += [cid(r['channel_url']) for r in csv.DictReader(open(os.path.join(NOTES, 'WWII Casebook setup review', 'uploaded_today_new_channels.csv')))] if 'channel_url' in open(os.path.join(NOTES, 'WWII Casebook setup review', 'uploaded_today_new_channels.csv')).readline() else []
plan['reread'] = list(dict.fromkeys(ww))
for niche, qs in D.items():
    plan['niche: ' + niche] = []
    for q in qs: run(q, WEEK, niche, plan['niche: ' + niche])
json.dump(plan, open(cohort.BASE + '/plan.json', 'w'))
ids = list(dict.fromkeys(c for k in ['reread', 'witness', 'durable', 'fresh', 'candidate'] + [k for k in plan if k.startswith('niche')] for c in plan[k]))
print('[plan]', {k: len(v) for k, v in plan.items()}, 'unique', len(ids), flush=True)
fails = 0
for i, c in enumerate(ids, 1):
    d = cohort.channel(c)
    if not d: fails += 1; print('FAIL', c, flush=True)
    elif i % 50 == 0: print(f"[chan {i}/{len(ids)}] {d['channel']} subs={d['subs']}", flush=True)

why = {}
for k, v in plan.items():
    for c in v: why.setdefault(c, []).append(k)
with open(os.path.join(OUT, 'channel_snapshots_final.jsonl'), 'w') as f:
    for c in ids:
        p = f"{cohort.BASE}/chan/{c}.json"
        if not os.path.exists(p): f.write(json.dumps({'channel_id': c, 'fetched_because': why[c], 'loaded': False}) + '\n'); continue
        d = json.load(open(p))
        f.write(json.dumps({'channel_id': c, 'fetched_because': why[c], 'loaded': True, 'channel': d['channel'], 'subscribers': d['subs'], 'videos': d['videos'], 'fetched_utc': d['fetched'],
                            'uploads': [{'views': r[0], 'age': r[1], 'length': r[2], 'title': r[3]} for r in d['rows']]}, ensure_ascii=False) + '\n')
with open(os.path.join(OUT, 'search_results_final.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['part', 'filter', 'search_query', 'fetched_utc', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id'])
    for part, lst in [('witness', A), ('durable', B), ('fresh', E), ('candidate', F)] + [('niche: ' + n, [(q, WEEK) for q in qs]) for n, qs in D.items()]:
        for q, sp in lst:
            d = json.load(open(f"{cohort.BASE}/search/{hashlib.md5((q + sp).encode()).hexdigest()[:12]}.json"))
            for i, r in enumerate(d['rows'], 1): w.writerow([part, LABEL[sp], q, d['fetched'], i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id']])
            if not d['rows']: w.writerow([part, LABEL[sp], q, d['fetched'], 0, '(no results returned)', '', '', '', '', '', ''])
print('[done] fails', fails, flush=True)
