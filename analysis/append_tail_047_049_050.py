#!/usr/bin/env python3
"""Append the live-panel tails for #047, #049, #050 (browser task ran
2026-11-29 03:10-03:15 PST, measured) to the partial files.

Order: build -> repair -> append (the #14/#15 resolved order). No
skip-navigation repair was needed for #049/#050 (verified 2026-11-29
~03:10 PST: 0 'Skip navigation' tokens; all 8 mid-line timestamps are
spoken content, not merged segments). #047 was repaired in the 00:13 run.

#047: 988 PDF + 18 tail (2:20:26-2:22:31) = 1006. Overlap 4 — 3 exact,
      1 truncation (2:19:59, live read cut at panel width; PDF fuller).
      RESOLVES the 81s gap: the live panel runs continuously 2:20:19,
      2:20:26, 2:20:37. The 8 final-stretch segments match the old
      047_tail_partial.json (2:21:40-2:22:31): all exact or truncations
      with the new read fuller. ONE UI-TOKEN STRIP: the PDF print's last
      segment ends '...the promised Sign in' — 'Sign in' is the page's
      sign-in button text, not caption text; the tail read corroborates
      the clean text. Same class as the #31 'Create 9+' strip.
#049: 932 PDF + 10 tail (2:08:23-2:09:32) = 942. Overlap 2 — 1 exact,
      1 truncation (2:08:06 'a para' vs PDF 'a paradigm check which';
      PDF fuller). 0 substantive.
#050: 1180 PDF + 14 tail (2:42:13-2:44:00) = 1194. Overlap 2 — 1 exact
      (2:42:06), 1 SUBSTANTIVE diff: the report reads 2:41:59 as
      '[Music]' but the PDF-region file has spoken text there, continuous
      with 2:41:50 ('calm kjm conning come hmm we're still' / 'talking
      car could tie...'). The PDF governs; the '[Music]' is NOT used.
      Same class as #20's substantive diffs.
The PDF governs for the overlap region; the tail text is used ONLY for
segments after the PDF cutoff. Tail PDFs saved by this browser task
(f1/f2/f3) print only to 2:11:47 / 1:03:22 / 1:14:42 — no tail text —
and were NOT retained as sources, per precedent.

This version handles the builder's footer correctly (the PARTIAL footer
line is removed and "--- END OF TRANSCRIPT ---" is appended at the very
end) and replaces the whole transcript_status line. Caption gaps below
are computed from the final files (timestamp jumps >20s), not copied
from any report.

Run ONCE. Asserts PARTIAL status, PDF counts, first/last tail
segments, and overlap before appending. Idempotent: an
already-TRANSCRIBED file is verified, not re-appended.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"
CC_LINE = ('- The player CC button read "Subtitles/closed captions unavailable" on this video '
           'while the "Show transcript" panel was present and full — the CC button is NOT a '
           'reliable caption check; the panel is the source of truth.')
TAIL_WINDOW = "2026-11-29 03:10-03:15 PST"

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
               expected_gaps, pre_strip=None):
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
    if pre_strip:
        old, new = pre_strip
        assert text.count(old) == 1, f"{fname}: pre-strip line not found uniquely"
        text = text.replace(old, new, 1)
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
                  f"segments: {total} ({pdf_segs} verified from the saved panel PDF + {len(beyond)} from the live-panel tail read, {TAIL_WINDOW}; tail from a separate browser run, last segment not independently corroborated)",
                  body, count=1)
    body = body.replace(f"last_segment: {cutoff}", f"last_segment: {tail_last}", 1)
    body = re.sub(r'(?m)^- PARTIAL: this file holds only the panel text the printed page rendered.*$',
                  header_notes["tail_note"], body, count=1)
    body = re.sub(r"(?m)^- The browser task quoted no total segment count.*$",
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
    assert caption_gaps(final) == expected_gaps, f"{fname}: final gaps {caption_gaps(final)} != expected {expected_gaps}"
    print(f"{fname}: {pdf_segs} + {len(beyond)} = {total} segs, 0:??-{tail_last} OK")

append_one("047_2hEnSsOILrg.txt", "047_tail.json", 988, "2026-11-29 00:15-00:27 PST",
           "2:20:19", "2:20:26", "2:22:31", 3, 4, 0,
           {
 "tail_note": "- TAIL: 18 segments 2:20:26-2:22:31 from the live-panel tail read (browser run 2026-11-29 03:10-03:15 PST, measured; PDF from the 2026-11-29 00:15-00:27 PST run). Tail text verified against the PDF-verified overlap (from ~1:40:00): 4 overlap segments — 3 exact, 1 truncation (2:19:59, live read cut at panel width; PDF fuller). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. RESOLVES the 81s gap: the live panel runs continuously 2:20:19, 2:20:26, 2:20:37 — there is no gap. The 8 final-stretch segments match the old 047_tail_partial.json (2:21:40-2:22:31): all exact or truncations with this read fuller. Seam 2:20:19-2:20:26 (7s): no segment in the gap; not invented. Last segment NOT independently corroborated by a second browser run. UI-TOKEN STRIP: the PDF print's last segment ended '...the promised Sign in' — 'Sign in' is the page's sign-in button text, not caption text; the tail read corroborates the clean text (same class as the #31 'Create 9+' strip).",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:02) and last segment (2:22:31 'created') match this file. The panel print renders only part of the transcript (to 2:20:19), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 59:57 -> 1:00:19 (22s), 1:09:00 -> 1:09:24 (24s), 1:09:54 -> 1:10:54 (60s), 1:11:02 -> 1:11:24 (22s), 1:11:24 -> 1:11:59 (35s), 1:14:31 -> 1:14:52 (21s), 1:30:22 -> 1:30:44 (22s), 1:39:52 -> 1:41:01 (69s); no segment in the PDF or the tail read at those points. The 1:41:01 segment exists in both tail reads (old partial + this run).",
  "- Skip-navigation repair 2026-11-29 (00:13 run): 1 merged segment split (51:44/51:52, precedent-only judgment call) + Chapter 16 heading restored (mangled into the 42:48 segment line; file had 34 chapter headings, now 35; time first-segment-derived 42:58 vs the report's 42:50).",
  "- CHAPTERS: 35, titles match the browser report 35/35; times are first-segment-derived and match the report's 'View all' panel-list times 10/35 (ch. 3, 9, 18, 19, 20, 21, 24, 25, 29, 30); the rest differ by 1-17s, all later than the panel-list time — the file uses the panel-derived times. DURATION: the player showed 2:22:32 vs the playlist's 2:22:33 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2019-08-27; at tail capture 5,318 views, 225 likes (PDF-run header recorded 5,317 views — 1 view of drift between runs).",
 ]},
           [("59:57", "1:00:19", 22), ("1:09:00", "1:09:24", 24), ("1:09:54", "1:10:54", 60),
            ("1:11:02", "1:11:24", 22), ("1:11:24", "1:11:59", 35), ("1:14:31", "1:14:52", 21),
            ("1:30:22", "1:30:44", 22), ("1:39:52", "1:41:01", 69)],
           pre_strip=("2:20:19 C we're just talking the Homeland the promised Sign in",
                      "2:20:19 C we're just talking the Homeland the promised"))

append_one("049_rM0PrOQxo48.txt", "049_tail.json", 932, "2026-11-29 02:39-02:51 PST",
           "2:08:15", "2:08:23", "2:09:32", 1, 2, 0,
           {
 "tail_note": "- TAIL: 10 segments 2:08:23-2:09:32 from the live-panel tail read (browser run 2026-11-29 03:10-03:15 PST, measured; PDF from the 2026-11-29 02:39-02:51 PST run). Tail text verified against the PDF-verified overlap (from ~1:40:00): 2 overlap segments — 1 exact (2:08:15), 1 truncation (2:08:06 'a para' vs PDF 'a paradigm check which'; PDF fuller). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 2:08:15-2:08:23 (8s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (2:09:32) match this file. The panel print renders only part of the transcript (to 2:08:15), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 1:20 -> 1:43 (23s), 13:45 -> 14:06 (21s), 14:28 -> 14:54 (26s), 17:12 -> 17:48 (36s), 17:52 -> 18:26 (34s), 19:37 -> 20:10 (33s), 25:22 -> 25:59 (37s), 37:58 -> 38:26 (28s), 42:15 -> 42:42 (27s), 57:52 -> 58:27 (35s), 1:15:42 -> 1:16:06 (24s), 1:38:33 -> 1:38:54 (21s), 1:45:10 -> 1:45:51 (41s), 1:47:02 -> 1:47:25 (23s), 1:56:03 -> 1:56:40 (37s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair: none needed — verified 2026-11-29 ~03:10 PST (0 'Skip navigation' tokens; the 1 mid-line timestamp is spoken content 'died at 12:02', not a merged segment).",
  "- CHAPTERS: 11, titles match the browser report 11/11; times are first-segment-derived and run 7-19s later than the report's approximate (~) times — the file uses the panel-derived times. DURATION: the player showed 2:09:39 vs the playlist's 2:09:40 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2019-08-29, 5,267 views, 177 likes at capture.",
 ]},
           [("1:20", "1:43", 23), ("13:45", "14:06", 21), ("14:28", "14:54", 26),
            ("17:12", "17:48", 36), ("17:52", "18:26", 34), ("19:37", "20:10", 33),
            ("25:22", "25:59", 37), ("37:58", "38:26", 28), ("42:15", "42:42", 27),
            ("57:52", "58:27", 35), ("1:15:42", "1:16:06", 24), ("1:38:33", "1:38:54", 21),
            ("1:45:10", "1:45:51", 41), ("1:47:02", "1:47:25", 23), ("1:56:03", "1:56:40", 37)])

append_one("050_qW6BDCe00vU.txt", "050_tail.json", 1180, "2026-11-29 02:39-02:51 PST",
           "2:42:06", "2:42:13", "2:44:00", 1, 2, 1,
           {
 "tail_note": "- TAIL: 14 segments 2:42:13-2:44:00 from the live-panel tail read (browser run 2026-11-29 03:10-03:15 PST, measured; PDF from the 2026-11-29 02:39-02:51 PST run). Tail text verified against the PDF-verified overlap (from ~1:40:00): 2 overlap segments — 1 exact (2:42:06), 1 SUBSTANTIVE diff: the report reads 2:41:59 as '[Music]' but the PDF-region file has spoken text there ('talking car could tie we still talking cat eh...'), continuous with 2:41:50 ('calm kjm conning come hmm we're still'). The PDF governs; the '[Music]' is NOT used (same class as #20's substantive diffs). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 2:42:06-2:42:13 (7s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:11) and last segment (2:44:00 'our shape Allah Allah') match this file. The panel print renders only part of the transcript (to 2:42:06), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): 1:14:22 -> 1:14:43 (21s), 1:15:18 -> 1:15:40 (22s), 1:15:40 -> 1:16:05 (25s), 1:17:25 -> 1:17:50 (25s), 1:20:28 -> 1:20:56 (28s), 1:38:03 -> 1:38:41 (38s), 1:40:59 -> 1:41:33 (34s), 1:41:37 -> 1:42:11 (34s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair: none needed — verified 2026-11-29 ~03:10 PST (0 'Skip navigation' tokens; the 7 mid-line timestamps are spoken content — dates, times, Bible verses, book pages — not merged segments).",
  "- CHAPTERS: 22, titles match the browser report 22/22; times are first-segment-derived and match the report's times 4/22 (3:44, 17:54, 53:55, 59:33); the rest differ by 1-28s, all later than the report's time — the file uses the panel-derived times. DURATION: the player showed 2:44:03 vs the playlist's 2:44:04 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: published 2019-09-06, 4,647 views, 164 likes at capture.",
 ]},
           [("1:14:22", "1:14:43", 21), ("1:15:18", "1:15:40", 22), ("1:15:40", "1:16:05", 25),
            ("1:17:25", "1:17:50", 25), ("1:20:28", "1:20:56", 28), ("1:38:03", "1:38:41", 38),
            ("1:40:59", "1:41:33", 34), ("1:41:37", "1:42:11", 34)])

print("APPEND OK")
