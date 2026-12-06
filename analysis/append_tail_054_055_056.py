#!/usr/bin/env python3
"""Append the live-panel tails for #054, #055, #056 (browser task ran
2026-11-29 03:32-03:38 PST, measured) to the REPAIRED partial files.

Order: build -> repair -> append (the #14/#15 resolved order). The repair
already ran (analysis/repair_054_056.py), so this script asserts
POST-REPAIR counts and post-repair overlap.

DIFFERENCE from the #051-#053 append: the CC-button boilerplate STANDS
here — this run's report establishes the reading ('on first load / paused
view, all three players showed the CC control labelled "Subtitles/closed
captions unavailable"'). This script asserts the CC line is PRESENT.

#054: 757 PDF + 12 tail (1:44:14-1:45:44) = 769. Overlap 32 — 29 exact,
      2 truncations, 1 SUBSTANTIVE (1:41:41: tail '...interesting right'
      vs file '...interesting you got cafe'; PDF governs, same class as
      #43's one-token diff). Seam 1:44:05-1:44:14 (9s).
#055: 993 PDF + 8 tail (2:14:21-2:15:23) = 1001. Overlap 9 — 8 exact,
      1 truncation (1:40:49). The report's 1:41:06/1:41:15/1:41:23 segments
      were EXCLUDED from the tail JSON: their text appears NOWHERE in the
      saved panel PDF (the PDF has different segments at 1:41:05/1:41:12/
      1:41:20); the PDF governs the overlap region. Seam 2:13:36-2:14:21
      (45s) is a COVERAGE HOLE — the PDF print ends at 2:13:36, not
      2:14:13 as the report's bracket claims; a follow-up panel re-read
      is planned to fill it. Recorded, not filled.
#056: 1278 PDF + 10 tail (2:55:32-2:56:42) = 1288. Overlap 15/15 exact.
      Seam 2:55:08-2:55:32 (24s) is a COVERAGE HOLE — the PDF print ends
      at 2:55:08, not 2:55:25 as the report's bracket claims; a follow-up
      panel re-read is planned to fill it. Recorded, not filled.
The PDF governs for the overlap region; the tail text is used ONLY for
segments after the PDF cutoff. Final segments use the fuller wording
visible in the panel screenshot at the bottom, per the report.

This version handles the builder's footer correctly (the PARTIAL footer
line is removed and "--- END OF TRANSCRIPT ---" is appended at the very
end) and replaces the whole transcript_status line. Caption gaps below
are computed from the final files (timestamp jumps >20s), not copied
from any report. The seam holes ARE in the gap lists (they are real
>20s jumps in the final files).

Run ONCE. Asserts PARTIAL status, repaired counts, first/last tail
segments, and overlap before appending. Idempotent: an
already-TRANSCRIBED file is verified, not re-appended.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"
CC_LINE = ('- The player CC button read "Subtitles/closed captions unavailable" on this video '
           'while the "Show transcript" panel was present and full — the CC button is NOT a '
           'reliable caption check; the panel is the source of truth.')
TAIL_WINDOW = "2026-11-29 03:32-03:38 PST"

def parse_ts(s):
    p = [int(x) for x in s.split(':')]
    return p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1]

def fmt(s):
    h = s // 3600; m = (s % 3600) // 60; sec = s % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"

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

def caption_gaps(segs):
    ts = [parse_ts(t) for t, _ in segs]
    return [(fmt(a), fmt(b), b - a) for a, b in zip(ts, ts[1:]) if b - a > 20]

def append_one(fname, tailfile, pdf_segs, pdf_window, cutoff, tail_first, tail_last,
               overlap_exact, overlap_total, overlap_substantive, header_notes,
               expected_gaps):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    tail = [(s['ts'], s['text']) for s in json.load(open(f"{BASE}/analysis/tails/{tailfile}"))['tail']]
    beyond = [s for s in tail if parse_ts(s[0]) > parse_ts(cutoff)]
    total = pdf_segs + len(beyond)
    if "transcript_status: TRANSCRIBED" in text:
        final = seg_lines(text)
        assert len(final) == total, f"{fname}: already-appended count {len(final)} != {total}"
        assert final[-1][0] == tail_last, f"{fname}: already-appended last {final[-1][0]} != {tail_last}"
        check_nondecreasing(final, fname)
        assert "PARTIAL" not in text, f"{fname}: PARTIAL still present"
        assert CC_LINE in text, f"{fname}: CC line missing (it stands for this batch)"
        assert text.rstrip("\n").endswith("--- END OF TRANSCRIPT ---"), f"{fname}: footer not at end"
        assert caption_gaps(final) == expected_gaps, f"{fname}: gaps changed {caption_gaps(final)}"
        print(f"{fname}: already appended, verified {total} segs, 0:??-{tail_last} OK")
        return
    assert "transcript_status: PARTIAL" in text, f"{fname}: not PARTIAL, refusing (append may already have landed)"
    assert f"caption_source: YouTube \"Show transcript\" panel, English (auto-generated), live browser, {pdf_window}" in text, f"{fname}: caption_source window not {pdf_window}"
    assert CC_LINE in text, f"{fname}: CC line missing (repair should have kept it)"
    segs = seg_lines(text)
    assert len(segs) == pdf_segs, f"{fname}: expected {pdf_segs} PDF segs, got {len(segs)}"
    assert segs[-1][0] == cutoff, f"{fname}: expected last PDF seg {cutoff}, got {segs[-1][0]}"
    overlap = [s for s in tail if parse_ts(s[0]) <= parse_ts(cutoff)]
    assert len(overlap) == overlap_total, f"{fname}: overlap total {len(overlap)} != {overlap_total}"
    by_ts = {t: x for t, x in segs}
    exact = trunc = subst = 0
    for ts, tx in overlap:
        fx = by_ts[ts]
        if tx == fx:
            exact += 1
        elif fx.startswith(tx) or tx.startswith(fx):
            trunc += 1
        else:
            subst += 1
    assert (exact, subst) == (overlap_exact, overlap_substantive), \
        f"{fname}: overlap exact {exact} subst {subst} (trunc {trunc}), expected {overlap_exact}/{overlap_substantive}"
    assert beyond[0][0] == tail_first and beyond[-1][0] == tail_last, \
        f"{fname}: beyond tail {beyond[0][0]}->{beyond[-1][0]}, expected {tail_first}->{tail_last}"
    check_nondecreasing(segs + beyond, fname)
    partial_footer = "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---\n"
    assert text.count(partial_footer) == 1, f"{fname}: PARTIAL footer not found uniquely"
    text = text.replace(partial_footer, "", 1)
    body = text.rstrip("\n") + "\n" + "\n".join(f"{ts} {tx}" for ts, tx in beyond) + "\n--- END OF TRANSCRIPT ---\n"
    body = re.sub(r'(?m)^transcript_status: PARTIAL.*$',
                  "transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)",
                  body, count=1)
    body, nsub = re.subn(r'(?m)^segments: \d+ \(verified by count from the saved panel PDF; panel text only, [^)]+\)$',
                  f"segments: {total} ({pdf_segs} verified from the saved panel PDF + {len(beyond)} from the live-panel tail read, {TAIL_WINDOW}; single browser run, last segment not independently corroborated)",
                  body, count=1)
    assert nsub == 1, f"{fname}: segments line not replaced"
    body = body.replace(f"last_segment: {cutoff}", f"last_segment: {tail_last}", 1)
    body = re.sub(r'(?m)^- PARTIAL: this file holds only the panel text the printed page rendered.*$',
                  header_notes["tail_note"], body, count=1)
    body = re.sub(r"(?m)^- The browser task quoted no total segment count.*$",
                  header_notes["report_note"], body, count=1)
    assert CC_LINE in body, f"{fname}: CC line missing after append"
    extra = "\n".join(header_notes["extra"])
    body = body.replace(header_notes["tail_note"], header_notes["tail_note"] + "\n" + extra, 1)
    open(path, "w").write(body)
    final_text = open(path).read()
    final = seg_lines(final_text)
    assert len(final) == total, f"{fname}: final count {len(final)} != {total}"
    assert final[-1][0] == tail_last, f"{fname}: final last {final[-1][0]} != {tail_last}"
    check_nondecreasing(final, fname)
    assert "transcript_status: TRANSCRIBED" in final_text
    assert "PARTIAL" not in final_text, f"{fname}: PARTIAL still present"
    assert CC_LINE in final_text, f"{fname}: CC line missing after append"
    assert final_text.rstrip("\n").endswith("--- END OF TRANSCRIPT ---"), f"{fname}: footer not at end"
    assert caption_gaps(final) == expected_gaps, f"{fname}: final gaps {caption_gaps(final)} != expected {expected_gaps}"
    print(f"{fname}: {pdf_segs} + {len(beyond)} = {total} segs, 0:??-{tail_last} OK")

append_one("054_PtmOZ14Xj3Q.txt", "054_tail.json", 757, "2026-11-29 03:32-03:38 PST",
           "1:44:05", "1:44:14", "1:45:44", 29, 32, 1,
           {
 "tail_note": "- TAIL: 12 segments 1:44:14-1:45:44 from the live-panel tail read (same browser run as the PDF, 2026-11-29 03:32-03:38 PST). Tail text verified against the PDF-verified overlap (from ~1:40:00): 32 overlap segments — 29 exact, 2 truncations, 1 SUBSTANTIVE (1:41:41: tail '...isn't that interesting right' vs PDF '...isn't that interesting you got cafe'; the PDF governs, same class as #43's one-token diff). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report. Seam 1:44:05-1:44:14 (9s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:03) and last segment (1:45:44 'a WoW') match this file. The panel print renders only part of the transcript (to 1:44:05), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 1:08:33 -> 1:08:57 (24s), 1:25:32 -> 1:25:53 (21s); no segment in the PDF or the tail read at those points.",
  "- Repair 2026-11-29: Chapter 12 heading restored (mangled into the 46:41 segment line with the 'Skip navigation' link interleaved; time first-segment-derived 46:50, matches the report exactly — same class as the #47 Chapter 16 restore); Chapter 4 heading cleaned of trailing 'Sign in' bleed (report-corroborated title); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. CC note: the report also records that after the transcript panel was open, the CC control showed as pressed ('Subtitles/closed captions keyboard shortcut c') — the 'unavailable' reading is the first-load/paused state. 'Sign in' bleed: 22 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 18, titles AND times match the browser report 18/18. DURATION: the player showed 1:45:47 vs the playlist's 1:45:48 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-05-05, 4,708 views, 214 likes at capture. Last segment 1:45:44 vs 1:45:48 duration — 4 seconds of outro with no captions is normal.",
 ]},
           [("1:08:33", "1:08:57", 24), ("1:25:32", "1:25:53", 21)])

append_one("055_oqFJF6uLsOI.txt", "055_tail.json", 993, "2026-11-29 03:32-03:38 PST",
           "2:13:36", "2:14:21", "2:15:23", 8, 9, 0,
           {
 "tail_note": "- TAIL: 8 segments 2:14:21-2:15:23 from the live-panel tail read (same browser run as the PDF, 2026-11-29 03:32-03:38 PST). Tail text verified against the PDF-verified overlap (head of the tail, 1:39:58-1:40:58): 9 overlap segments — 8 exact, 1 truncation (1:40:49). EXCLUDED from the tail: the report's 1:41:06/1:41:15/1:41:23 segments — their text appears NOWHERE in the saved panel PDF (the PDF has different segments at 1:41:05/1:41:12/1:41:20); the PDF governs the overlap region. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report. SEAM HOLE 2:13:36-2:14:21 (45s): the PDF print ends at 2:13:36, not 2:14:13 as the report's bracket claims; segments likely exist in this stretch that neither source captured — recorded, NOT filled; a follow-up panel re-read is planned. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:14) and last segment (2:15:23 'you') match this file. The panel print renders only part of the transcript (to 2:13:36), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 1:34:23 -> 1:35:02 (39s), 1:36:00 -> 1:36:22 (22s), 1:44:13 -> 1:44:43 (30s), 2:06:59 -> 2:08:08 (69s), 2:13:36 -> 2:14:21 (45s, the seam hole — see the tail note); no segment in the PDF or the tail read at those points.",
  "- Repair 2026-11-29: 2 merged lines split (1:16:09/1:16:15 and 1:28:48/1:28:55 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped) + header segments count corrected 991 -> 993 for the splits; CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 31 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 13, titles AND times match the browser report 13/13. DURATION: the player showed 2:15:25 vs the playlist's 2:15:26 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-05-17, 7,760 views, 357 likes at capture. Last segment 2:15:23 vs 2:15:26 duration — 3 seconds of outro with no captions is normal.",
 ]},
           [("1:34:23", "1:35:02", 39), ("1:36:00", "1:36:22", 22), ("1:44:13", "1:44:43", 30),
            ("2:06:59", "2:08:08", 69), ("2:13:36", "2:14:21", 45)])

append_one("056_4uzIin943Z8.txt", "056_tail.json", 1278, "2026-11-29 03:32-03:38 PST",
           "2:55:08", "2:55:32", "2:56:42", 15, 15, 0,
           {
 "tail_note": "- TAIL: 10 segments 2:55:32-2:56:42 from the live-panel tail read (same browser run as the PDF, 2026-11-29 03:32-03:38 PST). Tail text verified against the PDF-verified overlap (head of the tail, 1:39:55-1:41:59): 15 overlap segments — 15 exact. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report. SEAM HOLE 2:55:08-2:55:32 (24s): the PDF print ends at 2:55:08, not 2:55:25 as the report's bracket claims; segments likely exist in this stretch that neither source captured — recorded, NOT filled; a follow-up panel re-read is planned. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (2:56:42 'wha') match this file. The panel print renders only part of the transcript (to 2:55:08), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 3:37 -> 4:02 (25s), 46:57 -> 47:20 (23s), 48:56 -> 49:20 (24s), 50:37 -> 51:02 (25s), 1:11:58 -> 1:12:20 (22s), 1:35:55 -> 1:36:17 (22s), 1:36:39 -> 1:37:13 (34s), 1:45:30 -> 1:45:56 (26s), 2:08:38 -> 2:09:02 (24s), 2:27:50 -> 2:28:12 (22s), 2:29:57 -> 2:30:21 (24s), 2:34:17 -> 2:34:40 (23s), 2:55:08 -> 2:55:32 (24s, the seam hole — see the tail note); no segment in the PDF or the tail read at those points.",
  "- Repair 2026-11-29: 1 merged line split (1:59:09/1:59:18 — the 'Skip navigation' link was interleaved between the timestamp and its text; tokens stripped) + header segments count corrected 1277 -> 1278 for the split; CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 38 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 10, times match the browser report 10/10; titles 9/10 exact — Chapter 6 is 'The Nestorians and Mongols' in the PDF (kept, the PDF governs) vs 'Nestorians and Mongols' in the report (the report drops the leading 'The'). DURATION: the player showed 2:56:45 vs the playlist's 2:56:46 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-06-01, 6,606 views, 342 likes at capture. Last segment 2:56:42 vs 2:56:46 duration — 4 seconds of outro with no captions is normal.",
 ]},
           [("3:37", "4:02", 25), ("46:57", "47:20", 23), ("48:56", "49:20", 24),
            ("50:37", "51:02", 25), ("1:11:58", "1:12:20", 22), ("1:35:55", "1:36:17", 22),
            ("1:36:39", "1:37:13", 34), ("1:45:30", "1:45:56", 26), ("2:08:38", "2:09:02", 24),
            ("2:27:50", "2:28:12", 22), ("2:29:57", "2:30:21", 24), ("2:34:17", "2:34:40", 23),
            ("2:55:08", "2:55:32", 24)])

print("APPEND OK")
