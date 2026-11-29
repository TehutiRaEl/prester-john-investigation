#!/usr/bin/env python3
"""Repair the #069, #070, #071 PARTIAL transcript files built from the
saved panel PDFs (browser task ran 2026-11-29 06:07-06:23 PST, measured).

Fixes, in the same classes as repair_063_065.py:
- Header: caption_source window 2026-11-27 00:31-00:54 PST -> 2026-11-29
  06:07-06:23 PST; fetched_date 2026-11-27 -> 2026-11-29; the stale
  summary note ('The panel print renders only the first ~770 segments')
  replaced per file with a note recording the tail status (REJECTED for
  #69/#71, tail to append for #70 — the append runs separately).
  CC line STANDS on all three (asserted present; this run's report
  establishes the 'unavailable' reading).
- #69: 4 merged lines split (1:46:40/1:46:47, 1:51:48/1:51:55,
  2:10:26/2:10:35, 2:29:12/2:29:18 — the 'Skip navigation' link was
  interleaved between the two segments' text; tokens stripped; the text
  between 'Skip' and 'navigation' belongs to segment B, same class as
  repair_063_065.py). Chapter 6 heading cleaned of trailing 'Sign in'
  bleed (title 'Forbidden history of America'). The tail read for #69
  is REJECTED (see header note): from 1:40:18 the read's text diverges
  substantively from the PDF ('uriah the hittite' 0 hits in the PDF).
- #70: 1 merged line split (3:10/3:19 — variant: the ts_b token sits
  INSIDE the split link, 'Skip 3:19navigation'; tokens stripped).
  Chapter 2 + 15 headings cleaned of trailing 'Sign in' bleed
  ('The cavern of dragons', 'The fire of destruction'). The report's
  chapter TITLES for ch3-ch16 do NOT occur in the PDF (0 hits for
  'The five magical stones' / 'The stone of invisibility'); the PDF's
  titles govern (same class as #20). Times agree exactly.
- #71: 3 merged lines split (1:47:01/1:47:09, 2:33:46/2:33:53,
  2:42:27/2:42:35). No heading fixes (0 'Sign in' in headings).
  The tail read for #71 is REJECTED (see header note): 'anointed king
  of india' 0 hits in the PDF; 'prophecy of the nubian' 1 hit, only as
  the Chapter 83 heading.

Post-repair counts: #69 1216+4=1220, #70 318+1=319, #71 1438+3=1441.
Chapters: #69 9, #70 16, #71 86, unchanged in count. First/last
segments unchanged; timestamps non-decreasing; no Skip/navigation
chrome remains in segments.
"""
import re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-29 06:07-06:23 PST"

def parse_ts(s):
    p = [int(x) for x in s.split(':')]
    return p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1]

def seg_lines(text):
    out = []
    for line in text.splitlines():
        m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*\S)\s*$', line)
        if m:
            out.append((m.group(1), m.group(2)))
    return out

def chapters(text):
    out = []
    for line in text.splitlines():
        m = re.match(r'^## Chapter (\d+): (.*) \((\d{1,2}:\d{2}(?::\d{2})?)\)\s*$', line)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3)))
    return out

def check_nondecreasing(segs, label):
    ts = [parse_ts(t) for t, _ in segs]
    bad = [(a, b) for a, b in zip(ts, ts[1:]) if b < a]
    assert not bad, f"{label}: decreasing timestamps {bad[:5]}"

def split_merged(lines, ts_a, text_a, ts_b, text_b_core):
    """Merged line: `ts_a text_a Skip text_b_core navigation ts_b`
    (line ends at ts_b). Split into `ts_a text_a` and `ts_b text_b_core`."""
    found = False
    out = []
    for line in lines:
        if line.startswith(ts_a + " ") and "Skip" in line and "navigation" in line and not found:
            assert text_a in line, f"split {ts_a}: A text not in line: {line[:120]!r}"
            assert text_b_core in line, f"split {ts_a}: B text not in line: {line[:120]!r}"
            assert line.rstrip().endswith("navigation " + ts_b), \
                f"split {ts_a}: line does not end 'navigation {ts_b}': {line[:120]!r}"
            out.append(f"{ts_a} {text_a}")
            out.append(f"{ts_b} {text_b_core}")
            found = True
        else:
            out.append(line)
    assert found, f"split {ts_a}: merged line not found"
    return out

