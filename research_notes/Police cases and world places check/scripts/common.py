"""Shared reading code for the final check. No network access."""
import collections, csv, datetime as dt, json, os, re, statistics as st, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); NOTES = os.path.dirname(OUT)
STATE = os.path.join(NOTES, 'Best state for the channel'); GOAL = os.path.join(NOTES, 'Niche that meets the goal'); LAST = os.path.join(NOTES, 'Niche that lasts'); RECON = os.path.join(NOTES, 'Places niche reconfirmation')
sys.path[:0] = [HERE, os.path.join(STATE, 'scripts'), os.path.join(LAST, 'scripts')]
from analyze_stage import load, age_low, num, wilson, pct, FICTION
import states
import importlib.util
_s = importlib.util.spec_from_file_location('final_lanes', os.path.join(HERE, 'lanes.py')); lanes = importlib.util.module_from_spec(_s); _s.loader.exec_module(lanes)   # another folder has a lanes.py too
med = lambda x: st.median(x) if x else 0
OLDNICHE = {'police': 'Court and police cases', 'world': 'Places and hidden towns'}
def months(label): m = re.search(r'(\d+)\s*mo', label or ''); return int(m.group(1)) if m else None
def found():
    """Channel ids by option: found by newest-first searches, and behind a video 4 to 12 months old in by-relevance searches."""
    new = {k: set() for k in lanes.SEARCHES}; fol = {k: set() for k in lanes.SEARCHES}
    def take(k, newest, cid, label):
        if not cid: return
        if newest: new[k].add(cid)
        elif months(label) is not None and 4 <= months(label) <= 12: fol[k].add(cid)
    p = os.path.join(OUT, 'searches.csv')
    if os.path.exists(p):
        for r in csv.DictReader(open(p)): take(r['option'], r['filter'].startswith('this month'), r['channel_id'], r['age_label'])
    for r in csv.DictReader(open(os.path.join(GOAL, 'fresh_searches.csv'))):
        for k, n in OLDNICHE.items():
            if r['niche'] == n: take(k, r['filter'].startswith('this week'), r['channel_id'], r['age_label'])
    return new, fol
def pages():
    """Every channel page in English: this round's, else the last round's. Adds the share of titles matching each option."""
    C, raw = {}, {}
    for p in (os.path.join(GOAL, 'fresh_channels.jsonl'), os.path.join(OUT, 'channels.jsonl')):
        if not os.path.exists(p): continue
        for l in open(p): d = json.loads(l); raw[d['channel_id']] = d
        C.update(load(p))
    out = {}
    for c, v in C.items():
        if not v['loaded'] or not v['rows'] or not v['english']: continue
        t = [r['title'] for r in v['rows']]; n = len(t)
        v['share'] = {k: sum(bool(rx.search(x)) for x in t) / n for k, rx in lanes.WORDS.items()}
        fiction = sum(bool(FICTION.search(x)) for x in t) / n >= 0.3; one = max(collections.Counter(filter(None, map(states.state, t))).values(), default=0) / n >= 0.4
        v['in'] = {k for k in lanes.WORDS if v['share'][k] >= 0.4 and not fiction and not (k == 'world' and one)}
        v['videos'] = num(raw[c].get('videos') or ''); v['length'] = med([r['min'] for r in v['rows']]); out[c] = v
    return out
def feeds():
    p = os.path.join(OUT, 'feeds.jsonl'); return {json.loads(l)['channel_id']: json.loads(l) for l in open(p)} if os.path.exists(p) else {}
iso = lambda s: dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
clock = lambda s: dt.datetime.strptime(s[:16], '%Y-%m-%d %H:%M').replace(tzinfo=dt.timezone.utc)
def timing(v, f):
    """Adds when the channel began, its uploads of the last 30 days and its typical view count. Same code as the one-state recheck."""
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
def faceless():
    mk = {}
    for p, col in ((os.path.join(LAST, 'makeable_blind.csv'), 'makeable'), (os.path.join(GOAL, 'makeable_blind.csv'), 'makeable'), (os.path.join(GOAL, 'makeable_blind_seen.csv'), 'makeable'), (os.path.join(STATE, 'one_state_blind.csv'), 'makeable'), (os.path.join(RECON, 'faceless_blind.csv'), 'faceless'), (os.path.join(OUT, 'faceless_blind.csv'), 'faceless')):
        if os.path.exists(p): mk.update({r['channel_id']: r[col] for r in csv.DictReader(open(p))})
    return mk
def members():
    """For each option: its channels found newest-first, and its follow-up channels."""
    C = pages(); new, fol = found()
    return C, {k: [C[c] for c in new[k] if c in C and k in C[c]['in']] for k in lanes.SEARCHES}, {k: [C[c] for c in fol[k] if c in C and k in C[c]['in']] for k in lanes.SEARCHES}
