#!/usr/bin/env python3
"""Discovery: let YouTube show which niches new channels are winning in, instead of testing a list of my own.
General words only (no topic), long videos (20+ minutes), uploaded this week or this month, most viewed first.
Then every channel's page is read.

    COHORT_DIR=/some/cache python3 discover.py

Needs www.youtube.com. Pages are cached. Writes discovery_channels.jsonl and discovery_searches.csv."""
import csv, json, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
sys.path[:0] = [os.path.join(NOTES, 'Cross niche new channel study', 'scripts')]
import collect_pass1 as cohort
FILTER = {'CAMSBggDEAEYAg==': 'this week, 20+ minutes, most viewed', 'CAMSBggEEAEYAg==': 'this month, 20+ minutes, most viewed'}
WORDS = ['documentary', 'full documentary', 'explained', 'the story of', 'what happened to', 'the real reason', 'history of', 'the truth about', 'how it works',
         'every single', 'rise and fall', 'forgotten', 'inside the', 'the day', 'what life was like', 'facts you never knew', 'mystery', 'the man who', 'the woman who', 'lost', 'hidden',
         'the last', 'how they built', 'nobody talks about', 'strange', 'the dark side of', 'untold story', 'deadliest', 'greatest', 'worst ever', 'true stories', 'the problem with',
         'to fall asleep to', 'relaxing narration', 'why did', 'secrets of', 'how to', 'things you should never', 'before and after', 'what if']
if __name__ == '__main__':
    jobs = [(q, sp) for q in WORDS for sp in FILTER]
    with ThreadPoolExecutor(4) as ex: found = list(ex.map(lambda j: cohort.search(*j), jobs))
    ids = []
    with open(os.path.join(OUT, 'discovery_searches.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['search_query', 'filter', 'position', 'video_title', 'channel', 'views', 'age_label', 'length', 'video_id', 'channel_id'])
        for (q, sp), rows in zip(jobs, found):
            for i, r in enumerate(rows, 1):
                w.writerow([q, FILTER[sp], i, r['title'], r['channel'], r['views'], r['age'], r['length'], r['id'], r['channel_id']])
                if r['channel_id'] and r['channel_id'] not in ids: ids.append(r['channel_id'])
    print('[plan]', len(jobs), 'searches |', len(ids), 'channels', flush=True)
    if sys.argv[1:] == ['reverse']: ids.reverse()
    with ThreadPoolExecutor(2 if sys.argv[1:] else 5) as ex, open(os.devnull if sys.argv[1:] else os.path.join(OUT, 'discovery_channels.jsonl'), 'w') as f:
        for n, (c, d) in enumerate(ex.map(lambda c: (c, cohort.channel(c)), ids), 1):
            f.write(json.dumps({'channel_id': c, 'loaded': bool(d), 'channel': d and d['channel'], 'subscribers': d and d['subs'], 'videos': d and d['videos'], 'fetched_utc': d and d['fetched'],
                                'uploads': [{'views': r[0], 'age': r[1], 'length': r[2], 'title': r[3]} for r in d['rows']] if d else []}, ensure_ascii=False) + '\n')
            if n % 100 == 0: print(f'[chan {n}/{len(ids)}]', flush=True)
    print('[done]', len(ids), flush=True)
