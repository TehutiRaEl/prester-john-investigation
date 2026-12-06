#!/usr/bin/env python3
"""Append the verified clean re-read tails (#63-#65) and tails (#66-#68)
from browser task c3c6d848 (ran 2026-11-29 05:11-05:34 PST, measured) to
their PARTIAL transcript files.

Preconditions (verified by analysis/overlap_063_068.py, exit 0):
- All six files match their headers (counts, first/last, chapters,
  non-decreasing timestamps).
- Overlap: #63 4/4 exact, #64 2 exact + 1 trunc, #65 4/4 exact,
  #66 36 exact + 2 trunc, #67 19 exact + 2 trunc, #68 10/10 exact;
  0 substantive, 0 missing. Anchors 2:50:41 / 2:54:34 / 2:53:21 exact.
- Only segments AFTER each PDF cutoff are appended. The PDF governs the
  overlap region; no overlap segment is re-appended.
- #67: Chapter 37 'Modern environmental concerns' (3:00:38) is added —
  the closing block's first segment is the first segment under it
  (first-segment-derived time). Chapter 38 'Final closing thoughts' has
  no segment and no reported time: NOT added; owed by a follow-up read.
- #64: chapters stay 101. The live panel shows 103; ch102 'Job's Piety'
  and ch103 'Mount Warram and Rivers' are named but their start times
  were NOT reported: NOT added; owed by a follow-up read.
- #67 seam hole 2:58:44-3:00:38 (114s) and #68 seam hole 2:30:52-2:32:44
  (112s) stay open; #66 seam 2:14:37-2:14:46 (9s) stays open. Follow-up
  panel re-reads are delegated to the next browser task. Nothing invented.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-29 05:11-05:34 PST"

def parse_ts(s):
    p = [int(x) for x in s.split(':')]
    return p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1]

def fmt_gap(a, b):
    return f"{a} -> {b} ({parse_ts(b)-parse_ts(a)}s)"

def seg_lines(text):
    out = []
    for line in text.splitlines():
        m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*\S)\s*$', line)
        if m:
            out.append((m.group(1), m.group(2)))
    return out

def gaps(segs):
    out = []
    for (t1, _), (t2, _) in zip(segs, segs[1:]):
        if parse_ts(t2) - parse_ts(t1) > 20:
            out.append(fmt_gap(t1, t2))
    return out

def load_json(name):
    with open(f"{BASE}/analysis/tails/{name}") as f:
        return json.load(f)

def tail_after(js, cutoff):
    return [s for s in js["tail"] if parse_ts(s["ts"]) > parse_ts(cutoff)]

def replace_line(text, prefix, new):
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, f"{prefix}: {len(hits)} hits"
    lines[hits[0]] = new
    return "\n".join(lines)

def replace_note(text, startswith, new):
    """Replace the single NOTES line starting with `startswith`."""
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(startswith)]
    assert len(hits) == 1, f"note {startswith}: {len(hits)} hits"
    lines[hits[0]] = new
    return "\n".join(lines)

def append_one(fname, n, pre_count, pre_last, cutoff, js_name,
               tail_note, extra_heading=None):
    path = f"{BASE}/transcripts/{fname}"
    with open(path) as f:
        text = f.read()
    assert "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---" in text, n
    assert "transcript_status: PARTIAL" in text, n
    segs = seg_lines(text)
    assert len(segs) == pre_count, f"{n}: {len(segs)} != {pre_count}"
    assert segs[-1][0] == pre_last, f"{n}: last {segs[-1][0]} != {pre_last}"
    js = load_json(js_name)
    tail = tail_after(js, cutoff)
    assert tail, f"{n}: empty tail"
    assert all(parse_ts(s["ts"]) > parse_ts(pre_last) for s in tail), n
    assert [parse_ts(s["ts"]) for s in tail] == sorted(
        parse_ts(s["ts"]) for s in tail), f"{n}: tail not ordered"

    new_count = pre_count + len(tail)
    new_last = tail[-1]["ts"]
    text = replace_line(text, "transcript_status:",
        "transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)")
    text = replace_line(text, "segments:",
        f"segments: {new_count} ({pre_count} verified from the saved panel PDF + "
        f"{len(tail)} from the clean live-panel tail re-read, {WINDOW}; "
        f"last segment not independently corroborated)")
    text = replace_line(text, "last_segment:", f"last_segment: {new_last}")
    # Replace the PARTIAL note (063-065) or the TAIL note (066-068).
    if "- PARTIAL:" in text:
        text = replace_note(text, "- PARTIAL:", tail_note)
    else:
        text = replace_note(text, "- TAIL:", tail_note)
    # Append segments before the footer.
    body = ""
    if extra_heading:
        body += f"\n{extra_heading}\n"
    for s in tail:
        body += f"{s['ts']} {s['text']}\n"
    footer_old = "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---"
    assert text.rstrip().endswith(footer_old), n
    text = text.rstrip()
    text = text[: -len(footer_old)] + body + "--- END OF TRANSCRIPT ---\n"
    # Caption gaps from the final file, appended as a NOTES line.
    new_segs = seg_lines(text)
    assert len(new_segs) == new_count, f"{n}: final {len(new_segs)} != {new_count}"
    ts_list = [parse_ts(t) for t, _ in new_segs]
    assert all(b >= a for a, b in zip(ts_list, ts_list[1:])), f"{n}: decrease"
    assert "PARTIAL" not in text, f"{n}: PARTIAL remains"
    gap_list = gaps(new_segs)
    gap_note = ("- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): "
                + (", ".join(gap_list) if gap_list else "none")
                + "; no segment in the PDF or the tail re-read at those points.")
    # Insert the gap note right after the tail note line (exact match).
    lines = text.split("\n")
    idx = [i for i, l in enumerate(lines) if l == tail_note]
    assert len(idx) == 1, f"{n}: tail note not found for gap insert"
    lines.insert(idx[0] + 1, gap_note)
    text = "\n".join(lines)
    with open(path, "w") as f:
        f.write(text)
    print(f"#{n}: {pre_count}+{len(tail)}={new_count} last={new_last} "
          f"gaps={len(gap_list)}")
    if gap_list:
        print(f"  gaps: {'; '.join(gap_list)}")
    return new_count, new_last

# --- #63: clean re-read, anchor 2:50:41 exact (4/4). Rejected refrain absent.
append_one("063_oIPiupaTLAk.txt", "063", 1323, "2:50:41", "2:50:41",
    "063_reread.json",
    "- TAIL (CLEAN RE-READ): 23 segments 2:50:50-2:53:36 from the clean live-panel tail re-read "
    "(browser task ran 2026-11-29 05:11-05:34 PST, video paused, panel read from ~2:50:00). "
    "This REPLACES the REJECTED tail read recorded below. Overlap anchor 2:50:41 matches the saved "
    "panel PDF EXACTLY (4/4 exact incl. 2:50:05, 2:50:26, 2:50:34). The 2:50:12 segment the re-read "
    "did not quote is in the PDF region of this file, so no segment is missing there. The rejected "
    "refrain 'the place where the copper was mined' does not appear in this re-read. Chapters: 26, "
    "unchanged. Last segment 2:53:36 vs 2:53:39 duration — 3 seconds of outro with no captions is normal. "
    "Last segment NOT independently corroborated by a second browser run.")

# --- #64: clean re-read, anchor 2:54:34 exact (2 exact + 1 trunc).
append_one("064_0gXtnwc3iug.txt", "064", 1316, "2:54:34", "2:54:34",
    "064_reread.json",
    "- TAIL (CLEAN RE-READ): 21 segments 2:54:43-2:57:32 from the clean live-panel tail re-read "
    "(browser task ran 2026-11-29 05:11-05:34 PST, video paused, panel read from ~2:54:00). "
    "This REPLACES the REJECTED tail read recorded below. Overlap anchor 2:54:34 matches the saved "
    "panel PDF EXACTLY (2 exact + 1 truncation; the PDF is fuller). The rejected phrase 'the ogom "
    "script is in [country]' does not appear; the panel instead says 'ogam is pronounced' at 2:54:55. "
    "CHAPTERS: this file keeps the PDF's 101 chapters. The live panel shows 103 chapters with topical "
    "titles (ch97 'Queen Sheba Theories' and ch98 'Ethiopian Theory' match this file exactly, which "
    "corroborates the topical list and does NOT revive the REJECTED mechanical list); ch102 'Job's Piety' "
    "and ch103 'Mount Warram and Rivers' are named but their start times were NOT reported — a follow-up "
    "read is needed before they can be added. Last segment 2:57:32 vs 2:57:36 duration — 4 seconds of "
    "outro with no captions is normal. Last segment NOT independently corroborated by a second browser run.")

# --- #65: clean re-read, anchor 2:53:21 exact (4/4).
append_one("065_xrHSgSncWV8.txt", "065", 1230, "2:53:21", "2:53:21",
    "065_reread.json",
    "- TAIL (CLEAN RE-READ): 25 segments 2:53:29-2:56:28 from the clean live-panel tail re-read "
    "(browser task ran 2026-11-29 05:11-05:34 PST, video paused, panel read from ~2:53:00). "
    "This REPLACES the REJECTED tail read recorded below. Overlap anchor 2:53:21 matches the saved "
    "panel PDF EXACTLY (4/4 exact incl. 2:53:02, 2:53:11, 2:53:12). The rejected refrain 'the place "
    "where the copper was mined' does not appear; the panel instead talks about steel capper, the word "
    "copper, copper color naga, and cities of gold at 2:53:02. CHAPTERS: the live panel shows 35 chapters "
    "with topical titles, matching this file's 35. Last segment 2:56:28 vs 2:56:32 duration — 4 seconds "
    "of outro with no captions is normal. Last segment NOT independently corroborated by a second browser run.")

# --- #66: tail closing block, overlap 2:13:49-2:14:37 (6 segs in the 36 exact + 2 trunc).
append_one("066_IOwHe0RDkmI.txt", "066", 1030, "2:14:37", "2:14:37",
    "066_tail.json",
    "- TAIL APPENDED: 17 segments 2:14:46-2:16:42 from the closing block of analysis/tails/066_tail.json "
    "(browser task ran 2026-11-29 05:11-05:34 PST). The start block (1:40:05-1:45:17, 32 segments) and the "
    "closing block's overlap (2:13:49-2:14:37, 6 segments) check against this PDF: 36 exact + 2 truncations, "
    "0 substantive, 0 missing — the PDF governs the overlap region and only segments after the cutoff are "
    "used. SEAM 2:14:37-2:14:46 (9s): one segment may exist in the gap; not invented — a follow-up panel "
    "re-read is delegated. Chapters: 16, unchanged (all tail segments fall under ch16 'Dragon clouds and "
    "genealogy'). Last segment 2:16:42 vs 2:16:47 duration — 5 seconds of outro with no captions is normal. "
    "Last segment NOT independently corroborated by a second browser run.")

# --- #67: tail closing block; NO overlap (seam hole 114s). Chapter 37 added.
append_one("067_aR3WmXwLKb8.txt", "067", 1295, "2:58:44", "2:58:44",
    "067_tail.json",
    "- TAIL APPENDED: 13 segments 3:00:38-3:02:22 from the closing block of analysis/tails/067_tail.json "
    "(browser task ran 2026-11-29 05:11-05:34 PST). The start block (1:39:54-1:42:58, 21 segments) checks "
    "against this PDF: 19 exact + 2 truncations, 0 substantive, 0 missing. SEAM HOLE 2:58:44-3:00:38 (114s): "
    "segments likely exist in this stretch that neither source captured — recorded, NOT filled; a follow-up "
    "panel re-read is delegated. The closing block has NO overlap with this PDF, so it rests on the browser's "
    "element-read verification alone (same class as the #58/#59 finals before their seam fills). CHAPTERS: 36 "
    "-> 37 — Chapter 37 'Modern environmental concerns' added at 3:00:38 (first-segment-derived time; the "
    "closing block's first segment is the first segment under it). Chapter 38 'Final closing thoughts' has no "
    "transcript segment after it in the live panel and its start time was NOT reported — a follow-up read is "
    "needed before it can be added. Last segment 3:02:22 vs 3:02:29 duration — 7 seconds of outro with no "
    "captions is normal. Last segment NOT independently corroborated by a second browser run.",
    extra_heading="## Chapter 37: Modern environmental concerns (3:00:38)")

# --- #68: tail closing block; NO overlap (seam hole 112s).
append_one("068_suL2NTBRFTo.txt", "068", 1108, "2:30:52", "2:30:52",
    "068_tail.json",
    "- TAIL APPENDED: 11 segments 2:32:44-2:34:03 from the closing block of analysis/tails/068_tail.json "
    "(browser task ran 2026-11-29 05:11-05:34 PST). The start block (1:39:51-1:41:14, 10 segments) checks "
    "against this PDF: 10/10 exact, 0 substantive, 0 missing. SEAM HOLE 2:30:52-2:32:44 (112s): segments "
    "likely exist in this stretch that neither source captured — recorded, NOT filled; a follow-up panel "
    "re-read is delegated. The closing block has NO overlap with this PDF, so it rests on the browser's "
    "element-read verification alone (same class as the #58/#59 finals before their seam fills). Chapters: 35, "
    "unchanged (all tail segments fall under ch35 'Final reflections on the quest'). Last segment 2:34:03 vs "
    "2:34:11 duration — 8 seconds of outro with no captions is normal. Last segment NOT independently "
    "corroborated by a second browser run.")

print("APPEND 063-068 OK")
