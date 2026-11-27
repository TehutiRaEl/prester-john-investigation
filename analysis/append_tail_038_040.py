#!/usr/bin/env python3
"""Append the live-panel tails for #038-#040 (browser task ran 2026-11-27
05:14-06:10 PST, measured) to the REPAIRED partial files.

Order: build -> repair -> append (the #14/#15 resolved order). The repair
already ran (analysis/repair_skipnav_038_040.py), so this script asserts
POST-REPAIR counts and post-repair overlap.

#038: 929 PDF + 12 tail (2:00:26-2:01:36) = 941. Overlap 153/157 exact.
      4 diffs: 1:46:03 timestamp disagreement on identical text (1:46:00 in
      the PDF print); 1:52:45, 1:54:02 print renders "[ __ ]" vs live "[__]";
      1:57:19 SUBSTANTIVE wording diff (PDF governs).
#039: 841 PDF + 8 tail (2:01:17-2:02:14) = 849. Overlap 124/145 exact.
      21 diffs: 18 tail truncations (PDF fuller), 2 "[ __ ]" spacing,
      1 tail fuller by one word (2:01:09). 1:58:16/1:58:25 split is
      tail-corroborated (tail 1:58:25 matches the split exactly).
#040: 837 PDF + 11 tail (1:59:40-2:01:24) = 848. Overlap 128/134 exact.
      6 diffs: 1:49:22 PDF line-break hyphenation ("so- called"); 1:49:46
      tail drops opening clause; 1:53:48 tail drops "you know"; 1:55:56
      tail truncation; 1:52:19, 1:54:23 "[ __ ]" spacing.

This version also handles the builder's footer correctly (the #032-#034
append left the PARTIAL footer mid-file): the PARTIAL footer line is
removed and "--- END OF TRANSCRIPT ---" is appended at the very end.
It also replaces the whole transcript_status line (the #032-#034 append
left a dangling clause by replacing only the prefix).

Run ONCE. Asserts PARTIAL status, repaired counts, first/last tail
segments, and overlap before appending.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-27 05:14-06:10 PST"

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
    total = pdf_segs + len(beyond)
    partial_footer = "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---\n"
    assert text.count(partial_footer) == 1, f"{fname}: PARTIAL footer not found uniquely"
    text = text.replace(partial_footer, "", 1)
    body = text.rstrip("\n") + "\n" + "\n".join(f"{ts} {tx}" for ts, tx in beyond) + "\n--- END OF TRANSCRIPT ---\n"
    body = re.sub(r'(?m)^transcript_status: PARTIAL.*$',
                  "transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)",
                  body, count=1)
    body = re.sub(r'(?m)^segments: \d+ \(verified by count from the saved panel PDF; panel text only, [^)]+\)$',
                  f"segments: {total} ({pdf_segs} verified from the saved panel PDF + {len(beyond)} from the live-panel tail read, {WINDOW}; single browser run, last segment not independently corroborated)",
                  body, count=1)
    body = body.replace(f"last_segment: {cutoff}", f"last_segment: {tail_last}", 1)
    body = re.sub(r'(?m)^- PARTIAL: this file holds only the panel text the printed page rendered.*$',
                  header_notes["tail_note"], body, count=1)
    body = re.sub(r'(?m)^- The browser task\'s summary quoted a higher segment count.*$',
                  header_notes["report_note"], body, count=1)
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
    assert final_text.rstrip("\n").endswith("--- END OF TRANSCRIPT ---"), f"{fname}: footer not at end"
    print(f"{fname}: {pdf_segs} + {len(beyond)} = {total} segs, 0:??-{tail_last} OK")

append_one("038_4e7eioqefnQ.txt", "038", 929, "2:00:18", "2:00:26", "2:01:36", 153, 157, {
 "tail_note": "- TAIL: 12 segments 2:00:26-2:01:36 from the live-panel tail read (same browser run as the PDF, 2026-11-27 05:14-06:10 PST). Tail text verified against the PDF-verified overlap (from 1:40:01): 153/157 exact matches. The 4 diffs: 1:46:03 — timestamp disagreement on identical text ('bites so you got the refusing to drink' is 1:46:00 in the PDF print, 1:46:03 in the live read); 1:52:45 and 1:54:02 — the print renders '[ __ ]' where the live panel shows '[__]' (same token, spacing differs in the print); 1:57:19 — SUBSTANTIVE wording diff (PDF 'friar who journey through Europe but who was most famous' vs tail 'friar who just but who was most famous'), same class as #20's 1:40:47-1:41:28 — the PDF governs. The tail text is used ONLY for segments after the PDF cutoff. Seam 2:00:18-2:00:26: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (2:01:36) match this file. Where the panel's list view truncated a long segment, the browser verified the full text by reading the individual transcript element, so the tail is the panel's complete segment text. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS: none over 20s in the PDF or the tail read.",
  "- Skip-navigation repair 2026-11-27: 1 panel line cleaned — 1 merged segment split (58:28/58:37). Split direction: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). The split is rate-plausible (58:37 ~133 wpm) but the whole-line rate (~120 wpm) is also plausible, so it rests on the bare-timestamp precedent only — recorded as a judgment call. Genuine caption word left untouched: 50:27 'the eventual navigation around the Cape of Good Hope' (same class as #26 2:56).",
  "- CHAPTERS: 12, titles AND times match the browser report 12/12. NOTE: while the panel was scrolled to about 1:43:53, a bold section header in the panel read 'Kenites'; no chapter button with that title appears in the panel's chapter list. DURATION: the player showed 2:01:44 vs the playlist's 2:01:45 (1s difference, the usual rounding). CC BUTTON: the browser report for this run establishes the player CC button read 'Subtitles/closed captions unavailable' on this video, so the builder's CC line stands. PLAYBACK NOTE: the video briefly played after a transcript click (advanced 1:40:40 to 1:44:04 while the browser read segments) and was re-paused; the panel content was unaffected.",
 ]})

append_one("039_Div94tH2yGw.txt", "039", 841, "2:01:09", "2:01:17", "2:02:14", 124, 145, {
 "tail_note": "- TAIL: 8 segments 2:01:17-2:02:14 from the live-panel tail read (same browser run as the PDF, 2026-11-27 05:14-06:10 PST). Tail text verified against the PDF-verified overlap (from 1:40:05): 124/145 exact matches. The 21 diffs: 18 are the live read truncating long segments — the PDF print, with wrapped lines joined, is fuller (1:40:31, 1:47:33, 1:48:01, 1:48:34, 1:48:42, 1:49:41, 1:50:20, 1:51:12, 1:51:58, 1:52:14, 1:53:28, 1:55:10, 1:55:36, 1:55:58, 1:57:05, 1:58:16, 2:00:28, 2:00:45); 2 are the print rendering '[ __ ]' where the live panel shows '[__]' (1:57:29, 1:57:42); 1 is the tail fuller by one word (2:01:09, '...the hate the Hebrew then' vs PDF '...the hate the Hebrew'). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. The 1:58:16/1:58:25 split is CORROBORATED: the tail's 1:58:25 text matches the split exactly (the tail's 1:58:16 is the truncated read of the same segment). NOTE: the browser report's claim that long segments were individually verified against the panel's full text does not hold for this video — the tail read truncates at 18 segments and the PDF is fuller there. Seam 2:01:09-2:01:17: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:23) and last segment (2:02:14) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 5:12 -> 5:34 (22s), 7:09 -> 8:47 (98s), 13:29 -> 13:53 (24s), 14:05 -> 14:39 (34s), 26:16 -> 26:39 (23s), 30:34 -> 30:58 (24s), 31:31 -> 31:54 (23s), 33:10 -> 33:31 (21s), 1:13:12 -> 1:13:33 (21s), 1:46:50 -> 1:47:11 (21s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-27: 2 panel lines cleaned — 2 merged segments split (1:38:34/1:38:46, 1:58:16/1:58:25). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). 1:58:16/1:58:25 is CORROBORATED by the live tail read (tail 1:58:25 text matches the split exactly). 1:38:34/1:38:46 is rate-neutral (whole ~80 wpm; A ~35, B ~140 wpm) and rests on the bare-timestamp precedent only — recorded as a judgment call.",
  "- CHAPTERS: 22, titles AND times match the browser report 22/22 (first-segment-derived). The video description lists the first 8 chapters with start times 0:00, 2:12, 4:24, 6:21, 8:53, 11:02, 13:19, 16:07 — a few seconds earlier than the panel's first segment under each heading (0:23, 2:17, 4:28, 6:23, 8:53, 11:05, 13:20, 16:07); the file uses the panel-derived times. DURATION: the player showed 2:02:19 vs the playlist's 2:02:20 (1s difference, the usual rounding). CC BUTTON: the browser report for this run establishes the player CC button read 'Subtitles/closed captions unavailable' on this video, so the builder's CC line stands. PRE-ROLL: a monday.com ad played through, then an X ad was skipped; the video was paused at 0:14.",
 ]})

append_one("040_SZh2ApSc9HY.txt", "040", 837, "1:59:24", "1:59:40", "2:01:24", 128, 134, {
 "tail_note": "- TAIL: 11 segments 1:59:40-2:01:24 from the live-panel tail read (same browser run as the PDF, 2026-11-27 05:14-06:10 PST). Tail text verified against the PDF-verified overlap (from 1:40:00): 128/134 exact matches. The 6 diffs: 1:49:22 — PDF line-break hyphenation ('so- called' vs tail 'so-called', same class as #20's 'anti- histamine'); 1:49:46 — the tail drops the opening clause ('this is what America looks like'); 1:53:48 — the tail drops 'you know' mid-segment; 1:55:56 — the tail truncates ('...who have traced' vs PDF '...who have traced their ancestry'); 1:52:19 and 1:54:23 — the print renders '[ __ ]' where the live panel shows '[__]'. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. NOTE: the browser report's claim that long segments were individually verified against the panel's full text does not hold for every segment here — the tail read drops or truncates text at 3 segments (1:49:46, 1:53:48, 1:55:56) and the PDF is fuller there. Seam 1:59:24-1:59:40 (16s): one or two segments may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run. NOTE: the report's tail header says 146 segments, but the tail as printed contains 145 — the count claim is not used; the file holds the 145 as printed (134 overlap + 11 beyond).",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:02) and last segment (2:01:24) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 9:56 -> 10:17 (21s), 24:09 -> 24:33 (24s), 29:40 -> 30:01 (21s), 56:16 -> 56:40 (24s), 1:00:16 -> 1:00:57 (41s), 1:03:22 -> 1:03:47 (25s), 1:25:00 -> 1:25:27 (27s), 1:46:50 -> 1:47:11 (21s), 1:50:59 -> 1:51:25 (26s), 1:51:25 -> 1:51:55 (30s), 2:00:35 -> 2:01:02 (27s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-27: 2 panel lines cleaned — 2 merged segments split (1:09:33/1:09:40, 1:13:45/1:13:53). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). Both splits are rate-neutral (1:09:33 whole ~144 wpm; A ~189, B ~105 wpm; 1:13:45 whole ~94 wpm; A ~128, B ~60 wpm) and rest on the bare-timestamp precedent only — recorded as judgment calls.",
  "- CHAPTERS: 19, titles AND times match the browser report 19/19 (first-segment-derived). DURATION: the player showed 2:01:32 vs the playlist's 2:01:33 (1s difference, the usual rounding). CC BUTTON: the browser report for this run establishes the player CC button read 'Subtitles/closed captions unavailable' on this video, so the builder's CC line stands. No pre-roll ad; the video was paused at 0:10.",
 ]})

print("APPEND OK")
