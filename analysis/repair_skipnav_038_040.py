#!/usr/bin/env python3
"""Skip-navigation repair for #038-#040 (browser task ran 2026-11-27
05:14-06:10 PST, measured).

pdftotext interleaves YouTube's floating "Skip navigation" link into panel
lines, merging two segments. Split direction follows the #012 1:45:32
precedent: text after 'Skip' goes to the following bare timestamp. Also fixes
the stale caption_source window (builder hardcodes 00:31-00:54 PST) to the
measured run window.

Order: repair runs BEFORE the append (build -> repair -> append, the
#14/#15 resolved order), so the append script asserts post-repair counts.

#038: 1 line, 1 split -> 928 -> 929. 58:28/58:37 is RATE-NEUTRAL
      (whole ~120 wpm; A ~107, B ~133 wpm) — rests on the bare-timestamp
      precedent only, recorded as a judgment call. Genuine word left alone:
      50:27 'the eventual navigation around the Cape of Good Hope' (same
      class as #26 2:56).
#039: 2 lines, 2 splits -> 839 -> 841. 1:38:34/1:38:46 is RATE-NEUTRAL
      (whole ~80 wpm; A ~35, B ~140 wpm) — precedent only, judgment call.
      1:58:16/1:58:25 is TAIL-CORROBORATED: the tail read's 1:58:25 text
      ('themselves he was ruling the cush cush I in the 40th year the
      reign of Moses over cush') matches the split exactly. Whole-line
      ~148 wpm is plausible, so the corroboration (not rate) decides it.
#040: 2 lines, 2 splits -> 835 -> 837. Both RATE-NEUTRAL (1:09:33 whole
      ~144 wpm; A ~189, B ~105 wpm; 1:13:45 whole ~94 wpm; A ~128,
      B ~60 wpm) — precedent only, judgment calls.
Run ONCE. Asserts exact source lines; fails loudly on mismatch.
"""
import re

BASE = "/home/hatch/workspace/prester-john/transcripts"
WINDOW_OLD = "2026-11-27 00:31-00:54 PST"
WINDOW_NEW = "2026-11-27 05:14-06:10 PST"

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

# ---- #038 ----
fix_file("038_4e7eioqefnQ.txt", 928, 929, [
 ("58:28 here we go get from page 43 of the book it says this confused geography because Skip they were all confused about this Ethiopia this vagueness right this is the first verse of the book of Esther navigation 58:37",
  "58:28 here we go get from page 43 of the book it says this confused geography because\n58:37 they were all confused about this Ethiopia this vagueness right this is the first verse of the book of Esther"),
], [(WINDOW_OLD, WINDOW_NEW)])

# ---- #039 ----
fix_file("039_Div94tH2yGw.txt", 839, 841, [
 ("1:38:34 during this time so we mentioned cush Skip where is it man where is it man well you mentioned cuz we have orientation and we put courage back in navigation 1:38:46",
  "1:38:34 during this time so we mentioned cush\n1:38:46 where is it man where is it man well you mentioned cuz we have orientation and we put courage back in"),
 ("1:58:16 kingdom and he conducted the government of the children of cush in justice righteous it's integrity so before the children of Israel had Moses all to Skip themselves he was ruling the cush cush I in the 40th year the reign of Moses over cush navigation 1:58:25",
  "1:58:16 kingdom and he conducted the government of the children of cush in justice righteous it's integrity so before the children of Israel had Moses all to\n1:58:25 themselves he was ruling the cush cush I in the 40th year the reign of Moses over cush"),
], [(WINDOW_OLD, WINDOW_NEW)])

# ---- #040 ----
fix_file("040_SZh2ApSc9HY.txt", 835, 837, [
 ("1:09:33 eleven separated from the clan at his sentence the whole band pinched his tent pitched his tent and the far north and Skip Kadesh a month he got judges for seventy necessary of the ke night Canaan like navigation 1:09:40",
  "1:09:33 eleven separated from the clan at his sentence the whole band pinched his tent pitched his tent and the far north and\n1:09:40 Kadesh a month he got judges for seventy necessary of the ke night Canaan like"),
 ("1:13:45 you know if you're wondering if we have this or that I wonder if we put up this Skip Merle this picture that we had oh there navigation 1:13:53",
  "1:13:45 you know if you're wondering if we have this or that I wonder if we put up this\n1:13:53 Merle this picture that we had oh there"),
], [(WINDOW_OLD, WINDOW_NEW)])

print("REPAIR OK")
