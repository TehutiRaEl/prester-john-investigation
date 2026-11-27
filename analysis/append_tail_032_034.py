#!/usr/bin/env python3
"""Append the live-panel tails for #032-#034 (browser task ran 2026-11-27
04:04-04:19 PST, measured) to the REPAIRED partial files.

Order: build -> repair -> append (the #14/#15 resolved order). The repair
already ran (analysis/repair_skipnav_032_034.py), so this script asserts
POST-REPAIR counts and post-repair overlap.

#032: 640 PDF + 10 tail (1:31:58-1:33:10) = 650. Overlap 20/21 exact;
      1 diff trivial: 1:31:48 PDF truncates at "...are bridges" vs tail
      "...are bridges of sorts" — PDF governs.
#033: 617 PDF + 11 tail (1:24:06-1:25:39) = 628. Overlap 23/23 exact AFTER
      the repair (21/23 before: the 2 diffs were the 1:22:44 merged line;
      the repair splits it and the tail's 1:22:53 text matches the split
      exactly, corroborating the split direction).
#034: 722 PDF + 9 tail (1:36:28-1:38:14) = 731. Overlap 19/19 exact.

Run ONCE. Asserts PARTIAL status, repaired counts, first/last tail
segments, and overlap before appending.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-27 04:04-04:19 PST"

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

def append_one(fname, n, pdf_segs, cutoff, tail_first, tail_last,
               overlap_exact, overlap_total, header_notes):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    assert "transcript_status: PARTIAL" in text, f"{fname}: not PARTIAL, refusing (append may already have landed)"
    segs = seg_lines(text)
    assert len(segs) == pdf_segs, f"{fname}: expected {pdf_segs} PDF segs, got {len(segs)}"
    assert segs[-1][0] == cutoff, f"{fname}: expected last PDF seg {cutoff}, got {segs[-1][0]}"
    tail = [(s['ts'], s['text']) for s in json.load(open(f"{BASE}/analysis/tails/{n}_tail.json"))['tail']]
    overlap = [s for s in tail if parse_ts(s[0]) <= parse_ts(cutoff)]
    beyond = [s for s in tail if parse_ts(s[0]) > parse_ts(cutoff)]
    exact = sum(1 for ts, tx in overlap if tx in [t for t2, t in segs if t2 == ts])
    assert exact == overlap_exact and len(overlap) == overlap_total, \
        f"{fname}: overlap {exact}/{len(overlap)}, expected {overlap_exact}/{overlap_total}"
    assert beyond[0][0] == tail_first and beyond[-1][0] == tail_last, \
        f"{fname}: beyond tail {beyond[0][0]}->{beyond[-1][0]}, expected {tail_first}->{tail_last}"
    check_nondecreasing(segs + beyond, fname)
    # append
    body = text.rstrip("\n") + "\n" + "\n".join(f"{ts} {tx}" for ts, tx in beyond) + "\n"
    total = pdf_segs + len(beyond)
    # header updates
    body = body.replace(
        "transcript_status: PARTIAL — panel text as printed ends at " + cutoff,
        "transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)", 1)
    body = re.sub(r'(?m)^segments: \d+ \(verified by count from the saved panel PDF; panel text only, [^)]+\)$',
                  f"segments: {total} ({pdf_segs} verified from the saved panel PDF + {len(beyond)} from the live-panel tail read, {WINDOW}; single browser run, last segment not independently corroborated)",
                  body, count=1)
    body = body.replace(f"last_segment: {cutoff}", f"last_segment: {tail_last}", 1)
    # replace the PARTIAL bullet with the tail note
    body = re.sub(r'(?m)^- PARTIAL: this file holds only the panel text the printed page rendered.*$',
                  header_notes["tail_note"], body, count=1)
    # replace the boilerplate "browser task's summary quoted a higher segment count" line
    body = re.sub(r'(?m)^- The browser task\'s summary quoted a higher segment count.*$',
                  header_notes["report_note"], body, count=1)
    # insert the extra notes right after the tail note line
    extra = "\n".join(header_notes["extra"])
    body = body.replace(header_notes["tail_note"], header_notes["tail_note"] + "\n" + extra, 1)
    open(path, "w").write(body)
    # re-verify
    final = seg_lines(open(path).read())
    assert len(final) == total, f"{fname}: final count {len(final)} != {total}"
    assert final[-1][0] == tail_last, f"{fname}: final last {final[-1][0]} != {tail_last}"
    check_nondecreasing(final, fname)
    assert "transcript_status: TRANSCRIBED" in open(path).read()
    print(f"{fname}: {pdf_segs} + {len(beyond)} = {total} segs, 0:??-{tail_last} OK")

append_one("032_eg1RlT-xJMU.txt", "032", 640, "1:31:48", "1:31:58", "1:33:10", 20, 21, {
 "tail_note": "- TAIL: 10 segments 1:31:58-1:33:10 from the live-panel tail read (same browser run as the PDF, 2026-11-27 04:04-04:19 PST). Tail text verified against the PDF-verified overlap (from 1:29:03): 20/21 exact matches. The 1 diff is trivial: 1:31:48, where the PDF print truncates at '...are bridges' vs the tail's '...are bridges of sorts' — the PDF governs. The tail text is used ONLY for segments after the PDF cutoff. Seam 1:31:48-1:31:58: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:07) and last segment (1:33:10) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 1:36 -> 2:07 (31s), 15:50 -> 16:17 (27s), 25:01 -> 25:31 (30s), 25:58 -> 26:30 (32s), 26:30 -> 26:56 (26s), 29:34 -> 29:56 (22s), 30:52 -> 31:28 (36s), 31:28 -> 32:22 (54s), 1:12:48 -> 1:13:16 (28s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-27: 4 panel lines cleaned — 2 merged segments split (34:04/34:11, 1:23:15/1:23:22) and 2 texts prepended to the following segment's existing line (47:59 -> 48:07 'miracle of the fountain of', 52:34 -> 52:43 'David J Namath and'). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). All four splits are rate-plausible (34:11 ~111 wpm, 48:07 ~220 wpm, 52:43 ~129 wpm, 1:23:22 ~210 wpm) and rest on the panel's own printed following timestamps + the precedent; none is tail-corroborated (all four lie before the tail region) — recorded as judgment calls.",
  "- CHAPTERS: 12, titles match the browser report 12/12; builder times are first-segment-derived (ch. 2 4:56 vs report 4:50, ch. 4 12:36 vs 12:29, ch. 8 37:54 vs 37:48, ch. 12 1:25:23 vs 1:25:18) — the usual derived convention. DURATION: the player showed 1:33:18 vs the playlist's 1:33:19 (1s difference, the usual rounding). CC BUTTON: the browser report for this run establishes the player CC button read 'Subtitles/closed captions unavailable' on this video, so the builder's CC line stands.",
 ]})

append_one("033_NtLRJLyXPNA.txt", "033", 617, "1:23:56", "1:24:06", "1:25:39", 23, 23, {
 "tail_note": "- TAIL: 11 segments 1:24:06-1:25:39 from the live-panel tail read (same browser run as the PDF, 2026-11-27 04:04-04:19 PST). Tail text verified against the PDF-verified overlap (from 1:21:03): 23/23 exact matches AFTER the Skip-navigation repair (21/23 before: the 2 diffs were the 1:22:44 merged line, which the repair splits — the tail's 1:22:53 text matches the split exactly, corroborating the split direction). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:23:56-1:24:06: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:01) and last segment (1:25:39) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 28:14 -> 28:38 (24s), 51:54 -> 52:21 (27s), 57:13 -> 57:40 (27s), 1:03:08 -> 1:03:32 (24s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-27: 3 panel lines cleaned — 3 merged segments split (3:04/3:12, 1:00:15/1:00:21, 1:22:44/1:22:53). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). 1:22:44/1:22:53 is CORROBORATED by the live tail read (tail 1:22:53 text matches the split exactly). 3:04/3:12 (~100 wpm) and 1:00:15/1:00:21 (~80 wpm) are rate-plausible and rest on the bare-timestamp precedent only — recorded as judgment calls.",
  "- Legitimate duplicate timestamps, kept as shown (same class as #10 1:37:13, #18 4:46, #24 31:16): 43:03 ('[Music]' then '[Applause]'), 1:13:25 ('tragedy' then '[Music]'), 1:13:51 ('[Applause]' then '[Music]').",
  "- CHAPTERS: 13, titles match the browser report 13/13; builder times are first-segment-derived (ch. 3 5:54 vs report 5:50, ch. 5 14:50 vs 14:44, ch. 10 52:21 vs 52:13, ch. 12 1:10:55 vs 1:10:50) — the usual derived convention. DURATION: the player showed 1:25:42 vs the playlist's 1:25:43 (1s difference, the usual rounding). CC BUTTON: the browser report for this run establishes the player CC button read 'Subtitles/closed captions unavailable' on this video, so the builder's CC line stands. NOTE: a click aimed at the panel's Chapters tab briefly navigated to the YouTube home page; the browser went back, skipped the new pre-roll ad, re-paused the video, and got the chapters from the panel's Chapters list — no transcript data was lost.",
 ]})

append_one("034_EB9fpH2fpjg.txt", "034", 722, "1:36:21", "1:36:28", "1:38:14", 19, 19, {
 "tail_note": "- TAIL: 9 segments 1:36:28-1:38:14 from the live-panel tail read (same browser run as the PDF, 2026-11-27 04:04-04:19 PST). Tail text verified against the PDF-verified overlap (from 1:34:09): 19/19 exact matches, zero diffs. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:36:21-1:36:28: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:14) and last segment (1:38:14, '[Music]') match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 18:15 -> 18:48 (33s), 35:23 -> 35:47 (24s), 1:33:38 -> 1:33:59 (21s), 1:36:39 -> 1:37:12 (33s, between '[Music]' segments in the tail), 1:37:49 -> 1:38:11 (22s, '[Music]' then 'why Shibata'); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-27: 2 panel lines cleaned — 2 merged segments split (58:43/58:53, 1:28:42/1:28:50). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). Both splits are rate-plausible (58:53 ~146 wpm, 1:28:50 ~150 wpm) and rest on the bare-timestamp precedent only — recorded as judgment calls.",
  "- CHAPTERS: 31, titles match the browser report 31/31; builder times are first-segment-derived (ch. 2 2:26 vs report 2:20, ch. 5 11:02 vs 10:56, ch. 21 59:07 vs 59:03, ch. 30 1:30:16 vs 1:30:10) — the usual derived convention. DURATION: the player showed 1:38:15 vs the playlist's 1:38:16 (1s difference, the usual rounding). CC BUTTON: the browser report for this run establishes the player CC button read 'Subtitles/closed captions unavailable' on this video, so the builder's CC line stands.",
 ]})

print("APPEND OK")
