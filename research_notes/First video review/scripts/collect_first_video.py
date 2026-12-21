#!/usr/bin/env python3
"""Live check of ChatGPT's first-video pick: seven searches, each with three filters, then the /videos page of the channels
behind the videos that matter. Needs network access to www.youtube.com. Output goes to COHORT_DIR (default: ./cohort_first_video):
search/*.json and chan/*.json. The two raw files in this folder were written from that cache."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); STUDY = os.path.join(HERE, '..', '..', 'Cross niche new channel study')
sys.path.insert(0, os.path.join(STUDY, 'scripts'))
os.environ.setdefault('COHORT_DIR', os.path.join(HERE, 'cohort_first_video'))
import collect_pass1 as cohort
os.makedirs(cohort.BASE + '/search', exist_ok=True); os.makedirs(cohort.BASE + '/chan', exist_ok=True)
QUERIES = ['What Hitler Was Like Behind Closed Doors, According to Hermann Göring',   # ChatGPT's proposed title
           'They Asked Hermann Göring What Hitler Was Like',                           # the two competitor titles
           'Göring describes Hitler Nuremberg testimony', 'what Hitler was like in private', 'Hitler behind closed doors',
           'Göring Nuremberg cross examination Jackson', 'Göring telephone calls Anschluss Nuremberg']
FILTERS = {'any time, by relevance': '', 'this month, by views': 'CAMSBAgEEAE=', 'this week': 'CAISBAgDEAE='}
# Channels fetched: every channel behind a video in the title groups the report compares, plus the channels behind
# the other recent Göring and "what Hitler was like" results. Chosen by name after reading the search results.
CHANNELS = ['WW2 Recap', 'WWII: The Missing Pages', 'INTO WAR ZONE', 'Polemos History', 'WWII Answered', 'Iron Vault', 'WW2 Lost Chronicles',
 'TheWarVault11', 'What If World Official', 'Shadow Vault', 'Out of the Archives', 'Retrace History', 'Aeternal', 'Root Cause History',
 'Inside Nazi History', 'War on Trial', 'The Actual Record', 'Margin of Victory', 'The Battle Record', 'WWII Field Dossier', 'Project Nuremberg',
 'The History Archive', 'The Unwritten War', 'Through British Eyes', 'POSTWAR TV', 'Station Chief', 'Astroia', 'The Victory Wedge',
 'Arthur Hale Archives', 'Forgotten Front', 'Iron front Battles', 'WWII Untold', 'Echoes of the Backfront', 'Ashes of the Reich', 'Unravanta',
 'Sealed Since 1945', 'Vintage Contrast']
ids = {}
for q in QUERIES:
    for label, sp in FILTERS.items():
        rows = cohort.search(q, sp); print(f'[search] {q[:45]} | {label} -> {len(rows)}', flush=True); time.sleep(2)
        for r in rows:
            for name in CHANNELS:
                if r['channel'].startswith(name) and r['channel_id'] and name not in ids: ids[name] = r['channel_id']
print('[plan]', len(ids), 'channels; not found in results:', [n for n in CHANNELS if n not in ids], flush=True)
for name, cid in ids.items():
    if not cohort.channel(cid): print('FAIL', name, cid, flush=True)
print('[done]')
