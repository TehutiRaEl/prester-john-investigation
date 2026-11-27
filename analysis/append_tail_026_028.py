#!/usr/bin/env python3
"""Append the live-panel tails to #026/#027/#028 and flip them to TRANSCRIBED.

Provenance is the single browser run 2026-11-27 ~03:27-03:44 PST
(measured harness times). Overlap was verified separately before this
script runs (026: 19/20 exact — the 1 diff is the PDF print truncating
1:37:42 at '...blending of Greeks and' vs the tail's '...blending of
Greeks and Armenians'; 027: 13/13 exact; 028: 28/29 exact — the 1 diff
is SUBSTANTIVE at 48:09, where the PDF print gives the fuller text and
the tail read gives the shorter '...but I'; the PDF governs). This
script re-asserts cutoff/total counts and first/last segments against
the browser report before writing. Only segments AFTER the PDF cutoff
are appended; overlap text stays as the PDF printed it. Also fixes the
builder's hardcoded caption_source window (00:31-00:54 PST) to this
run's window, and corrects the builder's CC-button boilerplate (the
report for this run only says the CC button was ignored throughout; it
does NOT establish that it read 'unavailable' on any of these three
videos — the unsupported claim is removed from all three files). Run
ONCE: if it fails with "not a PARTIAL file", check whether the append
already landed (see PROGRESS.md 2026-11-27, the #017-#019
double-invocation anomaly) before re-running.
Usage: append_tail_026_028.py (no args).
"""
import json, re

def ts(s):
    p = [int(x) for x in s.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

RUN = "2026-11-27 ~03:27-03:44 PST"
JOBS = [
    dict(n=26, vid="a1ck7Urjosg", cutoff="1:37:42", total=729, pdf_n=717, beyond_n=12,
         tail_first="1:37:50", tail_last="1:39:14",
         first="0:01", first_text="man if you would have told me a couple of months back that we'd be doing a part 25 part",
         last_text="that we can have a basis again to come back to some of this great tra you can go back and get some more the mazaka",
         tail_note="- TAIL: 12 segments 1:37:50-1:39:14 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~03:27-03:44 PST). Tail text verified against the PDF-verified overlap (from 1:35:06): 19/20 exact matches. The 1 diff is trivial: the PDF print truncates segment 1:37:42 at '...blending of Greeks and' while the live tail read gives '...blending of Greeks and Armenians' — the live read is two words fuller at the panel-print wrap. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:37:42-1:37:50: one segment may exist in the gap; not invented. Last segment 1:39:14 'that we can have a basis again to come back to some of this great tra you can go back and get some more the mazaka' is cut off mid-word ('tra') as shown in the panel; not completed. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:01) and last segment (1:39:14) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note="- CC BUTTON NOTE CORRECTED: the builder's boilerplate said the player CC button read 'Subtitles/closed captions unavailable' on this video; the browser report for this run only says the CC button was ignored throughout and establishes no such reading for this video. The claim is removed. The CC button is NOT a reliable caption check in general; the transcript panel is the source of truth."),
    dict(n=27, vid="mCvkV6h9v3g", cutoff="1:41:42", total=767, pdf_n=755, beyond_n=12,
         tail_first="1:41:50", tail_last="1:43:16",
         first="0:01", first_text="peace and power to the family I hope you're having a great day great night all right getting a couple things figured out whatever it is mixing and",
         last_text="stay up choose up and suit up",
         tail_note="- TAIL: 12 segments 1:41:50-1:43:16 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~03:27-03:44 PST). Tail text verified against the PDF-verified overlap (from 1:40:04): 13/13 exact matches — zero diffs. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 1:41:42-1:41:50: one segment may exist in the gap; not invented. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:01) and last segment (1:43:16) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note="- CHAPTERS: the panel notes these chapters are auto-generated. DURATION: the player showed 1:43:20 vs the playlist's 1:43:21 (1s difference, the usual rounding). CC BUTTON NOTE CORRECTED: the builder's boilerplate said the player CC button read 'Subtitles/closed captions unavailable' on this video; the browser report for this run only says the CC button was ignored throughout and establishes no such reading for this video. The claim is removed. The CC button is NOT a reliable caption check in general; the transcript panel is the source of truth."),
    dict(n=28, vid="Dl3DLMxN3RA", cutoff="50:46", total=384, pdf_n=375, beyond_n=9,
         tail_first="50:55", tail_last="51:59",
         first="0:02", first_text="fair USand a caboose ball drop nation with it do I just want to fall back enjoy a little you know it's a couple little scenes at this movie it's a",
         last_text="praise are created by what diatribe nation",
         tail_note="- TAIL: 9 segments 50:55-51:59 from the live-panel tail read (same browser run as the PDF, 2026-11-27 ~03:27-03:44 PST). Tail text verified against the PDF-verified overlap (from 47:09): 28/29 exact matches — the largest overlap region yet (this 52-minute video's panel print runs to 50:46, so only 9 segments lie past the cutoff). The 1 diff is SUBSTANTIVE: at 48:09 the PDF print gives the fuller text ('...but I've never got a Dodge a hijacking three two one dr.') while the live tail read gives the shorter '...but I'. The PDF governs for the overlap region; the tail text is used ONLY for segments after the PDF cutoff. Seam 50:46-50:55: one segment may exist in the gap; not invented. Last segment 51:59 'praise are created by what diatribe nation' is cut off mid-sentence as shown in the panel; not completed. Last segment NOT independently corroborated by a second browser run.",
         summary_note="- The browser task quoted no segment count (the panel displays none); its first segment (0:02) and last segment (51:59) match this file. The panel print renders only the first ~770 segments, so the tail was captured separately as verbatim text. Counts above are from the PDF + tail.",
         extra_note="- CHAPTERS: the panel notes these chapters are auto-generated. DURATION: the player showed 52:04 vs the playlist's 52:05 (1s difference, the usual rounding). CC BUTTON NOTE CORRECTED: the builder's boilerplate said the player CC button read 'Subtitles/closed captions unavailable' on this video; the browser report for this run only says the CC button was ignored throughout and establishes no such reading for this video. The claim is removed. The CC button is NOT a reliable caption check in general; the transcript panel is the source of truth."),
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
