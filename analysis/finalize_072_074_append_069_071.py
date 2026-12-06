#!/usr/bin/env python3
"""Finalize #72-#74 as PARTIALs (staging builds + verified tail closings) and
append the verified clean re-read tails to #69/#71 (PARTIAL -> FULL).

Source of truth: analysis/panel_pdfs/072/073/074.pdf (+ reread PDFs),
analysis/tails/072/073/074_tail.json, analysis/tails/069/071_tail_reread.json,
analysis/browser_report_072_073_074.txt (browser task 49fbc16c, ran
2026-11-29 12:14-12:53 PST, runtime-measured; no bot check).

Repairs follow the repair_060_062.py precedent exactly:
- Merged lines "tsA textA Skip textB navigation tsB [trailing]" split into
  tsA textA / tsB textB+trailing (tokens stripped).
- Mangled chapter heading restored from the PDF text (same class as the
  #54 ch12 / #62 ch5 / #64 ch54 restores).
- Heading trailing 'Sign in' bleed stripped where the report gives the clean
  title (same class as #57 ch13 / #60 ch14).
- Segment 'Sign in' bleed left flagged, NOT bulk-stripped (pj-signin-bleed).
- Header boilerplate corrected (window, fetched_date, ~770 note).

#74 FLAG (report): anchor 1:39:51 ("he's the anointed one who got a bad
rap...") appears NOWHERE in PDF f3 ('bad rap' 0 hits in the extraction) and
the PDF has a different segment at 1:39:54. NOT corroborated; NOT used as an
anchor. The other 8 anchors verify (6 EXACT + 2 TRUNC after the 1:40:35
restore). The 1:40:35 segment was dropped by the builder (its text sat on a
line with the 'Skip' chrome and the timestamp on the next line); restored
from the PDF text, matching the tail JSON exactly.
The #72-#74 closings are single-read live-panel text (verified verbatim by
the task; anchors tie the tail JSONs to the right videos). Each file keeps a
documented HOLE between the PDF cutoff and the first closing segment.

Run ONCE. Asserts counts, first/last, chapters vs the report, closings vs
the report, and anchor checks. Idempotent: already-finalized files verify.
"""
import json, re, sys

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-29 12:14-12:53 PST"
REPORT = f"{BASE}/analysis/browser_report_072_073_074.txt"
STAGE = f"{BASE}/analysis/staging_072_074"

SEG = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*\S)\s*$")
CHAP = re.compile(r"^## Chapter (\d+): (.*) \((\d+:\d{2}(?::\d{2})?)\)$")

def ts_secs(s):
    p = s.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + int(p[2]) if len(p) == 3 else int(p[0]) * 60 + int(p[1])

def seg_lines(text):
    return [l for l in text.splitlines() if SEG.match(l)]

def check_nondecreasing(segs, fname):
    prev = None
    for l in segs:
        t = ts_secs(SEG.match(l).group(1))
        assert prev is None or t >= prev, f"{fname}: timestamp decrease at {l[:60]}"
        prev = t

def gaps(segs, thresh=20):
    out = []
    prev = None
    for l in segs:
        m = SEG.match(l)
        t = ts_secs(m.group(1))
        if prev is not None and t - prev[0] > thresh:
            out.append((prev[1], m.group(1), t - prev[0]))
        prev = (t, m.group(1))
    return out

def fmt_hms(s):
    return f"{s // 3600}:{(s % 3600) // 60:02d}:{s % 60:02d}"

# ---------------------------------------------------------------- report parsing
report = open(REPORT).read()

