"""The title rule, frozen before it was tested on channels not seen before.

Found by reading 143 "asked" titles on 21 new World War 2 channels collected up to 21 December 2026, 11:00 UTC.
Prediction: on channels outside that set, titles with a KNOWN name and a BIG question reach 10,000 views more often than
all other "asked" titles."""
import re
ASKED = re.compile(r"\bthey asked\b|\bwas asked\b|\basked (him|her)\b|^asked\b", re.I)
KNOWN = re.compile(r"g[öo]ring|goering|speer|rommel|rundstedt|keitel|paulus|galland|manstein|guderian|d[öo]nitz|himmler|goebbels|\bhess\b|jodl|ribbentrop|kesselring|halder|"
                   r"hitler's (secretary|doctor|sister|pilot|valet|nurse|photographer|interpreter|boyhood|nephew|driver|chauffeur)|eva braun|patton|eisenhower|zhukov|yamamoto|churchill|stalin\b", re.I)
BIG = re.compile(r"why (germany|hitler|japan|the germans|nazi germany).{0,25}(lost|lose|failed|could not win|couldn.t win|collapsed)|lost (the war|to america|d-day|the east|russia|stalingrad|north africa|europe)|"
                 r"when germany lost|what (hitler|he) (was|said|demanded|feared|really)|hitler was like|what beat|d-day|stalingrad|moscow|berlin|normandy|america", re.I)
