#!/usr/bin/env python3
"""Repair the #063, #064, #065 PARTIAL transcript files built from the
saved panel PDFs (browser task ran 2026-11-29 04:31-04:42 PST, measured).

Fixes, in the same classes as repair_060_062.py:
- Header: caption_source window 2026-11-27 00:31-00:54 PST -> 2026-11-29
  04:31-04:42 PST; fetched_date 2026-11-27 -> 2026-11-29; the stale
  summary note ('The panel print renders only the first ~770 segments')
  replaced per file with a note recording the REJECTED tail + PARTIAL
  status (+ the chapter-list rejection for #64/#65). CC line STANDS on
  all three (asserted present).
- #63: 2 merged lines split (2:36:13/2:36:21, 2:48:24/2:48:31 — the
  'Skip navigation' link was interleaved between the timestamp and its
  segment text; tokens stripped). No chapter fixes (26/26 present, no
  'Sign in' bleed in headings).
- #64: 3 missing chapters restored (ch54 'Guy wood and syphilis' 1:27:58,
  ch81 'Tauranian Race' 2:16:38, ch99 'Shibola and Shambala' 2:49:07 —
  headings mangled into the 1:27:49 / 2:16:29 / 2:48:59 segment lines,
  same class as the #54 ch12 / #62 ch5 restores); heading 'Sign in'
  bleed stripped from ch78 'King of the Earth', ch87 'Seven Cities
  Legend', ch96 'Shambala' (PDF titles only — the report's 103-chapter
  list is REJECTED, see the header note). No segment splits (the 3
  Skip/navigation lines are all the heading lines).
- #65: 1 missing chapter restored (ch3 'Roots of power and faith' 3:28 —
  heading mangled into the 3:18 segment line); 3 merged lines split
  (1:25:33/1:25:41, 1:33:02/1:33:22, 1:52:13/1:52:22); 1 token-only strip
  (1:29:11 'Skip ... navigation' with no second timestamp — the
  continuation 'to me all' stays on the 1:29:11 line, same class as
  #61 54:33); heading 'Sign in' bleed stripped from ch2 'Queen mother
  archetypes' and ch33 'Prophecy and humility' (PDF titles only — the
  report's 35-chapter list is REJECTED, see the header note).

Post-repair counts: #63 1321+2=1323, #64 1316 (no splits), #65 1227+3=1230.
Chapters: #63 26, #64 98+3=101 (NOT 103 — the report's count is rejected),
#65 34+1=35. First/last segments unchanged; timestamps non-decreasing;
chapter titles/times asserted verbatim against the PDF.
"""
import re

BASE = "/home/hatch/workspace/prester-john"
CC_LINE = ('- The player CC button read "Subtitles/closed captions unavailable" on this video '
           'while the "Show transcript" panel was present and full — the CC button is NOT a '
           'reliable caption check; the panel is the source of truth.')
WINDOW = "2026-11-29 04:31-04:42 PST"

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

# Expected chapter lists, verbatim from the saved panel PDFs (built files +
# the restores below). #64: 101 chapters (98 built + ch54/ch81/ch99).
CH63 = [(1, "The shepherd and the connection", "0:00"),
        (2, "Rejuvenating the foundation", "1:37"),
        (3, "The messenger and king david", "3:01"),
        (4, "Hidden history and titles", "4:48"),
        (5, "Reversing the history narrative", "6:02"),
        (6, "Analyzing ancient maps", "8:04"),
        (7, "Defining the old world", "9:23"),
        (8, "India Superior connection", "11:52"),
        (9, "The spirit of deep sleep", "16:12"),
        (10, "Translating biblical concepts", "20:07"),
        (11, "The conspiracy of sleep", "23:17"),
        (12, "Awakening from the stupor", "26:04"),
        (13, "The sacrifice of israel", "28:43"),
        (14, "Seeking the creator", "31:31"),
        (15, "Paleo-Hebrew frequency", "34:01"),
        (16, "The return of the tribes", "37:45"),
        (17, "Breaking the blockage", "40:06"),
        (18, "One shepherd prophecy", "42:55"),
        (19, "The moral of the story", "45:27"),
        (20, "Gathering of the nation", "48:57"),
        (21, "Deconstructing the divine name", "50:58"),
        (22, "Phoenician naga mythology", "1:14:38"),
        (23, "Geography and history", "1:24:36"),
        (24, "Kafernahum and judea", "1:31:18"),
        (25, "Sheba and the seven cities", "1:36:23"),
        (26, "Final reflections on covenant", "2:25:41")]
