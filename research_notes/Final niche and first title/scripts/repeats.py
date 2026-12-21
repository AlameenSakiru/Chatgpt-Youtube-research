"""Does repeating a question somebody already asked still work? Groups "asked" videos by who was asked and what was asked.

Two videos ask the same question when they name the same person and share at least 60% of the words in the question (the part
before the second sentence), names and filler words left out. Used by analyze_final.py; no network access."""
import re
PEOPLE = {'göring': r"g[öo]ring|goering", 'speer': r"speer", 'rundstedt': r"rundstedt", 'keitel': r"keitel", 'jodl': r"jodl", 'rommel': r"rommel", 'paulus': r"paulus", 'galland': r"galland", 'manstein': r"manstein", 'guderian': r"guderian",
          'dönitz': r"d[öo]nitz", 'hess': r"\bhess\b", 'halder': r"halder", 'kesselring': r"kesselring", 'ribbentrop': r"ribbentrop", 'secretary': r"secretary", 'sister': r"hitler's sister", 'doctor': r"doctor", 'valet': r"valet", 'driver': r"driver|chauffeur",
          'pilot': r"pilot", 'photographer': r"photographer", 'interpreter': r"interpreter", 'bodyguard': r"bodyguard", 'churchill': r"churchill", 'zhukov': r"zhukov", 'yamamoto': r"yamamoto", 'eisenhower': r"eisenhower", 'patton': r"patton"}
STOP = set("they asked was were did had has have the a an of in on at to for his her he she it him what why when how who which if about that really germany german germany's hitler's general field marshal hermann wilhelm alfred albert adolf gerd von and by with from as is are would could after before".split())
ASK = re.compile(r"\basked\b", re.I)
def question(t): return re.split(r"[.?!:|]\s+|\s[-–—]\s|\s{2,}", t.strip())[0].lower()
def key(t):
    if not ASK.search(t): return None
    q = question(t).replace('’', "'"); who = next((p for p, rx in PEOPLE.items() if re.search(rx, q)), None)
    if not who: return None
    w = {re.sub(r"(ed|ing|s)$", '', x) for x in re.findall(r"[a-zö0-9]+", q) if x not in STOP and not re.search(PEOPLE[who], x)}
    return (who, frozenset(w)) if w else None
def group(videos):
    """videos: list of (title, payload). Returns groups of payloads that ask the same question."""
    groups = []
    for t, p in videos:
        k = key(t)
        if not k: continue
        for g in groups:
            if g['who'] == k[0] and any(len(k[1] & o) / max(len(k[1] | o), 1) >= 0.6 for o in g['sets']): g['sets'].append(k[1]); g['items'].append((t, p)); break
        else: groups.append({'who': k[0], 'sets': [k[1]], 'items': [(t, p)]})
    return groups