def split_merged_mid_ts(lines, ts_a, text_a, ts_b, text_b_tail):
    """Variant: `ts_a text_a Skip ts_b navigation text_b_tail` — the ts_b
    token sits inside the split 'Skip navigation' link."""
    found = False
    out = []
    for line in lines:
        if line.startswith(ts_a + " ") and f"Skip {ts_b}navigation" in line and not found:
            assert text_a in line, f"split {ts_a}: A text not in line: {line[:120]!r}"
            assert text_b_tail in line, f"split {ts_a}: B text not in line: {line[:120]!r}"
            out.append(f"{ts_a} {text_a}")
            out.append(f"{ts_b} {text_b_tail}")
            found = True
        else:
            out.append(line)
    assert found, f"split {ts_a}: merged line not found"
    return out

def strip_token_only(lines, ts, needle, replacement, check_text):
    """Strip 'Skip ... navigation' chrome from a segment line that has no
    second timestamp: replace `needle` with `replacement`, keeping the
    spoken continuation on the line."""
    found = False
    out = []
    for line in lines:
        if line.startswith(ts + " ") and needle in line and not found:
            assert check_text in line, f"strip {ts}: check text not in line: {line[:120]!r}"
            out.append(line.replace(needle, replacement, 1))
            found = True
        else:
            out.append(line)
    assert found, f"strip {ts}: line not found"
    return out

def strip_heading_signin(lines, ch_no, title):
    """Remove a trailing 'Sign in' bleed from one chapter heading line."""
    found = False
    out = []
    for line in lines:
        m = re.match(rf'^## Chapter {ch_no}: (.*) \((\d{{1,2}}:\d{{2}}(?::\d{{2}})?)\)\s*$', line)
        if m and not found:
            assert "Sign in" in m.group(1), f"ch{ch_no}: no Sign in bleed in heading: {line!r}"
            clean = re.sub(r'\s+Sign in\s*$', '', m.group(1))
            assert clean == title, f"ch{ch_no}: cleaned title {clean!r} != {title!r}"
            out.append(f"## Chapter {ch_no}: {title} ({m.group(2)})")
            found = True
        else:
            out.append(line)
    assert found, f"ch{ch_no}: heading not found"
    return out

STALE_NOTE = ("- The browser task's summary quoted a higher segment count and a later last segment "
              "than this PDF shows; those figures are NOT used here. The panel print renders only "
              "the first ~770 segments, so the tail is captured separately. Counts above are from "
              "the PDF itself.")

