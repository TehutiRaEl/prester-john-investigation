#!/usr/bin/env python3
"""Append the live-panel tails for #057, #058, #059 (browser task ran
2026-11-29 03:44-03:53 PST, measured) to the REPAIRED partial files.

Order: build -> repair -> append (the #14/#15 resolved order). The repair
already ran (analysis/repair_057_059.py), so this script asserts
POST-REPAIR counts and post-repair overlap.

CC LINE STANDS on all three: this run's report establishes the reading
('In every video the player CC button reads "Subtitles/closed captions
unavailable"'). This script asserts the CC line is PRESENT.

#057: 1350 PDF + 25 tail (3:06:22-3:09:30) = 1375. Overlap 3 — 1 exact,
      1 truncation (3:06:14, tail-fuller), 1 SUBSTANTIVE (3:05:58: the
      tail starts 'you must keep the co...' while the file starts 'must
      keep the co...' — a segment-boundary word shift: the file's 3:05:50
      ends '...seek Allah and you'; the PDF governs). Seam 3:06:14-3:06:22 (8s).
#058: 1409 PDF + 9 tail (3:25:55-3:26:55) = 1418. Overlap 0 — the report
      gives NO verbatim text at/near the cutoff (its 1:39:58 and 3:25:48
      entries are placeholders, '[see PDF f2]'). The finals rest on the
      report's statement that they were 'verified in full by element read'
      and on the seam; a follow-up panel re-read is delegated to
      corroborate them. SEAM HOLE 3:24:04-3:25:55 (111s): the report's
      3:25:48 placeholder claims the text is in the PDF, but the PDF's
      actual last segment is 3:24:04 (verified in the raw extraction —
      the print ends and the comments begin). Recorded, NOT filled.
#059: 1380 PDF + 7 tail (3:18:08-3:18:57) = 1387. Overlap 0 — same
      situation as #058 (finals only, 'verified in full by element
      read'; follow-up re-read delegated). SEAM HOLE 3:15:55-3:18:08
      (133s). Recorded, NOT filled.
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
TAIL_WINDOW = "2026-11-29 03:44-03:53 PST"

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

append_one("057_Ld6Yck9wLaw.txt", "057_tail.json", 1350, "2026-11-29 03:44-03:53 PST",
           "3:06:14", "3:06:22", "3:09:30", 1, 3, 1,
           {
 "tail_note": "- TAIL: 25 segments 3:06:22-3:09:30 from the live-panel tail read (same browser run as the PDF, 2026-11-29 03:44-03:53 PST). Tail text verified against the PDF-verified overlap (from ~1:40:00): 3 overlap segments — 1 exact, 1 truncation (3:06:14, tail-fuller), 1 SUBSTANTIVE (3:05:58: the tail starts 'you must keep the co...' while the file starts 'must keep the co...' — a segment-boundary word shift, the file's 3:05:50 ends '...seek Allah and you'; the PDF governs, same class as #54's 1:41:41). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report. Seam 3:06:14-3:06:22 (8s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:01) and last segment (3:09:30 'soul we almost there you're shallow wha keep surfing the wave') match this file. The panel print renders only part of the transcript (to 3:06:14), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 32:25 -> 32:46 (21s), 36:19 -> 36:46 (27s), 1:32:58 -> 1:33:40 (42s), 1:42:05 -> 1:42:36 (31s), 2:08:15 -> 2:08:40 (25s); no segment in the PDF or the tail read at those points.",
  "- Repair 2026-11-29: 1 merged line split (7:42/7:50 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped) + 2 token-only strips (44:05 'navigation Skip' at line end; 2:20:47 'Skip navigation' mid-segment); Chapter 13 heading cleaned of trailing 'Sign in' bleed (report-corroborated title); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 40 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 20, titles AND times match the browser report 20/20. DURATION: the player showed 3:09:36 vs the playlist's 3:09:37 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-06-09, 8,280 views, 389 likes at capture. Last segment 3:09:30 vs 3:09:37 duration — 7 seconds of outro with no captions is normal.",
 ]},
           [("32:25", "32:46", 21), ("36:19", "36:46", 27), ("1:32:58", "1:33:40", 42),
            ("1:42:05", "1:42:36", 31), ("2:08:15", "2:08:40", 25)])

append_one("058_oUJt2Dgy-Ps.txt", "058_tail.json", 1409, "2026-11-29 03:44-03:53 PST",
           "3:24:04", "3:25:55", "3:26:55", 0, 0, 0,
           {
 "tail_note": "- TAIL: 9 segments 3:25:55-3:26:55 from the live-panel tail read (same browser run as the PDF, 2026-11-29 03:44-03:53 PST). OVERLAP = 0 segments: the report gives NO verbatim text at/near the PDF cutoff (its 1:39:58 and 3:25:48 entries are placeholders, '[see PDF f2]'); the finals rest on the report's statement that they were 'verified in full by element read' and on the seam. A follow-up panel re-read is delegated to corroborate them. SEAM HOLE 3:24:04-3:25:55 (111s): the report's 3:25:48 placeholder claims the text is in the PDF, but the PDF's actual last segment is 3:24:04 (verified in the raw extraction — the print ends and the comments begin). Segments likely exist in this stretch that neither source captured — recorded, NOT filled. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:07) and last segment (3:26:55 'surfing away with you pure water flowing keep the fire burning all praise our creator') match this file. The panel print renders only part of the transcript (to 3:24:04), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 2:33 -> 2:57 (24s), 6:09 -> 6:34 (25s), 42:53 -> 43:19 (26s), 45:30 -> 45:56 (26s), 48:14 -> 48:36 (22s), 50:45 -> 51:06 (21s), 1:16:53 -> 1:17:15 (22s), 1:17:15 -> 1:18:14 (59s), 1:18:32 -> 1:18:53 (21s), 1:36:22 -> 1:36:43 (21s), 1:46:31 -> 1:46:56 (25s), 1:55:44 -> 1:56:06 (22s), 2:19:34 -> 2:19:58 (24s), 2:32:58 -> 2:33:24 (26s), 2:37:24 -> 2:37:53 (29s), 2:46:30 -> 2:46:51 (21s), 2:46:51 -> 2:47:17 (26s), 2:47:28 -> 2:48:02 (34s), 2:50:29 -> 2:50:50 (21s), 3:24:04 -> 3:25:55 (111s, the seam hole — see the tail note); no segment in the PDF or the tail read at those points.",
  "- Repair 2026-11-29: 1 merged line split (3:07:16/3:07:24 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped) + 1 token-only strip (52:26 'Skip for navigation' at line end, the continuation 'for' kept); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 41 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 17, titles AND times match the browser report 17/17. DURATION: the player showed 3:27:09 vs the playlist's 3:27:10 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-08-31, 6,741 views, 307 likes at capture. Last segment 3:26:55 vs 3:27:10 duration — 15 seconds of outro with no captions is normal.",
 ]},
           [("2:33", "2:57", 24), ("6:09", "6:34", 25), ("42:53", "43:19", 26),
            ("45:30", "45:56", 26), ("48:14", "48:36", 22), ("50:45", "51:06", 21),
            ("1:16:53", "1:17:15", 22), ("1:17:15", "1:18:14", 59), ("1:18:32", "1:18:53", 21),
            ("1:36:22", "1:36:43", 21), ("1:46:31", "1:46:56", 25), ("1:55:44", "1:56:06", 22),
            ("2:19:34", "2:19:58", 24), ("2:32:58", "2:33:24", 26), ("2:37:24", "2:37:53", 29),
            ("2:46:30", "2:46:51", 21), ("2:46:51", "2:47:17", 26), ("2:47:28", "2:48:02", 34),
            ("2:50:29", "2:50:50", 21), ("3:24:04", "3:25:55", 111)])

append_one("059_ZCKaPwnDxpc.txt", "059_tail.json", 1380, "2026-11-29 03:44-03:53 PST",
           "3:15:55", "3:18:08", "3:18:57", 0, 0, 0,
           {
 "tail_note": "- TAIL: 7 segments 3:18:08-3:18:57 from the live-panel tail read (same browser run as the PDF, 2026-11-29 03:44-03:53 PST). OVERLAP = 0 segments: the report gives NO verbatim text at/near the PDF cutoff (finals only); the finals rest on the report's statement that they were 'verified in full by element read' and on the seam. A follow-up panel re-read is delegated to corroborate them. SEAM HOLE 3:15:55-3:18:08 (133s): segments likely exist in this stretch that neither source captured — recorded, NOT filled. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:02) and last segment (3:18:57 'john 59 man we did it again my nagas presta john 59 all day') match this file. The panel print renders only part of the transcript (to 3:15:55), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 33:38 -> 34:22 (44s), 1:01:42 -> 1:02:04 (22s), 1:11:27 -> 1:11:53 (26s), 1:37:04 -> 1:37:36 (32s), 1:45:34 -> 1:45:57 (23s), 1:48:48 -> 1:49:26 (38s), 1:52:31 -> 1:52:53 (22s), 2:07:55 -> 2:08:21 (26s), 2:09:43 -> 2:10:08 (25s), 3:09:46 -> 3:10:20 (34s), 3:15:55 -> 3:18:08 (133s, the seam hole — see the tail note); no segment in the PDF or the tail read at those points.",
  "- Repair 2026-11-29: 6 merged lines split (6:22/6:29, 10:03/10:12, 13:51/13:58, 21:41/21:50, 1:15:20/1:15:36, 1:39:17/1:39:24 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped) + 3 token-only strips (34:31, 1:05:34, 2:53:16 — continuation word + 'navigation' on one line, same pattern as #58 52:26); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 42 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 38, titles 38/38 and times 37/38 — Chapter 27 is 2:00:49 in the PDF (raw line 1875: the first segment under the heading) vs 2:02:49 in the report; the PDF governs and the report's time is recorded as uncorroborated, not used. DURATION: the player showed 3:19:10 vs the playlist's 3:19:11 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-09-02, 5,689 views, 272 likes at capture. Last segment 3:18:57 vs 3:19:11 duration — 14 seconds of outro with no captions is normal.",
 ]},
           [("33:38", "34:22", 44), ("1:01:42", "1:02:04", 22), ("1:11:27", "1:11:53", 26),
            ("1:37:04", "1:37:36", 32), ("1:45:34", "1:45:57", 23), ("1:48:48", "1:49:26", 38),
            ("1:52:31", "1:52:53", 22), ("2:07:55", "2:08:21", 26), ("2:09:43", "2:10:08", 25),
            ("3:09:46", "3:10:20", 34), ("3:15:55", "3:18:08", 133)])

print("APPEND OK")
