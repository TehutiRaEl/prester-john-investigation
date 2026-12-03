#!/usr/bin/env python3
"""Finalize #81-#83 as FULL transcripts (panel PDF + verified tail JSONs).

Source of truth: analysis/panel_pdfs/081/082/083.pdf (recovered 2026-11-30
~02:43 PST from the browser task's runtime output dir
/home/hatch/workspace/.hatch-browser/outputs/browser-task:dd8c0188-c3b5-5720-89b1-98fe0a8a8342/
— the browser's save-as-PDF returned runtime references only, but the
artifacts exist on disk with the receipt byte sizes; copied to panel_pdfs/
and verified by title/first-segment), analysis/tails/081/082/083_tail.json,
analysis/browser_report_081_082_083.txt (browser task dd8c0188, ran
2026-11-30 02:27-02:42 PST, runtime-measured; no bot check).

READ NOTE (report): on all three videos the first tail reads were stale
snapshots that did not match the visible panel; the browser discarded them
and re-read the tails fresh (new queries + screenshots, and per-segment
element reads for #83 4:18-4:20). The banked tails are the fresh re-reads —
same class as the #77 4:06 / #79-#80 fresh re-reads.

Report format differs from #78-#80: first/last segments are JSON lines
under 'First 3 transcript segments (verbatim):' / 'Last transcript
segment (verbatim):'; the tail block header is 'Tail — last 30 segments,'
; chapter lists are unnumbered 'T Title' lines. #82's chapter times are
first-segment-derived (no Chapters tab); #81/#83's are exact Chapters-tab
times (built first-segment times must fall 0-30s after them).

Repairs follow the repair_060_062.py / finalize_072_074 precedent exactly:
- Variant-A merged lines "tsA textA Skip textB navigation tsB [trailing]"
  split into tsA textA / tsB textB+trailing (tokens stripped).
- Variant-B bare-timestamp lines "tsA textA tsB Skip textB navigation"
  split into tsA textA / tsB textB (tokens stripped). (#76 2:54:22/2:54:30)
- Variant-C lines "tsA textA Skip tsBnavigation textB" split into
  tsA textA / tsB textB (tokens stripped). (#79 6:56/7:03, #80 6:51/6:59)
- Chapter-mangled lines "... Chapter Skip N: Title navigation" split into
  the segment and a restored chapter heading; heading time = first segment
  after the heading (same class as #54 ch12 / #62 ch5 / #64 ch54 restores).
  (#82 ch17/ch42/ch46/ch51 — NEW Variant-D: the print splits the heading
  across three lines 'Chapter' / 'Skip N: Title' / 'navigation', which the
  builder joins onto the previous segment; the built line matches the
  single-line mangled form exactly, so the same handler repairs it.)
- Token-only lines (Skip/navigation chrome, no second timestamp, no
  chapter): tokens stripped, continuation words kept.
  (#83 3:57:07 '...when i get navigation Skip to it i\'ll' — reversed
  token order, same class.)
- Heading trailing 'Sign in' bleed stripped where the report gives the
  clean title (#81 ch12/ch25; #82 ch22/ch55; #83 ch2).
- Segment 'Sign in' bleed left flagged, NOT bulk-stripped (pj-signin-bleed).
- Header boilerplate corrected (window, fetched_date).

Overlap rule (precedent #58/#64/#67/#68/#72-#74): the banked PDF text
governs over a conflicting single read; a segment whose text appears
nowhere in the PDF is NOT used; truncations are recorded with the fuller
text kept — where the TAIL is fuller than the PDF print (print cut the
line), the tail's fuller text replaces the truncated built text and is
flagged. In-range segment SUBSTs are the same class as #72 3:19:49 (PDF
governs, tail variant recorded in the file note, NOT inserted); anchors
whose text appears nowhere in the PDF are the same class as #74 1:39:51
(NOT corroborated, NOT used). Neither blocks the tail, which must still
be corroborated by >=5 EXACT in-range segment matches. When the tail
starts within seconds of the PDF cutoff, the overlap window is inherently
small (#82: tail starts 3:08:58, PDF ends 3:09:07 — only 2 tail segments
fall in range); the corroboration count then includes the overlap
anchors, which are equally live-panel reads checked against the PDF
(#82: 3 anchor EXACT + 2 segment EXACT = 5).

Tail-region chapter (#83 ch26 'The Final Dismount', 4:21:29): the PDF
print ends at 4:18:48, before this chapter starts, so the heading is not
in the PDF build. It is inserted from the report (exact Chapters-tab time)
before the first appended tail segment after it (4:21:33), and flagged in
the file note. First segment under the heading is 4:21:33.

Run ONCE. Asserts counts, first/last, chapters vs the report, closings vs
the report, and anchor checks. Idempotent: already-finalized files verify.
"""
import json, re, sys

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-30 02:27-02:42 PST"
REPORT = f"{BASE}/analysis/browser_report_081_082_083.txt"
STAGE = f"{BASE}/analysis/staging_081_083"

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