CH64 = [(1, "Introduction and context", "0:01"),
        (2, "Lilith and demonization", "0:59"),
        (3, "Folklore and connections", "1:49"),
        (4, "Seeds of Adam", "3:13"),
        (5, "Leviathan as food", "4:27"),
        (6, "Leviathan and Satan", "5:41"),
        (7, "Righteous sacrifices", "7:04"),
        (8, "Psalm 74 receipts", "8:18"),
        (9, "Leviathan's coiling", "9:20"),
        (10, "Shattered sea monsters", "10:34"),
        (11, "Food for the righteous", "11:53"),
        (12, "Lilith as Queen Sheba", "13:42"),
        (13, "Asherah and deification", "15:04"),
        (14, "Solomon and Sheba", "17:07"),
        (15, "Sheba's riddles", "18:48"),
        (16, "Sheba as Lilith", "20:30"),
        (17, "Historical context", "22:21"),
        (18, "Riddles and trials", "23:54"),
        (19, "Solomon's mirrors", "25:46"),
        (20, "Reign in the south", "27:43"),
        (21, "Identifying Sheba", "28:47"),
        (22, "Implications of connection", "30:26"),
        (23, "Adam, David, and Solomon", "31:53"),
        (24, "Babylon and Persia", "33:49"),
        (25, "Prester John investigation", "35:12"),
        (26, "Hanan and Kanaan", "37:13"),
        (27, "Canaan and Ham", "38:50"),
        (28, "Cities of Gold", "40:44"),
        (29, "Antion race and demons", "42:42"),
        (30, "Vortex ley lines", "44:39"),
        (31, "Root of the earth", "46:15"),
        (32, "Lilith as Sheba reconsidered", "48:13"),
        (33, "Fountain of Youth", "50:01"),
        (34, "Chronology and loops", "51:46"),
        (35, "Returning to Israel", "53:39"),
        (36, "Supernatural Succubus", "55:27"),
        (37, "Babylonian captivity", "57:07"),
        (38, "Nebuchadnezzar's revenge", "58:51"),
        (39, "Solomon's wives", "1:00:34"),
        (40, "High Amazon queens", "1:02:11"),
        (41, "Antarctica and Australia", "1:03:59"),
        (42, "No ice Antarctica", "1:06:02"),
        (43, "Terra del Fuego", "1:07:37"),
        (44, "High seated Amazon", "1:09:15"),
        (45, "Ganges River connection", "1:10:55"),
        (46, "Tree of Life", "1:13:02"),
        (47, "Hollywood and balsams", "1:14:48"),
        (48, "Barbers and knights", "1:16:45"),
        (49, "Cataclysmic event", "1:18:50"),
        (50, "Rodents and Barbers", "1:20:42"),
        (51, "American Empire", "1:22:21"),
        (52, "Tree of Life source", "1:24:19"),
        (53, "Balsam as a gift", "1:26:14"),
        (54, "Guy wood and syphilis", "1:27:58"),
        (55, "Holy tree and Hollywood", "1:29:43"),
        (56, "Five-petal flower", "1:31:36"),
        (57, "Five-toe dragons", "1:33:20"),
        (58, "Prester John plant", "1:35:31"),
        (59, "Syphilis treatment", "1:37:32"),
        (60, "Ruling families of Rhodes", "1:39:10"),
        (61, "Hebrew swans", "1:40:59"),
        (62, "South America and Asia", "1:42:47"),
        (63, "Ogam script and celts", "1:44:30"),
        (64, "Toltec genealogy", "1:46:19"),
        (65, "Hidden Amazon queens", "1:48:02"),
        (66, "Nebuchadnezzar's mother", "1:49:56"),
        (67, "Majestic embodiment", "1:51:46"),
        (68, "Sheba's wisdom", "1:53:30"),
        (69, "Sumerian demons", "1:55:16"),
        (70, "Shiva connection", "1:57:05"),
        (71, "Rhodians and Berbers", "1:58:52"),
        (72, "Torah Observant Queens", "2:00:42"),
        (73, "Prester John's Empire", "2:02:23"),
        (74, "Antion Race and Dark Energy", "2:04:03"),
        (75, "Third India", "2:06:04"),
        (76, "Shiban Queens", "2:07:40"),
        (77, "Davidic Princes", "2:09:30"),
        (78, "King of the Earth", "2:11:16"),
        (79, "Afghana Legend", "2:13:01"),
        (80, "Commander-in-Chief", "2:14:45"),
        (81, "Tauranian Race", "2:16:38"),
        (82, "Suntan and Gold", "2:18:25"),
        (83, "Anion Kingdom", "2:20:05"),
        (84, "Peruvian Race", "2:21:54"),
        (85, "Phoenician Naga", "2:23:42"),
        (86, "Quivera and Iber", "2:25:34"),
        (87, "Seven Cities Legend", "2:27:17"),
        (88, "El Dorado", "2:29:10"),
        (89, "Prester John's Kingdom", "2:31:05"),
        (90, "Mainland China", "2:32:49"),
        (91, "Swan Knightships", "2:34:42"),
        (92, "Marco Polo", "2:36:23"),
        (93, "Dimensional Travel", "2:38:15"),
        (94, "Kananian Race", "2:40:02"),
        (95, "Prester John's descendants", "2:41:53"),
        (96, "Shambala", "2:43:39"),
        (97, "Queen Sheba Theories", "2:45:30"),
        (98, "Ethiopian Theory", "2:47:19"),
        (99, "Shibola and Shambala", "2:49:07"),
        (100, "Sumerian Poems", "2:50:58"),
        (101, "Solomon and Water", "2:52:50")]
