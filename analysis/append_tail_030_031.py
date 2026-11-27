#!/usr/bin/env python3
"""Append the live-panel tails to #030/#031 and flip them to TRANSCRIBED.
(#029 had NO captions — no tail, no PDF; its stub is already updated.)

Provenance is the single browser run 2026-11-27 ~03:48-03:59 PST
(measured harness times). Overlap was verified separately before this
script runs (030: 28/29 exact — the 1 diff is the PDF print giving the
fuller text at 1:05:30 ('...to France 1448 the') vs the tail read ending
at '...to France'; 031: 24/28 exact — the 4 diffs are the 1:25:46/1:25:55
Skip/navigation merged line, which the repair splits and the tail
corroborates (overlap becomes 26/28 after the repair), plus 1:26:08
(PDF fuller: '...wishing on a jin. They're' vs the tail's '...wishing')
and 1:26:15 (the tail has a closing quote the PDF print lacks)). This
script re-asserts cutoff/total counts and first/last segments against
the browser report before writing. Only segments AFTER the PDF cutoff
are appended; overlap text stays as the PDF printed it. Also fixes the
builder's hardcoded caption_source window (00:31-00:54 PST) to this
run's window, and corrects the builder's CC-button boilerplate (the
report for this run does NOT establish that the CC button read
'unavailable' on either video — the unsupported claim is removed from
both files). Run ONCE: if it fails with "not a PARTIAL file", check
whether the append already landed (see PROGRESS.md 2026-11-27, the
#017-#019 double-invocation anomaly) before re-running.
Usage: append_tail_030_031.py (no args).
"""
import json, re

def ts(s):
    p = [int(x) for x in s.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

RUN = "2026-11-27 ~03:48-03:59 PST"
JOBS = [
    dict(n=30, vid="IJNyrQEZwNM", cutoff="1:08:43", total=520, pdf_n=511, beyond_n=9,
         tail_first="1:08:52", tail_last="1:10:01",
         first="0:03", first_text="yeah me",
         last_text="the ND",
         tail_note="- TAIL: 9 segments 1:08:52-1:10:01 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~03:48-03:59 PST). Tail text verified against the PDF-verified overlap (from 1:05:06): 28/29 exact matches. The 1 diff is the reverse of the usual wrap truncation: the PDF print gives the fuller text at 1:05:30 ('...King Charles the seventh to France 1448 the') while the live tail read ends at '...to France'. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:08:43-1:08:52: one segment may exist in the gap; not invented. Last segment 1:10:01 'the ND' is cut off mid-word as shown in the panel; not completed. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:03) and last segment (1:10:01) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note="- CHAPTERS: the report's chapter times are already first-segment-derived (the panel gives no separate timestamp for a chapter heading); the builder's times match the report 14/14. DURATION: the player showed 1:10:02 vs the playlist's 1:10:03 (1s difference, the usual rounding). CC BUTTON NOTE CORRECTED: the builder's boilerplate said the player CC button read 'Subtitles/closed captions unavailable' on this video; the browser report for this run establishes no such reading for this video. The claim is removed. The CC button is NOT a reliable caption check in general; the transcript panel is the source of truth."),
    dict(n=31, vid="MXct2n5mNCg", cutoff="1:28:31", total=663, pdf_n=651, beyond_n=12,
         tail_first="1:28:39", tail_last="1:29:58",
         first="0:04", first_text="Shabbat increase.",
         last_text="But the meaning man, you know, Yante Hebrew Prince, man, have been dropping amazing. Just drop after drop.",
         tail_note="- TAIL: 12 segments 1:28:39-1:29:58 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~03:48-03:59 PST). Tail text verified against the PDF-verified overlap (from 1:25:04): 24/28 exact matches. The 4 diffs: 2 are the Skip/navigation merged line at 1:25:46/1:25:55, which the repair splits — the tail's 1:25:55 text matches the split exactly, corroborating the split direction (overlap becomes 26/28 after the repair). The other 2 are trivial: 1:26:08, where the PDF print is fuller ('...wishing on a jin. They're' vs the tail's '...wishing'), and 1:26:15, where the tail has a closing quote the PDF print lacks. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:28:31-1:28:39: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:04) and last segment (1:29:58) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note="- CHAPTERS: the report's chapter times come from the 'In this video' panel; the builder's times are first-segment-derived (ch. 2 18:04 vs 18:07, etc.) — the usual derived convention. DURATION: the player showed 1:30:06 vs the playlist's 1:30:07 (1s difference, the usual rounding). CC BUTTON NOTE CORRECTED: the builder's boilerplate said the player CC button read 'Subtitles/closed captions unavailable' on this video; the browser report for this run establishes no such reading for this video. The claim is removed. The CC button is NOT a reliable caption check in general; the transcript panel is the source of truth."),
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
    cm = re.search(r"- The player CC button read \"Subtitles/closed captions unavailable\" on this video.*?source of truth\.\n", new, re.DOTALL)
    assert cm, f"#{j['n']}: CC note not found"
    new = new.replace(cm.group(0), "- The player CC button is NOT a reliable caption check; the transcript panel is the source of truth.\n", 1)
    assert "PARTIAL" not in new, f"#{j['n']}: PARTIAL text remains"
    assert "00:31-00:54" not in new, f"#{j['n']}: stale window remains"
    open(path, "w").write(new)
    print(f"#{j['n']}: appended {len(beyond)} tail segs; total now {j['total']}; last {j['tail_last']}")
print("OK")
