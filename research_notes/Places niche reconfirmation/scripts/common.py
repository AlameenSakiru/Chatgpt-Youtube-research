"""Shared reading code for the reconfirmation. No network access."""
import csv, datetime as dt, json, os, re, statistics as st, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
STATE = os.path.join(NOTES, 'Best state for the channel'); GOAL = os.path.join(NOTES, 'Niche that meets the goal'); LAST = os.path.join(NOTES, 'Niche that lasts')
sys.path[:0] = [os.path.join(STATE, 'scripts'), os.path.join(LAST, 'scripts')]
from analyze_stage import load, age_low, num, wilson, pct
import states
med = lambda x: st.median(x) if x else 0
def read(path):
    """Channels in English with at least one video that counts for a state, with the share of titles naming each state."""
    raw = {json.loads(l)['channel_id']: json.loads(l) for l in open(path)}; C = {}
    for c, v in load(path).items():
        if not v['loaded'] or not v['rows'] or not v['english']: continue
        v['by'] = {}
        for r in v['rows']:
            s = states.state(r['title']); age = age_low(r['age'])
            if s and states.counts(r['title']) and r['min'] >= 15 and age is not None and 7 <= age <= 365: v['by'].setdefault(s, []).append(r)
        if not v['by']: continue
        v['share'] = {s: sum(states.state(r['title']) == s for r in v['rows']) / len(v['rows']) for s in v['by']}
        v['state'] = max(v['share'], key=v['share'].get); v['one'] = v['share'][v['state']] >= 0.4; v['videos'] = num(raw[c].get('videos') or ''); v['length'] = med([r['min'] for r in v['rows']]); C[c] = v
    return C
def census():
    """Every one-state channel found in the 50-state comparison."""
    C = {}
    for i in '321': C.update({c: v for c, v in read(os.path.join(STATE, f'stage{i}_channels.jsonl')).items() if v['one']})
    return C
def followup():
    p = os.path.join(OUT, 'followup_channels.jsonl'); return read(p) if os.path.exists(p) else {}
def feeds():
    p = os.path.join(OUT, 'feeds.jsonl'); return {json.loads(l)['channel_id']: json.loads(l) for l in open(p)} if os.path.exists(p) else {}
iso = lambda s: dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
clock = lambda s: dt.datetime.strptime(s[:16], '%Y-%m-%d %H:%M').replace(tzinfo=dt.timezone.utc)
def timing(v, f):
    """Adds when the channel began, its uploads of the last 30 days and its typical view count."""
    f = f if f and f.get('created') else None; rows = v['rows']; long = [r for r in rows if r['min'] >= 4]
    v['account'] = (clock(f['fetched_utc']) - iso(f['created'])).days if f else None
    oldest = age_low(rows[-1]['age']) or 0; start = oldest
    if len(rows) >= 30: start = max(oldest, oldest * max(v['videos'], 30) / len(rows))
    v['start'] = min(start, v['account']) if v['account'] is not None else start
    page = [r['views'] for r in long if 2 <= (age_low(r['age']) or 0) <= 30]
    fd = [u['views'] for u in f['uploads'] if not u['short'] and 2 <= (clock(f['fetched_utc']) - iso(u['published'])).total_seconds() / 86400 <= 30] if f else []
    v['recent'] = fd if len(fd) >= len(page) else page; v['typical'] = med(v['recent']) if len(v['recent']) >= 3 else None
    v['older'] = 120 <= v['start'] <= 1095; v['fresh3'] = [r['views'] for r in long if 1 <= (age_low(r['age']) or 0) <= 3]
    return v
def sorted_before():
    """Faceless or not, from the earlier rounds' blind sorting."""
    mk = {}
    for p in (os.path.join(LAST, 'makeable_blind.csv'), os.path.join(GOAL, 'makeable_blind.csv'), os.path.join(GOAL, 'makeable_blind_seen.csv'), os.path.join(STATE, 'one_state_blind.csv')):
        mk.update({r['channel_id']: r['makeable'] for r in csv.DictReader(open(p))})
    return mk
def faceless():
    mk = sorted_before(); p = os.path.join(OUT, 'faceless_blind.csv')
    if os.path.exists(p): mk.update({r['channel_id']: r['faceless'] for r in csv.DictReader(open(p))})
    return mk
