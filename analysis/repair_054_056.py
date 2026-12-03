#!/usr/bin/env python3
"""Repair + header corrections for #054-#056 partials built from the
2026-11-29 03:32-03:38 PST browser task (measured).

HEADER FIXES (all three): the builder writes stale boilerplate
(caption_source window '2026-11-27 00:31-00:54 PST', fetched_date
'2026-11-27', '~770 segments' summary note). Corrected to this run.
CC LINE STANDS on all three: this run's report establishes the reading
('on first load / paused view, all three players showed the CC control
labelled "Subtitles/closed captions unavailable"') — per the #044/#045/#048
precedent the line stands when the report establishes it. (For #54 the
report also notes the control later showed as pressed once the panel was
open; the 'unavailable' reading is the first-load/paused state.)

#054 (757 segs, count unchanged):
- Chapter 12 heading RESTORED. The raw print has the heading mangled into
  the 46:41 segment line: 'Chapter' on its own line, then 'Skip 12:
  David's return and swan ships', then 'navigation' (the floating
  'Skip navigation' link). The builder joined it all into the 46:41
  segment. Repair: split the 46:41 line, restore '## Chapter 12: David's
  return and swan ships (46:50)' — time first-segment-derived (the 46:50
  segment follows immediately) and matches the report exactly. Same class
  as the #47 Chapter 16 restore.
- Chapter 4 heading: trailing padding + 'Sign in' stripped (report's
  chapter list gives 'The land of Israel in America'). Same class as the
  #53 ch31/ch37 heading fixes.
#055 (991 -> 993 segs, two splits):
- 1:16:09/1:16:15 merged line split. Raw layout: segment 1:16:09, then
  'Skip', then the 1:16:15 segment text, then 'navigation', then a bare
  '1:16:15' line. Split into '1:16:09 Elijah John is Elijah so who's
  this Elijah being prophesied' + '1:16:15 that's coming before the Great
  and dreadful day of a while who's this Elijah and you know did they give
  you', stripping 'Skip'/'navigation'. Same class as the #52 11:27/11:37
  split.
- 1:28:48/1:28:55 merged line split (same pattern): '1:28:48 all mix all
  this is connected all in the same investigation which is why which is
  why my naka' + '1:28:55 Israel returns right which is why Israel'.
#056 (1277 -> 1278 segs, one split):
- 1:59:09/1:59:18 merged line split (same pattern): '1:59:09 mother was
  an Ethiopian daughter of the old Sheba she boasts son of Rama oath
  covenant or seven the Queen of Sheba' + '1:59:18 Sheba Old Covenant
  seven it's not of Ethiopian origins or African origins and it's all
  likely that was not even from'.

NOT splits (spoken content, negative gaps, checked individually): #054
26:27 'at 9:00', 1:25:53/1:26:08/1:26:49 '16:45'; #055 1:18:19 '10:09',
1:52:22 '11:45', 2:02:44 'Genesis 2:'; #056 57:25 '12:18', 1:45:21
'11:35', 1:48:32 '15:30'. The 'Skippy'/'Skipton'/'skipping' lines in #056
are spoken content (same as #48's Skipton/Skippy precedent). #055 2:54
'Skip back in you know' has no 'navigation' token and no second
timestamp — left as spoken garble.

Run ONCE. Asserts counts, first/last segments, chapter titles/times
against the browser report. Idempotent: already-repaired files verify.
"""
import re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-29 03:32-03:38 PST"
CC_LINE = ('- The player CC button read "Subtitles/closed captions unavailable" on this video '
           'while the "Show transcript" panel was present and full — the CC button is NOT a '
           'reliable caption check; the panel is the source of truth.')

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

def check_nondecreasing(segs, label):
    ts = [parse_ts(t) for t, _ in segs]
    bad = [(a, b) for a, b in zip(ts, ts[1:]) if b < a]
    assert not bad, f"{label}: decreasing timestamps {bad[:5]}"

