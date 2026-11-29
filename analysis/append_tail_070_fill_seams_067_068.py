#!/usr/bin/env python3
"""Append the verified #70 tail and fill the #67/#68 seams, resolve the #66
seam, and add the #64 chapters, from browser task 7235ea31 (ran 2026-11-29
06:07-06:23 PST, measured).

Preconditions (verified by analysis/overlap_069_071_seams.py, exit 0):
- #70 tail overlap 35:00-43:41: 18 exact + 48 truncations, 0 substantive,
  0 missing. Only the 8 segments after the PDF cutoff (43:52-45:09) are
  appended. #70 goes FULL (319+8=327).
- #69 tail REJECTED (1 exact + 1 trunc + 5 subst + 24 missing) and #71 tail
  REJECTED (0 exact + 0 trunc + 2 subst + 38 missing): NOTHING from those
  JSONs is appended here. #69 stays PARTIAL (1220 segs), #71 stays PARTIAL
  (1441 segs); clean tail re-reads are delegated by the next run.
- #67 seam: anchor 2:58:44 truncation (PDF fuller), closing block
  3:00:38-3:02:22 checks 2 exact + 17 truncations, 0 substantive — EXCEPT
  the re-read lists one segment the banked tail lacks, 3:02:14 ("we know
  it's a lot going on right now so you know we're seeking for a
  [purpose...]"), bracketed by two verified segments (3:02:06 trunc,
  3:02:22 exact). It is inserted too, flagged in the header as a
  single-read segment (the first tail read had no segment at 3:02:14).
  #67: 1308+14=1322 (13 seam + 1 closing).
- #68 seam: anchor 2:30:52 truncation (PDF fuller), boundary 2:32:44
  truncation, closing block 2:32:44-2:34:03 checks 4 exact + 14
  truncations, 0 substantive. #68: 1119+13=1132.
- #66 seam RESOLVED as no-gap: the re-read shows NO segment between
  2:14:37 and 2:14:46 [Music]; its closing block checks 16 exact + 6
  truncations, 0 substantive, 0 missing. Nothing inserted; the last
  segment IS now independently corroborated.
- #64 ch102 'Job's Piety' (2:54:43) + ch103 'Mount Warram and Rivers'
  (2:56:26): verified against the banked file (2:54:34 truncation,
  2:54:43 [Music], 2:56:19 exact, 2:56:26 exact). Headings inserted;
  chapters 101 -> 103. #67 ch38 'Final closing thoughts' is NOT added:
  the heading sits after the last segment (3:02:22) with no captioned
  segment under it; its start is >3:02:22, not a precise timestamp.
Run ONCE.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-29 06:07-06:23 PST"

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

def chapters(text):
    out = []
    for line in text.splitlines():
        m = re.match(r'^## Chapter (\d+): (.*) \((\d{1,2}:\d{2}(?::\d{2})?)\)\s*$', line)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3)))
    return out

def gaps(segs):
    out = []
    for (t1, _), (t2, _) in zip(segs, segs[1:]):
        if parse_ts(t2) - parse_ts(t1) > 20:
            out.append(f"{t1} -> {t2} ({parse_ts(t2)-parse_ts(t1)}s)")
    return out

def classify(tail_text, file_text):
    if tail_text == file_text:
        return "exact"
    if '[' in tail_text and tail_text not in ("[Music]", "[__]"):
        prefix = tail_text.split('[')[0].rstrip()
        if prefix and file_text.startswith(prefix):
            return "truncation"
    return "substantive"

def replace_line(text, prefix, new):
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, f"{prefix}: {len(hits)} hits"
    lines[hits[0]] = new
    return "\n".join(lines)

def replace_note(text, startswith, new):
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(startswith)]
    assert len(hits) == 1, f"note {startswith}: {len(hits)} hits"
    lines[hits[0]] = new
    return "\n".join(lines)

def load_json(name):
    with open(f"{BASE}/analysis/tails/{name}") as f:
        return json.load(f)

# ---------------- #70: append tail, go FULL ----------------
path = f"{BASE}/transcripts/070_tiNmEDHcJUg.txt"
text = open(path).read()
assert "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---" in text
assert "transcript_status: PARTIAL" in text
segs = seg_lines(text)
assert len(segs) == 319 and segs[-1][0] == "43:41", f"#70: {len(segs)} segs, last {segs[-1][0]}"
j70 = load_json("070_tail.json")
tail = [s for s in j70["tail"] if parse_ts(s["ts"]) > parse_ts("43:41")]
assert len(tail) == 8 and tail[0]["ts"] == "43:52" and tail[-1]["ts"] == "45:09", \
    f"#70 tail: {len(tail)} segs {tail[0]['ts']}-{tail[-1]['ts']}"
tail_note = ("- TAIL APPENDED: 8 segments 43:52-45:09 from analysis/tails/070_tail.json (browser task ran "
             "2026-11-29 06:07-06:23 PST). The tail's overlap 35:00-43:41 checks against this PDF: 18 exact + "
             "48 truncations (live read cut at panel width; PDF fuller), 0 substantive, 0 missing — the PDF "
             "governs the overlap region and only segments after the cutoff are used. Last segment 45:09 vs "
             "45:18 player duration — 9 seconds of outro with no captions is normal. Last segment NOT "
             "independently corroborated by a second browser run.")
text = replace_line(text, "transcript_status:",
    "transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)")
text = replace_line(text, "segments:",
    "segments: 327 (319 verified from the saved panel PDF + 8 from the live-panel tail re-read, "
    "2026-11-29 06:07-06:23 PST; last segment not independently corroborated)")
text = replace_line(text, "last_segment:", "last_segment: 45:09")
text = replace_note(text, "- PARTIAL:", tail_note)
body = "".join(f"{s['ts']} {s['text']}\n" for s in tail)
footer_old = "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---"
assert text.rstrip().endswith(footer_old)
text = text.rstrip()[: -len(footer_old)] + body + "--- END OF TRANSCRIPT ---\n"
new_segs = seg_lines(text)
assert len(new_segs) == 327
assert all(parse_ts(b) >= parse_ts(a) for (a, _), (b, _) in zip(new_segs, new_segs[1:])), "#70: decrease"
assert "PARTIAL" not in text, "#70: PARTIAL remains"
gap_list = gaps(new_segs)
gap_note = ("- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): "
            + (", ".join(gap_list) if gap_list else "none") + ".")
lines = text.split("\n")
idx = [i for i, l in enumerate(lines) if l == tail_note]
assert len(idx) == 1
lines.insert(idx[0] + 1, gap_note)
open(path, "w").write("\n".join(lines))
print(f"#70: 319+8=327 last=45:09 gaps={len(gap_list)}")
if gap_list:
    print(f"  gaps: {'; '.join(gap_list)}")

# ---------------- seam fills #67 / #68 ----------------
def fill_seam(fname, seamfile, pre_count, new_count, overlap_ts, boundary_ts,
              insert_range, filled_note, gaps_old_entry):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    seam = [(s["ts"], s["text"]) for s in load_json(seamfile)["seam"]]
    by_ts = {t: x for t, x in seg_lines(text)}
    assert "transcript_status: TRANSCRIBED" in text
    assert len(seg_lines(text)) == pre_count, f"{fname}: {len(seg_lines(text))} != {pre_count}"
    ov = [s for s in seam if s[0] == overlap_ts]
    assert len(ov) == 1 and classify(ov[0][1], by_ts[overlap_ts]) in ("exact", "truncation"), \
        f"{fname}: overlap {overlap_ts} mismatch"
    bd = [s for s in seam if s[0] == boundary_ts]
    assert len(bd) == 1 and classify(bd[0][1], by_ts[boundary_ts]) in ("exact", "truncation"), \
        f"{fname}: boundary {boundary_ts} mismatch"
    new = [s for s in seam if parse_ts(insert_range[0]) <= parse_ts(s[0]) <= parse_ts(insert_range[1])]
    new = [s for s in new if s[0] not in by_ts]
    assert new, f"{fname}: no new segments"
    # Insert each new segment before the first file segment with a later
    # timestamp (each in its correct position — the seam segments belong
    # before the existing tail start, 3:02:14 belongs between 3:02:06 and
    # 3:02:22). If that segment is preceded by a chapter heading belonging
    # to it, insert before the heading instead.
    lines = text.splitlines(keepends=True)
    for ts, tx in new:
        idx = None
        for i, l in enumerate(lines):
            m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+', l)
            if m and parse_ts(m.group(1)) > parse_ts(ts):
                idx = i
                break
        assert idx is not None, f"{fname}: no insertion point for {ts}"
        if idx > 0 and lines[idx - 1].startswith("## Chapter"):
            idx -= 1
        lines.insert(idx, f"{ts} {tx}\n")
    text = "".join(lines)
    final = seg_lines(text)
    assert len(final) == new_count, f"{fname}: {len(final)} != {new_count}"
    assert all(parse_ts(b) >= parse_ts(a) for (a, _), (b, _) in zip(final, final[1:])), f"{fname}: decrease"
    text = replace_line(text, "segments:",
        f"segments: {new_count} ({pre_count} before the seam fill + {len(new)} from the follow-up panel "
        f"re-read, 2026-11-29 06:07-06:23 PST; last segment independently corroborated by the second "
        f"browser run — see the SEAM FILLED note)")
    text = text.replace("Last segment NOT independently corroborated by a second browser run.",
                        "Last segment IS now independently corroborated by the second browser run "
                        "(seam re-read 2026-11-29 06:07-06:23 PST confirms the closing block verbatim).", 1)
    text = replace_note(text, "- TAIL APPENDED:", filled_note)
    gap_list = gaps(final)
    assert gaps_old_entry not in "; ".join(gap_list), f"{fname}: seam gap still in gaps"
    gap_note = ("- CAPTION GAPS (from the final file, timestamp jumps >20s, nothing invented): "
                + (", ".join(gap_list) if gap_list else "none") + "; no segment in the PDF or the tail re-read at those points.")
    # replace the old gaps note (it starts with '- CAPTION GAPS')
    lines = text.split("\n")
    gidx = [i for i, l in enumerate(lines) if l.startswith("- CAPTION GAPS")]
    assert len(gidx) == 1, f"{fname}: gaps note not found"
    lines[gidx[0]] = gap_note
    open(path, "w").write("\n".join(lines))
    print(f"{fname}: {pre_count}+{len(new)}={new_count} gaps={len(gap_list)}")
    if gap_list:
        print(f"  gaps: {'; '.join(gap_list)}")

fill_seam("067_aR3WmXwLKb8.txt", "067_seam.json", 1308, 1322,
          "2:58:44", "3:00:38", ("2:58:53", "3:02:14"),
          ("- TAIL APPENDED: 13 segments 3:00:38-3:02:22 from the closing block of analysis/tails/067_tail.json "
           "(browser task ran 2026-11-29 05:11-05:34 PST). SEAM FILLED 2026-11-29: the 13 segments 2:58:53-3:00:29 "
           "were inserted from the follow-up panel re-read (browser task ran 2026-11-29 06:07-06:23 PST, measured); "
           "the re-read's 2:58:44 overlap is a truncation of the banked PDF text (PDF fuller) and its 3:00:38 boundary "
           "is a truncation of the banked tail text. The seam is now continuous (2:58:44-3:00:38, max jump 9s). "
           "PLUS 1 segment at 3:02:14 ('we know it's a lot going on right now so you know we're seeking for a "
           "[purpose...]') from the same re-read — the first tail read had no segment there; bracketed by two verified "
           "segments (3:02:06 truncation, 3:02:22 exact), single-read, flagged not fact. Chapter 38 'Final closing "
           "thoughts' has no transcript segment after it in the live panel (heading sits after 3:02:22; video ends "
           "3:02:28) — its start is >3:02:22, NOT added. Last segment 3:02:22 vs 3:02:29 duration — 7 seconds of outro "
           "with no captions is normal."),
          "2:58:44 -> 3:00:38 (114s)")

fill_seam("068_suL2NTBRFTo.txt", "068_seam.json", 1119, 1132,
          "2:30:52", "2:32:44", ("2:31:05", "2:32:36"),
          ("- TAIL APPENDED: 11 segments 2:32:44-2:34:03 from the closing block of analysis/tails/068_tail.json "
           "(browser task ran 2026-11-29 05:11-05:34 PST). SEAM FILLED 2026-11-29: the 13 segments 2:31:05-2:32:36 "
           "were inserted from the follow-up panel re-read (browser task ran 2026-11-29 06:07-06:23 PST, measured); "
           "the re-read's 2:30:52 overlap and 2:32:44 boundary are truncations of the banked texts (PDF/tail fuller). "
           "The seam is now continuous (2:30:52-2:32:44, max jump 13s). The re-read confirms the 11 final segments "
           "2:32:44-2:34:03 verbatim. Last segment 2:34:03 vs 2:34:11 duration — 8 seconds of outro with no captions "
           "is normal."),
          "2:30:52 -> 2:32:44 (112s)")

# ---------------- #66: seam resolved, no insert ----------------
path = f"{BASE}/transcripts/066_IOwHe0RDkmI.txt"
text = open(path).read()
assert len(seg_lines(text)) == 1047
old_seam = ("SEAM 2:14:37-2:14:46 (9s): one segment may exist in the gap; not invented — "
            "a follow-up panel re-read is delegated.")
new_seam = ("SEAM 2:14:37-2:14:46 (9s) RESOLVED 2026-11-29: the follow-up panel re-read (browser task ran "
            "2026-11-29 06:07-06:23 PST, measured) shows NO segment between 2:14:37 and 2:14:46 [Music] — "
            "the 9s is just spacing, not a missing segment; nothing inserted. The re-read's closing block "
            "2:14:46-2:16:42 checks against the banked tail: 16 exact + 6 truncations, 0 substantive, 0 missing.")
assert old_seam in text
text = text.replace(old_seam, new_seam, 1)
old_seam2 = "Seam 2:14:37-2:14:46 (9s): one segment may exist in the gap; not invented."
assert old_seam2 in text
text = text.replace(old_seam2,
    "Seam 2:14:37-2:14:46 (9s) RESOLVED 2026-11-29 (no segment exists there — see the TAIL APPENDED note).", 1)
assert "Last segment NOT independently corroborated by a second browser run." in text
text = text.replace("Last segment NOT independently corroborated by a second browser run.",
                    "Last segment IS now independently corroborated by the second browser run "
                    "(seam re-read 2026-11-29 06:07-06:23 PST confirms the closing block verbatim).", 1)
assert len(seg_lines(text)) == 1047
open(path, "w").write(text)
print("#66: seam resolved as no-gap, 1047 segs unchanged, last segment now corroborated")

# ---------------- #64: add chapters 102 + 103 ----------------
path = f"{BASE}/transcripts/064_0gXtnwc3iug.txt"
text = open(path).read()
assert len(seg_lines(text)) == 1337
assert len(chapters(text)) == 101
lines = text.splitlines(keepends=True)
def insert_heading(lines, ts, heading):
    idx = [i for i, l in enumerate(lines) if l.startswith(ts + " ")]
    assert len(idx) == 1, f"#64: {ts} segment not found"
    assert "## Chapter" not in lines[idx[0] - 1], f"#64: heading already before {ts}"
    lines.insert(idx[0], heading + "\n")
    return lines
lines = insert_heading(lines, "2:54:43", "## Chapter 102: Job's Piety (2:54:43)")
lines = insert_heading(lines, "2:56:26", "## Chapter 103: Mount Warram and Rivers (2:56:26)")
text = "".join(lines)
assert len(chapters(text)) == 103
assert len(seg_lines(text)) == 1337
old_ch = ("CHAPTERS: this file keeps the PDF's 101 chapters. The live panel shows 103 chapters with topical "
          "titles (ch97 'Queen Sheba Theories' and ch98 'Ethiopian Theory' match this file exactly, which "
          "corroborates the topical list and does NOT revive the REJECTED mechanical list); ch102 'Job's Piety' "
          "and ch103 'Mount Warram and Rivers' are named but their start times were NOT reported — a follow-up "
          "read is needed before they can be added.")
new_ch = ("CHAPTERS: this file now keeps 103 chapters (101 from the PDF + ch102 'Job's Piety' 2:54:43 and ch103 "
          "'Mount Warram and Rivers' 2:56:26, added 2026-11-29 from the follow-up panel read — browser task ran "
          "2026-11-29 06:07-06:23 PST, measured; the headings appear immediately before the 2:54:43 '[Music]' and "
          "2:56:26 segments, times first-segment-derived; the surrounding segments check against the banked file: "
          "2:54:34 truncation, 2:54:43 [Music] exact, 2:56:19 exact, 2:56:26 exact). The live panel shows 103 chapters "
          "with topical titles (ch97 'Queen Sheba Theories' and ch98 'Ethiopian Theory' match this file exactly, which "
          "corroborates the topical list and does NOT revive the REJECTED mechanical list).")
assert old_ch in text, "#64: chapter note not found"
text = text.replace(old_ch, new_ch, 1)
open(path, "w").write(text)
print("#64: chapters 101 -> 103, 1337 segs unchanged")
print("append/fill done")
