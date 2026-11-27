#!/usr/bin/env python3
"""Append the live-panel tails to #020/#021/#022 and flip them to TRANSCRIBED.

Provenance is the single browser run 2026-11-27 ~02:59-03:12 PST
(measured harness times). Overlap was verified separately before this
script runs (020: 27/34 exact with 7 diffs — see notes below; 021:
21/23 exact, the 2 diffs are the Skip/navigation merged line the repair
splits; 022: no overlap — tail starts after the PDF cutoff). This script
re-asserts cutoff/total counts and first/last segments against the
browser report before writing. Only segments AFTER the PDF cutoff are
appended; overlap text stays as the PDF printed it. Also fixes the
builder's hardcoded caption_source window (00:31-00:54 PST) to this
run's window. Run ONCE: if it fails with "not a PARTIAL file", check
whether the append already landed (see PROGRESS.md 2026-11-27, the
#017-#019 double-invocation anomaly) before re-running.
Usage: append_tail_020_022.py (no args).
"""
import json, re

def ts(s):
    p = [int(x) for x in s.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

RUN = "2026-11-27 ~02:59-03:12 PST"
JOBS = [
    dict(n=20, vid="-luC_r8j9LE", cutoff="1:44:16", total=781, pdf_n=766, beyond_n=15,
         tail_first="1:44:25", tail_last="1:46:11",
         first="0:01", first_text="peace and Power Drop Nation I hope everybody's feeling good and feeling fine and feeling hijack free dodging the hijack",
         last_text="guys this tree it's all over",
         tail_note="- TAIL: 15 segments 1:44:25-1:46:11 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~02:59-03:12 PST). Tail text verified against the PDF-verified overlap (from 1:40:00): 27/34 exact matches. The 7 diffs: 1 trivial (1:40:08 'anti- histamine' vs 'anti-histamine' — PDF line-break hyphenation) and 6 substantive same-timestamp wording differences at 1:40:47-1:41:28, where the tail read gives a different wording of the same passage than the PDF print. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:44:16-1:44:25: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:01) and last segment (1:46:11) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note="- CHAPTER DISCREPANCY (recorded, not smoothed over): the browser report's chapter titles for chapters 3-12 do not occur anywhere in the saved panel PDF. The PDF's chapter titles are used here (ch. 3 'Viewer comments', 4 'Genghis Khan analysis', 5 'Redemption and critique', 6 'Hidden history and plants', 7 'Bolivian citadel', 8 'The Voynich manuscript', 9 'Cipher analysis', 10 'New World connection', 11 'Medicinal herbs', 12 'Healing and closing'). Chapter TIMES agree 12/12 between the report and the PDF. The PDF governs."),
    dict(n=21, vid="zA_CauW__Ug", cutoff="1:43:05", total=790, pdf_n=777, beyond_n=13,
         tail_first="1:43:15", tail_last="1:44:56",
         first="0:04", first_text="[Music]",
         last_text="Look at this. Look at that. Same feather in the hat.",
         tail_note="- TAIL: 13 segments 1:43:15-1:44:56 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~02:59-03:12 PST). Tail text verified against the PDF-verified overlap (from 1:40:01): 21/23 exact matches. The 2 diffs are the Skip/navigation merged line at 1:41:17/1:41:19, which the repair splits — the tail's 1:41:19 text matches the split exactly, corroborating the split direction. Seam 1:43:05-1:43:15: one segment may exist in the gap; not invented. GAPS in the caption record: no segment exists at ~1:40:17, ~1:42:14 or ~1:44:01 in either the PDF or the tail read (18s, 18s and 17s jumps); not invented. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:04) and last segment (1:44:56) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note=None),
    dict(n=22, vid="R-i6dEJv29Q", cutoff="1:39:51", total=732, pdf_n=717, beyond_n=15,
         tail_first="1:39:59", tail_last="1:41:54",
         first="0:02", first_text="Time to Get Cozy lay on back if you're at work love to you if you're driving love to you if",
         last_text="Redemption stay up sud",
         tail_note="- TAIL: 15 segments 1:39:59-1:41:54 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~02:59-03:12 PST). NO overlap verification was possible: the tail read starts after the PDF cutoff (1:39:51), so no tail segment can be checked against the PDF. Seam 1:39:51-1:39:59: one segment may exist in the gap; not invented. GAP in the tail read: 1:40:22 -> 1:40:40 (18s) with no segment reported there, uncorroborated by the PDF (which ends before it); not invented. Last segment 1:41:54 'Redemption stay up sud' is cut off mid-word as shown in the panel; not completed. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:02) and last segment (1:41:54) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note=None),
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
    if j["extra_note"]:
        new = new.replace(j["summary_note"] + "\n", j["summary_note"] + "\n" + j["extra_note"] + "\n", 1)
    assert "PARTIAL" not in new, f"#{j['n']}: PARTIAL text remains"
    assert "00:31-00:54" not in new, f"#{j['n']}: stale window remains"
    open(path, "w").write(new)
    print(f"#{j['n']}: appended {len(beyond)} tail segs; total now {j['total']}; last {j['tail_last']}")
print("OK")
