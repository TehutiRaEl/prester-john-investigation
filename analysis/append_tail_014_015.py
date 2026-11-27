#!/usr/bin/env python3
"""Append the live-panel tails to #014/#015 and flip them to TRANSCRIBED.

Does NOT use append_tail.py as-is: that script hardcodes the 01:04-01:15
window and a false two-run corroboration. Provenance here is the single
browser run 2026-11-27 ~01:51-02:09 PST. Overlap was already verified
separately (014: 40/40 exact, 015: 34/34 exact); this script re-asserts
cutoff/total counts before writing. Only segments AFTER the PDF cutoff
are appended; overlap text stays as the PDF printed it.
Usage: append_tail_014_015.py (no args).
"""
import json, re

def ts(s):
    p = [int(x) for x in s.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

JOBS = [
    dict(n=14, vid="h-Rr1J4Mdd4", cutoff="1:45:01", total=779, pdf_n=768, beyond_n=11,
         tail_first="1:45:09", tail_last="1:46:32",
         tail_note="- TAIL: 11 segments 1:45:09-1:46:32 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~01:51-02:09 PST). Tail text verified against the PDF-verified overlap (from 1:40:00): 40/40 exact matches, zero diffs. Seam 1:45:01-1:45:09: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:07) and last segment (1:46:32) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail."),
    dict(n=15, vid="39h8IeGVEkg", cutoff="1:44:18", total=787, pdf_n=774, beyond_n=13,
         tail_first="1:44:21", tail_last="1:45:56",
         tail_note="- TAIL: 13 segments 1:44:21-1:45:56 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~01:51-02:09 PST). Tail text verified against the PDF-verified overlap (from 1:40:00): 34/34 exact matches, zero diffs. Seam 1:44:18-1:44:21: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none). DISCREPANCY: its report said the segment after 0:00 [Music] was 0:07 'oh yeah oh yeah oh yeah oh yeah' -- that phrase appears NOWHERE in the saved panel PDF; the PDF's second segment is 0:03 'what when I said this is going to be a 22p part series...'. The 'oh yeah' phrase does occur in the tail (1:44:25), so the report likely misattributed a tail segment to the opening. The PDF governs; the report's claim is NOT used. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail."),
]

for j in JOBS:
    path = f"transcripts/0{j['n']}_{j['vid']}.txt"
    tail = json.load(open(f"analysis/tails/0{j['n']}_tail.json"))["tail"]
    beyond = [t for t in tail if ts(t["ts"]) > ts(j["cutoff"])]
    assert len(beyond) == j["beyond_n"], f"#{j['n']}: beyond {len(beyond)} != {j['beyond_n']}"
    assert beyond[0]["ts"] == j["tail_first"] and beyond[-1]["ts"] == j["tail_last"]
    json.dump({"tail": beyond}, open(f"analysis/tails/0{j['n']}_tail_beyond.json", "w"), ensure_ascii=False)
    text = open(path).read()
    lines = text.split("\n")
    assert lines[-1] == "", f"#{j['n']}: unexpected trailing content"
    assert lines[-2] == "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---", f"#{j['n']}: not a PARTIAL file"
    seg_lines = [l for l in lines if re.match(r"^([0-9]+:)?[0-9]+:[0-9]+ ", l)]
    assert seg_lines[-1].split(" ")[0] == j["cutoff"], f"#{j['n']}: last seg mismatch"
    assert len(seg_lines) == j["pdf_n"], f"#{j['n']}: pdf segs {len(seg_lines)} != {j['pdf_n']}"
    body = lines[:-2]
    for t in beyond:
        body.append(f"{t['ts']} {t['text']}")
    body.append("--- END OF TRANSCRIPT ---")
    new = "\n".join(body) + "\n"
    new2, nsub = re.subn(
        r"transcript_status: PARTIAL — panel text as printed ends at [^;]+; video runs to [^.]+\. Tail after [^ ]+ NOT yet captured; file ends mid-sentence\.",
        "transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)", new, count=1)
    assert nsub == 1, f"#{j['n']}: status line not replaced"
    new = new2
    m = re.search(r"segments: \d+ \(verified by count from the saved panel PDF; panel text only, [0-9:]+–[0-9:]+\)", new)
    assert m, f"#{j['n']}: segments line not found"
    new = new.replace(m.group(0),
        f"segments: {j['total']} ({j['pdf_n']} verified from the saved panel PDF + {j['beyond_n']} from the live-panel tail read, 2026-11-27 ~01:51-02:09 PST; single browser run, last segment not independently corroborated)", 1)
    new, nsub = re.subn(r"last_segment: [0-9:]+", f"last_segment: {j['tail_last']}", new, count=1)
    assert nsub == 1, f"#{j['n']}: last_segment not replaced"
    pm = re.search(r"- PARTIAL: this file holds only the panel text.*?\n", new, re.DOTALL)
    assert pm, f"#{j['n']}: PARTIAL note not found"
    new = new.replace(pm.group(0), j["tail_note"] + "\n", 1)
    sm = re.search(r"- The browser task's summary quoted a higher segment count.*?Counts above are from the PDF itself\.\n", new, re.DOTALL)
    assert sm, f"#{j['n']}: summary boilerplate not found"
    new = new.replace(sm.group(0), j["summary_note"] + "\n", 1)
    assert "PARTIAL" not in new, f"#{j['n']}: PARTIAL text remains"
    open(path, "w").write(new)
    print(f"#{j['n']}: appended {len(beyond)} tail segs; total now {j['total']}; last {j['tail_last']}")
print("OK")