def repair_one(fname, n, exp_segs, first, last, exp_chaps, chap_titles_times, fixes, summary_note, heading_regex_fixes=None):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    if "caption_source: YouTube \"Show transcript\" panel, English (auto-generated), live browser, " + WINDOW in text:
        segs = seg_lines(text)
        assert len(segs) == exp_segs, f"{fname}: already-repaired count {len(segs)} != {exp_segs}"
        assert segs[0][0] == first and segs[-1][0] == last
        assert CC_LINE in text, f"{fname}: CC line should be present (report establishes the reading)"
        check_nondecreasing(segs, fname)
        print(f"{fname}: already repaired, verified {exp_segs} segs OK")
        return
    # header fixes
    assert 'caption_source: YouTube "Show transcript" panel, English (auto-generated), live browser, 2026-11-27 00:31-00:54 PST' in text
    text = text.replace('live browser, 2026-11-27 00:31-00:54 PST', f'live browser, {WINDOW}', 1)
    assert 'fetched_date: 2026-11-27' in text
    text = text.replace('fetched_date: 2026-11-27', 'fetched_date: 2026-11-29', 1)
    assert CC_LINE in text, f"{fname}: CC line missing — it must STAND (report establishes the reading)"
    old_summary = ("- The browser task's summary quoted a higher segment count and a later last segment than this PDF shows; "
                   "those figures are NOT used here. The panel print renders only the first ~770 segments, so the tail is "
                   "captured separately. Counts above are from the PDF itself.")
    assert old_summary in text, f"{fname}: summary boilerplate not found"
    text = text.replace(old_summary, summary_note, 1)
    # line fixes (exact)
    for old, new in fixes:
        assert text.count(old) == 1, f"{fname}: fix line not found uniquely: {old[:70]}"
        text = text.replace(old, new, 1)
    # heading fixes (regex, padding varies)
    for pat, rep in (heading_regex_fixes or []):
        text, cnt = re.subn(pat, rep, text, count=1, flags=re.MULTILINE)
        assert cnt == 1, f"{fname}: heading fix pattern not found: {pat[:60]}"
    open(path, "w").write(text)
    final = open(path).read()
    segs = seg_lines(final)
    assert len(segs) == exp_segs, f"{fname}: repaired count {len(segs)} != {exp_segs}"
    assert segs[0] == first, f"{fname}: first {segs[0]} != {first}"
    assert segs[-1][0] == last, f"{fname}: last {segs[-1][0]} != {last}"
    check_nondecreasing(segs, fname)
    assert CC_LINE in final, f"{fname}: CC line missing after repair"
    assert "2026-11-27 00:31-00:54" not in final and "fetched_date: 2026-11-27" not in final
    assert "~770" not in final, f"{fname}: stale ~770 boilerplate remains"
    chaps = [ln for ln in final.splitlines() if ln.startswith('## Chapter')]
    assert len(chaps) == exp_chaps, f"{fname}: chapters {len(chaps)} != {exp_chaps}"
    for (num, title, t), ln in zip(chap_titles_times, chaps):
        assert ln == f"## Chapter {num}: {title} ({t})", f"{fname}: chapter mismatch: {ln} != {num} {title} {t}"
    print(f"{fname}: repaired, {exp_segs} segs, {exp_chaps} chapters OK")

repair_one("054_PtmOZ14Xj3Q.txt", 54, 757, ("0:03", "the story oppressed Ajay it's too stole your romance"), "1:44:05", 18,
    [(1, "The history of romance", "0:03"), (2, "Defining romance and heroes", "1:49"),
     (3, "Hebrew roots of romance", "5:52"), (4, "The land of Israel in America", "10:37"),
     (5, "Recovering Egypt and Israel", "14:49"), (6, "The pomegranate connection", "20:08"),
     (7, "Prester John and America", "24:29"), (8, "Hebrew principality in France", "29:05"),
     (9, "Theodoric and Davidic kings", "33:33"), (10, "Reconquering America", "37:20"),
     (11, "Prester John and immortality", "42:34"), (12, "David's return and swan ships", "46:50"),
     (13, "Olmec and Hebrew connections", "52:20"), (14, "The She and Genghis Khan", "58:02"),
     (15, "Nehemiah and Jerusalem", "1:07:09"), (16, "Fomenko's chronology", "1:13:58"),
     (17, "Prester John's kingdom in Asia", "1:20:44"), (18, "Lost tribes in America", "1:29:23")],
    [("46:41 whom I will raise up for the are you not reading the script my nod is Chapter Skip 12: David's return and swan ships navigation\n",
      "46:41 whom I will raise up for the are you not reading the script my nod is\n## Chapter 12: David's return and swan ships (46:50)\n")],
    "- The browser task quoted no total segment count (the panel displays none); its last segment (1:45:44 'a WoW') is later than this PDF's last segment (1:44:05) because the tail was read separately. The panel print renders only part of the transcript, so the tail is captured separately as verbatim text. Counts above are from the PDF itself.",
    heading_regex_fixes=[
        (r"^(## Chapter 4: The land of Israel in America)\s+Sign in \(10:37\)$", r"\1 (10:37)"),
    ])

