#!/usr/bin/env python3
"""Skip-navigation repair for #032-#034 (browser task ran 2026-11-27
04:04-04:19 PST, measured).

pdftotext interleaves YouTube's floating "Skip navigation" link into panel
lines, merging two segments. Split direction follows the #012 1:45:32
precedent: text after 'Skip' goes to the following bare timestamp; text
after that timestamp belongs to it too. Also fixes the stale
caption_source window (builder hardcodes 00:31-00:54 PST) to the measured
run window, and restores the quotes around "Vibranium" in #33's title.

Order: repair runs BEFORE the append (build -> repair -> append, the
#14/#15 resolved order), so the append script asserts post-repair counts.

#032: 4 lines, 2 splits + 2 prepend-merges into existing lines -> 638 -> 640
#033: 3 lines, 3 splits (1:22:44 tail-corroborated) -> 614 -> 617
#034: 2 lines, 2 splits -> 720 -> 722
Run ONCE. Asserts exact source lines; fails loudly on mismatch.
"""
import re, sys

BASE = "/home/hatch/workspace/prester-john/transcripts"
WINDOW_OLD = "2026-11-27 00:31-00:54 PST"
WINDOW_NEW = "2026-11-27 04:04-04:19 PST"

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
    # update the segments: header line to the repaired count
    text = re.sub(r'(?m)^(segments: )\d+( \(verified by count from the saved panel PDF; panel text only, )',
                  rf'\g<1>{expected_after}\g<2>', text, count=1)
    n1 = check_nondecreasing(text, fname)
    assert n1 == expected_after, f"{fname}: expected {expected_after} segs after repair, got {n1}"
    assert "Skip" not in text.split("## Chapter")[1] if "## Chapter" in text else True, f"{fname}: 'Skip' remains in body"
    open(path, "w").write(text)
    print(f"{fname}: {expected_before} -> {expected_after} segs OK")

# ---- #032 ----
fix_file("032_eg1RlT-xJMU.txt", 638, 640, [
 ("34:04 proper setting for the two first sticks so that we can keep in mind what we're trying to do and importance of it Skip okay so princess will you please start the reading everybody in chapter 6 navigation 34:11",
  "34:04 proper setting for the two first sticks so that we can keep in mind what we're trying to do and importance of it\n34:11 okay so princess will you please start the reading everybody in chapter 6"),
 ("47:59 years ago and since then we have bathed in the fountain six times in other words Presta John was letting readers know that by the Skip miracle of the fountain of navigation",
  "47:59 years ago and since then we have bathed in the fountain six times in other words Presta John was letting readers know that by the"),
 ("48:07 youth he was five hundred and sixty-two",
  "48:07 miracle of the fountain of youth he was five hundred and sixty-two"),
 ("52:34 around Carnivale you're reading these documents like this hard-to-find document right here called press to John and the gypsies Skip David J Namath and navigation",
  "52:34 around Carnivale you're reading these documents like this hard-to-find document right here called press to John and the gypsies"),
 ("52:43 Central Michigan University doing drop on what the problem of gypsy prehistoric",
  "52:43 David J Namath and Central Michigan University doing drop on what the problem of gypsy prehistoric"),
 ("1:23:15 next to East se wha-at see wha who's SC wha let's see his breath was Skip warm his massive chest expanded as he breathed like that of the bellows before the fire long before the written histories navigation 1:23:22 of human written records of",
  "1:23:15 next to East se wha-at see wha who's SC wha let's see his breath was\n1:23:22 warm his massive chest expanded as he breathed like that of the bellows before the fire long before the written histories of human written records of"),
], [(WINDOW_OLD, WINDOW_NEW)])

# ---- #033 ----
fix_file("033_NtLRJLyXPNA.txt", 614, 617, [
 ("3:04 blue and had white stripes and it was bigger than the ostrich egg he asked the shopkeeper if it's real of Skip course it's a dragon egg don't you know that dragons live in either Antarctica 3:12navigation",
  "3:04 blue and had white stripes and it was bigger than the ostrich egg he asked the shopkeeper if it's real of\n3:12 course it's a dragon egg don't you know that dragons live in either Antarctica"),
 ("1:00:15 okay a third was the mystery rock or 1:00:21 Skip medicine Rock waka waka medicine Rock of the Mandan and Hidatsa near Yellowstone navigation",
  "1:00:15 okay a third was the mystery rock or\n1:00:21 medicine Rock waka waka medicine Rock of the Mandan and Hidatsa near Yellowstone"),
 ("1:22:44 you think 7/8 D is 70 AD it's really 1070 or 1170 they call it the Dark Ages Skip medieval right medieval that triggers something in you psychologically to turn it off that's a trick or turn it off navigation 1:22:53",
  "1:22:44 you think 7/8 D is 70 AD it's really 1070 or 1170 they call it the Dark Ages\n1:22:53 medieval right medieval that triggers something in you psychologically to turn it off that's a trick or turn it off"),
], [(WINDOW_OLD, WINDOW_NEW),
    ('title: kingdrop 2017 | Antarctica Indian Paradise, WaKaDa Black Panther Vibranium | Prester John #32',
     'title: kingdrop 2017 | Antarctica Indian Paradise, WaKaDa Black Panther "Vibranium" | Prester John #32')])

# ---- #034 ----
fix_file("034_EB9fpH2fpjg.txt", 720, 722, [
 ("58:43 that's where they're hiding priest came Prestidge on it see treatment of another world containing infinite kingdoms in Skip which those things which he recounted earlier actually happened this is a question that must be asked of the navigation 58:53",
  "58:43 that's where they're hiding priest came Prestidge on it see treatment of another world containing infinite kingdoms in\n58:53 which those things which he recounted earlier actually happened this is a question that must be asked of the"),
 ("1:28:42 treacherous Knights beware of the treacherous Templars because although they claim to be Knights and uphold a code they do not Skip oppose no code they are even these Moors will turn on you however the image of the dragon is no navigation 1:28:50",
  "1:28:42 treacherous Knights beware of the treacherous Templars because although they claim to be Knights and uphold a code they do not\n1:28:50 oppose no code they are even these Moors will turn on you however the image of the dragon is no"),
], [(WINDOW_OLD, WINDOW_NEW)])

print("REPAIR OK")
