#!/usr/bin/env python3
"""Check every quotation used in reports/First video review.md against the published Nuremberg trial record, and write
transcript_quotes.csv with the volume, page and day of each one.

    python3 check_transcript_quotes.py

Needs network access to www.gutenberg.org and avalon.law.yale.edu unless the three pages are already in the cache folder
(TRANSCRIPT_CACHE, default ./transcript_cache next to this script). Sources:
  vol9      Trial of the Major War Criminals, volume 9 (8 to 23 March 1946), Project Gutenberg ebook 63467
  vol2      the session of 29 November 1945 from volume 2, Yale Avalon Project
  judgment  the Tribunal's judgment on Göring, Yale Avalon Project
A quotation passes only if it appears word for word once whitespace and quotation-mark styles are normalised.
Page numbers: the Gutenberg edition marks the start of each printed page. The Avalon pages print the page number at the
foot of each page, so the text after number N is on page N+1. The two editions agree where I compared them.
"""
import csv, html, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.dirname(HERE)
CACHE = os.environ.get('TRANSCRIPT_CACHE', os.path.join(HERE, 'transcript_cache'))
URLS = {'vol9': ('gutenberg_vol9.html', 'https://www.gutenberg.org/files/63467/63467-h/63467-h.htm'),
        'vol2': ('avalon_11-29-45.html', 'https://avalon.law.yale.edu/imt/11-29-45.asp'),
        'judgment': ('avalon_judgoeri.html', 'https://avalon.law.yale.edu/imt/judgoeri.asp')}

def load(key):
    name, url = URLS[key]; path = os.path.join(CACHE, name)
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        subprocess.run(['curl', '-sS', '-L', '-m', '120', '-o', path, url], check=True)
    return open(path, 'rb').read()
def norm(s):
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\u2014', '--')
    return re.sub(r'\s+', ' ', s).strip()
def strip_tags(raw):
    raw = re.sub(r'(?is)<(script|style).*?</\1>', ' ', raw)
    raw = re.sub(r'(?i)</?(p|div|br|h\d|tr|td|li|blockquote)\b[^>]*>', ' ', raw)   # block tags separate words
    return html.unescape(re.sub(r'<[^>]+>', '', raw))                              # inline tags (italics) do not

# ---------- volume 9: text with page marks ----------
raw9 = load('vol9').decode('utf-8', 'replace')
raw9 = re.sub(r"<span class='pageno' title='(\d+)' id='Page_\d+'></span>", r' [[PAGE \1]] ', raw9)
T9 = norm(strip_tags(raw9))
PAGES9 = [(m.start(), int(m.group(1))) for m in re.finditer(r'\[\[PAGE (\d+)\]\]', T9)]
DAYS9 = [(m.start(), m.group(1)) for m in re.finditer(r'(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday), (\d+ March 1946)', T9)]
def last(marks, pos): return [v for p, v in marks if p <= pos][-1]
def find9(q):
    plain = re.sub(r' ?\[\[PAGE \d+\]\] ?', ' ', T9)                      # a quotation may run across a page break
    if norm(q) not in plain: return None
    words = norm(q).split(' ')
    rx = r'(?: \[\[PAGE \d+\]\])? ?'.join(re.escape(w) for w in words)   # allow a page mark between any two words
    m = re.search(rx, T9)
    a, b = last(PAGES9, m.start()), last(PAGES9, m.end())
    return (str(a) if a == b else f'{a}-{b}'), last(DAYS9, m.start())

# ---------- volume 2, 29 November 1945: paragraphs with page numbers at the foot ----------
raw2 = load('vol2').decode('latin-1', 'replace')
raw2 = re.sub(r'(?i)<br\s*/?>|</p>|</div>|</h\d>', '\n', re.sub(r'(?is)<(script|style).*?</\1>', ' ', raw2))
paras2 = [norm(p) for p in html.unescape(re.sub(r'<[^>]+>', '', raw2)).split('\n')]
paras2 = [p for p in paras2 if p]
def find2(q):
    page = None
    for p in paras2:
        if re.fullmatch(r'\d{3}', p): page = int(p) + 1; continue
        if norm(q) in p: return str(page), '29 November 1945'
    return None

# ---------- judgment ----------
TJ = norm(strip_tags(load('judgment').decode('latin-1', 'replace')))
def findj(q): return ('', '30 September and 1 October 1946') if norm(q) in TJ else None

