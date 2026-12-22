#!/usr/bin/env python3
"""How many channels each goal has to work with. Prints counts only, no results, so that a top-up can be decided blind."""
import sys; sys.dont_write_bytecode = True
from analyze_fresh import NEW, OLD, FOL, SEARCHES, mk
for n in SEARCHES: print(f"{n:36} new {len(NEW[n]):>3} | older, matchable {sum(mk.get(v['id']) == 'yes' for v in OLD[n]):>3} | follow-up, matchable {sum(mk.get(v['id']) == 'yes' for v in FOL[n]):>3} | older with 1,000+ subscribers {sum(v['subs'] >= 1000 for v in OLD[n]):>3}")
