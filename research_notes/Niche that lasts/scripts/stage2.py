"""Stage 2 searches for the finalists, written after stage 1 and before any stage 2 page was read."""
SEARCHES = {
 'AI news and model tests': {
  'week': ['artificial intelligence news today', 'new ai model released', 'best ai tools this week', 'openai vs google', 'ai robots news', 'claude ai tutorial', 'ai video generator review', 'local llm test', 'future of ai documentary', 'ai jobs replaced explained'],
  'year': ['artificial intelligence documentary', 'ai news explained', 'chatgpt tips', 'best ai tools', 'dangers of ai']},
 'Space and science': {
  'week': ['space documentary to fall asleep', 'physics for sleep', 'universe explained', 'mars documentary', 'neutron star explained', 'moons of jupiter', 'end of the universe', 'quantum physics explained', 'milky way galaxy documentary', 'einstein relativity explained'],
  'year': ['space documentary', 'physics to fall asleep to', 'universe mysteries explained', 'solar system documentary', 'black holes explained']},
 'Animals and nature': {
  'week': ['dinosaur documentary', 'prehistoric animals explained', 'ocean animals documentary', 'extinct animals', 'africa wildlife film', 'snakes documentary', 'evolution of animals explained', 'apex predators', 'insects documentary', 'giant prehistoric sea monsters'],
  'year': ['dinosaur documentary', 'prehistoric predators', 'deep sea documentary', 'extinct animals documentary', 'nature documentary narration']},
 'Medieval and royal history': {
  'week': ['medieval castle life', 'henry viii wives', 'english monarchs explained', 'queen victoria documentary', 'black death history', 'medieval knights explained', 'french revolution marie antoinette', 'russian royal family romanov', 'viking history documentary', 'daily life in medieval times'],
  'year': ['medieval life documentary', 'tudor documentary', 'royal scandal history', 'kings and queens of england', 'viking documentary']},
 'Archaeology and lost civilisations': {
  'week': ['ancient egypt documentary', 'gobekli tepe', 'pyramids mystery explained', 'maya civilization documentary', 'ancient civilizations explained', 'bible archaeology discovery', 'mesopotamia sumerians', 'ancient technology mystery', 'pompeii documentary', 'human origins documentary'],
  'year': ['lost civilization documentary', 'ancient egypt documentary', 'archaeological discoveries', 'ancient mysteries documentary', 'sumerians documentary']},
 'True crime': {
  'week': ['true crime story explained', 'solved murder case', 'interrogation analysis', 'serial killer documentary', 'missing person found', 'forensic files case', 'small town murder', 'killer confession', 'true crime to fall asleep', 'unsolved murder'],
  'year': ['true crime documentary', 'solved cold case', 'interrogation documentary', 'murder mystery documentary', 'disappearance documentary']},
 'World War 2 (control)': {
  'week': ['ww2 tank battle', 'ww2 soldiers stories', 'nazi germany documentary', 'battle of the bulge', 'ww2 pilots', 'japan ww2 history', 'eastern front documentary', 'ww2 secrets', 'holocaust history documentary', 'ww2 navy battle'],
  'year': ['ww2 documentary', 'german soldiers ww2', 'pacific war documentary', 'nazi generals documentary', 'ww2 stories']},
}
# Top-up, written after the first stage 2 pass left most niches short of 15 channels on the follow-up test. Space and science had
# already failed test 1 on 28 channels, so it gets none. Every other finalist and the control get the same number: ten and three.
TOPUP2 = {
 'AI news and model tests': (['how ai works explained', 'agi explained', 'ai robots explained', 'ai agents explained', 'new ai model test', 'ai video generator', 'ai takeover documentary', 'openai story', 'nvidia ai explained', 'ai bubble explained'], ['deepmind breakthrough', 'humanoid robots news', 'open source ai model']),
 'Animals and nature': (['ice age animals', 'megalodon documentary', 'ocean creatures explained', 'evolution documentary', 'animals facts explained', 'extinct giant animals', 'wolves documentary', 'jurassic period explained', 'strangest animals on earth', 'animal documentary for sleep'], ['ice age animals', 'birds of prey documentary', 'permian extinction']),
 'Medieval and royal history': (['anne boleyn', 'medieval punishments', 'victorian era life', 'medieval history for sleep', 'queen elizabeth i documentary', 'worst kings in history', 'medieval knights', 'royal family history explained', 'habsburg family', 'plague documentary'], ['anne boleyn', 'victorian era life', 'crusades history']),
 'Archaeology and lost civilisations': (['gobekli tepe explained', 'pyramids documentary', 'maya civilization', 'ancient rome engineering', 'human origins', 'bronze age collapse', 'ancient technology explained', 'sunken cities', 'neanderthals documentary', 'ancient history for sleep'], ['neanderthals', 'bronze age collapse', 'inca empire history']),
 'True crime': (['serial killer documentary', 'police interrogation analysis', 'missing persons case solved', 'dna solves murder', 'crime stories to sleep', 'murder case explained', 'killer caught on camera', 'unsolved murders', 'family murder case', 'crime documentary full'], ['dna solves cold case', 'murder trial explained', 'kidnapping survivor story']),
 'World War 2 (control)': (['ww2 tanks explained', 'eastern front', 'd day documentary', 'hitler documentary', 'japan ww2', 'ww2 aircraft story', 'ww2 prisoners of war', 'nuremberg trials', 'battle of stalingrad', 'ww2 history for sleep'], ['ww2 submarines', 'd day story', 'ww2 generals']),
}
for n, (year, week) in TOPUP2.items(): SEARCHES[n]['year'] = SEARCHES[n]['year'] + year; SEARCHES[n]['week'] = SEARCHES[n]['week'] + week