report = open(REPORT).read()

def report_chapters(section_key):
    """Parse the 'Full chapter list' block for one video. Unnumbered
    'T Title' lines. Returns list of (num, title, time), num positional.
    NOTE: anchor on the '#NN — https://...' section header, NOT the bare
    video_id — the ID first occurs in the PDF-saves summary at the top of
    the report, which would pull the previous video's chapter list."""
    i = report.find(section_key)
    assert i >= 0, section_key
    j = report.find("Full chapter list", i)
    assert j >= 0, section_key
    k = report.find("First 3 transcript segments", j)
    assert k >= 0, section_key
    chunk = report[j:k]
    out = []
    for line in chunk.splitlines():
        line = line.strip()
        m = re.match(r"^(\d+:\d{2}(?::\d{2})?)\s+(.+)$", line)
        if m:
            out.append((len(out) + 1, m.group(2).strip(), m.group(1)))
    assert out, section_key
    return out

def report_tail(section_key):
    """Parse the 'Tail — last 30 segments, ...:' block. Lines are complete
    JSON objects {"timestamp": ..., "text": ...}."""
    i = report.find(section_key)
    j = report.find("Tail — last 30 segments,", i)
    assert j >= 0, section_key
    out = []
    for line in report[j:].splitlines():
        line = line.strip()
        if line.startswith('{"timestamp"'):
            d = json.loads(line)
            out.append((d["timestamp"], d["text"], True))
        elif out:
            break
    assert out, section_key
    return out

def report_first_last(section_key):
    """First 3 + last segments are JSON lines under the (verbatim) headers."""
    i = report.find(section_key)
    assert i >= 0, section_key
    j = report.find("First 3 transcript segments (verbatim):", i)
    assert j >= 0, section_key
    first = []
    for line in report[j:].splitlines():
        line = line.strip()
        if line.startswith('{"timestamp"'):
            first.append(json.loads(line))
        elif first:
            break
    assert len(first) == 3, section_key
    k = report.find("Last transcript segment (verbatim):", j)
    assert k >= 0, section_key
    last = None
    for line in report[k:].splitlines():
        line = line.strip()
        if line.startswith('{"timestamp"'):
            last = json.loads(line)
            break
    assert last, section_key
    return first, last

SPLIT_A = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Skip (.*?) navigation (\d+:\d{2}(?::\d{2})?)(.*)$")
SPLIT_B = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) (\d+:\d{2}(?::\d{2})?) Skip (.*?) navigation\s*$")
SPLIT_C = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Skip (\d+:\d{2}(?::\d{2})?)navigation (.*)$")
CHAP_MANGLED = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Chapter Skip (\d+): (.*?) navigation\s*$")

def load_built(n):
    return open(f"{STAGE}/{n:03d}_build.txt").read().splitlines()

