#!/usr/bin/env python3
"""Append the live-panel tails to #017/#018/#019 and flip them to TRANSCRIBED.

Does NOT use append_tail.py as-is: that script hardcodes the 01:04-01:15
window and a false two-run corroboration. Provenance here is the single
browser run 2026-11-27 ~02:30-02:44 PST (measured harness times).
Overlap was verified separately (017: 21/21 exact, 018: 23/23 exact,
019: 16/16 exact — cleaner than #011-#013); this script re-asserts
cutoff/total counts and first/last segments against the browser report
before writing. Only segments AFTER the PDF cutoff are appended; overlap
text stays as the PDF printed it. Also fixes the builder's hardcoded
caption_source window (00:31-00:54 PST) to this run's window.
Usage: append_tail_017_019.py (no args).
"""
import json, re

def ts(s):
    p = [int(x) for x in s.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

RUN = "2026-11-27 ~02:30-02:44 PST"
JOBS = [
    dict(n=17, vid="MEa_RFwi5s0", cutoff="1:42:45", total=754, pdf_n=743, beyond_n=11,
         tail_first="1:42:54", tail_last="1:44:13",
         first="0:05", first_text="falling a big red cedar falling a big red",
         last_text="the X-Men man peace and Power",
         tail_note="- TAIL: 11 segments 1:42:54-1:44:13 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~02:30-02:44 PST). Tail text verified against the PDF-verified overlap (from 1:40:06): 21/21 exact matches, zero diffs. Seam 1:42:45-1:42:54: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:05) and last segment (1:44:13) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail."),
    dict(n=18, vid="u6DucqifIUo", cutoff="1:42:47", total=784, pdf_n=769, beyond_n=15,
         tail_first="1:42:54", tail_last="1:44:47",
         first="0:02", first_text="Peace and power drop nation all across the plane. We are back in the investigation of Preston John.",
         last_text="up, man. Love to Dre Stew. Love to the family. We back at y'all. We won't stop dropping a drop. And we will be here for it all. We love you.",
         tail_note="- TAIL: 15 segments 1:42:54-1:44:47 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~02:30-02:44 PST). Tail text verified against the PDF-verified overlap (from 1:40:04): 23/23 exact matches, zero diffs. Seam 1:42:47-1:42:54: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:02) and last segment (1:44:47) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail."),
    dict(n=19, vid="ieJ70x1P6W0", cutoff="1:42:04", total=761, pdf_n=745, beyond_n=16,
         tail_first="1:42:13", tail_last="1:44:11",
         first="0:03", first_text="prestor John or the noble Ethiopian abian this is part 18 of the",
         last_text="Emperor I love y'all stay up suit up and choose up and stay hijack free your day",
         tail_note="- TAIL: 16 segments 1:42:13-1:44:11 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~02:30-02:44 PST). Tail text verified against the PDF-verified overlap (from 1:40:06): 16/16 exact matches, zero diffs. Seam 1:42:04-1:42:13: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:03) and last segment (1:44:11) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail."),
]

for j in JOBS:
    path = f"transcripts/0{j['n']}_{j['vid']}.txt"
    tail = json.load(open(f"analysis/tails/0{j['n']}_tail.json"))["tail"]
    beyond = [t for t in tail if ts(t["ts"]) > ts(j["cutoff"])]
    assert len(beyond) == j["beyond_n"], f"#{j['n']}: beyond {len(beyond)} != {j['beyond_n']}"
    assert beyond[0]["ts"] == j["tail_first"] and beyond[-1]["ts"] == j["tail_last"]
    assert beyond[-1]["text"] == j["last_text"], f"#{j['n']}: last tail text mismatch"
    json.dump({"tail": beyond}, open(f"analysis/tails/0{j['n']}_tail_beyond.json", "w"), ensure_ascii=False)
    text = open(path).read()
    lines = text.split("\n")
    assert lines[-1] == "", f"#{j['n']}: unexpected trailing content"
    assert lines[-2] == "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---", f"#{j['n']}: not a PARTIAL file"
    seg_lines = [l for l in lines if re.match(r"^([0-9]+:)?[0-9]+:[0-9]+ ", l)]
    assert seg_lines[-1].split(" ")[0] == j["cutoff"], f"#{j['n']}: last seg mismatch"
    assert len(seg_lines) == j["pdf_n"], f"#{j['n']}: pdf segs {len(seg_lines)} != {j['pdf_n']}"
    assert seg_lines[0] == f"{j['first']} {j['first_text']}", f"#{j['n']}: first seg mismatch: {seg_lines[0]!r}"
    # fix the builder's hardcoded caption_source window
    assert "2026-11-27 00:31-00:54 PST" in text, f"#{j['n']}: stale window not found"
    text = text.replace("live browser, 2026-11-27 00:31-00:54 PST", f"live browser, {RUN}", 1)
    lines = text.split("\n")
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
        f"segments: {j['total']} ({j['pdf_n']} verified from the saved panel PDF + {j['beyond_n']} from the live-panel tail read, {RUN}; single browser run, last segment not independently corroborated)", 1)
    new, nsub = re.subn(r"last_segment: [0-9:]+", f"last_segment: {j['tail_last']}", new, count=1)
    assert nsub == 1, f"#{j['n']}: last_segment not replaced"
    pm = re.search(r"- PARTIAL: this file holds only the panel text.*?\n", new, re.DOTALL)
    assert pm, f"#{j['n']}: PARTIAL note not found"
    new = new.replace(pm.group(0), j["tail_note"] + "\n", 1)
    sm = re.search(r"- The browser task's summary quoted a higher segment count.*?Counts above are from the PDF itself\.\n", new, re.DOTALL)
    assert sm, f"#{j['n']}: summary boilerplate not found"
    new = new.replace(sm.group(0), j["summary_note"] + "\n", 1)
    assert "PARTIAL" not in new, f"#{j['n']}: PARTIAL text remains"
    assert "00:31-00:54" not in new, f"#{j['n']}: stale window remains"
    open(path, "w").write(new)
    print(f"#{j['n']}: appended {len(beyond)} tail segs; total now {j['total']}; last {j['tail_last']}")
print("OK")