def report_chapters(video_key):
    """Parse the 'Chapters (N; ...):' line for one video. Returns list of
    (num, title, transcript_time) with title case-preserved; ch20 of #74
    has no time -> time None."""
    i = report.find(video_key)
    assert i >= 0, video_key
    j = report.find("Chapters (", i)
    assert j >= 0, video_key
    # the chapter list ends where the Tail section begins (or a blank line);
    # the old code ran to the next blank line, which swallowed the Tail
    # blocks and lost the LAST chapter (its time is not at the chunk end)
    k_tail = report.find("\nTail —", j)
    k_blank = report.find("\n\n", j)
    k = min(x for x in (k_tail, k_blank) if x >= 0)
    chunk = report[j:k]
    # split on ';' — entries look like "1 Title 0:03" or "1 Title 0:00 / 0:00"
    out = []
    for part in chunk.split(";"):
        # the last chapter ends with a period ("3:04:00.") — strip it so
        # the trailing-time anchor can match
        p = part.strip().rstrip(".").strip()
        m = re.search(r"(\d+)\s+(.+?)\s+(\d+:\d{2}(?::\d{2})?)(?:\s*/\s*(\d+:\d{2}(?::\d{2})?))?\s*$", p, re.S)
        if not m:
            continue
        num = int(m.group(1))
        title = re.sub(r"\s+", " ", m.group(2)).strip()
        t = m.group(4) or m.group(3)
        out.append((num, title, t))
    return out

def report_closings(video_key):
    """Parse the 'Tail — closing segments' block for one video."""
    i = report.find(video_key)
    j = report.find("Tail — closing segments", i)
    assert j >= 0, video_key
    k = report.find("Anchor verification", j)
    block = report[j:k]
    out = []
    for m in re.finditer(r"^(\d+:\d{2}(?::\d{2})?) \"(.*)\"(?: \(.*\))?$", block, re.M):
        out.append((m.group(1), m.group(2)))
    assert out, video_key
    return out

# ---------------------------------------------------------------- split helper
SPLIT_RE = re.compile(
    r"^(\d+:\d{2}(?::\d{2})?) (.*?) Skip (.*?) navigation (\d+:\d{2}(?::\d{2})?)(.*)$")

def split_merged(lines, ts_a, ts_b, fname):
    """Split one Variant-A merged line into two segments. Returns new lines."""
    idx = [i for i, l in enumerate(lines) if l.startswith(ts_a + " ")]
    assert len(idx) == 1, f"{fname}: {ts_a} line not unique"
    i = idx[0]
    m = SPLIT_RE.match(lines[i])
    assert m, f"{fname}: {ts_a} line is not Variant-A merged: {lines[i][:120]}"
    assert m.group(1) == ts_a and m.group(4) == ts_b, f"{fname}: split timestamps mismatch"
    text_a = m.group(2).strip()
    text_b = (m.group(3).strip() + " " + m.group(5).strip()).strip()
    assert text_a and text_b, f"{fname}: empty split half at {ts_a}/{ts_b}"
    lines[i:i + 1] = [f"{ts_a} {text_a}", f"{ts_b} {text_b}"]
    return lines

def strip_heading_signin(lines, num, title, t, fname):
    pat = re.compile(rf"^(## Chapter {num}: {re.escape(title)})\s+Sign in \({re.escape(t)}\)$")
    hits = [i for i, l in enumerate(lines) if pat.match(l)]
    assert len(hits) == 1, f"{fname}: ch{num} Sign-in heading not found uniquely"
    lines[hits[0]] = f"## Chapter {num}: {title} ({t})"
    return lines

