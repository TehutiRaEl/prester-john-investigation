#!/usr/bin/env python3
"""Append the live-panel tails for #035-#037 (browser task ran 2026-11-27
04:25-04:35 PST, measured) to the REPAIRED partial files.

Order: build -> repair -> append (the #14/#15 resolved order). The repair
already ran (analysis/repair_skipnav_035_037.py), so this script asserts
POST-REPAIR counts and post-repair overlap.

#035: 773 PDF + 10 tail (1:44:48-1:45:58) = 783. Overlap 27/28 exact;
      1 diff trivial: 1:41:50 PDF truncates at "...and though" vs tail
      "...and though in the sight of men they'd suffer" — PDF governs.
#036: 587 PDF + 10 tail (1:19:27-1:20:38) = 597. Overlap 26/26 exact.
#037: 422 PDF + 9 tail (58:13-59:15) = 431. Overlap 30/30 exact AFTER the
      repair (28/30 before: 56:52 is a PDF truncation, 57:01 is the merged
      line the repair splits — the tail's 57:01 text matches the split
      exactly, corroborating the split direction).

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
WINDOW = "2026-11-27 04:25-04:35 PST"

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
    # remove the builder's PARTIAL footer (it would otherwise sit mid-file),
    # then append the tail segments and the final footer.
    partial_footer = "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---\n"
    assert text.count(partial_footer) == 1, f"{fname}: PARTIAL footer not found uniquely"
    text = text.replace(partial_footer, "", 1)
    body = text.rstrip("\n") + "\n" + "\n".join(f"{ts} {tx}" for ts, tx in beyond) + "\n--- END OF TRANSCRIPT ---\n"
    # header updates: replace the WHOLE status line (no dangling clause)
    body = re.sub(r'(?m)^transcript_status: PARTIAL.*$',
                  "transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)",
                  body, count=1)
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
    final_text = open(path).read()
    final = seg_lines(final_text)
    assert len(final) == total, f"{fname}: final count {len(final)} != {total}"
    assert final[-1][0] == tail_last, f"{fname}: final last {final[-1][0]} != {tail_last}"
    check_nondecreasing(final, fname)
    assert "transcript_status: TRANSCRIBED" in final_text
    assert "PARTIAL" not in final_text, f"{fname}: PARTIAL still present"
    assert final_text.rstrip("\n").endswith("--- END OF TRANSCRIPT ---"), f"{fname}: footer not at end"
    print(f"{fname}: {pdf_segs} + {len(beyond)} = {total} segs, 0:??-{tail_last} OK")

append_one("035_2K3rrDCUqms.txt", "035", 773, "1:44:35", "1:44:48", "1:45:58", 27, 28, {
 "tail_note": "- TAIL: 10 segments 1:44:48-1:45:58 from the live-panel tail read (same browser run as the PDF, 2026-11-27 04:25-04:35 PST). Tail text verified against the PDF-verified overlap (from 1:41:03): 27/28 exact matches. The 1 diff is trivial: 1:41:50, where the PDF print truncates at '...and though' vs the tail's '...and though in the sight of men they'd suffer' — the PDF governs. The tail text is used ONLY for segments after the PDF cutoff. Seam 1:44:35-1:44:48: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:02) and last segment (1:45:58) match this file. Where the panel's list view truncated a long segment, the browser verified the full text by reading the individual transcript element, so the tail is the panel's complete segment text. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 37:04 -> 37:28 (24s), 43:46 -> 44:18 (32s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-27: 1 panel line cleaned — 1 merged segment split (1:04:28/1:04:35). Split direction: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). The split is rate-plausible (1:04:35 ~140 wpm) and rests on the bare-timestamp precedent only — recorded as a judgment call.",
  "- CHAPTERS: none — the first chapterless video in the series. The 'In this video' panel shows only Timeline and Transcript tabs, and the expanded description has no Chapters section. The builder was patched (analysis/build_transcript_from_pdf.py) to fall back to the first timestamped segment when no 'Chapter 1:' heading exists. DURATION: the player showed 1:45:59 vs the playlist's 1:46:00 (1s difference, the usual rounding). CC BUTTON: the browser report for this run establishes the player CC button read 'Subtitles/closed captions unavailable' on this video, so the builder's CC line stands.",
 ]})

append_one("036_OQZv08jUIwc.txt", "036", 587, "1:19:19", "1:19:27", "1:20:38", 26, 26, {
 "tail_note": "- TAIL: 10 segments 1:19:27-1:20:38 from the live-panel tail read (same browser run as the PDF, 2026-11-27 04:25-04:35 PST). Tail text verified against the PDF-verified overlap (from 1:16:06): 26/26 exact matches, zero diffs. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:19:19-1:19:27: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (1:20:38) match this file. Where the panel's list view truncated a long segment, the browser verified the full text by reading the individual transcript element, so the tail is the panel's complete segment text. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 43:15 -> 43:37 (22s); no segment in the PDF or the tail read at that point.",
  "- Skip-navigation repair 2026-11-27: 3 panel lines cleaned — 3 merged segments split (23:37/23:46, 31:09/31:18, 35:04/35:09). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). All three splits are rate-plausible (23:46 ~193 wpm, 31:18 ~165 wpm, 35:09 ~48 wpm) and rest on the bare-timestamp precedent only — recorded as judgment calls.",
  "- CHAPTERS: 26, titles match the browser report 26/26; builder times are first-segment-derived (ch. 2 2:32 vs report 2:28, ch. 3 5:30 vs 5:25, ch. 17 43:37 vs 43:19, ch. 26 59:50 vs 59:41) — the usual derived convention. DURATION: the player showed 1:20:45 vs the playlist's 1:20:46 (1s difference, the usual rounding). CC BUTTON: the browser report for this run establishes the player CC button read 'Subtitles/closed captions unavailable' on this video, so the builder's CC line stands.",
 ]})

append_one("037_rtquNy5mnZA.txt", "037", 422, "58:05", "58:13", "59:15", 30, 30, {
 "tail_note": "- TAIL: 9 segments 58:13-59:15 from the live-panel tail read (same browser run as the PDF, 2026-11-27 04:25-04:35 PST). Tail text verified against the PDF-verified overlap (from 54:01): 30/30 exact matches AFTER the Skip-navigation repair (28/30 before: 56:52 is a PDF truncation, 57:01 is the merged line the repair splits — the tail's 57:01 text matches the split exactly, corroborating the split direction). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 58:05-58:13: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (59:15, 'buy') match this file. Where the panel's list view truncated a long segment, the browser verified the full text by reading the individual transcript element, so the tail is the panel's complete segment text. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 27:51 -> 28:17 (26s); no segment in the PDF or the tail read at that point.",
  "- Skip-navigation repair 2026-11-27: 3 panel lines cleaned — 2 merged segments split (7:06/7:13, 56:52/57:01) and 1 text prepended to the following segment's existing line (39:19 -> 39:28 'weave'). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). 56:52/57:01 is CORROBORATED by the live tail read (tail 57:01 text matches the split exactly). 7:06/7:13 (~150 wpm) and 39:28 (~120 wpm) are rate-plausible and rest on the bare-timestamp precedent only — recorded as judgment calls.",
  "- CHAPTERS: 5 inline headings (no timed Chapters list — the panel is titled only 'Transcript', no Chapters tab, and the description has no Chapters section): Introduction to the Book (0:00), The History of Prester John (1:35), Connection to America (34:51), The Letter and Legends (40:32), Interpreting the Text (46:12). Builder times match the report exactly 5/5. DURATION: the player showed 59:15 vs the playlist's 59:16 (1s difference, the usual rounding). CC BUTTON: the browser report for this run establishes the player CC button read 'Subtitles/closed captions unavailable' on this video, so the builder's CC line stands.",
 ]})

print("APPEND OK")
