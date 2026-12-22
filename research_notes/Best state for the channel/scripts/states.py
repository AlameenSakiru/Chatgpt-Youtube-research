"""State names, searches and the words that decide which videos count. Fixed before collection."""
import re
STATES = ['Alabama','Alaska','Arizona','Arkansas','California','Colorado','Connecticut','Delaware','Florida','Georgia','Hawaii','Idaho','Illinois','Indiana','Iowa','Kansas','Kentucky','Louisiana','Maine','Maryland','Massachusetts','Michigan','Minnesota','Mississippi','Missouri','Montana','Nebraska','Nevada','New Hampshire','New Jersey','New Mexico','New York','North Carolina','North Dakota','Ohio','Oklahoma','Oregon','Pennsylvania','Rhode Island','South Carolina','South Dakota','Tennessee','Texas','Utah','Vermont','Virginia','Washington','West Virginia','Wisconsin','Wyoming']
MONTH, YEAR, WEEK = 'CAISBggEEAEYAg==', 'EgYIBRABGAI=', 'CAISBggDEAEYAg=='
SEARCHES = {s: [(f'{s} small towns', MONTH), (f'strange places in {s}', MONTH), (f'living in {s} towns', MONTH), (f'{s} towns documentary', YEAR)] for s in STATES}
PLACE = re.compile(r"towns?\b|cit(y|ies)\b|places?\b|count(y|ies)\b|villages?|abandon|ghost|forgotten|hidden|secret|locals|liv(e|es|ing)\b|life in|retire|moving|leaving|move to|restaurants?|diners?|steakhouses?|cafes?|buffets?|stores?|malls?|region|mountains?|lakes?|islands?|strange|weird|creep|haunt|mansions?|landmark|roadside|main street|history|vanish|disappear|dying|isolated|forbidden|underground|facts|untold|nobody", re.I)
OUT = re.compile(r"football|basketball|baseball|hockey|\bnfl\b|\bnba\b|\bncaa\b|volleyball|wrestling|highlights|\bvs\.?\b|\bgame\b|playoff|coach|election|governor|senat|congress|trump|democrat|republican|breaking|\bnews\b|live stream|livestream|bodycam|police|trooper|sheriff|trial|judge|murder|killer|serial|shooting|tornado (warning|watch)|forecast|weather|hunting|fishing|deer|bass\b|train|railfan|real estate agent|podcast|sermon|church service|webcam|lottery|highway patrol", re.I)
RX = {s: re.compile((r'(?<!west )' if s == 'Virginia' else r'(?<!ar)' if s == 'Kansas' else '') + r'\b' + s + r"(ns?|ans?|ers?|’s|'s)?\b" + (r'(?!,? ?d\.?c)' if s == 'Washington' else ''), re.I) for s in STATES}
RX['Texas'] = re.compile(r"\btexas\b|\btexans?\b", re.I)
def state(title):
    hit = [s for s in STATES if RX[s].search(title)]
    return hit[0] if len(hit) == 1 else None
counts = lambda t: bool(PLACE.search(t)) and not OUT.search(t)
