#!/usr/bin/env python3
"""Write down the last round's faceless places channels with a Join reading (the 29 behind "7 of 29"), with their lane.
Writes last_round_join.csv. No network access."""
import contextlib, csv, io, os, sys
import common as k
sys.path.insert(0, os.path.join(k.GOAL, 'scripts')); sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    import include_seen as s
    from place_lanes import lane
P = 'Places and hidden towns'; rows = [(v['id'], v['name'], lane(v), int(v['subs']), s.J[v['id']]) for v in s.OLD[P] if s.J.get(v['id']) in ('yes', 'no') and s.mk.get(v['id']) == 'yes']
with open(os.path.join(k.OUT, 'last_round_join.csv'), 'w', newline='') as f: w = csv.writer(f); w.writerow(['channel_id', 'channel', 'lane', 'subscribers', 'join_button_shown']); w.writerows(rows)
print(len(rows), 'channels |', sum(r[4] == 'yes' for r in rows), 'show a Join button')
