#!/usr/bin/env python3
"""Append the live-panel tails to #023/#024/#025 and flip them to TRANSCRIBED.

Provenance is the single browser run 2026-11-27 ~03:16-03:23 PST
(measured harness times). Overlap was verified separately before this
script runs (023: 21/23 exact — the 2 diffs are the 1:40:11/1:40:19
Skip/navigation merged line the repair splits; 024: 5/6 exact — the 1
diff is the PDF print truncating 1:40:42 at '...from idol' vs the tail's
'...from idol worship.'; 025: 1/2 exact — the 1 diff is the PDF print
truncating 1:40:14 at '...moved to a new city' vs the tail's '...moved to
a new city in'). This script re-asserts cutoff/total counts and
first/last segments against the browser report before writing. Only
segments AFTER the PDF cutoff are appended; overlap text stays as the
PDF printed it. Also fixes the builder's hardcoded caption_source
window (00:31-00:54 PST) to this run's window. Run ONCE: if it fails
with "not a PARTIAL file", check whether the append already landed
(see PROGRESS.md 2026-11-27, the #017-#019 double-invocation anomaly)
before re-running.
Usage: append_tail_023_025.py (no args).
"""
import json, re

def ts(s):
    p = [int(x) for x in s.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

RUN = "2026-11-27 ~03:16-03:23 PST"
JOBS = [
    dict(n=23, vid="VZg6Tq3ie4w", cutoff="1:43:07", total=778, pdf_n=764, beyond_n=14,
         tail_first="1:43:14", tail_last="1:44:54",
         first="0:01", first_text="if they can't tell us who we are how can they tell us who we're not man I'm excited love to everybody krice Rock the",
         last_text="delos alinos and next time man we're going to get",
         tail_note="- TAIL: 14 segments 1:43:14-1:44:54 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~03:16-03:23 PST). Tail text verified against the PDF-verified overlap (from 1:40:04): 21/23 exact matches. The 2 diffs are the Skip/navigation merged line at 1:40:11/1:40:19, which the repair splits — the tail's 1:40:19 text matches the split exactly, corroborating the split direction. Seam 1:43:07-1:43:14: one segment may exist in the gap; not invented. Last segment 1:44:54 'delos alinos and next time man we're going to get' is cut off mid-sentence as shown in the panel; not completed. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:01) and last segment (1:44:54) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note="- CC BUTTON NOTE CORRECTED: the builder's boilerplate said the player CC button read 'Subtitles/closed captions unavailable' on this video; the browser report establishes that only for videos 2 and 3 of this run (#024, #025) and says nothing about the CC button on this video. The claim is removed for #023. The CC button is NOT a reliable caption check in general; the transcript panel is the source of truth."),
    dict(n=24, vid="w1C9da1C2lU", cutoff="1:40:42", total=770, pdf_n=757, beyond_n=13,
         tail_first="1:40:53", tail_last="1:42:19",
         first="0:07", first_text="Let go.",
         last_text="complexities of the emerging racial consciousness of the Renaissance. For for",
         tail_note="- TAIL: 13 segments 1:40:53-1:42:19 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~03:16-03:23 PST). Tail text verified against the PDF-verified overlap (from 1:40:01): 5/6 exact matches. The 1 diff is trivial: the PDF print truncates segment 1:40:42 at '...from idol' while the live tail read gives '...from idol worship.' — the live read is one word fuller at the panel-print wrap. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:40:42-1:40:53: one segment may exist in the gap; not invented. Last segment 1:42:19 'complexities of the emerging racial consciousness of the Renaissance. For for' is cut off mid-sentence as shown in the panel; not completed. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:07) and last segment (1:42:19) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note="- OVERLAY NOTE: the browser screenshots rendered a secondary video overlay showing '0:02 / 27:59' over the player area on this video; the page's own player controls (seek slider and duration button) and the transcript panel consistently showed the full duration (1:42:26) and the transcript running to 1:42:19, so the full duration is the one recorded here."),
    dict(n=25, vid="dfVSboBjgz4", cutoff="1:40:14", total=740, pdf_n=726, beyond_n=14,
         tail_first="1:40:23", tail_last="1:42:06",
         first="0:02", first_text="fair use all up on your Caboose all up on your Caboose bone",
         last_text="again it says the United States government just just",
         tail_note="- TAIL: 14 segments 1:40:23-1:42:06 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~03:16-03:23 PST). Tail text verified against the PDF-verified overlap (from 1:40:05): 1/2 exact matches. The 1 diff is trivial: the PDF print truncates segment 1:40:14 at '...moved to a new city' while the live tail read gives '...moved to a new city in' — the live read is one word fuller at the panel-print wrap. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:40:14-1:40:23: one segment may exist in the gap; not invented. Last segment 1:42:06 'again it says the United States government just just' is cut off mid-sentence as shown in the panel; not completed. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:02) and last segment (1:42:06) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note="- OVERLAY NOTE: the browser screenshots rendered a secondary video overlay showing '0:02 / 27:59' over the player area on this video; the page's own player controls (seek slider and duration button) and the transcript panel consistently showed the full duration (1:42:10) and the transcript running to 1:42:06, so the full duration is the one recorded here."),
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
    if j["n"] == 23:
        cm = re.search(r"- The player CC button read \"Subtitles/closed captions unavailable\" on this video.*?source of truth\.\n", new, re.DOTALL)
        assert cm, "#23: CC note not found"
        new = new.replace(cm.group(0), "- The player CC button is NOT a reliable caption check; the transcript panel is the source of truth.\n", 1)
    assert "PARTIAL" not in new, f"#{j['n']}: PARTIAL text remains"
    assert "00:31-00:54" not in new, f"#{j['n']}: stale window remains"
    open(path, "w").write(new)
    print(f"#{j['n']}: appended {len(beyond)} tail segs; total now {j['total']}; last {j['tail_last']}")
print("OK")
