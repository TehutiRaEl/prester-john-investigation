#!/usr/bin/env python3
"""Skip-navigation repair for #035-#037 (browser task ran 2026-11-27
04:25-04:35 PST, measured).

pdftotext interleaves YouTube's floating "Skip navigation" link into panel
lines, merging two segments. Split direction follows the #012 1:45:32
precedent: text after 'Skip' goes to the following bare timestamp; text
after that timestamp belongs to it too. Also fixes the stale
caption_source window (builder hardcodes 00:31-00:54 PST) to the measured
run window, and restores the quotes around "Encrypted Hebrew" in #35's
title.

Order: repair runs BEFORE the append (build -> repair -> append, the
#14/#15 resolved order), so the append script asserts post-repair counts.

#035: 1 line, 1 split -> 772 -> 773. First chapterless video (0 chapters);
      the builder was patched to fall back to the first timestamped segment.
#036: 3 lines, 3 splits -> 584 -> 587
#037: 3 lines, 2 splits + 1 prepend-merge into existing 39:28 line -> 420 -> 422
      (56:52/57:01 is tail-corroborated)
Run ONCE. Asserts exact source lines; fails loudly on mismatch.
"""
import re

BASE = "/home/hatch/workspace/prester-john/transcripts"
WINDOW_OLD = "2026-11-27 00:31-00:54 PST"
WINDOW_NEW = "2026-11-27 04:25-04:35 PST"

def seg_count(text):
    return len(re.findall(r'(?m)^\d{1,2}:\d{2}(?::\d{2})?\s', text))

def check_nondecreasing(text, label):
    ts = []
    for m in re.finditer(r'(?m)^(\d{1,2}:\d{2}(?::\d{2})?)\s', text):
        p = [int(x) for x in m.group(1).split(':')]
        ts.append(p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1])
    bad = [(a, b) for a, b in zip(ts, ts[1:]) if b < a]
    assert not bad, f"{label}: decreasing timestamps {bad[:5]}"
    return len(ts)

def fix_file(fname, expected_before, expected_after, replacements, header_edits):
    path = f"{BASE}/{fname}"
    text = open(path).read()
    assert "transcript_status: PARTIAL" in text, f"{fname}: not PARTIAL, refusing"
    n0 = seg_count(text)
    assert n0 == expected_before, f"{fname}: expected {expected_before} segs before repair, got {n0}"
    for old, new in replacements:
        assert text.count(old) == 1, f"{fname}: replacement source not unique/found: {old[:60]!r}"
        text = text.replace(old, new, 1)
    for old, new in header_edits:
        assert text.count(old) == 1, f"{fname}: header edit source not unique/found: {old[:60]!r}"
        text = text.replace(old, new, 1)
    text = re.sub(r'(?m)^(segments: )\d+( \(verified by count from the saved panel PDF; panel text only, )',
                  rf'\g<1>{expected_after}\g<2>', text, count=1)
    n1 = check_nondecreasing(text, fname)
    assert n1 == expected_after, f"{fname}: expected {expected_after} segs after repair, got {n1}"
    body = text.split("## Chapter")[1] if "## Chapter" in text else text.split("NOTES:")[1]
    assert "Skip" not in body, f"{fname}: 'Skip' remains in body"
    open(path, "w").write(text)
    print(f"{fname}: {expected_before} -> {expected_after} segs OK")

# ---- #035 ----
fix_file("035_2K3rrDCUqms.txt", 772, 773, [
 ("1:04:28 shaper your ha Y or your Y now you're ready for your rest that's how I know Skip the creator's name and frequency is this breath every breath I take is the creator's name every breath you take is navigation 1:04:35",
  "1:04:28 shaper your ha Y or your Y now you're ready for your rest that's how I know\n1:04:35 the creator's name and frequency is this breath every breath I take is the creator's name every breath you take is"),
], [(WINDOW_OLD, WINDOW_NEW),
    ('title: kingdrop 2018 | Prester John #34 | Rajadhiraja Chola II, Hebreo-Georgian Indian Encrypted Hebrew',
     'title: kingdrop 2018 | Prester John #34 | Rajadhiraja Chola II, Hebreo-Georgian Indian "Encrypted Hebrew"')])

# ---- #036 ----
fix_file("036_OQZv08jUIwc.txt", 584, 587, [
 ("23:37 designers innovators inventors yeah I'm saying all the creative people in Texas and he's sharing it with you as they discuss you know I'm saying just a real Skip spill and the growth within themselves you know I'm saying they share that with you live to hold a whole group session a navigation 23:46 whole group either session with his",
  "23:37 designers innovators inventors yeah I'm saying all the creative people in Texas and he's sharing it with you as they discuss you know I'm saying just a real\n23:46 spill and the growth within themselves you know I'm saying they share that with you live to hold a whole group session a whole group either session with his"),
 ("31:09 survival job you want to learn more about your tents how to sharpen knives you know I'm saying how to put up hammocks and stuff you know how to keep fire by him Skip I'm reading out of a Dave kind of berries bushcraft you know I mean so I do that every Sunday yeah I mean Sunday navigation 31:18",
  "31:09 survival job you want to learn more about your tents how to sharpen knives you know I'm saying how to put up hammocks and stuff you know how to keep fire by him\n31:18 I'm reading out of a Dave kind of berries bushcraft you know I mean so I do that every Sunday yeah I mean Sunday"),
 ("35:04 man saliva drop here we dropped a little Skip on this when I ready this letter policy navigation 35:09",
  "35:04 man saliva drop here we dropped a little\n35:09 on this when I ready this letter policy"),
], [(WINDOW_OLD, WINDOW_NEW)])

# ---- #037 ----
fix_file("037_rtquNy5mnZA.txt", 420, 422, [
 ("7:06 get to letter number four which is the door letting number four is the doorman we walk through that door that portal we Skip like where they do who's meeting us on the other side big momma momma with our 7:13navigation",
  "7:06 get to letter number four which is the door letting number four is the doorman we walk through that door that portal we\n7:13 like where they do who's meeting us on the other side big momma momma with our"),
 ("39:19 leaving this place we've heard so many great things please Moctezuma take us on a tour we need to see everything there's so much Skip weave navigation",
  "39:19 leaving this place we've heard so many great things please Moctezuma take us on a tour we need to see everything there's so much"),
 ("39:28 with so much we heard you guys are so amazing now I'm gonna kill all y'all now I'm",
  "39:28 weave with so much we heard you guys are so amazing now I'm gonna kill all y'all now I'm"),
 ("56:52 the fact if you go down that road the road is gonna run out let's call me no roll you're gonna drop off the clip now what we do very well as we line up Skip hijacks and we boot the ass on the metaphysical magical cliff bone and Mount Shasta you know every night in the ether you navigation 57:01 know I mean we mean we do it",
  "56:52 the fact if you go down that road the road is gonna run out let's call me no roll you're gonna drop off the clip now what we do very well as we line up\n57:01 hijacks and we boot the ass on the metaphysical magical cliff bone and Mount Shasta you know every night in the ether you know I mean we mean we do it"),
], [(WINDOW_OLD, WINDOW_NEW)])

print("REPAIR OK")