CH65 = [(1, "The royal bloodline", "0:01"),
        (2, "Queen mother archetypes", "1:58"),
        (3, "Roots of power and faith", "3:28"),
        (4, "Demonizing sacred figures", "5:12"),
        (5, "Ritual and spiritual baking", "7:27"),
        (6, "Honoring the first woman", "9:33"),
        (7, "The mystery of Nebuchadnezzar", "11:35"),
        (8, "Identifying the original queen", "14:18"),
        (9, "Dragons and demonology", "17:11"),
        (10, "The quest for truth", "20:58"),
        (11, "Codes of conduct and order", "23:18"),
        (12, "Idolatry and divine anger", "26:44"),
        (13, "The symbolism of cakes", "29:05"),
        (14, "Nebuchadnezzar's perspective", "32:22"),
        (15, "Redemption and restoration", "34:10"),
        (16, "Uncovering Daniel's origins", "37:44"),
        (17, "Chronological time shifts", "44:10"),
        (18, "Evidence from parallel timelines", "47:32"),
        (19, "Solomon the builder", "51:08"),
        (20, "The swan knights and barbers", "54:45"),
        (21, "Tracing the sheba legacy", "57:38"),
        (22, "Etymology and symbolism", "1:00:20"),
        (23, "The american empire", "1:04:06"),
        (24, "Queen esther and antiquity", "1:07:16"),
        (25, "Connecting moses and david", "1:09:12"),
        (26, "Analyzing chronological inconsistencies", "1:14:07"),
        (27, "Legitimate history and projection", "1:24:00"),
        (28, "The quran and sheba", "1:31:16"),
        (29, "The truth about sheba", "1:42:48"),
        (30, "Unraveling the mystery", "1:58:57"),
        (31, "The union of sheba and solomon", "2:10:52"),
        (32, "Nebuchadnezzar's lineage", "2:19:07"),
        (33, "Prophecy and humility", "2:22:57"),
        (34, "Identifying the mesh shack", "2:27:31"),
        (35, "Conclusion on the royal line", "2:35:11")]

STALE_SUMMARY = ("- The browser task's summary quoted a higher segment count and a later last segment "
                 "than this PDF shows; those figures are NOT used here. The panel print renders only "
                 "the first ~770 segments, so the tail is captured separately. Counts above are from "
                 "the PDF itself.")

