"""Niches, search phrases and the words that place a channel in a niche. Fixed before collection."""
import re
R = lambda s: re.compile(s, re.I)
# name: (stage 1 searches, words that must appear in 30% of a channel's titles)
NEW = {
 'Survival and mountain disasters': (['mountain climbing disaster', 'survival story documentary', 'caving accident explained'], R(r"surviv|mountain|everest|climb|\bcav(e|ing)|k2\b|hik(er|ing)|avalanche|stranded|lost (at|in)|rescue|diver|diving|disaster|trapped|expedition")),
 'Scams and fraud': (['scam exposed documentary', 'fraud documentary', 'ponzi scheme explained'], R(r"scam|fraud|ponzi|con (man|artist)|fake|stole|heist|swindl|million|billion|lied|exposed")),
 'Sleep history': (['boring history for sleep', 'history to fall asleep to', 'medieval life for sleep'], R(r"sleep|boring history|bedtime|fall asleep")),
 'Ancient Rome and Greece': (['roman empire documentary', 'ancient rome explained', 'ancient greece documentary'], R(r"rom(e|an)|greek|greece|sparta|athen|caesar|legion|gladiator|emperor|alexander|ancient|carthage|hannibal")),
 'Medieval and royal history': (['medieval history documentary', 'tudor history', 'royal family history documentary'], R(r"mediev|tudor|king|queen|royal|prince|henry|castle|knight|monarch|plague|elizabeth|crown|duke|viking")),
 'American history and the Old West': (['old west documentary', 'american civil war documentary', 'forgotten american history'], R(r"old west|wild west|civil war|cowboy|outlaw|gunfight|americ|frontier|sheriff|lincoln|president|pioneer|confedera|union army|native|apache|comanche|texas")),
 'American nostalgia': (['things that disappeared from the 1970s', 'forgotten 1980s childhood', 'growing up in the 1960s'], R(r"19[3-9]0s|\b[5-9]0s\b|nostalg|forgotten|disappeared|remember|vintage|childhood|grew up|growing up|boomer|vanished|old school")),
 'Food history': (['forgotten foods great depression', 'history of fast food', 'food history documentary'], R(r"food|recipe|eat|ate\b|meal|cook|restaurant|snack|candy|bread|cereal|soda|burger|depression|kitchen|dish")),
 'Retirement and Social Security': (['social security update 2027', 'retirement mistakes', 'medicare explained'], R(r"retire|social security|medicare|senior|401|pension|\bira\b|over (5|6|7)\d|age (6|7)\d|benefit")),
 'Personal finance': (['how to build wealth', 'credit score explained', 'money habits'], R(r"money|wealth|rich|poor|invest|credit|debt|income|saving|budget|financ|stock|broke|afford|\$")),
 'Modern military': (['us navy explained', 'military technology documentary', 'special forces mission documentary'], R(r"navy|army|military|submarine|carrier|missile|fighter|jet\b|f-\d\d|special forces|seal\b|seals|marine|drone|weapon|tank|bomber|warship|helicopter|sniper|delta")),
 'Trains and railways': (['train disaster documentary', 'railroad history', 'locomotive history'], R(r"train|rail|locomotive|steam engine|subway|amtrak|station|tunnel")),
 'Pioneer and farm life': (['old farming methods', 'how pioneers survived winter', 'forgotten homestead skills'], R(r"farm|pioneer|homestead|settler|cabin|winter|off.grid|barn|amish|frontier|harvest|old.time|ancestor|grandpa|cellar|firewood|stove|survival")),
 'Bible and Christianity': (['bible story explained', 'book of revelation explained', 'biblical archaeology'], R(r"bible|biblical|jesus|god\b|christ|genesis|revelation|moses|enoch|angel|prophe|gospel|apostle|israel|church|satan|heaven|demon|scripture")),
 'Stoicism and philosophy': (['stoicism', 'philosophy explained', 'marcus aurelius lessons'], R(r"stoic|philosoph|marcus aurelius|nietzsche|jung|seneca|schopenhauer|wisdom|socrates|plato|dostoevsky|epictetus")),
 'Unsolved mysteries and cults': (['unsolved mystery documentary', 'cult documentary', 'missing person mystery explained'], R(r"myster|unsolved|cult\b|cults|missing|vanish|disappear|unexplained|strange|creepy|disturbing|secret")),
 'Industrial and nuclear accidents': (['industrial accident explained', 'nuclear accident documentary', 'chemical plant explosion explained'], R(r"accident|disaster|explosion|nuclear|chernobyl|radiation|reactor|collapse|chemical|factory|plant|toxic|exploded|catastroph|failure")),
 'Medical cases and history': (['medical mystery case explained', 'rare disease explained', 'history of medicine documentary'], R(r"medic|disease|doctor|patient|surger|hospital|virus|syndrome|poison|body|brain|cancer|drug|died|symptom|condition|epidemic")),
 'Geopolitics': (['geopolitics explained', 'why country is collapsing', 'china economy explained'], R(r"china|russia|iran|europe|india|israel|ukrain|geopolit|war\b|economy|nato|trump|putin|country|collaps|global|africa|turkey|america|\bus\b|\bu\.s")),
 'Music history': (['band breakup documentary', 'story behind the song', 'one hit wonders what happened'], R(r"song|band|music|singer|album|rock\b|guitar|hit\b|hits\b|beatles|elvis|record|country star|tour|concert|motown|drummer|\btoured")),
 'Sports stories': (['nfl player downfall documentary', 'boxing history documentary', 'nba player what happened to'], R(r"nfl|nba|box(er|ing)|player|coach|team|football|basketball|baseball|mlb|champion|quarterback|fight|tyson|jordan|sport|season|game")),
 'Court and police cases': (['courtroom verdict reaction', 'police bodycam explained', 'supreme court case explained'], R(r"court|judge|verdict|police|cop\b|cops|bodycam|arrest|trial|sentenc|officer|lawyer|jury|suspect|guilty|killer|murder")),
 'Abandoned places and failed projects': (['abandoned mall documentary', 'abandoned town history', 'failed theme park documentary'], R(r"abandon|ghost town|mall|theme park|failed|forgotten|ruins|closed|empty|left behind|demolish|decay|lost\b|what happened")),
 'World War 2 (control)': (['ww2 documentary', 'world war 2 history', 'd-day story'], R(r"ww2|wwii|world war|german|hitler|nazi|panzer|d-day|normandy|pacific|1939|194\d|soviet|luftwaffe|japan")),
}
OLD = {   # searches were done in the last round; only the words are new
 'Psychology explainers': R(r"psycholog|people who|narcissis|brain|signs|habits|intelligen|personality|mind|introvert|child|emotion|behavio"),
 'Old Hollywood and celebrity': R(r"hollywood|actor|actress|star\b|stars|celebrit|movie|cast\b|film|tv\b|then (and|vs|&) now|died|sitcom"),
 'True crime': R(r"murder|kill|detective|interrogat|crime|case|police|victim|cold case|suspect|missing|court|sentenc|dna|disappear|confess"),
 'Space and science': R(r"space|nasa|planet|universe|black hole|star\b|moon|mars|telescope|webb|physics|voyager|quantum|galaxy|earth|cosmos|science|time\b|light"),
 'Business documentaries': R(r"business|compan|brand|bankrupt|failed|rise and fall|store|ceo|market|industry|collapse|empire|billion|profit|sell|retail|why .* (failed|died|flopped|works|thrives)"),
 'AI news and model tests': R(r"\bai\b|gpt|claude|gemini|openai|llm|agent|anthropic|copilot|grok|model"),
 'Aviation and air disasters': R(r"flight|plane|air(craft|line|port|liner)|pilot|crash|boeing|airbus|jet|cockpit|aviation|bomber|747|737"),
 'Ships and sea disasters': R(r"ship|submarine|titanic|sank|sink|sea\b|ocean|boat|ferry|vessel|naval|navy|adrift|wreck"),
 'Engineering and megaprojects': R(r"engineer|megaproject|bridge|dam\b|tunnel|built|build|skyscraper|construction|tower|canal|infrastructure|road|railway"),
 'Mafia and organised crime': R(r"mafia|mob\b|mobster|cartel|gang|boss|gambino|gotti|hitman|escobar|chapo|capo|hells angel|drug"),
 'Archaeology and lost civilisations': R(r"archaeolog|ancient|lost (city|civili)|pyramid|egypt|tomb|discover|civiliz|civilis|artifact|temple|maya|excavat|göbekli|bones"),
 'Animals and nature': R(r"animal|wildlife|nature|shark|lion|deep sea|creature|snake|bird|wolf|bear|ocean|jungle|forest|species|predator"),
 'Geography and maps': R(r"country|countries|map|geograph|nobody lives|island|city|cities|border|river|desert|why .* (live|empty)|population|state"),
 'Health and the body': R(r"health|body|doctor|vitamin|blood|heart|sleep|food|eat|brain|kidney|liver|sugar|exercise|symptom|muscle|over (5|6|7)\d"),
 'Cars and machines': R(r"car\b|cars|engine|truck|tractor|ford|chevy|motor|dodge|toyota|vehicle|machine|v8|pickup|diesel"),
 'Cold War and espionage testimony': R(r"spy|spies|kgb|cia|cold war|soviet|defect|espionage|agent|mi6|stasi|nuclear|secret"),
}
FICTION = R(r"billionaire|millionaire|mistress|full movie|my (husband|wife|son|daughter|sister|mother|father)\b|poor girl|poor (little )?boy|single (dad|mom|mother|father)|her (stepfather|stepmother|fianc)|ceo('s)? (wife|daughter|son)|maid\b|waitress|pregnant wife|unaware (she|he)|not knowing (you|she|he)|hoa karen|revenge story|love story|drama movie|nollywood|episode \d+ .*drama")
# Stage 2 searches are added in stage2.py once the finalists are known, before any stage 2 page is read.
