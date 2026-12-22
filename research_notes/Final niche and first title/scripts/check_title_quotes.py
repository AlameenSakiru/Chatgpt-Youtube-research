#!/usr/bin/env python3
"""Check every quotation behind the candidate first titles against the published Nuremberg trial record, word for word, and
write title_quotes.csv with the volume, page and day of each.

    python3 check_title_quotes.py

Needs www.gutenberg.org and avalon.law.yale.edu unless the pages are already in TRANSCRIPT_CACHE (default ./transcript_cache).
A quotation passes only if it appears word for word once whitespace, dashes, quotation-mark styles and ö/oe spellings are normalised. In the
Avalon pages the page number stands at the foot of each printed page, so text after number N is on page N+1."""
import csv, html, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.dirname(HERE); CACHE = os.environ.get('TRANSCRIPT_CACHE', os.path.join(HERE, 'transcript_cache')); os.makedirs(CACHE, exist_ok=True)
G9 = ('gutenberg_vol9.html', 'https://www.gutenberg.org/files/63467/63467-h/63467-h.htm')
AV = lambda d: (f'avalon_{d}.html', f'https://avalon.law.yale.edu/imt/{d}.asp')
def raw(src):
    p = os.path.join(CACHE, src[0])
    if not os.path.exists(p): subprocess.run(['curl', '-sS', '-L', '-m', '120', '-o', p, src[1]], check=True)
    return open(p, 'rb').read()
def norm(s):
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u2014', '-'), ('\u2013', '-'), ('--', '-'), ('\u00f6', 'o'), ('\u00fc', 'u'), ('oe', 'o'), ('ue', 'u')): s = s.replace(a, b)
    return re.sub(r'\s*-\s*', '-', re.sub(r'\s+', ' ', s)).strip()
def strip(r): return html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)</?(p|div|br|h\d|tr|td|li|blockquote)\b[^>]*>', ' ', re.sub(r'(?is)<(script|style).*?</\1>', ' ', r))))
_r9 = re.sub(r"<span class='pageno' title='(\d+)' id='Page_\d+'></span>", r' [[P\1]] ', raw(G9).decode('utf-8', 'replace')); T9 = norm(strip(_r9))
D9 = [(m.start(), m.group(1)) for m in re.finditer(r'(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday), (\d+ March 1946)', T9)]
def find9(q):
    m = re.search(r'(?: ?\[\[P\d+\]\])? ?'.join(re.escape(w) for w in norm(q).split(' ')), T9)
    if not m: return None
    pg = lambda o: [int(x.group(1)) for x in re.finditer(r'\[\[P(\d+)\]\]', T9[:o])][-1]; a, b = pg(m.start()), pg(m.end())
    return (str(a) if a == b else f'{a}-{b}'), [d for o, d in D9 if o <= m.start()][-1]
def find_av(src, q, day):
    t = norm(strip(raw(src).decode('latin-1', 'replace'))); foot = r'(?: \d{1,3} \d{1,2} [A-Z][a-z]+\.? ?\d\d)? ?'
    m = re.search(foot.join(re.escape(w) for w in norm(q).split(' ')), t)
    if not m: return None
    nums = [int(x.group(1)) for x in re.finditer(r' (\d{1,3}) \d{1,2} (?:Jan|Feb|Mar|March|Apr|April|May|June|July|Aug|Sept)\.? ?46', t[:m.start()])]
    return (str(nums[-1] + 1) if nums else 'not marked'), day
