#!/usr/bin/env python3
"""Count what the World War 2 channels say about footage, AI and rights in their own channel descriptions.
Reads ../channel_descriptions.csv. No network access needed.

    python3 summarize_descriptions.py
"""
import csv, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'channel_descriptions.csv'))))
for r in rows: r['subs'] = int(r['subscribers'])
big = [r for r in rows if r['subs'] >= 1000]; small = [r for r in rows if r['subs'] < 1000]
print(f"descriptions: {len(rows)} | channels with 1,000+ subscribers: {len(big)} | under 1,000: {len(small)} | empty: {sum(not r['description'] for r in rows)}")
CATS = [
 ('says it uses archive footage, film or photographs', r"archiv\w* (footage|film|photo|material|image)|(real|original|authentic|period|wartime) (footage|film|photograph)|newsreel|signal corps footage"),
 ('discloses AI narration or AI images', r"\bA\.?I\.?\b|artificial intelligence|synthetic|ai[- ]generated"),
 ('says its footage or photos are public domain or openly licensed', r"public[- ]domain|openly licensed|creative commons"),
 ('names an archive (National Archives, Library of Congress, Bundesarchiv, IWM)', r"national archives|\bnara\b|library of congress|bundesarchiv|imperial war"),
 ('mentions licences, fair use or copyright', r"fair use|copyright|licen[sc]e"),
 ('promises sources: documents, records, transcripts or testimony', r"\bsources?\b|documents?\b|records?\b|transcript|testimon|interrogat"),
]
for lab, rx in CATS:
    b = [r for r in big if re.search(rx, r['description'], re.I)]; s = [r for r in small if re.search(rx, r['description'], re.I)]
    print(f"{lab:78} 1,000+: {len(b):>2} of {len(big)} | under 1,000: {len(s):>2} of {len(small)}")
    if len(b) <= 8: print('      ' + '; '.join(f"{r['channel']} ({r['subs']:,})" for r in b))
ANY = '|'.join(rx for _, rx in CATS[:5])
none = [r for r in big if not re.search(ANY, r['description'], re.I)]
print(f"says nothing about footage, AI or rights: {len(none)} of {len(big)} channels with 1,000+ subscribers (of which {sum(not r['description'] for r in none)} have an empty description)")