TAIL_NOTES = {
    "063": ("- TAIL READ REJECTED: the browser task returned a tail read (a 'copper-mines' cycle, "
            "~1:40:02-2:53:32), but overlap-check against this PDF found the refrain ('the place "
            "where the copper was mined') 0 times and the phrase 'juharim' 0 times in the PDF; the "
            "PDF at 1:40:00 is about Capernaum, different text; the report's tail timestamps "
            "1:40:07, 1:41:05, 1:41:11, 1:41:17, 2:00:04, 2:50:32, 2:50:40 are ABSENT from the PDF; "
            "and the #63 tail shares its opening text with the #65 tail (different videos, same "
            "text) — conclusive it was not read from this panel. The tail is NOT used here. A clean "
            "tail re-read is delegated to the next browser task. Counts above are from the PDF itself."),
    "064": ("- TAIL READ REJECTED: the browser task returned a tail read (an 'ogom script' litany, "
            "~1:40:02-2:57:32), but overlap-check against this PDF found 1:40:03 exact and then "
            "1:40:15 a SUBSTANTIVE diff (PDF: 'bravo is the barber of the swan knights' vs report: "
            "'like wow these people look at this you got the ogom script in this part'); the litany "
            "'the ogom script is in [country]' appears 0 times in the PDF; the report's tail "
            "timestamps 1:40:23, 1:41:00, 1:42:48 are absent; and the tail's middle is unquoted in "
            "the report, compressed as 'the panel continued with the same pattern'. The tail is NOT "
            "used here. A clean tail re-read is delegated to the next browser task. CHAPTER LIST: "
            "the report's 103-chapter list is REJECTED — nearly all mechanical 'The Queen of "
            "Sheba's [noun]' titles; the PDF has 101 chapters (98 built + ch54/ch81/ch99 restored) "
            "with topical titles; only ch1 (0:01) and ch2 (0:59) match. The PDF governs. Counts above "
            "are from the PDF itself."),
    "065": ("- TAIL READ REJECTED: the browser task returned a tail read (a 'copper-mines' cycle, "
            "~1:40:02-2:56:27), but overlap-check against this PDF found the refrain ('the place "
            "where the copper was mined') 0 times and the phrase 'juharim' 0 times in the PDF; "
            "1:40:06 shares the opening ('rodons rhoda is an area') but the report's version is "
            "truncated and the report's timestamps 1:40:13, 1:40:22, 1:41:18, 1:41:25, 1:41:33 are "
            "absent; the PDF at 1:40:00 is about Rhoda and the four corners, different text; and "
            "the #65 tail shares its opening text with the #63 tail (different videos, same text) — "
            "conclusive it was not read from this panel. The tail is NOT used here. A clean tail "
            "re-read is delegated to the next browser task. CHAPTER LIST: the report's 35-chapter "
            "list is REJECTED — nearly all mechanical 'The Queen of Heaven's [noun]' titles; the "
            "PDF has 35 chapters (34 built + ch3 restored) with topical titles; only ch1 (0:01) "
            "matches. The PDF governs. Counts above are from the PDF itself."),
}

def split_merged(lines, ts_a, text_a, ts_b, text_b_core, text_b_tail=""):
    """Replace the single merged line for ts_a with two segment lines.
    The merged line is `ts_a text_a Skip text_b_core navigation ts_b
    text_b_tail` (or with the ts_b token before 'Skip', as in #65 1:25:33);
    the tail is the continuation after the ts_b token, which belongs to
    segment B. The full B text is text_b_core + ' ' + text_b_tail."""
    text_b = (text_b_core + " " + text_b_tail).strip() if text_b_tail else text_b_core
    found = False
    out = []
    for line in lines:
        if line.startswith(ts_a + " ") and "Skip" in line and "navigation" in line and not found:
            assert text_a in line, f"split {ts_a}: expected A text not in line: {line[:120]!r}"
            assert text_b_core in line, f"split {ts_a}: expected B text not in line: {line[:120]!r}"
            if text_b_tail:
                assert line.rstrip().endswith(text_b_tail), \
                    f"split {ts_a}: expected tail {text_b_tail!r} at end of line: {line[:120]!r}"
            out.append(f"{ts_a} {text_a}")
            out.append(f"{ts_b} {text_b}")
            found = True
        else:
            out.append(line)
    assert found, f"split {ts_a}: merged line not found"
    return out

def strip_token_only(lines, ts, needle, replacement, check_text):
    """Strip the 'Skip ... navigation' chrome from a segment line that has
    no second timestamp; the continuation text (replacement) stays."""
    found = False
    out = []
    for line in lines:
        if line.startswith(ts + " ") and needle in line and not found:
            assert check_text in line, f"token-only {ts}: expected text not in line: {line[:120]!r}"
            out.append(line.replace(needle, replacement))
            found = True
        else:
            out.append(line)
    assert found, f"token-only {ts}: line not found"
    return out

def restore_chapter(lines, seg_ts, chrome, ch_num, title, first_ts):
    """Strip the mangled heading chrome from the seg_ts segment line and
    insert the chapter heading before the first_ts segment."""
    found_chrome = found_first = False
    out = []
    for line in lines:
        if line.startswith(seg_ts + " ") and chrome in line and not found_chrome:
            out.append(line.replace(chrome, "").rstrip())
            found_chrome = True
        elif line.startswith(first_ts + " ") and not found_first:
            out.append(f"## Chapter {ch_num}: {title} ({first_ts})")
            out.append(line)
            found_first = True
        else:
            out.append(line)
    assert found_chrome, f"ch{ch_num}: chrome not found on {seg_ts} line"
    assert found_first, f"ch{ch_num}: first segment {first_ts} not found"
    return out