repair_one("055_oqFJF6uLsOI.txt", 55, 993, ("0:14", "[Music]"), "2:13:36", 13,
    [(1, "Introduction to the investigation", "0:14"), (2, "Does North America exist", "4:50"),
     (3, "Genghis Khan as a Black man", "9:12"), (4, "The oriental leader Prester John", "14:46"),
     (5, "Connecting America to Asia", "22:43"), (6, "Teachings of Sylvanus", "29:54"),
     (7, "The Romani and the Grail", "43:28"), (8, "Olmec and Mongolian connections", "49:45"),
     (9, "Mongolian blue spots and melanin", "1:03:01"), (10, "King David and Prester John", "1:11:03"),
     (11, "John the Baptist as Prester John", "1:17:55"), (12, "The Holy Grail and authority", "1:24:13"),
     (13, "The lost tribes of Israel", "1:33:23")],
    [("1:16:09 Elijah John is Elijah so who's this Elijah being prophesied Skip that's coming before the Great and dreadful day of a while who's this Elijah and you know did they give you navigation 1:16:15\n",
      "1:16:09 Elijah John is Elijah so who's this Elijah being prophesied\n1:16:15 that's coming before the Great and dreadful day of a while who's this Elijah and you know did they give you\n"),
     ("1:28:48 all mix all this is connected all in the same investigation which is why which is why my naka Skip Israel returns right which is why Israel navigation 1:28:55\n",
      "1:28:48 all mix all this is connected all in the same investigation which is why which is why my naka\n1:28:55 Israel returns right which is why Israel\n")],
    "- The browser task quoted no total segment count (the panel displays none); its last segment (2:15:23 'you') is later than this PDF's last segment (2:13:36) because the tail was read separately. The panel print renders only part of the transcript, so the tail is captured separately as verbatim text. Counts above are from the PDF itself.")

repair_one("056_4uzIin943Z8.txt", 56, 1278, ("0:00", "[Music]"), "2:55:08", 10,
    [(1, "Voynich manuscript mystery", "0:00"), (2, "Prester John investigation", "7:05"),
     (3, "The Bering Strait connection", "12:40"), (4, "Lineage of the exilarchs", "22:20"),
     (5, "Decoding family histories", "34:54"), (6, "The Nestorians and Mongols", "50:17"),
     (7, "Forgotten maps and history", "1:02:52"), (8, "Amazon Queens and Sheba", "1:20:05"),
     (9, "Inscriptions in America", "1:46:28"), (10, "Restoring noble identity", "2:20:18")],
    [("1:59:09 mother was an Ethiopian daughter of the old Sheba she boasts son of Rama oath covenant or seven the Queen of Sheba Skip Sheba Old Covenant seven it's not of Ethiopian origins or African origins and it's all likely that was not even from navigation 1:59:18\n",
      "1:59:09 mother was an Ethiopian daughter of the old Sheba she boasts son of Rama oath covenant or seven the Queen of Sheba\n1:59:18 Sheba Old Covenant seven it's not of Ethiopian origins or African origins and it's all likely that was not even from\n")],
    "- The browser task quoted no total segment count (the panel displays none); its last segment (2:56:42 'wha') is later than this PDF's last segment (2:55:08) because the tail was read separately. The panel print renders only part of the transcript, so the tail is captured separately as verbatim text. Counts above are from the PDF itself.")

print("REPAIR OK")
