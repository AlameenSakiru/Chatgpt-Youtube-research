#!/usr/bin/env python3
"""Fresh sample: four searches with YouTube's "today" upload filter (newest first), then the /videos page of every channel
behind a World War 2 video in the results. Needs network access to www.youtube.com. Output goes to COHORT_DIR
(default: ./cohort_today): search/*.json and chan/*.json."""
import os, re, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); STUDY = os.path.join(HERE, '..', '..', 'Cross niche new channel study')
sys.path.insert(0, os.path.join(STUDY, 'scripts'))
os.environ.setdefault('COHORT_DIR', os.path.join(HERE, 'cohort_today'))
import collect_pass1 as cohort
os.makedirs(cohort.BASE + '/search', exist_ok=True); os.makedirs(cohort.BASE + '/chan', exist_ok=True)
TODAY = 'CAISBAgCEAE='   # uploaded today, videos, newest first
QUERIES = ['what german generals said after the war', 'they asked german general ww2', 'what german soldiers thought of americans', 'ww2 interrogation documentary']
WAR = re.compile(r"ww2|wwii|world war|german|hitler|nazi|reich|luftwaffe|u-boat|panzer|wehrmacht|\bss\b|gestapo|nuremberg|d-day|normandy|stalingrad|pearl harbor|pacific|japan|marines|soviet|red army|eastern front|pow\b|g\.?i\.?s?\b|1939|194\d|göring|goring|speer|rommel|himmler|auschwitz|holocaust|churchill|eisenhower|patton|bastogne|bismarck|manstein|guderian|peiper", re.I)
MODERN = re.compile(r"putin|nato|merkel|trump|ukraine|bloomberg", re.I)
ids = []
for q in QUERIES:
    rows = cohort.search(q, TODAY); print(f'[search] {q} -> {len(rows)}', flush=True); time.sleep(3)
    for r in rows:
        if r['channel_id'] and WAR.search(r['title']) and not MODERN.search(r['title']) and r['channel_id'] not in ids: ids.append(r['channel_id'])
print('[plan]', len(ids), flush=True)
for cid in ids:
    if not cohort.channel(cid): print('FAIL', cid, flush=True)
print('[done]')
