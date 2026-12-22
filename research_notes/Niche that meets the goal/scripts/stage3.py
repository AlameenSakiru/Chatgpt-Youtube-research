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