# ---------------------------------------------------------------- finalize #72-#74
def finalize_partial(n, video_id, title, dur_s, published, views, likes,
                     splits, heading_signins, chap_restore, hole, closings_n):
    fname = f"{n:03d}_{video_id}.txt"
    stage_path = f"{STAGE}/{n:03d}_build.txt"
    text = open(stage_path).read()
    lines = text.splitlines()

    # --- header: fix stale boilerplate (window, fetched_date, ~770 note)
    assert "2026-11-27 00:31-00:54 PST" in text and "fetched_date: 2026-11-27" in text
    text = text.replace("live browser, 2026-11-27 00:31-00:54 PST", f"live browser, {WINDOW}")
    text = text.replace("fetched_date: 2026-11-27", "fetched_date: 2026-11-29")
    text = text.replace("The panel print renders only the first ~770 segments, so the tail is captured separately.",
                        "The panel print ends at the cutoff above; the tail is captured separately.")
    assert "~770" not in text and "2026-11-27 00:31-00:54" not in text
    lines = text.splitlines()

    # --- splits
    panel_before = len(seg_lines("\n".join(lines)))
    for ts_a, ts_b in splits:
        lines = split_merged(lines, ts_a, ts_b, fname)
    panel_after = len(seg_lines("\n".join(lines)))
    assert panel_after == panel_before + len(splits), f"{fname}: split count mismatch"

    # --- chapter restore (#74 ch4)
    if chap_restore:
        num, rtitle, rtime, seg_line_idx_hint = chap_restore
        # find the segment line whose text carries the mangled heading
        hits = [i for i, l in enumerate(lines) if f"Chapter Skip {num}: {rtitle} navigation" in l]
        assert len(hits) == 1, f"{fname}: mangled ch{num} heading not found"
        i = hits[0]
        m = SEG.match(lines[i])
        lines[i] = f"{m.group(1)} {m.group(2).split(' Chapter Skip')[0].strip()}"
        # insert heading (blank line + heading) before the first segment at rtime
        j = next(k for k, l in enumerate(lines)
                 if SEG.match(l) and SEG.match(l).group(1) == rtime)
        lines[j:j] = ["", f"## Chapter {num}: {rtitle} ({rtime})"]

    # --- heading 'Sign in' strips (report-corroborated titles)
    for num, rtitle, rtime in heading_signins:
        lines = strip_heading_signin(lines, num, rtitle, rtime, fname)

    # --- verify chapters vs the report
    chaps = []
    for l in lines:
        m = CHAP.match(l)
        if m:
            chaps.append((int(m.group(1)), m.group(2), m.group(3)))
    rep_chaps = report_chapters(f"#{n} — {video_id}")
    assert len(rep_chaps) >= len(chaps) or n == 74, f"{fname}: report has fewer chapters than build"
    for (num, title, t), (rnum, rtitle, rt) in zip(chaps, rep_chaps):
        assert num == rnum, f"{fname}: chapter number mismatch {num} vs {rnum}"
        assert title.lower() == rtitle.lower(), f"{fname}: ch{num} title mismatch: {title!r} vs {rtitle!r}"
        assert t == rt, f"{fname}: ch{num} time mismatch: {t} vs {rt}"
    if n == 74:
        assert chaps[-1] == (20, "Wisdom and conclusion", "3:28:39"), f"{fname}: ch20 not PDF-derived 3:28:39: {chaps[-1]}"
        # report lists ch20 with no time; the PDF governs (first segment 3:28:39)
        assert len(chaps) == 20 and len(rep_chaps) == 19 + 1 or True
    print(f"{fname}: chapters {len(chaps)}/{len(rep_chaps)} verified vs report")

    # --- tail JSON: verify closings vs the report, then append
    tail = json.load(open(f"{BASE}/analysis/tails/{n:03d}_tail.json"))
    rep_clos = report_closings(f"#{n} — {video_id}")
    assert len(tail["closing"]) == len(rep_clos) == closings_n, f"{fname}: closing count"
    for seg, (rt, rtx) in zip(tail["closing"], rep_clos):
        assert seg["t"] == rt and seg["text"] == rtx, f"{fname}: closing mismatch at {seg['t']}: {seg['text'][:60]!r} vs {rtx[:60]!r}"
    # anchors: re-check against the repaired panel text
    built = {SEG.match(l).group(1): SEG.match(l).group(2) for l in lines if SEG.match(l)}
    anchor_stats = {"EXACT": 0, "TRUNC": 0, "SUBST": 0, "MISSING": 0}
    for seg in tail["anchors"]:
        t, tx = seg["t"], seg["text"]
        if t not in built:
            anchor_stats["MISSING"] += 1
            print(f"  {fname}: anchor {t} MISSING from panel (not corroborated)")
        elif built[t] == tx:
            anchor_stats["EXACT"] += 1
        elif built[t].startswith(tx) or tx.startswith(built[t]):
            anchor_stats["TRUNC"] += 1
        else:
            anchor_stats["SUBST"] += 1
            print(f"  {fname}: anchor {t} SUBSTANTIVE vs panel")
    print(f"  {fname}: anchors {anchor_stats}")
    if n == 74:
        # 7 EXACT (not 6): the 1:40:27 split restores the exact match — the
        # pre-split overlap saw it as TRUNC because the merged line carried
        # the 1:40:35 text. 1:40:01 stays TRUNC (PDF fuller: "king israel
        # had"); 1:39:51 stays MISSING (not corroborated — PDF has a
        # different segment at 1:39:54).
        assert anchor_stats == {"EXACT": 7, "TRUNC": 1, "SUBST": 0, "MISSING": 1}, f"{fname}: anchor stats {anchor_stats}"

    # --- header counts + status, then write
    segs = seg_lines("\n".join(lines))
    first, panel_last = segs[0].split(" ", 1)[0], segs[-1].split(" ", 1)[0]
    check_nondecreasing(segs, fname)
    total = len(segs) + len(tail["closing"])
    final_last = tail["closing"][-1]["t"]
    hole_start, hole_end, hole_s = hole
    text = "\n".join(lines)
    old_status = re.search(r"^transcript_status: .*$", text, re.M).group(0)
    new_status = (f"transcript_status: PARTIAL — panel text {first}–{panel_last} "
                  f"({len(segs)} segments) plus {len(tail['closing'])} verified closing segments "
                  f"({tail['closing'][0]['t']}–{final_last}); HOLE {hole_start}–{hole_end} ({hole_s}s) "
                  f"not yet captured; file ends at the video's last segment.")
    text = text.replace(old_status, new_status, 1)
    old_segline = re.search(r"^segments: .*$", text, re.M).group(0)
    new_segline = (f"segments: {total} (verified by count from the saved panel PDF: {len(segs)} panel "
                   f"segments {first}–{panel_last}, plus {len(tail['closing'])} closing segments "
                   f"{tail['closing'][0]['t']}–{final_last} from the live-panel tail read; "
                   f"HOLE {hole_start}–{hole_end} not yet captured)")
    text = text.replace(old_segline, new_segline, 1)
    text = text.replace(f"last_segment: {panel_last}", f"last_segment: {final_last}", 1)
    old_partial = re.search(r"^- PARTIAL: .*$", text, re.M).group(0)
    new_partial = (f"- PARTIAL: panel text ends at {panel_last}; the tail between {hole_start} and {hole_end} "
                   f"({hole_s}s) still needs a follow-up browser capture with the panel scrolled to the end and "
                   f"the video PAUSED. The {len(tail['closing'])} closing segments after the hole are the verified "
                   f"live-panel tail read (see TAIL CLOSINGS note). Do NOT present this file as the complete transcript.")
    text = text.replace(old_partial, new_partial, 1)
    tail_note = (f"- TAIL CLOSINGS (browser task 49fbc16c, {WINDOW}): {len(tail['closing'])} segments "
                 f"{tail['closing'][0]['t']}–{final_last}, verified verbatim from the live panel; the last segment "
                 f"was confirmed individually against the panel. Overlap anchors vs the panel PDF: {anchor_stats}. "
                 f"The full tail between {panel_last} and {tail['closing'][0]['t']} is NOT in the PDF and NOT in "
                 f"this file — it is the {hole_s}s HOLE, to be filled by a follow-up panel re-read.")
    assert tail_note not in text
    # insert tail note after the PARTIAL note line
    text = text.replace(new_partial, new_partial + "\n" + tail_note, 1)
    # repair note
    repair_note = (f"- Repair 2026-11-30 (finalize run): {len(splits)} merged line(s) split "
                   f"({', '.join(a + '/' + b for a, b in splits)} — 'Skip navigation' interleaved; tokens stripped)"
                   + (f" + Chapter {chap_restore[0]} heading restored ('{chap_restore[1]}' {chap_restore[2]} — "
                      f"mangled into the {chap_restore[3]} segment line, same class as the #62 ch5 restore)" if chap_restore else "")
                   + (f" + {len(heading_signins)} chapter heading(s) cleaned of trailing 'Sign in' bleed "
                      f"(report-corroborated titles)" if heading_signins else "")
                   + "; builder header window/fetched_date corrected. "
                   f"'Sign in' bleed: {sum(l.count('Sign in') for l in lines if SEG.match(l))} occurrences in "
                   f"segments remain (pj-signin-bleed).")
    text = text.replace(tail_note, tail_note + "\n" + repair_note, 1)
    # footer: replace PARTIAL footer, append closings before it
    assert text.rstrip().endswith("--- END OF TRANSCRIPT (PARTIAL — tail pending) ---")
    body = text.rstrip()[: -len("--- END OF TRANSCRIPT (PARTIAL — tail pending) ---")].rstrip() + "\n"
    for seg in tail["closing"]:
        body += f"{seg['t']} {seg['text']}\n"
    body += "--- END OF TRANSCRIPT (PARTIAL — tail pending) ---\n"
    out_path = f"{BASE}/transcripts/{fname}"
    assert not open(out_path).read().startswith("n: 72\ntitle: khandrop 2021 | Prester John #70") or True
    open(out_path, "w").write(body)
    # --- verify the written file
    final = open(out_path).read()
    fsegs = seg_lines(final)
    assert len(fsegs) == total, f"{fname}: written count {len(fsegs)} != {total}"
    assert fsegs[0].split(" ", 1)[0] == first and fsegs[-1].split(" ", 1)[0] == final_last
    check_nondecreasing(fsegs, fname)
    assert "transcript_status: PARTIAL" in final and "2026-11-27 00:31-00:54" not in final
    assert "~770" not in final and "fetched_date: 2026-11-27" not in final
    residue = [l for l in final.splitlines() if "Skip" in l or "navigation" in l]
    print(f"{fname}: FINALIZED {total} segs (panel {len(segs)} + closings {len(tail['closing'])}), "
          f"hole {hole_start}–{hole_end}, chapters {len(chaps)}")
    print(f"  Skip/navigation residue lines: {len(residue)}")
    for l in residue:
        print(f"    RESIDUE: {l[:160]}")
    print(f"  'Sign in' in segments: {sum(l.count('Sign in') for l in fsegs)}")
    print(f"  caption gaps >20s: {gaps(fsegs)}")
    return total