Q = [('vol 9', G9, None, 'Jackson', 'And those are the chief persons in your testimony, who have been mentioned as being responsible', 'The question that drew the answer'),
     ('vol 9', G9, None, 'Göring', 'The chief influence on the Führer, at least up till the end of 1941 or the beginning of 1942, if one can speak of influence at all, was exerted by me.', 'He names himself'),
     ('vol 9', G9, None, 'Göring', 'All in all, I do not believe anyone had anything like the influence on the Führer that I had.', 'He repeats it'),
     ('vol 9', G9, None, 'Göring', 'From then until 1943 my influence gradually decreased, after which it rapidly dwindled.', 'When it ended'),
     ('vol 9', G9, None, 'Göring', 'The latter had, at the end, a disastrously strong influence.', 'On Martin Bormann'),
     ('vol 9', G9, None, 'Göring', 'Before the seizure of power and during the years immediately following the seizure of power, Hess had a certain influence, but only in regard to his special sphere.', 'On Rudolf Hess'),
     ('vol 9', G9, None, 'Horn', 'You mentioned a few days ago the diversified influence which the various personages had on Hitler.', 'A second lawyer asks about influence'),
     ('vol 9', G9, None, 'Göring', 'Herr Von Ribbentrop definitely had no influence in the sense that he could have steered Hitler in any one direction.', 'On the foreign minister'),
     ('vol 9', G9, None, 'Göring', 'I personally should be interested if I could see those who today consider themselves "no-men."', 'On the generals who said Keitel was a yes-man'),
     ('vol 9', G9, None, 'Maxwell-Fyfe', 'Do you remember what you said about the relations between you and the Führer? May I repeat your words:', 'A British prosecutor reads his answer back'),
     ('vol 9', G9, None, 'Maxwell-Fyfe and Göring', 'That is your view on that matter? GÖRING: Yes.', 'He confirms it'),
     ('vol 9', G9, None, 'Göring', 'I never opposed the Führer so clearly and strongly as in this matter, and I gave him my views about it. After that no conversation between the Führer and myself took place for months.', 'On the 50 murdered airmen: what his influence was worth in 1944'),
     ('vol 9', G9, None, 'Rudenko', 'did their recommendations have any considerable influence on Hitler\'s final decisions?', 'A Soviet prosecutor asks the same thing'),
     ('vol 9', G9, None, 'Göring', 'Their influence was only effective to the extent that their convictions concurred with those of the Führer.', 'His answer undercuts his own boast'),
     ('judgment', AV('judgoeri'), '30 September and 1 October 1946', 'Tribunal', 'had tremendous influence with Hitler, at least until 1943 when their relationship deteriorated, ending in his arrest in 1945.', 'The court accepts the boast'),
     ('judgment', AV('judgoeri'), '30 September and 1 October 1946', 'Tribunal', 'there can remain no doubt that Goering was the moving force for aggressive war second only to Hitler.', 'And uses it'),
     ('judgment', AV('judgoeri'), '30 September and 1 October 1946', 'Tribunal', 'his own admissions are more than sufficiently wide to be conclusive of his guilt.', 'The turn at the end'),
     ('judgment', AV('judgoeri'), '30 September and 1 October 1946', 'Tribunal', 'The record discloses no excuses for this man.', 'The last line'),
     ('vol 12', AV('04-30-46'), '30 April 1946', 'Dix', 'to give the Tribunal a detailed description of your real attitude and your judgment of Adolf Hitler', 'Schacht is asked about Hitler'),
     ('vol 12', AV('04-30-46'), '30 April 1946', 'Schacht', 'He was a mass psychologist of really diabolical genius.', 'Second video'),
     ('vol 12', AV('04-30-46'), '30 April 1946', 'Schacht', 'But I certainly consider myself deceived, swindled, and cheated by him to the highest degree', 'Second video'),
     ('vol 12', AV('05-02-46'), '2 May 1946', 'Schacht', 'As soon as the picture was brought into my room I recognized it as a forgery', 'Second video: the painting Hitler gave him'),
     ('vol 10', AV('03-28-46'), '28 March 1946', 'Schmidt', 'both gentlemen were absolutely silent for about a minute.', 'Third video: the moment Britain\'s ultimatum was read')]
rows = []; bad = 0
for vol, src, day, who, q, why in Q:
    r = find9(q) if src is G9 else find_av(src, q, day)
    if not r: bad += 1; print('NOT FOUND', vol, q)
    else: rows.append([vol, r[0], r[1], who, q, why, src[1]]); print('ok ', vol, 'p.', r[0], r[1], '|', who, '|', q[:80])
with open(os.path.join(DATA, 'title_quotes.csv'), 'w', newline='') as f: w = csv.writer(f); w.writerow(['source', 'page', 'day', 'speaker', 'quotation', 'use', 'checked_at']); w.writerows(rows)
print(f'{len(rows)} of {len(Q)} found word for word')