QUOTES = [
 # source, speaker, quotation, what it shows
 ('vol9', 'Record', "[The Defendant Göring took the stand.]", 'Göring begins his testimony'),
 ('vol9', 'Göring', "He received me at once and after I had introduced myself he said it was an extraordinary turn of fate that we should meet.", 'First private meeting with Hitler, late 1922'),
 ('vol9', 'Göring', "The end of October or the beginning of November 1922.", 'Date of that meeting'),
 ('vol9', 'Göring', "I told him that I myself to the fullest extent, and all I was, and all I possessed, were completely at his disposal", 'What he offered Hitler at that meeting'),
 ('vol9', 'Göring', "The office had no agents, no intelligence service, but was a purely technical office intercepting wireless messages, telephone conversations, and telegrams", 'What the Air Ministry research office did'),
 ('vol9', 'Göring', "On that day I was in the Reich Chancellery, alone with the Führer in his room.", 'Alone with Hitler on 11 March 1938'),
 ('vol9', 'Göring', "And from this moment on I must take 100 percent responsibility for all further happenings, because it was not the Führer so much as I myself who set the pace and, even overruling the Führer's misgivings, brought everything to its final development.", 'He, not Hitler, drove the takeover of Austria'),
 ('vol9', 'Göring', "My telephone conversations have been read here. I demanded spontaneously, without actually having first spoken to the Führer about it, the immediate retirement of Chancellor Schuschnigg.", 'He refers to the telephone file himself, and says he acted without first speaking to Hitler'),
 ('vol9', 'Göring', "That was absolutely true de jure; de facto, of course it was my wish.", 'His explanation of the call to Ribbentrop'),
 ('vol9', 'Göring', "That was the second point where the Führer interfered and we were not of the same opinion.", 'Hitler wanted a request for troops as the reason for marching in'),
 ('vol9', 'Göring', "Mussolini's consent did not come until 11:30 at night. It is well known what a relief that was for the Führer.", "Hitler's relief that night"),
 ('vol9', 'Göring', "He initiated me into these problems for the most part in many long discussions, which would take place for many hours, day after day.", 'How Hitler briefed him'),
 ('vol9', 'Göring', "for anybody who knew him as well as I did the purpose which he pursued was obvious", 'Hitler suited what he said to his audience'),
 ('vol9', 'Göring', "The tension was so strong that from this moment on, as far as I remember, the Führer withdrew from the Officers Club jointly used by both his Operations Staff and High Command, and even took his meals alone.", 'Hitler after his quarrel with Jodl'),
 ('vol9', 'Göring', "it was extremely hard for him to get used to new faces, and that he did not like to make any changes in his entourage", "Hitler's habits with his staff"),
 ('vol9', 'Göring', "If I had imposed my will every time, then I would probably have become the Number 1 man.", 'Who decided when the two disagreed'),
 ('vol9', 'Göring', "This will, or this final act of the Führer's, is based on an extremely regrettable mistake, and one which grieves me deeply--that the Führer could believe in his last hours that I could ever be disloyal to him.", "On Hitler's last will, which expelled him"),
 ('vol9', 'Jackson', "In any event you were arrested and expected to be shot?", 'The end of the relationship, April 1945'),
 ('vol9', 'Göring', "The chief influence on the Führer, at least up till the end of 1941 or the beginning of 1942, if one can speak of influence at all, was exerted by me. From then until 1943 my influence gradually decreased, after which it rapidly dwindled. All in all, I do not believe anyone had anything like the influence on the Führer that I had.", 'His own influence on Hitler'),
 ('vol9', 'Göring', "That was possible only because the Führer was filled with profound mistrust after 20 July", "Hitler's mistrust after the 1944 bomb plot"),
 ('vol9', 'Göring', "the Führer himself had still not made up his mind as to whether the union with Austria should not be brought about by means of a joint head of state", 'Hitler undecided on the night of 11 March 1938'),
 ('vol9', 'Dahlerus', "I was received by him immediately upon my arrival. He was alone with Göring.", 'A neutral witness alone with Hitler and Göring, night of 26 to 27 August 1939'),
 ('vol9', 'Dahlerus', "Then he seemed very excited, walked up and down the room, and in the end got himself into a very agitated condition and told me that, if it came to a war, he would build U-boats, U-boats, and more U-boats. He seemed really to speak as though he were not aware that there was still anybody in the room.", "Hitler's behaviour at that meeting"),
 ('vol9', "Maxwell-Fyfe, reading Dahlerus's book", "I stared at him in amazement and turned to see how Göring reacted, but he did not turn a hair.", "Göring's reaction, as Dahlerus wrote it"),
 ('vol9', "Maxwell-Fyfe, reading Dahlerus's book", "His desire to dominate was explicable, but to require such obsequious humility, as Göring now exhibited, from his closest collaborator seemed to me excessively repellent and unprepossessing.", 'How Hitler treated Göring in private'),
 ('vol9', 'Maxwell-Fyfe', "Do you remember what you said about the relations between you and the Führer?", 'The closest the record comes to the question in the title'),
 ('vol9', 'Record', "[The defendant left the stand.]", 'Göring ends his testimony'),
 ('vol2', 'The file', "Consequently the national Ministers, Seyss-Inquart, and the others are being requested immediately to hand in their resignations to the Chancellor, and also to ask the Chancellor to resign.", 'The 15:05 call carries the demand that Schuschnigg resign'),
 ('vol2', 'Alderman (prosecution)', "With what a sigh of relief did Hitler hear at 10:25 p.m. that night", "The time of Hitler's call with Philipp of Hesse"),
 ('vol9', 'Göring', "I am here neither to justify the Führer Adolf Hitler nor to glorify him. I am here only to emphasize that I remained faithful to him, for I believe in keeping one's oath not in good times only, but also in bad times when it is much more difficult.", 'His loyalty, under cross-examination'),
 ('vol9', 'Göring', "After that no conversation between the Führer and myself took place for months.", 'After he opposed Hitler over the shooting of 50 escaped airmen'),
 ('vol9', 'Göring', "I might add that in my opinion not even the Führer knew the extent of what was going on.", "His claim about the killing of Jews. The judgment rejected his protestations; quote only with that"),
 ('vol2', 'Alderman (prosecution)', 'I offer them as Exhibit USA-76, and, offering them, I am reminded of Job\'s outcry, "Oh, that mine enemy would write a book!"', 'The telephone file, 2949-PS, is entered in evidence'),
 ('vol2', 'Cover letter in the file', "To the General Field Marshal. Enclosed I submit, as ordered, the copies of your telephone conversations.", 'The file was made for Göring on his order'),
 ('vol2', 'Alderman (prosecution)', "Most of the conversations transcribed and recorded in the volume I have offered, were conducted by the Defendant Goering, although at least one interesting one was conducted by Hitler.", "What the file holds"),
 ('vol2', 'The file', "Thereafter a conversation took place between Goering and the Fuehrer. Afterwards Goering again telephoned Seyss-Inquart. This conversation was held at 15:05.", 'The file notes that Göring and Hitler spoke before the demand that Schuschnigg resign'),
 ('vol2', 'Göring, in the file', "will march in tonight along the whole line, and Austria will cease to exist", 'The ultimatum to the Austrian president, 5:26 p.m.'),
 ('vol2', 'Göring, in the file', "I can hardly justify it as a matter of fact. I am not entitled to do so", 'Göring on waiting a few more minutes'),
 ('vol2', 'Göring, in the file', "well, he does not even need to send the telegram. All he needs to do is to say,", 'The request for German troops, dictated from Berlin'),
 ('vol2', 'Alderman (prosecution)', "The record of the conversation shows the excitement under which Hitler was operating when he spoke over the telephone.", "The prosecutor on Hitler's call"),
 ('vol2', 'Hitler, in the file', "Then please tell Mussolini I will never forget him for this.", "Hitler's call with Philipp of Hesse, 10:25 p.m. on 11 March 1938"),
 ('vol2', 'Hitler, in the file', "Never, never, never, whatever happens.", 'The same call'),
 ('vol2', 'Hitler, in the file', "I am no longer in fear of the terrible position which would have existed militarily in case we had gotten into a conflict.", 'The same call'),
 ('vol2', 'Göring, in the file', "The Fuehrer was deeply moved, when he talked to me last night.", 'Göring to Ribbentrop, 13 March 1938'),
 ('vol2', 'Alderman (prosecution)', "I don't think he had in mind that his own telephone calls might constitute documents.", 'The prosecutor on the Ribbentrop call'),
 ('judgment', 'The Tribunal', "In the Austrian Anschluss, he was indeed the central figure, the ringleader.", "The court's finding on Austria"),
 ('judgment', 'The Tribunal', "I even overruled objections by the Fuehrer and brought everything to its final development.", "The judgment's own wording of his statement, which differs from the transcript's"),
 ('judgment', 'The Tribunal', "Goering was far from disinterested or inactive, despite his protestations in the witness box.", 'The court on his claim not to have known'),
]
FIND = {'vol9': find9, 'vol2': find2, 'judgment': findj}
LABEL = {'vol9': 'Trial record, volume 9', 'vol2': 'Trial record, volume 2', 'judgment': 'Judgment on Göring'}
rows, missing = [], 0
for src, who, q, shows in QUOTES:
    hit = FIND[src](q)
    if not hit: missing += 1; print('NOT FOUND:', src, '|', q[:80]); continue
    page, day = hit
    rows.append([LABEL[src], page, day, who, q, shows, URLS[src][1]])
    print(f"ok  {LABEL[src][-8:]:>8} p.{page:<8} {day:<32} {who[:24]:24} {q[:60]}")
with open(os.path.join(DATA, 'transcript_quotes.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['source', 'page', 'day', 'speaker', 'quotation', 'what_it_shows', 'checked_at']); w.writerows(rows)
print(f"\n{len(rows)} of {len(QUOTES)} quotations found word for word; wrote transcript_quotes.csv")
sys.exit(1 if missing else 0)