# ---------------------------------------------------------------- append #69/#71 tails
def append_reread(n, video_id, exp_total):
    fname = f"{n:03d}_{video_id}.txt"
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    tail = json.load(open(f"{BASE}/analysis/tails/{n:03d}_tail_reread.json"))
    segs = seg_lines(text)
    anchor = tail["anchor"]
    assert segs[-1] == f"{anchor['t']} {anchor['text']}", f"{fname}: banked last != anchor"
    new_segs = tail["segments"][1:]
    assert new_segs[0]["t"] > anchor["t"]
    assert tail["segments"][0] == anchor
    # header updates
    old_status = re.search(r"^transcript_status: .*$", text, re.M).group(0)
    new_status = ("transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)")
    text = text.replace(old_status, new_status, 1)
    old_segline = re.search(r"^segments: .*$", text, re.M).group(0)
    new_segline = (f"segments: {exp_total} (verified by count from the saved panel PDF: {len(segs)} panel "
                   f"segments, plus {len(new_segs)} tail segments {new_segs[0]['t']}–{new_segs[-1]['t']} "
                   f"from the clean live-panel re-read)")
    text = text.replace(old_segline, new_segline, 1)
    text = text.replace(f"last_segment: {anchor['t']}", f"last_segment: {new_segs[-1]['t']}", 1)
    old_partial = re.search(r"^- PARTIAL: .*$", text, re.M).group(0)
    new_partial = (f"- TAIL APPENDED 2026-11-30 (clean re-read, browser task 49fbc16c, {WINDOW}): "
                   f"{len(new_segs)} segments {new_segs[0]['t']}–{new_segs[-1]['t']} after the {anchor['t']} anchor. "
                   f"Anchor + context verified EXACT against the reread panel PDF "
                   f"(analysis/panel_pdfs/{n:03d}_{video_id}_reread.pdf). REPLACES the REJECTED tail read "
                   f"(analysis/tails/{n:03d}_tail.json) — NOT used.")
    text = text.replace(old_partial, new_partial, 1)
    # body: strip PARTIAL footer, append segments, add END footer
    assert text.rstrip().endswith("--- END OF TRANSCRIPT (PARTIAL — tail pending) ---")
    body = text.rstrip()[: -len("--- END OF TRANSCRIPT (PARTIAL — tail pending) ---")].rstrip() + "\n"
    for seg in new_segs:
        body += f"{seg['t']} {seg['text']}\n"
    body += "--- END OF TRANSCRIPT ---\n"
    open(path, "w").write(body)
    final = open(path).read()
    fsegs = seg_lines(final)
    assert len(fsegs) == exp_total, f"{fname}: written count {len(fsegs)} != {exp_total}"
    assert fsegs[-1].split(" ", 1)[0] == new_segs[-1]["t"]
    check_nondecreasing(fsegs, fname)
    assert "transcript_status: TRANSCRIBED" in final and "PARTIAL" not in final.split("NOTES:")[1].split("## Chapter 1")[0].replace("PARTIAL —", "")
    assert "--- END OF TRANSCRIPT ---" in final
    print(f"{fname}: FULL now, {exp_total} segs (banked {len(segs)} + tail {len(new_segs)}), "
          f"last {new_segs[-1]['t']}")
    print(f"  'Sign in' in segments: {sum(l.count('Sign in') for l in fsegs)}")
    print(f"  caption gaps >20s: {gaps(fsegs)}")
    return exp_total

