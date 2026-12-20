"""Run with Python 3 against the pinned channels.json described in Archive.md."""
import csv
import json
import re
import sys
from statistics import median

with open(sys.argv[1], encoding="utf8") as source:
    channels = json.load(source)

def subscribers(channel):
    match = re.fullmatch(r'([\d.]+)([KM]?) subscribers', channel.get('subscriberDisplay') or '')
    if match:
        return round(float(match[1]) * {'K':1000, 'M':1000000, '':1}[match[2]])
    return 0

pats={'Japan and household money':r'(?=.*\b(?:japan|japanese)\b)(?=.*\b(?:money|sav\w*|wealth\w*|rich\w*|spend\w*|frugal\w*|budget\w*|cost\w*|financial\w*)\b)','AI and business tasks':r'(?=.*\b(?:ai|chatgpt|claude|n8n|gemini)\b)(?=.*\b(?:business|invoic\w*|pricing|scheduling|quotes?|bookkeeping|crm|quickbooks|spreadsheet\w*)\b)'}
small = [c for c in channels if 0 < subscribers(c) < 25000]
print(len(channels), len(small))
with open("Archive.csv", "w", newline="", encoding="utf8") as output:
    rows = csv.writer(output, lineterminator="\n")
    rows.writerow(["Screen","Channel","Displayed subs (parsed)","Video","Views","Seconds","Raw date","Link"])
    for topic, pattern in pats.items():
        for channel in small:
            videos = {v["id"]:v for v in channel["videos"]
                      if int(v.get("duration") or 0)>180 and re.search(pattern,v["title"],re.I)}
            views = []
            for v in videos.values():
                rows.writerow([topic, channel["name"], subscribers(channel), v["title"],
                               v["viewCount"], v["duration"], v["uploadDate"], "https://www.youtube.com/watch?v=" + v["id"]])
                views.append(int(v["viewCount"]))
            if views:
                print(channel["name"],len(views),median(views),sorted(views,reverse=True)[:3])