NOTES = {
 69: ("- Repair 2026-11-29: 4 merged lines split (1:46:40/1:46:47, 1:51:48/1:51:55, 2:10:26/2:10:35, "
      "2:29:12/2:29:18 — 'Skip navigation' interleaved; tokens stripped) + 2 token-only strips (19:59 "
      "'andnavigation Skip' reversed chrome, 2:34:14 trailing 'Skip ... navigation' — continuations kept) + "
      "Chapter 6 heading cleaned of trailing 'Sign in' bleed (title 'Forbidden history of America'); CC line STANDS (this run's report "
      "establishes the 'unavailable' reading); builder header window/fetched_date corrected. "
      "'Sign in' bleed: 37 occurrences in segments remain (pj-signin-bleed).\n"
      "- TAIL READ REJECTED (browser task ran 2026-11-29 06:07-06:23 PST): the tail head 1:40:01-1:43:53 "
      "in analysis/tails/069_tail.json matches the PDF for its first 2 segments only (1:40:01 exact, "
      "1:40:10 truncation); from 1:40:18 the text diverges substantively — the PDF talks about "
      "Jesse/Ezekiel/Job while the read gives a David-perfection / Uriah-the-Hittite passage "
      "('uriah the hittite' 0 hits in the PDF, 'shed blood abundantly' 0 hits). The tail middle "
      "(approx. 1:44-2:57) was not reproduced in the report. NOT used. Clean tail re-read needed "
      "for 2:53:44-2:57:44 (PDF cutoff 2:53:44, anchor quoted verbatim). Chapter times: first-segment-derived; "
      "the report's chapter-list times differ slightly (ch3 15:37 vs 15:39, ch4 23:06 vs 23:09, ch5 34:04 vs 34:06, "
      "ch7 1:03:43 vs 1:03:49, ch8 1:20:25 vs 1:20:40) — the PDF governs."),
 70: ("- Repair 2026-11-29: 1 merged line split (3:10/3:19 — the ts_b token sits inside the split 'Skip navigation' "
      "link; tokens stripped) + Chapter 2 + 15 headings cleaned of trailing 'Sign in' bleed "
      "('The cavern of dragons', 'The fire of destruction'); CC line STANDS (this run's report establishes the "
      "'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 9 occurrences in "
      "segments remain (pj-signin-bleed).\n"
      "- CHAPTER TITLES: the report's ch3-ch16 titles do NOT occur in the PDF (0 hits for 'The five magical stones' / "
      "'The stone of invisibility'); the PDF's titles govern (same class as #20). Times agree exactly with the report's list. "
      "Tail: 8 segments 43:52-45:09 from analysis/tails/070_tail.json appended separately (overlap 35:00-43:41 verified "
      "18 exact + 48 truncations, 0 substantive, 0 missing)."),
 71: ("- Repair 2026-11-29: 3 merged lines split (1:47:01/1:47:09, 2:33:46/2:33:53, 2:42:27/2:42:35 — 'Skip navigation' "
      "interleaved; tokens stripped); CC line STANDS (this run's report establishes the 'unavailable' reading); "
      "builder header window/fetched_date corrected. 'Sign in' bleed: 46 occurrences in segments remain (pj-signin-bleed).\n"
      "- TAIL READ REJECTED (browser task ran 2026-11-29 06:07-06:23 PST): the end block 3:20:13-3:24:34 and spot checks "
      "3:12:05-3:12:53 / 3:17:01-3:17:25 in analysis/tails/071_tail.json do NOT verify against the PDF — "
      "'anointed king of india' 0 hits in the PDF; 'prophecy of the nubian' 1 hit, only as the Chapter 83 heading. "
      "The PDF at those timestamps talks about Oliver/Pelagius/crusaders, David anointed king of the Indians, and King "
      "David's victory letters. The tail opening (1:40:44-3:06:10) was not reproduced in the report; the spans "
      "3:06:10-3:12:05, 3:12:53-3:17:01, 3:17:25-3:20:13 lie inside the PDF region. NOT used. Clean tail re-read needed "
      "for 3:20:32-3:24:34 (PDF cutoff 3:20:32, anchor quoted verbatim). Chapter times: first-segment-derived; the report's "
      "chapter-list times run 2-8s earlier on most chapters — the PDF governs."),
}

SPLITS = {
 69: [("1:46:40", "bed and pretend to be ill and when your father comes to see you say it again let my sister tomorrow come and give me bread and prepare the food",
       "1:46:47", "in my sight that i may see it and eat from her hands so what are you talking this tomorrow story"),
      ("1:51:48", "he gathered a huge army so this uriah here unlike the script you're seeing a reason for why",
       "1:51:55", "they had to ride on europe you're right you did he gathered a huge army from the greeks to which some"),
      ("2:10:26", "the overall family but it don't mean that she's his daughter it means that this is a title that she is taking as a namesake love",
       "2:10:35", "to the templar which is why we circuit we searching we connecting the shawls but let's go"),
      ("2:29:12", "he became that guy right oh man",
       "2:29:18", "where do we want where do we want who let's go from here man let's go from")],
 71: [("1:47:01", "well that would mean he's biting off of something real right this is a question that",
       "1:47:09", "must be asked of the president john legend that joffrey is getting his new school"),
      ("2:33:46", "but what do the old gear you know have to do with the uh allmax",
       "2:33:53", "you know nah man"),
      ("2:42:27", "having been in conflict with conflict with the emperor ends up assuming the traits both of a savior of the christian world at the time of",
       "2:42:35", "extreme danger and of a world conquer he extends his power over the entire east and like alexander")],
}