def strip_heading_bleed(lines, ch_num, title):
    found = False
    out = []
    for line in lines:
        m = re.match(rf'^## Chapter {ch_num}: {re.escape(title)}\s+Sign in \((\d{{1,2}}:\d{{2}}(?::\d{{2}})?)\)\s*$', line)
        if m and not found:
            out.append(f"## Chapter {ch_num}: {title} ({m.group(1)})")
            found = True
        else:
            out.append(line)
    assert found, f"ch{ch_num}: heading with 'Sign in' bleed not found"
    return out

def repair_one(fname, n, pdf_segs, first_seg, last_seg, expected_chapters,
               expected_total, repair_note):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    assert CC_LINE in text, f"{fname}: CC line missing — it STANDS for this batch"
    assert "transcript_status: PARTIAL" in text, f"{fname}: not PARTIAL"
    assert "2026-11-27 00:31-00:54 PST" in text, f"{fname}: stale window not found"
    assert "fetched_date: 2026-11-27" in text, f"{fname}: stale fetched_date not found"
    assert STALE_SUMMARY in text, f"{fname}: stale summary note not found"
    segs = seg_lines(text)
    assert len(segs) == pdf_segs, f"{fname}: expected {pdf_segs} PDF segs, got {len(segs)}"
    assert segs[0][0] == first_seg and segs[-1][0] == last_seg, \
        f"{fname}: first/last {segs[0][0]}/{segs[-1][0]} != {first_seg}/{last_seg}"
    lines = text.splitlines()

    # Header fixes.
    lines = [l.replace("2026-11-27 00:31-00:54 PST", WINDOW) for l in lines]
    lines = [l.replace("fetched_date: 2026-11-27", "fetched_date: 2026-11-29") for l in lines]
    lines = [TAIL_NOTES[n] if l == STALE_SUMMARY else l for l in lines]
    # Repair note appended after the tail note.
    idx = next(i for i, l in enumerate(lines) if l.startswith("- TAIL READ REJECTED"))
    lines.insert(idx + 1, repair_note)

    # Body fixes per file.
    if n == "063":
        lines = split_merged(lines, "2:36:13",
            "to make her evil but what really went down it says she wanted equality but maybe she understood that it's a",
            "2:36:21",
            "frame of shape or connection i mean how does the real story go could it be possible that this lilith has")
        lines = split_merged(lines, "2:48:24",
            "the sabbath is the sheba and the sheba is the daughter of the oath",
            "2:48:31",
            "these are the daughters keeping the cold we're talking the cold not hindu mythology they're keeping the cold and the cold",
            "is")
    elif n == "064":
        lines = restore_chapter(lines, "1:27:49",
            " Chapter Skip 54: Guy wood and syphilis navigation", 54, "Guy wood and syphilis", "1:27:58")
        lines = restore_chapter(lines, "2:16:29",
            " Chapter Skip 81: Tauranian Race navigation", 81, "Tauranian Race", "2:16:38")
        lines = restore_chapter(lines, "2:48:59",
            " Chapter Skip 99: Shibola and Shambala navigation", 99, "Shibola and Shambala", "2:49:07")
        lines = strip_heading_bleed(lines, 78, "King of the Earth")
        lines = strip_heading_bleed(lines, 87, "Seven Cities Legend")
        lines = strip_heading_bleed(lines, 96, "Shambala")
    elif n == "065":
        lines = restore_chapter(lines, "3:18",
            " Chapter Skip 3: Roots of power and faith navigation", 3, "Roots of power and faith", "3:28")
        lines = split_merged(lines, "1:25:33",
            "between a period of time which you have a sequence of roman rulers and then a period of time more than 300 years later in which you",
            "1:25:41",
            "have another sequence of roman roman emperors now let's start here with augustus okay he reigns for 41 years and")
        lines = strip_token_only(lines, "1:29:11",
            " Skip to me all navigation", " to me all", "lego like really nailed down")
        lines = split_merged(lines, "1:33:02",
            "of the swan knights templar",
            "1:33:22",
            "what happens when you add this time back to kill you the son of david what happens to david")
        lines = split_merged(lines, "1:52:13",
            "one time for your mind bone so when we talking antion and we're talking you know i mean solomon the builder and so vanessa texas the toltecs",
            "1:52:22",
            "and where it's all happening at and where it's all happening from")
        lines = strip_heading_bleed(lines, 2, "Queen mother archetypes")
        lines = strip_heading_bleed(lines, 33, "Prophecy and humility")

    body = "\n".join(lines) + "\n"
    # Update the segments count line to the post-repair total.
    body, nsub = re.subn(r'(?m)^segments: \d+ \(verified by count from the saved panel PDF; panel text only, [^)]+\)$',
        f"segments: {expected_total} (verified by count from the saved panel PDF; panel text only, {first_seg}–{last_seg}; repaired {WINDOW})",
        body, count=1)
    assert nsub == 1, f"{fname}: segments line not replaced"
    final = seg_lines(body)
    assert len(final) == expected_total, f"{fname}: final count {len(final)} != {expected_total}"
    assert final[0][0] == first_seg and final[-1][0] == last_seg, \
        f"{fname}: first/last changed {final[0][0]}/{final[-1][0]}"
    check_nondecreasing(final, fname)
    ch = chapters(body)
    assert ch == expected_chapters, f"{fname}: chapters mismatch:\n got {ch}\n want {expected_chapters}"
    # Chrome check: segment lines only — the repair note and tail note
    # legitimately NAME the 'Skip navigation' chrome, so the whole-body
    # check would false-trip on the note text itself (caught 2026-11-29:
    # the unpatched assert failed on #063 with the splits already done).
    seg_body = [l for l in body.splitlines()
                if re.match(r'^\d{1,2}:\d{2}(?::\d{2})? ', l)]
    assert not any("Skip" in l or "navigation" in l for l in seg_body), \
        f"{fname}: Skip/navigation chrome remains in segments"
    assert "Sign in" not in "\n".join(l for l in body.splitlines() if l.startswith("## Chapter")), \
        f"{fname}: 'Sign in' bleed remains in a chapter heading"
    assert CC_LINE in body, f"{fname}: CC line missing after repair"
    assert "2026-11-27 00:31-00:54 PST" not in body and "fetched_date: 2026-11-27" not in body, \
        f"{fname}: stale boilerplate remains"
    open(path, "w").write(body)
    bleed = sum(1 for l in body.splitlines() if "Sign in" in l)
    print(f"{fname}: {pdf_segs} -> {expected_total} segs, {len(ch)} chapters, first {first_seg} last {last_seg} OK, 'Sign in' lines now {bleed}")