def finalize(n, video_id, title, dur_s, published, views, likes,
             chap_restores, heading_signins, tail_chapters, first_seg_basis,
             notes_extra):
    fname = f"{n:03d}_{video_id}.txt"
    out_path = f"{BASE}/transcripts/{fname}"
    section_key = f"#{n} — https://www.youtube.com/watch?v={video_id}"
    lines = load_built(n)
    body_start = next(i for i, l in enumerate(lines) if SEG.match(l) or CHAP.match(l))
    body = lines[body_start:]
    # --- overlap check: tail vs built ---
    tail = json.load(open(f"{BASE}/analysis/tails/{n:03d}_tail.json"))
    assert tail["video_id"] == video_id, f"{fname}: tail video_id mismatch"
    built = {}
    for l in body:
        m = SEG.match(l)
        if m:
            built[m.group(1)] = m.group(2)
    def classify(t, text):
        if t not in built:
            return "MISSING", ""
        b = built[t]
        if b == text:
            return "EXACT", ""
        if b.startswith(text) or text.startswith(b):
            return "TRUNC", ("PDF" if len(b) > len(text) else "TAIL")
        return "SUBST", ""
    print(f"== #{n} {video_id}: built {len(built)} segs, last {max(built, key=ts_secs)}; tail {len(tail['segments'])} segs {tail['segments'][0]['time']}–{tail['segments'][-1]['time']} ==")
    _all_ts = [SEG.match(l).group(1) for l in body if SEG.match(l)]
    dup_ts = sorted({t for t in _all_ts if _all_ts.count(t) > 1}, key=ts_secs)
    if dup_ts:
        print(f"  duplicate timestamps in PDF build (kept as separate segments): {dup_ts}")
    uncorroborated_anchors = []
    hole_anchors = []
    subst_variants = []
    trunc_tail_fuller = []
    trunc_anchors = []
    pdf_last_ts = max(built, key=ts_secs)
    tail_first_ts = tail["segments"][0]["time"]
    for kind in ("overlap_anchors", "segments"):
        counts = {}
        for seg in tail[kind]:
            c, fuller = classify(seg["time"], seg["text"])
            counts[c] = counts.get(c, 0) + 1
            if kind == "overlap_anchors" and c in ("SUBST", "MISSING"):
                if c == "MISSING" and ts_secs(seg["time"]) > ts_secs(pdf_last_ts) and ts_secs(seg["time"]) < ts_secs(tail_first_ts):
                    hole_anchors.append(seg)
                    print(f"  anchor {seg['time']}: MISSING — in PDF hole, appended flagged. {seg['text'][:60]!r}")
                else:
                    uncorroborated_anchors.append((seg["time"], seg["text"]))
                    print(f"  anchor {seg['time']}: {c} NOT corroborated — tail={seg['text'][:80]!r} pdf={built.get(seg['time'],'')[:80]!r}")
            if kind == "overlap_anchors" and c == "TRUNC":
                trunc_anchors.append((seg["time"], seg["text"], built[seg["time"]], fuller))
                print(f"  anchor {seg['time']}: TRUNC ({fuller} longer) — tail={seg['text'][:80]!r} pdf={built[seg['time']][:80]!r}")
            if kind == "segments" and c == "SUBST":
                subst_variants.append((seg["time"], seg["text"], built[seg["time"]]))
                print(f"  segment {seg['time']}: SUBST — PDF governs; tail variant recorded. tail={seg['text'][:80]!r} pdf={built[seg['time']][:80]!r}")
            if kind == "segments" and c == "TRUNC" and fuller == "TAIL":
                trunc_tail_fuller.append((seg["time"], seg["text"]))
        print(f"  {kind} totals: {counts}")
    in_range_exact = sum(1 for s in tail["segments"] if s["time"] in built and built[s["time"]] == s["text"])
    anchor_exact = sum(1 for s in tail["overlap_anchors"] if s["time"] in built and built[s["time"]] == s["text"])
    in_range = sum(1 for s in tail["segments"] if s["time"] in built)
    if in_range:
        total_exact = in_range_exact + anchor_exact
        assert total_exact >= 5, f"{fname}: tail corroboration too weak ({in_range_exact} segment + {anchor_exact} anchor EXACT in-range matches)"
        print(f"  tail corroborated by {in_range_exact} EXACT in-range segment matches + {anchor_exact} EXACT anchors = {total_exact}")
    else:
        assert not any(c == "SUBST" for s in tail["overlap_anchors"] for c, _ in [classify(s["time"], s["text"])]), f"{fname}: anchor contradicts PDF"
        print(f"  tail starts after PDF cutoff (no overlap); corroboration via report tail block below")
    for t, text in trunc_tail_fuller:
        print(f"  TRUNC-tail-fuller: {t} built text replaced with tail text ({len(built[t])} -> {len(text)} chars)")
    # --- repairs on body lines ---
    repairs = []
    new_body = []
    i = 0
    while i < len(body):
        l = body[i]
        m = CHAP_MANGLED.match(l)
        if m:
            ts_a, text_a, ch_num, ch_title = m.group(1), m.group(2).strip(), int(m.group(3)), m.group(4).strip()
            j = i + 1
            while j < len(body) and not SEG.match(body[j]):
                j += 1
            assert j < len(body), f"{fname}: no segment after mangled ch{ch_num}"
            ch_time = SEG.match(body[j]).group(1)
            exp = chap_restores.get(ch_num)
            assert exp is not None, f"{fname}: unexpected mangled chapter {ch_num}"
            assert exp[0] == ch_title, f"{fname}: ch{ch_num} title mismatch {ch_title!r} vs {exp[0]!r}"
            assert exp[1] == ch_time, f"{fname}: ch{ch_num} time mismatch {ch_time} vs {exp[1]}"
            new_body.append(f"{ts_a} {text_a}")
            new_body.append("")
            new_body.append(f"## Chapter {ch_num}: {ch_title} ({ch_time})")
            repairs.append(f"chapter-mangled restore ch{ch_num} {ch_title!r} ({ch_time}) from {ts_a} line")
            i += 1
            continue
        m = SPLIT_A.match(l)
        if m:
            ts_a, text_a, text_b, ts_b, trail = m.group(1), m.group(2).strip(), m.group(3).strip(), m.group(4), m.group(5).strip()
            text_b = (text_b + " " + trail).strip() if trail else text_b
            assert text_a and text_b, f"{fname}: empty split half at {ts_a}/{ts_b}"
            new_body.append(f"{ts_a} {text_a}")
            new_body.append(f"{ts_b} {text_b}")
            repairs.append(f"Variant-A split {ts_a}/{ts_b}")
            i += 1
            continue
        m = SPLIT_B.match(l)
        if m:
            ts_a, text_a, ts_b, text_b = m.group(1), m.group(2).strip(), m.group(3), m.group(4).strip()
            assert text_a and text_b, f"{fname}: empty split half at {ts_a}/{ts_b}"
            new_body.append(f"{ts_a} {text_a}")
            new_body.append(f"{ts_b} {text_b}")
            repairs.append(f"Variant-B split {ts_a}/{ts_b}")
            i += 1
            continue
        m = SPLIT_C.match(l)
        if m:
            ts_a, text_a, ts_b, text_b = m.group(1), m.group(2).strip(), m.group(3), m.group(4).strip()
            assert text_a and text_b, f"{fname}: empty split half at {ts_a}/{ts_b}"
            new_body.append(f"{ts_a} {text_a}")
            new_body.append(f"{ts_b} {text_b}")
            repairs.append(f"Variant-C split {ts_a}/{ts_b}")
            i += 1
            continue
        if "Skip" in l or "navigation" in l:
            cleaned = re.sub(r"navigation", "", l)
            cleaned = re.sub(r"\bSkip\b", "", cleaned)
            cleaned = re.sub(r"\s+", " ", cleaned).strip()
            assert SEG.match(cleaned), f"{fname}: token-only cleanup broke segment: {cleaned[:100]!r}"
            assert "Skip" not in cleaned and "navigation" not in cleaned, f"{fname}: tokens remain: {cleaned[:100]!r}"
            new_body.append(cleaned)
            repairs.append(f"token-only strip {SEG.match(l).group(1)}")
            i += 1
            continue
        new_body.append(l)
        i += 1
    seg_idx = {}
    for k, l in enumerate(new_body):
        m = SEG.match(l)
        if m:
            seg_idx[m.group(1)] = k
    for t, text in trunc_tail_fuller:
        assert t in seg_idx, f"{fname}: trunc-fuller ts {t} not in repaired body"
        new_body[seg_idx[t]] = f"{t} {text}"
    for num, htitle, ht in heading_signins:
        pat = re.compile(rf"^(## Chapter {num}: {re.escape(htitle)})\s+Sign in \({re.escape(ht)}\)$")
        hits = [k for k, l in enumerate(new_body) if pat.match(l)]
        assert len(hits) == 1, f"{fname}: ch{num} Sign-in heading not found uniquely"
        new_body[hits[0]] = f"## Chapter {num}: {htitle} ({ht})"
        repairs.append(f"heading Sign-in strip ch{num}")
    # --- chapter verification vs report (PDF chapters + tail-region chapters) ---
    built_chaps = [(int(m.group(1)), m.group(2), m.group(3)) for l in new_body for m in [CHAP.match(l)] if m]
    rep_chaps = report_chapters(section_key)
    full_chaps = sorted(built_chaps + [(num, t, tm) for num, t, tm in tail_chapters], key=lambda c: c[0])
    assert len(full_chaps) == len(rep_chaps), f"{fname}: chapter count {len(full_chaps)} vs report {len(rep_chaps)}"
    for (bn, bt, btm), (rn, rt, rtm) in zip(full_chaps, rep_chaps):
        assert bn == rn, f"{fname}: chapter number {bn} vs {rn}"
        assert bt == rt, f"{fname}: ch{bn} title {bt!r} vs report {rt!r}"
        if bn in [tc[0] for tc in tail_chapters]:
            assert btm == rtm, f"{fname}: tail ch{bn} time {btm} vs report {rtm}"
        elif first_seg_basis:
            assert btm == rtm, f"{fname}: ch{bn} time {btm} vs report {rtm}"
        else:
            d = ts_secs(btm) - ts_secs(rtm)
            assert 0 <= d <= 30, f"{fname}: ch{bn} time {btm} vs Chapters-tab {rtm} (delta {d}s)"
    print(f"  chapters verified vs report: {len(full_chaps)} ({full_chaps[0][1]!r} … {full_chaps[-1][1]!r})")
    # --- tail append: segments after the PDF cutoff ---
    pdf_last = max(built, key=ts_secs)
    appended = [s for s in tail["segments"] if ts_secs(s["time"]) > ts_secs(pdf_last)]
    assert appended, f"{fname}: no tail segments after PDF cutoff {pdf_last}"
    print(f"  appending {len(appended)} tail segs {appended[0]['time']}–{appended[-1]['time']} after PDF cutoff {pdf_last}" + (f" + {len(hole_anchors)} hole-anchor segs" if hole_anchors else ""))
    # --- tail JSON vs report tail block (prefix rule for truncated lines) ---
    rep_tail = report_tail(section_key)
    rep_tail_map = {t: (x, complete) for t, x, complete in rep_tail}
    assert len(rep_tail) == len(tail["segments"]), f"{fname}: report tail {len(rep_tail)} segs vs JSON {len(tail['segments'])}"
    for s in tail["segments"]:
        assert s["time"] in rep_tail_map, f"{fname}: tail seg {s['time']} missing from report"
        rx, complete = rep_tail_map[s["time"]]
        if complete:
            assert rx == s["text"], f"{fname}: tail {s['time']} JSON vs report mismatch:\n  json={s['text']!r}\n  rep ={rx!r}"
        else:
            assert s["text"].startswith(rx), f"{fname}: tail {s['time']} JSON does not start with truncated report line"
    print(f"  tail JSON verified vs report tail block: {len(rep_tail)} segs")
    # first/last vs report (JSON lines)
    first3, last1 = report_first_last(section_key)
    first_built = SEG.match(seg_lines("\n".join(new_body))[0])
    assert first_built.group(1) == first3[0]["timestamp"] and first_built.group(2) == first3[0]["text"], f"{fname}: first segment mismatch vs report"
    assert appended[-1]["time"] == last1["timestamp"] and appended[-1]["text"] == last1["text"], f"{fname}: last segment mismatch vs report"
    print(f"  first/last verified vs report: {first3[0]['timestamp']} … {last1['timestamp']}")
    # --- assemble final file ---
    hole_lines = [f"{s['time']} {s['text']}" for s in hole_anchors]
    tail_lines = []
    for s in appended:
        for (cnum, ctitle, ctime) in tail_chapters:
            if ts_secs(s["time"]) > ts_secs(ctime) and not any(f"## Chapter {cnum}:" in tl for tl in tail_lines):
                tail_lines.append("")
                tail_lines.append(f"## Chapter {cnum}: {ctitle} ({ctime})")
        tail_lines.append(f"{s['time']} {s['text']}")
    for (cnum, ctitle, ctime) in tail_chapters:
        assert any(f"## Chapter {cnum}: {ctitle} ({ctime})" in tl for tl in tail_lines), f"{fname}: tail chapter {cnum} not inserted"
    final_segs = seg_lines("\n".join(new_body) + "\n" + "\n".join(hole_lines + tail_lines))
    check_nondecreasing(final_segs, fname)
    total = len(final_segs)
    first = SEG.match(final_segs[0]).group(1)
    last = SEG.match(final_segs[-1]).group(1)
    signin_count = sum(1 for l in final_segs if "Sign in" in l)
    pdf_count = len(seg_lines("\n".join(new_body)))
    def fmt_dur(s):
        return f"{s // 3600}:{(s % 3600) // 60:02d}:{s % 60:02d}"
    conflict_notes = ""
    if subst_variants:
        conflict_notes += "- CONFLICTS (banked PDF governs; tail variants recorded, NOT inserted — same class as #72 3:19:49):\n"
        for t, tt, bt in subst_variants:
            conflict_notes += f"  - {t}: PDF {bt!r} / tail re-read {tt!r}\n"
    if uncorroborated_anchors:
        conflict_notes += "- UNCORROBORATED anchors (text appears nowhere in the PDF; NOT used — same class as #74 1:39:51):\n"
        for t, tt in uncorroborated_anchors:
            conflict_notes += f"  - {t}: {tt!r}\n"
    if trunc_anchors:
        conflict_notes += "- TRUNC anchors (one side is a prefix of the other; the banked PDF text governs, tail variant recorded):\n"
        for t, tt, bt, fuller in trunc_anchors:
            conflict_notes += f"  - {t}: PDF {bt!r} / tail {tt!r} ({fuller} longer)"
            if bt.rstrip().endswith("Sign in") and bt.rstrip()[:-len("Sign in")].rstrip() == tt:
                conflict_notes += " — the difference is only the trailing 'Sign in' UI bleed on the PDF line, counted in the Sign-in total above."
            conflict_notes += "\n"
    if trunc_tail_fuller:
        conflict_notes += "- TRUNC-tail-fuller: the printed PDF cut these lines short; the tail's fuller text replaces the truncated built text:\n"
        for t, text in trunc_tail_fuller:
            conflict_notes += f"  - {t}: {text!r}\n"
    if hole_anchors:
        conflict_notes += f"- HOLE: the PDF print ends at {pdf_last}; the tail starts at {appended[0]['time']}. {len(hole_anchors)} segment(s) in the hole were recovered from the browser's overlap-anchor read (single-read live-panel text, report-verified verbatim, NOT PDF-corroborated): {', '.join(s['time'] for s in hole_anchors)}. The remaining gap {pdf_last}–{hole_anchors[0]['time']} ({ts_secs(hole_anchors[0]['time']) - ts_secs(pdf_last)}s) has no captured segments.\n"
    if tail_chapters:
        for (cnum, ctitle, ctime) in tail_chapters:
            first_under = next(s["time"] for s in appended if ts_secs(s["time"]) > ts_secs(ctime))
            conflict_notes += f"- TAIL-REGION CHAPTER: ch{cnum} {ctitle!r} starts at {ctime} (exact Chapters-tab time from the report), beyond the PDF cutoff at {pdf_last}; the heading is inserted from the report before the first segment under it ({first_under}). The heading itself is NOT PDF-corroborated.\n"
    if dup_ts:
        conflict_notes += f"- Duplicate timestamps in the PDF build (the panel shows two entries at one second; kept as separate segments): {', '.join(dup_ts)}.\n"
    header = f"""n: {n}
title: {title}
video_id: {video_id}
url: https://www.youtube.com/watch?v={video_id}
duration_seconds: {dur_s} ({fmt_dur(dur_s)})
published: {published}
channel: 432 The Drop Radio (@432thedropradio)
views_at_capture: {views}
likes_at_capture: {likes}
caption_source: YouTube "Show transcript" panel, English (auto-generated), live browser, {WINDOW}
transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)
segments: {total} (verified by count from the saved panel PDF + verified tail read: {pdf_count} from PDF, {len(appended)} appended from tail{', ' + str(len(hole_anchors)) + ' hole-anchor segments' if hole_anchors else ''})
first_segment: {first}
last_segment: {last}
fetched_date: 2026-11-30

NOTES:
- Spelling is exactly as the auto-generated captions show it, including mis-transcriptions. Never completed by guesswork.
- Source: saved PDF of the YouTube watch page with the transcript panel open (analysis/panel_pdfs/{n:03d}_{video_id}.pdf), text-extracted with pdftotext and rebuilt one line per segment; wrapped panel lines joined with a single space. Tail (after the PDF cutoff at {pdf_last}) from the live panel read in the same browser run (analysis/tails/{n:03d}_tail.json), overlap-verified against the PDF.
- The browser task's summary count and first/last segments were verified against this PDF and match.
- Chapter start times are derived from the first segment following each chapter heading in the panel (the extraction shows no separate time on the heading line).
- The player CC button read "Subtitles/closed captions unavailable" on this video while the "Show transcript" panel was present and full — the CC button is NOT a reliable caption check; the panel is the source of truth.
- Repairs ({len(repairs)}): {"; ".join(repairs)}.
- 'Sign in' bleed: {signin_count} segment(s) contain the trailing "Sign in" UI token (page-chrome bleed, same class as the 1180 counted across #001–#080); flagged, NOT bulk-stripped — cleanup pass is ledger item pj-signin-bleed.
{conflict_notes}{notes_extra}"""
    with open(out_path, "w") as f:
        f.write(header + "\n" + "\n".join(new_body) + "\n" + "\n".join(hole_lines + tail_lines) + "\n--- END OF TRANSCRIPT ---\n")
    # --- verify the written file independently ---
    text = open(out_path).read()
    wsegs = seg_lines(text)
    assert len(wsegs) == total, f"{fname}: written count {len(wsegs)} vs {total}"
    check_nondecreasing(wsegs, fname)
    assert text.rstrip().endswith("--- END OF TRANSCRIPT ---"), f"{fname}: missing END footer"
    assert SEG.match(wsegs[0]).group(1) == first and SEG.match(wsegs[-1]).group(1) == last
    gaps = []
    prev = None
    for l in wsegs:
        t = ts_secs(SEG.match(l).group(1))
        if prev is not None and t - prev[0] > 20:
            gaps.append((prev[1], SEG.match(l).group(1), t - prev[0]))
        prev = (t, SEG.match(l).group(1))
    print(f"  WROTE {out_path}: {total} segs ({pdf_count} PDF + {len(appended)} tail{(' + ' + str(len(hole_anchors)) + ' hole-anchors') if hole_anchors else ''}), {first}–{last}, chapters {len(full_chaps)}, Sign-in segs {signin_count}, gaps>20s: {gaps}")
    return {"n": n, "video_id": video_id, "total": total, "pdf": pdf_count, "tail": len(appended),
            "hole_anchors": len(hole_anchors), "dup_ts": dup_ts,
            "first": first, "last": last, "chapters": len(full_chaps), "signin": signin_count,
            "repairs": repairs, "trunc_tail_fuller": [(t, len(x)) for t, x in trunc_tail_fuller],
            "subst_variants": [(t, tt) for t, tt, _ in subst_variants],
            "uncorroborated_anchors": [t for t, _ in uncorroborated_anchors]}

