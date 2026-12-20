#!/usr/bin/env python3
"""Third pass: sub-lanes inside history documentaries. 'This week' sample plus 'top this month by views' per lane."""
import json, os, time
from collect_pass1 import search, channel, BASE, NEW, TOP
LANES = {
 'WW2 enemy perspective':      'what german soldiers thought of americans',
 'WW2 interrogations':         'what german generals said after the war',
 'WW2 Pacific':                'pacific war documentary',
 'Vietnam War':                'vietnam war documentary',
 'American Civil War':         'american civil war documentary',
 'Cold War spies':             'cia kgb cold war spy documentary',
 'Roman Empire':               'roman empire documentary',
 'Medieval life':              'medieval life documentary',
 'Ancient Egypt':              'ancient egypt documentary',
 'Native American history':    'native american history documentary',
 'Slavery history':            'slavery history documentary',
 'Wild West':                  'wild west history documentary',
 'Historical disasters':       'disaster documentary what really happened',
 'American nostalgia':         'life in america 1960s 1970s',
 'Soviet Union':               'soviet union history documentary',
 'Royal history':              'royal family dark history documentary',
}
if __name__ == '__main__':
    plan = {}
    for lane, q in LANES.items():
        wk = [r['channel_id'] for r in search(q, NEW)[:25] if r['channel_id']]
        tp = [r['channel_id'] for r in search(q, TOP)[:20] if r['channel_id']]
        plan[lane] = {'query': q, 'week': list(dict.fromkeys(wk)), 'top': list(dict.fromkeys(tp))}
        print(f'[search] {lane} week={len(plan[lane]["week"])} top={len(plan[lane]["top"])}', flush=True)
    json.dump(plan, open(BASE + '/plan3.json', 'w'))
    todo = list(dict.fromkeys(c for p in plan.values() for c in p['week'] + p['top']))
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