for n in (69, 70, 71):
    path = f"{BASE}/transcripts/0{n}_{{}}.txt"
    import glob
    path = glob.glob(f"{BASE}/transcripts/0{n}_*.txt")[0]
    text = open(path).read()
    lines = text.splitlines()
    ch_before = chapters(text)
    segs_before = seg_lines(text)
    first_before, last_before = segs_before[0], segs_before[-1]

    # header corrections
    assert "2026-11-27 00:31-00:54 PST" in text
    text = text.replace("2026-11-27 00:31-00:54 PST", WINDOW)
    assert "fetched_date: 2026-11-27" in text
    text = text.replace("fetched_date: 2026-11-27", "fetched_date: 2026-11-29")
    assert STALE_NOTE in text
    text = text.replace(STALE_NOTE, NOTES[n])
    lines = text.splitlines()

    if n in SPLITS:
        for ts_a, text_a, ts_b, text_b in SPLITS[n]:
            lines = split_merged(lines, ts_a, text_a, ts_b, text_b)
    if n == 70:
        lines = split_merged_mid_ts(
            lines, "3:10",
            "with the deepness and depth that is most deep and most cavernly full of secret places indeed in this place there are infinite",
            "3:19",
            "thousands of dragons which the residents of those surrounding provinces guard with the")
        lines = strip_heading_signin(lines, 2, "The cavern of dragons")
        lines = strip_heading_signin(lines, 15, "The fire of destruction")
    if n == 69:
        lines = strip_token_only(
            lines, "19:59", "andnavigation Skip ", "and ",
            "start youtube channels andnavigation Skip pop off")
        lines = strip_token_only(
            lines, "2:34:14", " Skip upper curved face navigation",
            " upper curved face",
            "by almonds swelling up their Skip upper curved face navigation")
        lines = strip_heading_signin(lines, 6, "Forbidden history of America")

    new_text = "\n".join(lines) + "\n"
    segs_after = seg_lines(new_text)
    ch_after = chapters(new_text)
    expected = {69: 1220, 70: 319, 71: 1441}[n]
    assert len(segs_after) == expected, f"#{n}: {len(segs_after)} segs != {expected}"
    assert segs_after[0] == first_before and segs_after[-1] == last_before, f"#{n}: first/last changed"
    check_nondecreasing(segs_after, f"#{n}")
    assert len(ch_after) == len(ch_before), f"#{n}: chapter count changed"
    assert [c[0] for c in ch_after] == [c[0] for c in ch_before], f"#{n}: chapter numbers changed"
    seg_body = [l for l in lines if re.match(r'^\d{1,2}:\d{2}', l)]
    # Chrome check: standalone capitalised 'Skip' (the UI link token).
    # Genuine spoken 'navigation' (e.g. #71 2:03:14 'all the navigation
    # we got to do') and 'Skipton'/'Skippy' do NOT trip this — same class
    # as #38's 'the eventual navigation around the Cape of Good Hope'.
    assert not any(re.search(r'\bSkip\b', l) for l in seg_body), \
        f"#{n}: Skip chrome remains in segments"
    assert "Subtitles/closed captions unavailable" in new_text, f"#{n}: CC line missing"
    # segment count line in header
    m = re.search(r'^segments: (\d+) ', new_text, re.M)
    assert m and int(m.group(1)) != expected, f"#{n}: header count already {expected}?"
    new_text = re.sub(r'^segments: \d+ ', f'segments: {expected} ', new_text, count=1, flags=re.M)
    open(path, "w").write(new_text)
    print(f"#{n}: {len(segs_before)}->{len(segs_after)} segs, "
          f"chapters {len(ch_after)}, first {segs_after[0][0]}, last {segs_after[-1][0]}")
print("repair done")
