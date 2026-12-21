#!/usr/bin/env python3
"""A fresh sample for four runner-up niches, taken the same way as the third World War 2 sample: three searches each that
no earlier sample used, with YouTube's "this week" filter (newest first), then the /videos page of every channel in the results.

Needs network access to www.youtube.com. Output goes to COHORT_DIR (default: ./cohort_recheck), then to
search_results_runner_ups.csv and channel_snapshots_runner_ups.jsonl next to the other raw files."""
import csv, hashlib, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
sys.path.insert(0, os.path.join(NOTES, 'Cross niche new channel study', 'scripts'))
os.environ.setdefault('COHORT_DIR', os.path.join(HERE, 'cohort_recheck'))
import collect_pass1 as cohort
os.makedirs(cohort.BASE + '/search', exist_ok=True); os.makedirs(cohort.BASE + '/chan', exist_ok=True)
NICHES = {'AI news and model tests': ['new AI model tested', 'best AI model right now', 'AI benchmark results explained'],
          'True crime': ['police interrogation full case', 'missing person case solved', 'murder case documentary 2026'],
          'Psychology explainers': ['why people who', 'signs someone is highly intelligent psychology', 'psychology of quiet people'],
          'Old Hollywood and celebrity': ['actors from the 1960s then and now', 'hollywood legends untold story', 'what happened to 1970s tv stars']}
found = {}
for niche, qs in NICHES.items():
    for q in qs:
        rows = cohort.search(q, cohort.NEW); print(f'[search] {niche} | {q} -> {len(rows)}', flush=True); time.sleep(2)
        for r in rows:
            if r['channel_id']: found.setdefault(r['channel_id'], niche)
print('[plan]', len(found), flush=True)
for i, c in enumerate(found, 1):
    d = cohort.channel(c)
    if not d: print('FAIL', c, flush=True)
    elif i % 25 == 0: print(f"[chan {i}/{len(found)}] {d['channel']} subs={d['subs']}", flush=True)
with open(os.path.join(OUT, 'channel_snapshots_runner_ups.jsonl'), 'w') as f:
    for c, niche in found.items():
        p = f"{cohort.BASE}/chan/{c}.json"
        if not os.path.exists(p): continue
        d = json.load(open(p))
        f.write(json.dumps({'channel_id': c, 'niche': niche, 'channel': d['channel'], 'subscribers': d['subs'], 'videos': d['videos'], 'fetched_utc': d['fetched'],
                            'uploads': [{'views': r[0], 'age': r[1], 'length': r[2], 'title': r[3]} for r in d['rows']]}, ensure_ascii=False) + '\n')
with open(os.path.join(OUT, 'search_results_runner_ups.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['niche', 'filter', 'search_query', 'fetched_utc', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id'])
    for niche, qs in NICHES.items():
        for q in qs:
            d = json.load(open(f"{cohort.BASE}/search/{hashlib.md5((q + cohort.NEW).encode()).hexdigest()[:12]}.json"))
            for i, r in enumerate(d['rows'], 1): w.writerow([niche, 'uploaded this week, newest first', q, d['fetched'], i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id']])
print('[done]', flush=True)