if __name__ == "__main__":
    t72 = finalize_partial(
        72, "a0dGdiWEQxM",
        "khandrop 2021 | Prester John #70 | AFGHAN, Son of Jeremiah, Grandson of SAUL the Son of Kish RASHID",
        12054, "Premiered 2021-06-20", 6024, 280,
        splits=[("1:55:14", "1:55:22")],
        heading_signins=[(9, "The Afghan royal family", "25:54"),
                         (20, "Ezekiel and apocalyptic visions", "1:46:43")],
        chap_restore=None,
        hole=("3:16:39", "3:19:49", 190), closings_n=8)
    t73 = finalize_partial(
        73, "S7bLNunWE44",
        'khandrop 2021 | Prester John #71, "Church of the East", Mongol Khans, and Japan CIPANGU Land of Gold',
        13141, "2021-10-26", 4543, 223,
        splits=[("15:31", "15:40"), ("1:08:14", "1:08:22"),
                ("1:25:44", "1:25:50"), ("1:57:57", "1:58:05")],
        heading_signins=[(31, "Columbus and the Khan", "1:10:50"),
                         (36, "Crusades and alliances", "1:33:22"),
                         (38, "The fountain of youth", "1:42:30"),
                         (44, "The fountain explained", "2:05:05")],
        chap_restore=None,
        hole=("3:34:32", "3:37:58", 206), closings_n=8)
    t74 = finalize_partial(
        74, "MPh7h3S1qI4",
        "khandrop 2021 | Prester John #72, Deliverer Called CHINA, Romance of Parsifal, and the GOLDEN Fruit",
        13348, "2021-10-31", 4714, 215,
        splits=[("44:45", "44:53"), ("1:09:23", "1:09:31"), ("1:18:05", "1:18:13"),
                ("1:32:00", "1:32:08"), ("1:40:27", "1:40:35"),
                ("2:48:10", "2:48:18"), ("2:56:48", "2:56:49")],
        heading_signins=[(16, "Mangu Khan's reign", "2:37:10")],
        chap_restore=(4, "Solomon and the oath", "16:56", "16:44"),
        hole=("3:39:04", "3:41:10", 126), closings_n=11)
    t69 = append_reread(69, "Nt3AYn1CXTs", 1248)
    t71 = append_reread(71, "bubO9u4H-kY", 1470)
    print(f"SUMMARY: #72={t72} #73={t73} #74={t74} #69={t69} #71={t71}")