repair_one("063_oIPiupaTLAk.txt", "063", 1321, "0:00", "2:50:41", CH63, 1323,
    "- Repair 2026-11-29: 2 merged lines split (2:36:13/2:36:21, 2:48:24/2:48:31 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 39 occurrences in segments remain (pj-signin-bleed).")
repair_one("064_0gXtnwc3iug.txt", "064", 1316, "0:01", "2:54:34", CH64, 1316,
    "- Repair 2026-11-29: 3 missing chapters restored (ch54 'Guy wood and syphilis' 1:27:58, ch81 'Tauranian Race' 2:16:38, ch99 'Shibola and Shambala' 2:49:07 — headings mangled into the 1:27:49 / 2:16:29 / 2:48:59 segment lines, same class as the #54 ch12 / #62 ch5 restores); heading 'Sign in' bleed stripped from ch78 'King of the Earth', ch87 'Seven Cities Legend', ch96 'Shambala' (PDF titles only — the report's 103-chapter list is REJECTED, see the tail note); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 39 occurrences in segments remain (pj-signin-bleed).")
repair_one("065_xrHSgSncWV8.txt", "065", 1227, "0:01", "2:53:21", CH65, 1230,
    "- Repair 2026-11-29: 1 missing chapter restored (ch3 'Roots of power and faith' 3:28 — heading mangled into the 3:18 segment line); 3 merged lines split (1:25:33/1:25:41, 1:33:02/1:33:22, 1:52:13/1:52:22) + 1 token-only strip (1:29:11 'Skip ... navigation' with no second timestamp, the continuation 'to me all' kept on the 1:29:11 line); heading 'Sign in' bleed stripped from ch2 'Queen mother archetypes' and ch33 'Prophecy and humility' (PDF titles only — the report's 35-chapter list is REJECTED, see the tail note); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 37 occurrences in segments remain (pj-signin-bleed).")
print("REPAIR 063-065 OK")
