"""Searches and words for the two options. Fixed before any search was run."""
import re
MONTH, YEAR = 'CAISBggEEAEYAg==', 'EgYIBRABGAI='   # this month, 20+ minutes, newest first; this year, 20+ minutes, by relevance
STATES15 = ['Florida', 'Texas', 'California', 'Ohio', 'Georgia', 'Michigan', 'Tennessee', 'Arizona', 'Oklahoma', 'Missouri', 'Indiana', 'Kentucky', 'Alabama', 'Colorado', 'Washington']
STYLES = ['police bodycam {}', 'interrogation {} detectives', 'courtroom {} judge', 'sentencing {} murder trial', 'cold case solved {}', 'police chase {} dashcam', 'dui arrest {} bodycam', 'missing person case {} police', 'traffic stop {} bodycam', 'true crime case {}']
PLACES = ['Norway', 'Iceland', 'Greenland', 'Mongolia', 'Siberia', 'Japan', 'North Korea', 'Afghanistan', 'Iran', 'Cuba', 'Madagascar', 'Faroe Islands', 'Svalbard', 'Nepal', 'Bhutan', 'Tibet', 'Papua New Guinea', 'Namibia', 'Yemen', 'Kiribati',
          'Nunavut', 'Patagonia', 'Bolivia', 'Peru', 'Tasmania', 'New Zealand', 'Scotland', 'Ireland', 'Switzerland', 'Finland', 'Albania', 'Romania', 'Kazakhstan', 'Kyrgyzstan', 'Laos', 'Myanmar', 'Vietnam', 'Philippines', 'Indonesia', 'Ethiopia',
          'Morocco', 'Egypt', 'Turkey', 'Greece', 'Portugal', 'Chile', 'Colombia', 'Canada', 'Australia', 'South Africa']
SEARCHES = {'police': [(s.format(st), MONTH) for s in STYLES for st in STATES15] + [(s.format(st), YEAR) for s in STYLES for st in STATES15[:6]],
            'world': [(p.format(pl), MONTH) for p in ('living in {}', 'how people live in {}') for pl in PLACES] + [(f'life in {pl} documentary', YEAR) for pl in PLACES]}
WORDS = {'police': re.compile(r"court|judge|verdict|police|\bcops?\b|body ?cam|dash ?cam|arrest|trial|sentenc|officer|deput(y|ies)|sheriff|trooper|lawyer|jury|suspect|guilty|killer|murder|interrogat|detective|cold case|crime|convict|inmate|prison|confess|\b911\b", re.I),
         'world': re.compile(r"living in|how people (really |actually )?live|(real )?life in|\b4k\b|\b8k\b|unseen|impossible places|travel documentary", re.I)}
NAMES = {'police': 'Police and court cases', 'world': 'World places'}
