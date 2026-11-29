#!/usr/bin/env python3
"""Append the live-panel tails for #051, #052, #053 (browser task ran
2026-11-29 03:19-03:25 PST, measured) to the REPAIRED partial files.

Order: build -> repair -> append (the #14/#15 resolved order). The repair
already ran (analysis/repair_051_053.py), so this script asserts
POST-REPAIR counts and post-repair overlap.

DIFFERENCE from the #044-#050 appends: the CC-button boilerplate was
REMOVED in the repair — this run's report does not establish the CC-button
reading (per the #041-#043 precedent the line stands only when the report
establishes it). This script asserts the CC line is ABSENT.

#051: 840 PDF + 14 tail (1:58:37-2:00:29) = 854. Overlap 3/3 exact
      (1:58:18, 1:58:25, 1:58:31). Seam 1:58:31-1:58:37 (6s).
#052: 748 PDF + 12 tail (1:45:43-1:47:14) = 760. Overlap 3 — 0 exact,
      3 truncations (the live read cuts long segments at panel width;
      the PDF print, with wrapped lines joined, is fuller). 0 substantive.
      Seam 1:45:35-1:45:43 (8s).
#053: 878 PDF + 20 tail (1:59:57-2:02:27) = 898. Overlap 3/3 exact
      (1:59:36, 1:59:43, 1:59:50). Seam 1:59:50-1:59:57 (7s).
The PDF governs for the overlap region; the tail text is used ONLY for
segments after the PDF cutoff. Final segments use the fuller wording
visible in the panel screenshot at the bottom, per the report.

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
TAIL_WINDOW = "2026-11-29 03:19-03:25 PST"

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
        assert CC_LINE not in text, f"{fname}: CC line present (it was removed for this batch)"
        assert text.rstrip("\n").endswith("--- END OF TRANSCRIPT ---"), f"{fname}: footer not at end"
        assert caption_gaps(final) == expected_gaps, f"{fname}: gaps changed {caption_gaps(final)}"
        print(f"{fname}: already appended, verified {total} segs, 0:??-{tail_last} OK")
        return
    assert "transcript_status: PARTIAL" in text, f"{fname}: not PARTIAL, refusing (append may already have landed)"
    assert f"caption_source: YouTube \"Show transcript\" panel, English (auto-generated), live browser, {pdf_window}" in text, f"{fname}: caption_source window not {pdf_window}"
    assert CC_LINE not in text, f"{fname}: CC line present (repair should have removed it)"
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
    body = re.sub(r'(?m)^segments: \d+ \(verified by count from the saved panel PDF; panel text only, [^)]+\)$',
                  f"segments: {total} ({pdf_segs} verified from the saved panel PDF + {len(beyond)} from the live-panel tail read, {TAIL_WINDOW}; single browser run, last segment not independently corroborated)",
                  body, count=1)
    body = body.replace(f"last_segment: {cutoff}", f"last_segment: {tail_last}", 1)
    body = re.sub(r'(?m)^- PARTIAL: this file holds only the panel text the printed page rendered.*$',
                  header_notes["tail_note"], body, count=1)
    body = re.sub(r"(?m)^- The browser task quoted no total segment count.*$",
                  header_notes["report_note"], body, count=1)
    assert CC_LINE not in body, f"{fname}: CC line present after append"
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
    assert CC_LINE not in final_text, f"{fname}: CC line present after append"
    assert final_text.rstrip("\n").endswith("--- END OF TRANSCRIPT ---"), f"{fname}: footer not at end"
    assert caption_gaps(final) == expected_gaps, f"{fname}: final gaps {caption_gaps(final)} != expected {expected_gaps}"
    print(f"{fname}: {pdf_segs} + {len(beyond)} = {total} segs, 0:??-{tail_last} OK")

append_one("051_sYwkR9rvJyg.txt", "051_tail.json", 840, "2026-11-29 03:19-03:25 PST",
           "1:58:31", "1:58:37", "2:00:29", 3, 3, 0,
           {
 "tail_note": "- TAIL: 14 segments 1:58:37-2:00:29 from the live-panel tail read (same browser run as the PDF, 2026-11-29 03:19-03:25 PST). Tail text verified against the PDF-verified overlap (from ~1:40:00): 3 overlap segments — 3 exact. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report. Seam 1:58:31-1:58:37 (6s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (2:00:29 'hijack and bodybagging the illusion all praise are correct Allah Allah') match this file. The panel print renders only part of the transcript (to 1:58:31), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 0:07 -> 0:33 (26s), 2:30 -> 2:54 (24s), 28:34 -> 28:57 (23s), 29:38 -> 29:59 (21s), 50:01 -> 50:22 (21s), 1:05:36 -> 1:06:00 (24s), 1:13:18 -> 1:13:41 (23s), 1:20:16 -> 1:20:43 (27s), 1:21:33 -> 1:21:55 (22s), 1:24:09 -> 1:24:32 (23s), 1:36:43 -> 1:37:08 (25s); no segment in the PDF or the tail read at those points.",
  "- Repair 2026-11-29: mid-line '15:30' removed from the 15:30 segment (chapter-time chrome interleaved by the print layout under the Chapter 5 heading, whose time IS 15:30); trailing ' Sign in' stripped from 1:58:08 (the tail read gives the clean text — same class as the #47 2:20:19 strip); CC line REMOVED (this run's report does not establish the CC-button reading); builder header window/fetched_date corrected. 'Sign in' bleed: 25 further occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 16, titles AND times match the browser report 16/16. DURATION: the player showed 2:00:38 vs the playlist's 2:00:39 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-01-24, 4,600 views, 166 likes at capture. Last segment 2:00:29 vs 2:00:39 duration — 10 seconds of outro with no captions is normal.",
 ]},
           [("0:07", "0:33", 26), ("2:30", "2:54", 24), ("28:34", "28:57", 23),
            ("29:38", "29:59", 21), ("50:01", "50:22", 21), ("1:05:36", "1:06:00", 24),
            ("1:13:18", "1:13:41", 23), ("1:20:16", "1:20:43", 27), ("1:21:33", "1:21:55", 22),
            ("1:24:09", "1:24:32", 23), ("1:36:43", "1:37:08", 25)])

append_one("052_Nh7ZM_8siPU.txt", "052_tail.json", 748, "2026-11-29 03:19-03:25 PST",
           "1:45:35", "1:45:43", "1:47:14", 0, 3, 0,
           {
 "tail_note": "- TAIL: 12 segments 1:45:43-1:47:14 from the live-panel tail read (same browser run as the PDF, 2026-11-29 03:19-03:25 PST). Tail text verified against the PDF-verified overlap (from ~1:40:00): 3 overlap segments — 0 exact, 3 truncations (the live read cuts long segments at panel width; the PDF print, with wrapped lines joined, is fuller). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report. Seam 1:45:35-1:45:43 (8s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:02) and last segment (1:47:14 'see y'all impressive John part 52 in our investigation for the priest King allow') match this file. The panel print renders only part of the transcript (to 1:45:35), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 15:46 -> 16:49 (63s), 53:48 -> 54:10 (22s), 59:47 -> 1:00:27 (40s), 1:02:31 -> 1:03:09 (38s), 1:11:02 -> 1:11:25 (23s); no segment in the PDF or the tail read at those points.",
  "- Repair 2026-11-29: 1 merged line split (11:27/11:37 — the 'Skip navigation' link was interleaved between the timestamp and its segment text in the print; tokens stripped) + header segments count corrected 747 -> 748 for the split; CC line REMOVED (this run's report does not establish the CC-button reading); builder header window/fetched_date corrected. 'Sign in' bleed: 24 occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 38, titles AND times match the browser report 38/38. DURATION: the player showed 1:47:21 vs the playlist's 1:47:22 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-02-12, 3,522 views, 153 likes at capture. Last segment 1:47:14 vs 1:47:22 duration — 8 seconds of outro with no captions is normal.",
 ]},
           [("15:46", "16:49", 63), ("53:48", "54:10", 22), ("59:47", "1:00:27", 40),
            ("1:02:31", "1:03:09", 38), ("1:11:02", "1:11:25", 23)])

append_one("053_6WpBjxgYius.txt", "053_tail.json", 878, "2026-11-29 03:19-03:25 PST",
           "1:59:50", "1:59:57", "2:02:27", 3, 3, 0,
           {
 "tail_note": "- TAIL: 20 segments 1:59:57-2:02:27 from the live-panel tail read (same browser run as the PDF, 2026-11-29 03:19-03:25 PST). Tail text verified against the PDF-verified overlap (from ~1:40:00): 3 overlap segments — 3 exact. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report. Seam 1:59:50-1:59:57 (7s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (2:02:27 'shaker a see our impressive child number 53 allow shadow ba Baracus') match this file. The panel print renders only part of the transcript (to 1:59:50), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 26:03 -> 26:27 (24s), 52:25 -> 52:48 (23s); no segment in the PDF or the tail read at those points.",
  "- Repair 2026-11-29: Chapter 31 + 37 headings cleaned of trailing 'Sign in' bleed (report-corroborated titles 'Solomon and Ethiopia' / 'Josephus and moussaka'); CC line REMOVED (this run's report does not establish the CC-button reading); builder header window/fetched_date corrected. 'Sign in' bleed: 26 further occurrences in segments remain (pj-signin-bleed).",
  "- CHAPTERS: 39, titles AND times match the browser report 39/39. DURATION: the player showed 2:02:36 vs the playlist's 2:02:37 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2020-04-12, 7,097 views, 301 likes at capture. Last segment 2:02:27 vs 2:02:37 duration — 10 seconds of outro with no captions is normal.",
 ]},
           [("26:03", "26:27", 24), ("52:25", "52:48", 23)])

print("APPEND OK")
