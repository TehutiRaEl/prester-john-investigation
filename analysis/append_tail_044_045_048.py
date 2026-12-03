#!/usr/bin/env python3
"""Append the live-panel tails for #044, #045, #048 (browser task ran
2026-11-29 00:15-00:27 PST, measured) to the REPAIRED partial files.

Order: build -> repair -> append (the #14/#15 resolved order). The repair
already ran (analysis/repair_skipnav_044_048.py), so this script asserts
POST-REPAIR counts and post-repair overlap.

DIFFERENCE from the #041-#043 append: the CC-button boilerplate STANDS
here. This run's report establishes the CC button read 'Subtitles/closed
captions unavailable' on all three videos while the transcript panel was
present and full, so the builder's CC line is corroborated, not removed
(unlike #041-#043, where the report established no such reading).

#044: 959 PDF + 16 tail (2:17:00-2:19:01) = 975. Overlap 4/4 exact
      (1:40:02, 1:40:09, 1:40:18, 2:16:53) — the tail read is clean, unlike
      the previous run's rejected report (261 overlap, 1 exact; phrases
      nowhere in the PDF). Seam 2:16:53-2:17:00 (7s).
#045: 1026 PDF + 10 tail (2:29:29-2:30:47) = 1036. Overlap 3 — 1 exact,
      2 truncations (the live read truncates long segments; PDF fuller).
      0 substantive. Seam 2:29:21-2:29:29 (8s).
#048: 933 PDF + 18 tail (2:12:45-2:15:23) = 951. Overlap 33 — 10 exact,
      23 truncations (the browser's ~100-char listing truncates long
      segments; the PDF print, with wrapped lines joined, is fuller).
      0 substantive. Seam 2:12:36-2:12:45 (9s). Two beyond-cutoff
      segments are truncated as shown in the panel listing (2:13:53,
      2:14:34) — cut-off words NOT completed. Final 26s seam 2:14:57 to
      the 2:15:23 '[Music]' segment.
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

def append_one(fname, n, tailfile, pdf_segs, cutoff, tail_first, tail_last,
               overlap_exact, overlap_total, window, header_notes):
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
        print(f"{fname}: already appended, verified {total} segs, 0:??-{tail_last} OK")
        return
    assert "transcript_status: PARTIAL" in text, f"{fname}: not PARTIAL, refusing (append may already have landed)"
    assert f"caption_source: YouTube \"Show transcript\" panel, English (auto-generated), live browser, {window}" in text, f"{fname}: caption_source window not {window}"
    segs = seg_lines(text)
    assert len(segs) == pdf_segs, f"{fname}: expected {pdf_segs} PDF segs, got {len(segs)}"
    assert segs[-1][0] == cutoff, f"{fname}: expected last PDF seg {cutoff}, got {segs[-1][0]}"
    overlap = [s for s in tail if parse_ts(s[0]) <= parse_ts(cutoff)]
    exact = sum(1 for ts, tx in overlap if tx in [t for t2, t in segs if t2 == ts])
    assert exact == overlap_exact and len(overlap) == overlap_total, \
        f"{fname}: overlap {exact}/{len(overlap)}, expected {overlap_exact}/{overlap_total}"
    assert beyond[0][0] == tail_first and beyond[-1][0] == tail_last, \
        f"{fname}: beyond tail {beyond[0][0]}->{beyond[-1][0]}, expected {tail_first}->{tail_last}"
    check_nondecreasing(segs + beyond, fname)
    total = pdf_segs + len(beyond)
    partial_footer = "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---\n"
    assert text.count(partial_footer) == 1, f"{fname}: PARTIAL footer not found uniquely"
    text = text.replace(partial_footer, "", 1)
    body = text.rstrip("\n") + "\n" + "\n".join(f"{ts} {tx}" for ts, tx in beyond) + "\n--- END OF TRANSCRIPT ---\n"
    body = re.sub(r'(?m)^transcript_status: PARTIAL.*$',
                  "transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)",
                  body, count=1)
    body = re.sub(r'(?m)^segments: \d+ \(verified by count from the saved panel PDF; panel text only, [^)]+\)$',
                  f"segments: {total} ({pdf_segs} verified from the saved panel PDF + {len(beyond)} from the live-panel tail read, {window}; single browser run, last segment not independently corroborated)",
                  body, count=1)
    body = body.replace(f"last_segment: {cutoff}", f"last_segment: {tail_last}", 1)
    body = re.sub(r'(?m)^- PARTIAL: this file holds only the panel text the printed page rendered.*$',
                  header_notes["tail_note"], body, count=1)
    body = re.sub(r'(?m)^- The browser task\'s summary quoted a higher segment count.*$',
                  header_notes["report_note"], body, count=1)
    assert CC_LINE in body, f"{fname}: CC line not found (it stands for this batch)"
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
    print(f"{fname}: {pdf_segs} + {len(beyond)} = {total} segs, 0:??-{tail_last} OK")

append_one("044_yDEcXBXeiZ0.txt", "044", "044_tail.json", 959, "2:16:53", "2:17:00", "2:19:01", 4, 4,
           "2026-11-28 00:31-00:54 PST", {
 "tail_note": "- TAIL: 16 segments 2:17:00-2:19:01 from the live-panel tail read (browser run 2026-11-29 00:15-00:27 PST; PDF from the 2026-11-28 00:31-00:54 PST run). Tail text verified against the PDF-verified overlap (from 1:40:00): 4/4 exact matches. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 2:16:53-2:17:00 (7s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run. NOTE: an earlier tail report for this video (2026-11-28 run) was REJECTED — 261 overlap segments, only 1 exact, phrases nowhere in the PDF — and was NOT used; this run's tail was re-read with the video paused.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:03) and last segment (2:19:01 'shuttle wha', truncated as shown) match this file. The panel print renders only part of the transcript (to 2:16:53), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 20:04 -> 20:31 (27s), 31:35 -> 32:06 (31s), 39:13 -> 39:44 (31s), 41:20 -> 42:00 (40s), 42:00 -> 42:24 (24s), 1:02:13 -> 1:02:37 (24s), 1:09:07 -> 1:09:28 (21s), 1:13:56 -> 1:14:17 (21s), 1:19:26 -> 1:19:58 (32s), 1:20:13 -> 1:21:02 (49s), 1:35:56 -> 1:36:22 (26s), 1:36:25 -> 1:36:55 (30s), 1:42:03 -> 1:42:38 (35s), 2:07:12 -> 2:07:48 (36s), 2:10:52 -> 2:11:13 (21s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-29: 2 panel lines cleaned — 2 merged segments split (1:25:15/1:25:27 rate-ambiguous, 2:13:46/2:13:55 rate-neutral; both rest on the bare-timestamp precedent only, recorded as judgment calls).",
  "- CHAPTERS: 25, titles match the browser report 25/25; times are first-segment-derived and match the report's panel-list times only 3/25 (the rest differ by 1-8s, all later than the panel-list time — the file uses the panel-derived times). DURATION: the player showed 2:19:02 vs the playlist's 2:19:03 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2019-08-21; at tail capture 7,188 views, 285 likes (PDF-run header recorded 7,187 views — 1 view of drift between runs).",
 ]})

append_one("045_sos6GzuwbrU.txt", "045", "045_tail.json", 1026, "2:29:21", "2:29:29", "2:30:47", 1, 3,
           "2026-11-28 00:31-00:54 PST", {
 "tail_note": "- TAIL: 10 segments 2:29:29-2:30:47 from the live-panel tail read (browser run 2026-11-29 00:15-00:27 PST; PDF from the 2026-11-28 00:31-00:54 PST run). Tail text verified against the PDF-verified overlap (from 1:40:00): 3 overlap segments — 1 exact, 2 truncations (the live read truncates long segments; the PDF print, with wrapped lines joined, is fuller). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 2:29:21-2:29:29 (8s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run. NOTE: an earlier tail report for this video (2026-11-28 run) was REJECTED — its 1:40:02 endpoint was contradicted by the PDF — and was NOT used; this run's tail was re-read with the video paused.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:04) and last segment (2:30:47) match this file. The panel print renders only part of the transcript (to 2:29:21), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 35:36 -> 36:09 (33s), 44:29 -> 44:50 (21s), 48:01 -> 48:43 (42s), 49:57 -> 50:19 (22s), 56:13 -> 56:39 (26s), 1:01:52 -> 1:02:14 (22s), 1:02:54 -> 1:03:16 (22s), 1:03:59 -> 1:04:29 (30s), 1:06:06 -> 1:06:32 (26s), 1:30:46 -> 1:31:59 (73s), 1:33:43 -> 1:34:08 (25s), 1:44:27 -> 1:45:01 (34s), 1:45:17 -> 1:45:44 (27s), 1:45:44 -> 1:46:19 (35s), 1:46:44 -> 1:47:08 (24s), 1:49:55 -> 1:50:23 (28s), 1:57:43 -> 1:58:11 (28s), 2:25:20 -> 2:25:44 (24s), 2:27:33 -> 2:28:12 (39s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-29: 2 panel lines cleaned — 1 merged segment split (12:18/12:20, bare-timestamp precedent, judgment call) + 1 token-only strip (25:45 'pull it up pull it up').",
  "- CHAPTERS: 19, titles AND times match the browser report 19/19 (first-segment-derived). No separate Chapters section in the expanded description; chapters appear only as headings inside the transcript panel. DURATION: the player showed 2:30:54 vs the playlist's 2:30:55 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2019-08-23; at tail capture 6,546 views, 251 likes (PDF-run header recorded 6,545 views — 1 view of drift between runs).",
 ]})

append_one("048_lp3mkby5RL4.txt", "048", "048_tail.json", 933, "2:12:36", "2:12:45", "2:15:23", 10, 33,
           "2026-11-29 00:15-00:27 PST", {
 "tail_note": "- TAIL: 18 segments 2:12:45-2:15:23 from the live-panel tail read (same browser run as the PDF, 2026-11-29 00:15-00:27 PST). Tail text verified against the PDF-verified overlap (from 2:07:40, the final chapter): 33 overlap segments — 10 exact, 23 truncations (the browser's ~100-char listing truncates long segments; the PDF print, with wrapped lines joined, is fuller). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Two beyond-cutoff segments are truncated as shown in the panel listing (2:13:53, 2:14:34) — cut-off words NOT completed by guesswork. Seam 2:12:36-2:12:45 (9s): one segment may exist in the gap; not invented. Final seam 2:14:57-2:15:23 (26s) to the closing '[Music]' segment. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (2:15:23 '[Music]') match this file. The panel print renders only part of the transcript (to 2:12:36), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 50:55 -> 51:21 (26s), 51:21 -> 51:58 (37s), 1:01:41 -> 1:02:23 (42s), 1:02:23 -> 1:03:09 (46s), 1:03:09 -> 1:03:58 (49s), 1:03:58 -> 1:04:28 (30s), 2:04:38 -> 2:04:59 (21s), 2:06:12 -> 2:06:41 (29s), 2:14:57 -> 2:15:23 (26s, final-music seam); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-29: 3 panel lines cleaned — 3 merged segments split (28:15/28:22, 50:32/50:41, 1:53:03/1:53:08; all rest on the bare-timestamp precedent only, recorded as judgment calls). Genuine caption words left untouched: 1:36:22 'Skipton' and 1:36:46 'Skippy'.",
  "- CHAPTERS: 18, titles match the browser report 18/18; times are first-segment-derived and match the report's panel-list times only 4/18 (the rest differ by 1-8s, all later than the panel-list time — the file uses the panel-derived times). DURATION: the player showed 2:15:24 vs the playlist's 2:15:25 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2019-08-29, 5,108 views, 183 likes at capture.",
 ]})

print("APPEND OK")
