"""Candidates, searches and words for the fresh test. Written after the discovery round and before any of these pages was read.
All searches are limited to videos of 20 minutes or more. 'week' = uploaded this week, newest first. 'year' = this year, by relevance."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'Niche that lasts', 'scripts'))
from niches import NEW, OLD
R = lambda s: re.compile(s, re.I)
WEEK, YEAR = 'CAISBggDEAEYAg==', 'EgYIBRABGAI='
SEARCHES = {
 'Everyday life in the past': {
  'week': ['what life was really like in', 'daily life in the 1800s', 'how people survived winter in the past', 'life of a victorian servant', 'what people ate in the past', 'life in colonial america', 'a day in the life history', 'how the poor lived victorian london', 'life in the 1920s', 'how families lived 100 years ago', 'gilded age life', 'life in ancient egypt daily', 'pioneer life history', 'how people slept in the past'],
  'year': ['what life was really like in the past', 'daily life history documentary', 'victorian life documentary', 'how people lived in the 1800s', 'life in medieval times documentary', 'gilded age documentary']},
 'Places and hidden towns': {
  'week': ['most isolated towns', 'real life in the smallest countries', 'why nobody lives in', 'strangest towns in america', 'hidden places documentary', 'life in the most remote village', 'forgotten towns usa', 'places you are not allowed to visit', 'life in alaska documentary', 'poorest towns in america', 'island documentary life', 'why this city is empty', 'appalachia documentary', 'desert towns history'],
  'year': ['isolated towns documentary', 'life in remote places documentary', 'weirdest towns in america', 'forbidden places documentary', 'small countries documentary', 'hidden places in america']},
 'Medieval and royal history': {
  'week': ['what happened to the queen after', 'medieval kings documentary', 'tudor england story', 'royal scandals documentary', 'henry viii documentary', 'medieval england life', 'russian tsars history', 'french monarchy history', 'knights templar history', 'princess tragic story history', 'house of windsor history', 'mary queen of scots', 'habsburg history', 'medieval warfare documentary'],
  'year': ['royal history full documentary', 'medieval england documentary', 'henry viii wives documentary', 'romanov documentary', 'queen victoria children', 'medieval castle documentary']},
 'Archaeology and lost civilisations': {
  'week': ['archaeologists discovered', 'ancient civilization documentary', 'gobekli tepe discovery', 'ancient egypt secrets', 'lost city found', 'ancient ruins explained', 'maya aztec inca documentary', 'biblical archaeology', 'megalithic structures', 'roman ruins discovery', 'ancient human species', 'stone age documentary', 'ancient mesopotamia', 'underwater ruins'],
  'year': ['ancient civilizations full documentary', 'archaeology documentary', 'gobekli tepe documentary', 'stone age humans documentary', 'lost cities documentary', 'ancient egypt full documentary']},
 'Survival and disasters': {
  'week': ['survival story documentary', 'shipwreck survivors story', 'mountain disaster documentary', 'cave diving disaster', 'plane crash survivors', 'lost at sea', 'avalanche story', 'everest tragedy', 'stranded in the wilderness', 'ferry disaster', 'polar expedition disaster', 'mine disaster rescue', 'titanic documentary', 'castaway true story'],
  'year': ['survival documentary true story', 'shipwreck documentary', 'everest disaster documentary', 'cave disaster documentary', 'arctic expedition documentary', 'lost at sea documentary']},
 'Court and police cases': {
  'week': ['police interrogation', 'bodycam arrest', 'murder trial verdict', 'detective solves case', 'killer confession interrogation', 'judge sentencing', 'cold case dna', 'welfare check bodycam', 'suspect lies to police', 'courtroom drama real', 'traffic stop bodycam', 'missing woman case', 'husband murdered wife case', 'teen killer interrogation'],
  'year': ['interrogation full documentary', 'bodycam documentary', 'court case documentary', 'cold case solved documentary', 'police case explained', 'murder trial documentary']},
 'Unsolved mysteries and cults': {
  'week': ['unsolved mysteries', 'cult documentary', 'disappearance mystery', 'strange disappearances', 'unexplained events', 'mystery finally solved', 'last seen on camera', 'creepy mysteries', 'internet mystery', 'conspiracy documentary', 'missing hikers', 'secret society history', 'unidentified person case', 'bizarre deaths'],
  'year': ['unsolved mysteries documentary', 'cult leader documentary', 'mysterious disappearances documentary', 'internet mysteries explained', 'unexplained mysteries documentary', 'strangest mysteries']},
 'Trains and railways': {
  'week': ['railroad history documentary', 'steam locomotive', 'train wreck history', 'abandoned railroad', 'union pacific history', 'how railroads were built', 'passenger trains history', 'amtrak documentary', 'train disaster', 'diesel locomotive history', 'subway history', 'pennsylvania railroad', 'railway tunnel history', 'forgotten railroads'],
  'year': ['railroad documentary', 'steam locomotive documentary', 'train disasters documentary', 'history of railroads in america', 'abandoned railroads documentary', 'great trains history']},
}
WORDS = {
 'Everyday life in the past': R(r"life (was|in|of|like|inside|as|on)\b|lived|lives of|daily|everyday|how (people|families|servants|peasants|women|men|they|did)|surviv|servant|peasant|victorian|tenement|slept|gilded|1[5-8]\d\ds?|19[0-3]0s?|medieval|colonial|pioneer|ate\b"),
 'Places and hidden towns': R(r"town|cit(y|ies)\b|island|countr(y|ies)|village|place|region|county|remote|isolated|nobody (lives|visits)|(live|living|life) (in|on)|alaska|texas|california|florida|appalachia|africa|america\b|states?\b|desert|border|abandon"),
 'Survival and disasters': R(NEW['Survival and mountain disasters'][1].pattern + '|' + OLD['Ships and sea disasters'].pattern),
 'Medieval and royal history': NEW['Medieval and royal history'][1], 'Archaeology and lost civilisations': OLD['Archaeology and lost civilisations'],
 'Court and police cases': NEW['Court and police cases'][1], 'Unsolved mysteries and cults': NEW['Unsolved mysteries and cults'][1], 'Trains and railways': NEW['Trains and railways'][1],
}
# Top-up, written after goal 1 was read for all eight and before any other goal was read for any of them. The five candidates at 6% or
# less on goal 1 stop there. The three at 15% or more get the same number of extra searches: 22 and 14.
TOPUP3 = {
 'Places and hidden towns': (['ghost towns in texas', 'worst towns in ohio', 'small towns in tennessee', 'living in norway how people live', 'living in alaska', 'forbidden places in california', 'strangest places in florida', 'life in siberia', 'real life in japan countryside', 'hidden towns in kentucky', 'why nobody lives in nevada', 'towns to avoid in georgia', 'cheapest towns to retire', 'islands where people still live', 'what is life like in greenland', 'west virginia hidden places', 'new mexico strange towns', 'life in mongolia', 'dying cities in america', 'most dangerous cities in america', 'new zealand remote places', 'scotland remote islands life'],
                             ['ghost towns documentary', 'living in alaska documentary', 'how people live in', 'worst towns in america', 'dying towns in america', 'most remote island in the world', 'life in siberia documentary', 'abandoned towns in america', 'strange towns', 'appalachia hidden towns', 'why nobody lives in this part of america', 'forbidden islands', 'real life in north korea', 'greenland life documentary']),
 'Court and police cases': (['police body camera full', 'interrogation of killer wife', 'cops find body', 'dui arrest bodycam', 'drug bust traffic stop', 'courtroom judge loses it', 'sentencing hearing murderer', 'murder solved after 30 years', '911 call murder', 'fake kidnapping police', 'karen arrested bodycam', 'entitled arrested police', 'husband lies to police', 'police chase arrest', 'swat standoff bodycam', 'house of horrors police', 'teacher arrested', 'corrupt cop arrested', 'mother killed child case', 'neighbor dispute shooting', 'fraud suspect interrogation', 'inmate prison case'],
                             ['police interrogation psychology', 'killer has no idea police know', 'bodycam full arrest', 'judge sentencing killer', 'murder case solved dna', 'wife killed husband interrogation', 'teen killer interrogation', 'police chase bodycam', 'court verdict reaction murderer', 'cop arrested bodycam', 'dumbest criminals', 'entitled people arrested', 'cold case arrest', 'true crime interrogation']),
 'Unsolved mysteries and cults': (['vanished without a trace', 'missing person found', 'national park disappearances', 'disappeared hiker found', 'mystery of the missing family', 'strange deaths unexplained', 'cult leader exposed', 'secret cult story', 'unsolved murder mystery', 'jane doe identified', 'mysterious disappearance of', 'true scary mysteries', 'bizarre cases', 'the mystery of', 'unexplained phenomena', 'dark internet mysteries', 'missing 411', 'mystery deaths case', 'ghost ship mystery', 'lost people never found', 'strange but true stories', 'creepiest disappearances'],
                             ['vanished without a trace documentary', 'missing people cases', 'national park mysteries', 'cults explained', 'unsolved murders documentary', 'jane doe documentary', 'bizarre disappearances', 'disturbing mysteries', 'dark mysteries', 'missing hiker case', 'mysterious deaths', 'solved mysteries', 'weird history mysteries', 'cold case mystery']),
}
if os.environ.get('FRESH_PART') == 'topup': SEARCHES = {n: {'week': w, 'year': y} for n, (w, y) in TOPUP3.items()}
elif os.environ.get('FRESH_PART') != 'first':
    for n, (w, y) in TOPUP3.items(): SEARCHES[n] = {'week': SEARCHES[n]['week'] + w, 'year': SEARCHES[n]['year'] + y}
