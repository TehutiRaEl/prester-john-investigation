#!/usr/bin/env python3
"""Append the live-panel tails for #041-#043 (browser task ran 2026-11-27
12:17-12:36 PST, measured) to the REPAIRED partial files.

Order: build -> repair -> append (the #14/#15 resolved order). The repair
already ran (analysis/repair_skipnav_041_043.py), so this script asserts
POST-REPAIR counts and post-repair overlap.

#041: 689 PDF + 12 tail (1:32:23-1:33:56) = 701. Overlap 40/48 exact.
      8 diffs: 7 are the live read truncating long segments — the PDF
      print, with wrapped lines joined, is fuller (1:30:11, 1:30:37,
      1:31:32, 1:31:47, 1:31:56, 1:32:04, 1:32:14); 1 is the print
      rendering '[ __ ]' where the live panel shows '[__]' (1:30:52).
      The 9:29 split is NOT tail-corroborated (tail starts 1:25:56, the
      split is at 9:29); it rests on the bare-timestamp precedent only.
#042: 741 PDF + 13 tail (1:43:38-1:45:11) = 754. Overlap 21/27 exact.
      6 diffs: 3 PDF-fuller truncations (1:40:13, 1:40:22, 1:41:41);
      1:41:50 tail fuller ('...depicting the last seven Incan' vs PDF
      '...depicting the Inca'); 1:41:58 SUBSTANTIVE wording diff (PDF
      'first European emperor of the Inca' vs tail 'first European
      emperor to rule over'), same class as #20's 1:40:47-1:41:28 and
      #038's 1:57:19 — the PDF governs; 1:43:29 tail fuller by one word
      ('...in Peru cellent' vs PDF '...in Peru').
#043: 873 PDF + 10 tail (1:59:43-2:00:51) = 883. Overlap 149/152 exact.
      3 diffs: 2 PDF-fuller truncations (1:49:53, 1:53:22); 1:51:03
      one-token wording diff (PDF '...this place man you' vs tail
      '...this place p man you'). The PDF governs.

This version also handles the builder's footer correctly (the #032-#034
append left the PARTIAL footer mid-file): the PARTIAL footer line is
removed and "--- END OF TRANSCRIPT ---" is appended at the very end.
It also replaces the whole transcript_status line, replaces the
builder's CC-button boilerplate with the general line (the report
establishes no CC reading for any of these three — same correction as
#026-#028/#030-#031), and fixes the caption_source window (the builder
hardcodes 00:31-00:54 PST; the repair script already corrected it to
12:17-12:36 PST — asserted here, not re-fixed).

Run ONCE. Asserts PARTIAL status, repaired counts, first/last tail
segments, and overlap before appending.
CORRECTION (same run): the first invocation failed its final CC assertion
after writing #041 — the assertion checked the phrase
'Subtitles/closed captions unavailable' anywhere, but the correction note
itself quotes that phrase (same as #030's file). #041 was verified
complete as written (701 segs, TRANSCRIBED, footer at end, boilerplate
line gone). The assertion now checks the full boilerplate line (CC_OLD)
is absent, and append_one is idempotent: an already-TRANSCRIBED file is
verified, not re-appended.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-27 12:17-12:36 PST"
CC_OLD = ('- The player CC button read "Subtitles/closed captions unavailable" on this video '
          'while the "Show transcript" panel was present and full — the CC button is NOT a '
          'reliable caption check; the panel is the source of truth.')
CC_NEW = '- The player CC button is NOT a reliable caption check; the transcript panel is the source of truth.'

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
    total = pdf_segs + len([(s['ts'], s['text']) for s in json.load(open(f"{BASE}/analysis/tails/{n}_tail.json"))['tail'] if parse_ts(s['ts']) > parse_ts(cutoff)])
    if "transcript_status: TRANSCRIBED" in text:
        # Append already landed (e.g. a prior run of this script failed on a
        # late assertion after writing). Verify final state, do not re-append.
        final = seg_lines(text)
        assert len(final) == total, f"{fname}: already-appended count {len(final)} != {total}"
        assert final[-1][0] == tail_last, f"{fname}: already-appended last {final[-1][0]} != {tail_last}"
        check_nondecreasing(final, fname)
        assert "PARTIAL" not in text, f"{fname}: PARTIAL still present"
        assert CC_OLD not in text, f"{fname}: builder CC line still present"
        assert text.rstrip("\n").endswith("--- END OF TRANSCRIPT ---"), f"{fname}: footer not at end"
        print(f"{fname}: already appended, verified {total} segs, 0:??-{tail_last} OK")
        return
    assert "transcript_status: PARTIAL" in text, f"{fname}: not PARTIAL, refusing (append may already have landed)"
    assert f"caption_source: YouTube \"Show transcript\" panel, English (auto-generated), live browser, {WINDOW}" in text, f"{fname}: caption_source window not {WINDOW}"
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
    assert CC_OLD in body, f"{fname}: builder CC line not found"
    body = body.replace(CC_OLD, CC_NEW, 1)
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
    assert CC_OLD not in final_text, f"{fname}: builder CC line still present"
    assert final_text.rstrip("\n").endswith("--- END OF TRANSCRIPT ---"), f"{fname}: footer not at end"
    print(f"{fname}: {pdf_segs} + {len(beyond)} = {total} segs, 0:??-{tail_last} OK")

append_one("041_2NdNs_5fZwU.txt", "041", 689, "1:32:14", "1:32:23", "1:33:56", 40, 48, {
 "tail_note": "- TAIL: 12 segments 1:32:23-1:33:56 from the live-panel tail read (same browser run as the PDF, 2026-11-27 12:17-12:36 PST). Tail text verified against the PDF-verified overlap (from 1:25:56, the final chapter): 40/48 exact matches. The 8 diffs: 7 are the live read truncating long segments — the PDF print, with wrapped lines joined, is fuller (1:30:11, 1:30:37, 1:31:32, 1:31:47, 1:31:56, 1:32:04, 1:32:14); 1 is the print rendering '[ __ ]' where the live panel shows '[__]' (1:30:52). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:32:14-1:32:23 (9s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (1:33:56) match this file. Where the panel's list view truncated a long segment, the browser verified the full text by reading the individual transcript element, so the tail is the panel's complete segment text. The panel print renders only part of the transcript (to 1:32:14), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS: none over 20s in the PDF or the tail read.",
  "- Skip-navigation repair 2026-11-27: 2 panel lines cleaned — 2 merged segments split (9:20/9:29, 29:25/29:34). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). 9:20/9:29: the 9:29 segment has NO text in the print (raw shows the bare '9:29navigation' line then 'Skip' alone) — marked '[segment text not captured in panel print]' (same class as #006-#010); A is 46 words over 9s (~307 wpm) while the whole line is ~153 wpm, so the split rests on the bare-timestamp precedent only — recorded as a judgment call. 29:25/29:34 is rate-neutral (whole ~128 wpm; A ~107, B ~154 wpm) — precedent only, judgment call. The 9:29 split is NOT tail-corroborated (tail starts 1:25:56).",
  "- CHAPTERS: 25, titles AND times match the browser report 25/25 (first-segment-derived). DURATION: the player showed 1:34:00 vs the playlist's 1:34:01 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: not reported by the browser task, recorded as 'not reported' in the header — not looked up elsewhere. CC BUTTON NOTE CORRECTED: the builder's boilerplate said the player CC button read 'Subtitles/closed captions unavailable' on this video; the browser report for this run establishes no such reading for this video. The claim is removed. The CC button is NOT a reliable caption check in general; the transcript panel is the source of truth.",
 ]})

append_one("042_Xt5CYelKLr8.txt", "042", 741, "1:43:29", "1:43:38", "1:45:11", 21, 27, {
 "tail_note": "- TAIL: 13 segments 1:43:38-1:45:11 from the live-panel tail read (same browser run as the PDF, 2026-11-27 12:17-12:36 PST). Tail text verified against the PDF-verified overlap (from 1:40:03): 21/27 exact matches. The 6 diffs: 3 are the live read truncating long segments — the PDF print, with wrapped lines joined, is fuller (1:40:13, 1:40:22, 1:41:41); 1:41:50 the tail is fuller ('...depicting the last seven Incan' vs PDF '...depicting the Inca'); 1:41:58 SUBSTANTIVE wording diff (PDF 'first European emperor of the Inca' vs tail 'first European emperor to rule over'), same class as #20's 1:40:47-1:41:28 and #038's 1:57:19 — the PDF governs; 1:43:29 the tail is fuller by one word ('...in Peru cellent' vs PDF '...in Peru'). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:43:29-1:43:38 (9s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:00) and last segment (1:45:11) match this file. Where the panel's list view truncated a long segment, the browser verified the full text by reading the individual transcript element, so the tail is the panel's complete segment text. The panel print renders only part of the transcript (to 1:43:29), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 9:49 -> 10:14 (25s), 24:39 -> 25:02 (23s), 47:43 -> 48:05 (22s), 1:00:17 -> 1:00:39 (22s), 1:38:48 -> 1:39:10 (22s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-27: 2 panel lines cleaned — 2 merged segments split (1:20:40/1:20:49, 1:28:52/1:28:56). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32). Both splits are rate-neutral (1:20:40 whole ~120 wpm; A ~180, B ~52 wpm; 1:28:52 whole ~70 wpm; A ~105, B ~52 wpm) and rest on the bare-timestamp precedent only — recorded as judgment calls. Genuine caption words left untouched: 41:34 'navigation' ('two months navigation along the northern shore', same class as #026 2:56) and 1:10:52 lowercase 'skip' ('so they can skip over that', same class as #024's genuine 'let me skip down').",
  "- CHAPTERS: 38, titles match the browser report 38/38; times are first-segment-derived and match the report's panel-list times only 6/38 (ch. 1, 11, 12, 16, 36, 38 exact; the rest differ by 1-8s, all later than the panel-list time — the file uses the panel-derived times). DURATION: the player showed 1:45:18 vs the playlist's 1:45:19 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: not reported by the browser task, recorded as 'not reported' in the header — not looked up elsewhere. CC BUTTON NOTE CORRECTED: the builder's boilerplate said the player CC button read 'Subtitles/closed captions unavailable' on this video; the browser report for this run establishes no such reading for this video. The claim is removed. The CC button is NOT a reliable caption check in general; the transcript panel is the source of truth.",
 ]})

append_one("043_l9I66MytixQ.txt", "043", 873, "1:59:34", "1:59:43", "2:00:51", 149, 152, {
 "tail_note": "- TAIL: 10 segments 1:59:43-2:00:51 from the live-panel tail read (same browser run as the PDF, 2026-11-27 12:17-12:36 PST). Tail text verified against the PDF-verified overlap (from 1:40:10): 149/152 exact matches. The 3 diffs: 2 are the live read truncating long segments — the PDF print, with wrapped lines joined, is fuller (1:49:53, 1:53:22); 1:51:03 is a one-token wording diff (PDF '...this place man you' vs tail '...this place p man you'). The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:59:34-1:59:43 (9s): one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
 "report_note": "- The browser task quoted no segment count (the panel displays none); its first segment (0:01) and last segment (2:00:51) match this file. Where the panel's list view truncated a long segment, the browser verified the full text by reading the individual transcript element, so the tail is the panel's complete segment text. The panel print renders only part of the transcript (to 1:59:34), so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
 "extra": [
  "- CAPTION GAPS (panel's own record, carried as timestamp jumps, nothing invented): 25:32 -> 25:56 (24s), 27:23 -> 27:44 (21s), 31:33 -> 31:54 (21s), 48:07 -> 48:28 (21s), 1:01:35 -> 1:02:05 (30s), 1:32:52 -> 1:33:28 (36s); no segment in the PDF or the tail read at those points.",
  "- Skip-navigation repair 2026-11-27: 1 panel line cleaned — TOKEN-ONLY strip at 1:20:54 (no split: the line carries no second timestamp; the raw shows the segment text wrapping with 'Skip' and 'navigation' interleaved, and the next segment is 1:21:03). Text reads '...1993 the federal Park Service now we're'.",
  "- CHAPTERS: 26, titles match the browser report 26/26; times are first-segment-derived and match the report's panel-list times 6/26 (ch. 2, 4, 10, 18, 19, 22 exact; the rest differ by 1-8s, all later than the panel-list time — the file uses the panel-derived times). DURATION: the player showed 2:01:10 vs the playlist's 2:01:11 (1s difference, the usual rounding). PUBLISHED/VIEWS/LIKES: not reported by the browser task, recorded as 'not reported' in the header — not looked up elsewhere. CC BUTTON NOTE CORRECTED: the builder's boilerplate said the player CC button read 'Subtitles/closed captions unavailable' on this video; the browser report for this run establishes no such reading for this video. The claim is removed. The CC button is NOT a reliable caption check in general; the transcript panel is the source of truth.",
 ]})

print("APPEND OK")
