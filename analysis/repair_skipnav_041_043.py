#!/usr/bin/env python3
"""Skip-navigation repair for #041-#043 (browser task ran 2026-11-27
12:17-12:36 PST, measured).

pdftotext interleaves YouTube's floating "Skip navigation" link into panel
lines, merging two segments. Split direction follows the #012 1:45:32
precedent: text after 'Skip' goes to the following bare timestamp. Also fixes
the stale caption_source window (builder hardcodes 00:31-00:54 PST) to the
measured run window.

Order: repair runs BEFORE the append (build -> repair -> append, the
#14/#15 resolved order), so the append script asserts post-repair counts.

#041: 2 lines, 2 splits -> 687 -> 689.
      9:20/9:29: the 9:29 segment has NO text in the print (raw shows the
      bare "9:29navigation" line then "Skip" alone, then 9:38) — marked
      '[segment text not captured in panel print]' (same class as #006-#010).
      A is 46 words over 9s (~307 wpm); whole-line 46 words over 18s
      (~153 wpm) is plausible — the split rests on the bare-timestamp
      precedent only, recorded as a judgment call.
      29:25/29:34: RATE-NEUTRAL (whole ~128 wpm; A ~107, B ~154 wpm) —
      precedent only, judgment call.
#042: 2 lines, 2 splits -> 739 -> 741.
      1:20:40/1:20:49 and 1:28:52/1:28:56 are both RATE-NEUTRAL (wholes
      ~120 and ~70 wpm; A ~180/~105, B ~52/~52 wpm) — precedent only,
      judgment calls. Genuine words left alone: 41:34 'navigation'
      ('two months navigation along the northern shore', same class as
      #026 2:56); 1:10:52 lowercase 'skip' ('so they can skip over
      that', same class as #024's genuine 'let me skip down').
#043: 1 line, TOKEN-ONLY strip -> 873 -> 873 (no split). 1:20:54 has no
      second timestamp on the line: the raw shows the segment text wrapping
      ('...1993 the federal' / 'Skip Park Service now we're' /
      'navigation') and the next segment is 1:21:03 — 'Skip' and
      'navigation' are interleaved UI tokens only. Text reads '...1993
      the federal Park Service now we're'.
Run ONCE. Asserts exact source lines; fails loudly on mismatch.
"""
import re

BASE = "/home/hatch/workspace/prester-john/transcripts"
WINDOW_OLD = "2026-11-27 00:31-00:54 PST"
WINDOW_NEW = "2026-11-27 12:17-12:36 PST"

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

# ---- #041 ----
fix_file("041_2NdNs_5fZwU.txt", 687, 689, [
 ("9:20 get it I get it's all I gotta say that give me some start here in the Chronicles in Malabar just fall back enjoy the flutes get signing it's drop nation tuna it's a big part of your journey it's being able to tune up don't 9:29navigation Skip",
  "9:20 get it I get it's all I gotta say that give me some start here in the Chronicles in Malabar just fall back enjoy the flutes get signing it's drop nation tuna it's a big part of your journey it's being able to tune up don't\n9:29 [segment text not captured in panel print]"),
 ("29:25 you would I forget I mean doesn't that kind of giveaway at a telltale like any Skip blame Toshi been with the top ten in Africa don't associate you with the cotton in Africa man navigation 29:34",
  "29:25 you would I forget I mean doesn't that kind of giveaway at a telltale like any\n29:34 blame Toshi been with the top ten in Africa don't associate you with the cotton in Africa man"),
], [(WINDOW_OLD, WINDOW_NEW)])

# ---- #042 ----
fix_file("042_Xt5CYelKLr8.txt", 739, 741, [
 ("1:20:40 know we got our israelite family over there fighting the same hijack we fighting over here and it's a small world man because it's the three India's Skip man and it's all under King David navigation 1:20:49",
  "1:20:40 know we got our israelite family over there fighting the same hijack we fighting over here and it's a small world man because it's the three India's\n1:20:49 man and it's all under King David"),
 ("1:28:52 don't make all black people in America Skip under this prophet and why why me navigation 1:28:56",
  "1:28:52 don't make all black people in America\n1:28:56 under this prophet and why why me"),
], [(WINDOW_OLD, WINDOW_NEW)])

# ---- #043 ----
fix_file("043_l9I66MytixQ.txt", 873, 873, [
 ("1:20:54 Fund and green dragon trust word founded to help raise awareness of the dire situation of the Green Dragons 1993 the federal Skip Park Service now we're navigation",
  "1:20:54 Fund and green dragon trust word founded to help raise awareness of the dire situation of the Green Dragons 1993 the federal Park Service now we're"),
], [(WINDOW_OLD, WINDOW_NEW)])

print("REPAIR OK")
