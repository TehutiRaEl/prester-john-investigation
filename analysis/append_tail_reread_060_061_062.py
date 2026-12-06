#!/usr/bin/env python3
"""Append the CLEAN live-panel tail re-reads for #060, #061, #062
(browser task ran 2026-11-29 04:31-04:42 PST, measured) to the REPAIRED
partial files. These re-reads REPLACE the REJECTED tail reads
(analysis/tails/060_tail.json etc., marked REJECTED) — do not confuse
the two. The re-reads were overlap-verified against the PDFs by
analysis/overlap_reread_060_062.py before this append.

Order: build -> repair -> append. The repair already ran
(analysis/repair_060_062.py), so this script asserts POST-REPAIR counts
and post-repair overlap.

CC LINE STANDS on all three: the PDF-run report establishes the reading
('the CC button reads "Subtitles/closed captions unavailable" on every
video'). This script asserts the CC line is PRESENT.

#060: 1510 PDF + 25 tail (3:36:41-3:40:18) = 1535. Overlap 4 — 1 exact
      (anchor 3:36:32) + 3 MISSING (pre-anchor 3:36:00/3:36:13/3:36:21:
      their text appears NOWHERE in the PDF; the PDF has different
      segments at 3:35:58/3:36:06/3:36:16/3:36:24; the PDF governs and
      those 3 segments are NOT used). No seam: the anchor is the last
      PDF segment, the tail starts 9s later (3:36:41).
#061: 1347 PDF + 27 tail (3:07:36-3:13:28) = 1374. Overlap 1 — anchor
      3:07:28 exact. The closing three segments match the closing words
      of the REJECTED tail read at corrected timestamps — NOT independent
      corroboration (same task family, rejected as a whole).
#062: 764 PDF + 16 tail (1:44:11-1:46:12) = 780. Overlap 1 — anchor
      1:44:04 exact (raw scratch line 1770). The final two segments match
      the REJECTED tail read's finals exactly — NOT independent
      corroboration. The task flagged an earlier-looking different closing
      sequence after 1:45:17; it re-queried the live panel (no match) and
      the verified live-panel version is reported here.
The PDF governs for the overlap region; the tail text is used ONLY for
segments after the PDF cutoff.

This version handles the builder's footer correctly (the PARTIAL footer
line is removed and "--- END OF TRANSCRIPT ---" is appended at the very
end) and replaces the whole transcript_status line. Caption gaps below
are computed from the final files (timestamp jumps >20s), not copied
from any report.

Run ONCE. Asserts PARTIAL status, repaired counts, first/last tail
segments, and overlap before appending. Idempotent: an
already-TRANSCRIBED file is verified, not re-appended.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"
CC_LINE = ('- The player CC button read "Subtitles/closed captions unavailable" on this video '
           'while the "Show transcript" panel was present and full — the CC button is NOT a '
           'reliable caption check; the panel is the source of truth.')
PDF_WINDOW = "2026-11-29 04:07-04:16 PST"
TAIL_WINDOW = "2026-11-29 04:31-04:42 PST"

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

def append_one(fname, tailfile, pdf_segs, cutoff, tail_first, tail_last,
               overlap_exact, overlap_total, overlap_substantive, overlap_missing,
               header_notes, expected_gaps):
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
    assert f"caption_source: YouTube \"Show transcript\" panel, English (auto-generated), live browser, {PDF_WINDOW}" in text, f"{fname}: caption_source window not {PDF_WINDOW}"
    assert CC_LINE in text, f"{fname}: CC line missing (repair should have kept it)"
    segs = seg_lines(text)
    assert len(segs) == pdf_segs, f"{fname}: expected {pdf_segs} PDF segs, got {len(segs)}"
    assert segs[-1][0] == cutoff, f"{fname}: expected last PDF seg {cutoff}, got {segs[-1][0]}"
    overlap = [s for s in tail if parse_ts(s[0]) <= parse_ts(cutoff)]
    assert len(overlap) == overlap_total, f"{fname}: overlap total {len(overlap)} != {overlap_total}"
    by_ts = {t: x for t, x in segs}
    exact = trunc = subst = missing = 0
    for ts, tx in overlap:
        if ts not in by_ts:
            missing += 1
            continue
        fx = by_ts[ts]
        if tx == fx:
            exact += 1
        elif fx.startswith(tx) or tx.startswith(fx):
            trunc += 1
        else:
            subst += 1
    assert (exact, subst, missing) == (overlap_exact, overlap_substantive, overlap_missing), \
        f"{fname}: overlap exact {exact} subst {subst} missing {missing} (trunc {trunc}), expected {overlap_exact}/{overlap_substantive}/{overlap_missing}"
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
                  f"segments: {total} ({pdf_segs} verified from the saved panel PDF + {len(beyond)} from the clean live-panel tail re-read, {TAIL_WINDOW}; last segment not independently corroborated)",
                  body, count=1)
    assert nsub == 1, f"{fname}: segments line not replaced"
    body = body.replace(f"last_segment: {cutoff}", f"last_segment: {tail_last}", 1)
    body = re.sub(r'(?m)^- PARTIAL: this file holds only the panel text the printed page rendered.*$',
                  header_notes["tail_note"], body, count=1)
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

append_one("060_vthTNWjK6sA.txt", "060_reread.json", 1510,
           "3:36:32", "3:36:41", "3:40:18", 1, 4, 0, 3,
           {
 "tail_note": "- TAIL (CLEAN RE-READ): 25 segments 3:36:41-3:40:18 from the clean live-panel tail re-read (browser task ran 2026-11-29 04:31-04:42 PST, video paused, panel read from ~3:36:00). This REPLACES the REJECTED tail read (analysis/tails/060_tail.json, marked REJECTED). Overlap anchor 3:36:32 matches the saved panel PDF EXACTLY. The 3 pre-anchor segments (3:36:00, 3:36:13, 3:36:21) do NOT match the PDF — the PDF has segments at 3:35:58, 3:36:06, 3:36:16, 3:36:24 with different text, and the re-read's pre-anchor text ('my naga my naga...') appears NOWHERE in the PDF; the PDF governs the overlap region and those 3 segments are NOT used. The tail text is used ONLY for segments after the PDF cutoff. The 'no no no' line appears 6 times (3:38:31, 3:38:52, 3:39:03, 3:39:11, 3:39:20, 3:39:26), quoted each time as shown. 'i love you' appears twice (3:39:48, 3:39:55). Last segment NOT independently corroborated by a second browser run.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 19:42 -> 20:04 (22s), 29:25 -> 29:47 (22s), 58:15 -> 58:46 (31s), 1:03:10 -> 1:03:41 (31s), 1:16:04 -> 1:16:38 (34s), 1:18:34 -> 1:18:59 (25s), 1:24:23 -> 1:24:48 (25s), 1:33:39 -> 1:34:03 (24s), 1:34:21 -> 1:34:46 (25s), 1:59:24 -> 1:59:47 (23s), 2:06:12 -> 2:06:34 (22s), 2:26:37 -> 2:27:07 (30s), 2:28:50 -> 2:29:27 (37s), 2:30:24 -> 2:31:00 (36s), 2:57:55 -> 2:58:16 (21s), 3:01:04 -> 3:01:33 (29s), 3:08:56 -> 3:09:33 (37s), 3:38:31 -> 3:38:52 (21s); no segment in the PDF or the tail re-read at those points.",
  "- Repair 2026-11-29: 7 merged lines split (3:01/3:09, 15:10/15:19, 1:12:43/1:12:57, 1:55:50/1:56:04, 2:23:53/2:24:01, 2:43:10/2:43:19, 2:48:06/2:48:16 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped) + Chapter 14 heading cleaned of trailing 'Sign in' bleed (report-corroborated title 'Uriah and David'); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 46 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 24, titles AND times match the browser report 24/24. DURATION: the player showed 3:40:26 vs the playlist's 3:40:27 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-09-07, 8,527 views, 328 likes at capture. Last segment 3:40:18 vs 3:40:27 duration — 9 seconds of outro with no captions is normal.",
 ]},
           [("19:42", "20:04", 22), ("29:25", "29:47", 22), ("58:15", "58:46", 31),
            ("1:03:10", "1:03:41", 31), ("1:16:04", "1:16:38", 34), ("1:18:34", "1:18:59", 25),
            ("1:24:23", "1:24:48", 25), ("1:33:39", "1:34:03", 24), ("1:34:21", "1:34:46", 25),
            ("1:59:24", "1:59:47", 23), ("2:06:12", "2:06:34", 22), ("2:26:37", "2:27:07", 30),
            ("2:28:50", "2:29:27", 37), ("2:30:24", "2:31:00", 36), ("2:57:55", "2:58:16", 21),
            ("3:01:04", "3:01:33", 29), ("3:08:56", "3:09:33", 37), ("3:38:31", "3:38:52", 21)])

append_one("061_r7PDZArmusM.txt", "061_reread.json", 1347,
           "3:07:28", "3:07:36", "3:13:28", 1, 1, 0, 0,
           {
 "tail_note": "- TAIL (CLEAN RE-READ): 27 segments 3:07:36-3:13:28 from the clean live-panel tail re-read (browser task ran 2026-11-29 04:31-04:42 PST, video paused, panel read from ~3:07:00). This REPLACES the REJECTED tail read (analysis/tails/061_tail.json, marked REJECTED). Overlap anchor 3:07:28 matches the saved panel PDF EXACTLY. '[__]' is the panel's own redaction placeholder as shown. No line is repeated in this tail. The closing three segments (3:13:14 'hey man i'll see you on the next one man...', 3:13:21 'why shall', 3:13:28 'you') match the closing words of the REJECTED tail read at corrected timestamps — the rejected read had looped the sign-off three times from 3:12:31; the clean re-read shows it once, at the end. That agreement is NOT independent corroboration (same task family, rejected as a whole). Last segment NOT independently corroborated by a second browser run.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 12:25 -> 12:46 (21s), 1:46:15 -> 1:46:38 (23s), 1:52:00 -> 1:52:21 (21s), 1:57:58 -> 1:58:22 (24s), 2:55:18 -> 2:55:42 (24s), 2:56:24 -> 2:56:45 (21s), 3:09:07 -> 3:09:29 (22s), 3:09:56 -> 3:10:24 (28s), 3:10:37 -> 3:11:49 (72s), 3:12:26 -> 3:12:59 (33s); no segment in the PDF or the tail re-read at those points.",
  "- Repair 2026-11-29: 13 merged lines split (11:12/11:20, 24:10/24:20, 31:38/31:46, 1:07:46/1:07:53, 1:16:21/1:16:30, 1:20:38/1:20:46, 1:38:23/1:38:30, 1:42:21/1:42:28, 2:23:59/2:24:12, 2:33:16/2:33:25, 2:37:48/2:37:58, 2:41:59/2:42:07, 2:59:54/3:00:01 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped) + 2 token-only strips (54:33, 1:29:38); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 43 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 10, titles AND times match the browser report 10/10. DURATION: the player showed 3:13:29 vs the playlist's 3:13:30 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-09-29, 6,693 views, 360 likes at capture. Last segment 3:13:28 vs 3:13:30 duration — 2 seconds of outro with no captions is normal.",
 ]},
           [("12:25", "12:46", 21), ("1:46:15", "1:46:38", 23), ("1:52:00", "1:52:21", 21),
            ("1:57:58", "1:58:22", 24), ("2:55:18", "2:55:42", 24), ("2:56:24", "2:56:45", 21),
            ("3:09:07", "3:09:29", 22), ("3:09:56", "3:10:24", 28), ("3:10:37", "3:11:49", 72),
            ("3:12:26", "3:12:59", 33)])

append_one("062_PUZT8SqM-vE.txt", "062_reread.json", 764,
           "1:44:04", "1:44:11", "1:46:12", 1, 1, 0, 0,
           {
 "tail_note": "- TAIL (CLEAN RE-READ): 16 segments 1:44:11-1:46:12 from the clean live-panel tail re-read (browser task ran 2026-11-29 04:31-04:42 PST, video paused, panel read from ~1:43:30). This REPLACES the REJECTED tail read (analysis/tails/062_tail.json, marked REJECTED). Overlap anchor 1:44:04 is EXACT — the re-read's segment matches the saved panel PDF's 1:44:04 verbatim (raw scratch line 1770). The final two segments (1:46:06 'we got that map from the british museum...', 1:46:12 'we making a dismount') match the REJECTED tail read's finals exactly — the rejected read's refrain was false, but its closing two segments were genuine; that agreement is NOT independent corroboration. DISCREPANCY FLAGGED BY THE TASK: an earlier full-panel view of this video appeared to show a different set of closing lines after 1:45:17 (a 'digging / noggin / victory lap / we did it again / i appreciate y'all' sequence); the task re-queried the live panel for that wording (no match) and inspected every tail element individually — the live panel consistently shows the 'kingdoms of president john' sequence quoted here. The verified live-panel version is reported, not the earlier-looking one. Last segment NOT independently corroborated by a second browser run.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 12:02 -> 12:35 (33s), 12:35 -> 12:58 (23s), 13:24 -> 13:46 (22s), 13:54 -> 14:15 (21s); no segment in the PDF or the tail re-read at those points.",
  "- Repair 2026-11-29: 4 merged lines split (2:29/2:37, 9:46/9:53, 1:26:37/1:26:46, 1:38:56/1:39:04 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped) + Chapter 5 heading restored (mangled into the 6:10 segment line with the 'Skip navigation' link interleaved; time first-segment-derived 6:18, matches the report exactly — same class as the #54 ch12 restore) + Chapter 16 heading cleaned of trailing 'Sign in' bleed (report-corroborated title 'Law and land'); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 25 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 24, titles AND times match the browser report 24/24. DURATION: the player showed 1:46:14 vs the playlist's 1:46:15 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-10-01, 5,141 views, 257 likes at capture. Last segment 1:46:12 vs 1:46:15 duration — 3 seconds of outro with no captions is normal.",
 ]},
           [("12:02", "12:35", 33), ("12:35", "12:58", 23), ("13:24", "13:46", 22),
            ("13:54", "14:15", 21)])

print("APPEND OK")
