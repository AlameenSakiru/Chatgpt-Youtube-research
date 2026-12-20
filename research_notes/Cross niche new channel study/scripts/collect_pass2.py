#!/usr/bin/env python3
"""Second pass: more 'this week' searches for a shortlist of niches (less popularity-biased than view-sorted)."""
import json, os, time, sys
from collect_pass1 import search, channel, BASE, NEW
DEEP = {
 'History documentary':      ['history documentary', 'ww2 documentary', 'german soldiers ww2', 'cold war documentary', 'ancient history documentary'],
 'Psychology explainers':    ['psychology of people who', 'traits of people who', 'psychology facts about human behavior', 'stoicism'],
 'Space and science':        ['space documentary', 'universe documentary', 'what if scenario', 'science explained'],
 'True crime':               ['true crime documentary', 'bodycam interrogation', 'true crime story', 'cold case solved'],
 'Scary stories':            ['true scary stories', 'scary stories', '911 calls unexplained', 'true horror stories compilation'],
 'AI news and model tests':  ['Astra vs Fable', 'GPT-6.3 Astra', 'AI news this week', 'Claude Fable test'],
 'AI tools for business':    ['AI for small business', 'ChatGPT for business owners', 'AI automation small business', 'Claude for small business'],
 'AI at work tutorials':     ['how to use Copilot at work', 'ChatGPT full guide', 'Claude tutorial', 'excel tutorial'],
 'Business documentaries':   ['rise and fall of company', 'why did company fail', 'discontinued products history', 'rise and fall documentary'],
 'Old Hollywood and celebrity': ['old hollywood stars', 'golden age hollywood stars', 'classic movie stars', 'celebrity life story'],
}
if __name__ == '__main__':
    plan = {}
    for niche, qs in DEEP.items():
        ids = []
        for q in qs:
            rows = search(q, NEW)
            print(f'[search] {niche} | {q} -> {len(rows)}', flush=True)
            for r in rows[:25]:
                if r['channel_id'] and r['channel_id'] not in ids: ids.append(r['channel_id'])
        plan[niche] = ids
    json.dump(plan, open(BASE + '/plan2.json', 'w'))
    todo = [c for ids in plan.values() for c in ids]; todo = list(dict.fromkeys(todo))
    need = [c for c in todo if not os.path.exists(f'{BASE}/chan/{c}.json')]
    print(f'[plan] {len(todo)} channels, {len(need)} to fetch', flush=True)
    fails = 0
    for i, c in enumerate(need, 1):
        d = channel(c)
        if d is None:
            fails += 1; print(f'[chan {i}/{len(need)}] FAIL {c}', flush=True)
            if fails >= 6: print('[stop]', flush=True); break
            time.sleep(30); continue
        fails = 0
        if i % 25 == 0: print(f'[chan {i}/{len(need)}] {d["channel"]} subs={d["subs"]}', flush=True)
    print('[done]', flush=True)