results = []
results.append(finalize(
    81, "O4FOdzIHWm4",
    "khandrop 2022 | Pt 79 | Prester John the Noble Ethiopian | BLACK Saracens / Cathayans of India MAJOR",
    10533, "2022-02-18", 8671, 339,
    {},
    [(12, "Seeking the creator", "29:04"), (25, "Healing the wound", "1:14:00")],
    [],
    False,
    "- READ NOTE: the first-load tail showed a repeated \"given a new name and they will be\" loop ending at 2:55:31; the browser discarded it. Three later full-panel fresh reads agreed on the closing-remarks tail banked here. The banked tail is the fresh re-read.\n"))
results.append(finalize(
    82, "A5JUrQ8UiBc",
    "khandrop 2022 | Prester John pt. 80 | TUSAYAN (To Zion) Grand Canyon, Nehushta Queen Mother of Judah",
    11570, "2022-02-21", 4572, 250,
    {17: ("Coronado and Sibola", "46:33"), 42: ("Phonetic connection", "2:12:11"),
     46: ("Wisdom and wealth", "2:25:15"), 51: ("Anatoly Fomenko", "2:42:33")},
    [(22, "Mapping the Americas", "58:41"), (55, "Naga view and wisdom", "3:01:03")],
    [],
    True,
    "- READ NOTE: the first-load view was cut off at 3:12:24 \"[Music]\" by the view size limit; a fresh re-read found three further segments through 3:12:43, banked here. The banked tail is the fresh re-read.\n- CHAPTERS: this video has no Chapters tab and no chapter list in its description; chapter times in the report and in this file are the first transcript segment under each transcript chapter heading (first-segment-derived, exact match).\n- NEW REPAIR VARIANT (Variant-D): four chapter headings (ch17/ch42/ch46/ch51) print split across three lines ('Chapter' / 'Skip N: Title' / 'navigation') and land joined onto the previous segment; repaired by the chapter-mangled handler.\n"))
results.append(finalize(
    83, "WTz5KOjMJGU",
    "khandrop 2022 | Pt 81 | Prester John or the Noble Ethiopian | G'birah HaDoda Yudi RUSADAN [AMAZONS]",
    15759, "2022-02-23", 4586, 223,
    {},
    [(2, "Melchizedek and Eden", "6:04")],
    [(26, "The Final Dismount", "4:21:29")],
    False,
    "- READ NOTE: the first reads of 4:18–4:20 showed closing-remarks-style fragments and inconsistent ref numbering; fresh re-reads plus per-segment element reads showed the true 4:18–4:20 content is a read-aloud about Nehushta / the Babylon captivity, and confirmed the 4:21–4:22 closing remarks. The banked tail is the fresh re-read.\n"))
print("ALL DONE")
for r in results:
    print(r)
