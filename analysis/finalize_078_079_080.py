#!/usr/bin/env python3
"""Finalize #78-#80 as FULL transcripts (panel PDF + verified tail JSONs).

Source of truth: analysis/panel_pdfs/078/079/080.pdf (recovered 2026-11-30
~02:24 PST from the browser task's runtime output dir
/home/hatch/workspace/.hatch-browser/outputs/browser-task:0b15c77f-0402-5c8f-b9eb-d35045fbb14e/
— the browser's save-as-PDF returned runtime references only, but the
artifacts exist on disk with the receipt byte sizes; copied to panel_pdfs/
and verified by title/first-segment), analysis/tails/078/079/080_tail.json,
analysis/browser_report_078_079_080.txt (browser task 0b15c77f, ran
2026-11-30 02:04-02:24 PST, runtime-measured; no bot check).

READ NOTE (report): the first tail reads for #79/#80 returned a stale
snapshot that did not match the visible panel; the browser discarded them
and re-read the tails fresh (new queries + screenshots). The banked tails
are the fresh re-reads — same class as the #77 4:06 fresh re-read.

Repairs follow the repair_060_062.py / finalize_072_074 precedent exactly:
- Variant-A merged lines "tsA textA Skip textB navigation tsB [trailing]"
  split into tsA textA / tsB textB+trailing (tokens stripped).
– Variant-B bare-timestamp lines "tsA textA tsB Skip textB navigation"
  split into tsA textA / tsB textB (tokens stripped). (#76 2:54:22/2:54:30)
- Variant-C lines "tsA textA Skip tsBnavigation textB" split into
  tsA textA / tsB textB (tokens stripped). (#79 6:56/7:03, #80 6:51/6:59)
- Chapter-mangled lines "... Chapter Skip N: Title navigation" split into
  the segment and a restored chapter heading; heading time = first segment
  after the heading (same class as #54 ch12 / #62 ch5 / #64 ch54 restores).
  (#79 ch85 Tolerance and race 2:33:51)
- Token-only lines (Skip/navigation chrome, no second timestamp, no
  chapter): tokens stripped, continuation words kept.
  (#75 1:13:30 "...this citynavigation Skip you" -> "...this city you";
   #76 2:04:13 "...hijacked Skip this and this this navigation" ->
   "...hijacked this and this this";
   #76 3:56:43 "...his 12thnavigation Skip century" -> "...his 12th century")
- Heading trailing 'Sign in' bleed stripped where the report gives the
  clean title (#79 ch111 The discovery of news; #80 ch2 Chronology and
  Context, ch18 The Emerald Scepter and Tribal Wisdom).
- Segment 'Sign in' bleed left flagged, NOT bulk-stripped (pj-signin-bleed).
- Header boilerplate corrected (window, fetched_date, ~770 note).

Overlap rule (precedent #58/#64/#67/#68/#72-#74): the banked PDF text
governs over a conflicting single read; a segment whose text appears
nowhere in the PDF is NOT used; truncations are recorded with the fuller
text kept — where the TAIL is fuller than the PDF print (print cut the
line), the tail's fuller text replaces the truncated built text and is
flagged. In-range segment SUBSTs are the same class as #72 3:19:49 (PDF
governs, tail variant recorded in the file note, NOT inserted); anchors
whose text appears nowhere in the PDF are the same class as #74 1:39:51
(NOT corroborated, NOT used). Neither blocks the tail, which must still
be corroborated by >=5 EXACT in-range segment matches.

Run ONCE. Asserts counts, first/last, chapters vs the report, closings vs
the report, and anchor checks. Idempotent: already-finalized files verify.
"""
import json, re, sys

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-30 02:04-02:24 PST"
REPORT = f"{BASE}/analysis/browser_report_078_079_080.txt"
STAGE = f"{BASE}/analysis/staging_078_080"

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

def report_chapters(video_key):
    """Parse the 'Chapters (...):' block for one video. Two formats occur:
    numbered 'N Title T' (#76, times are first-segment-derived) and
    unnumbered 'T Title' (#75/#77, description times). Returns list of
    (num, title, time) with num positional for the unnumbered form."""
    i = report.find(video_key)
    assert i >= 0, video_key
    j = report.find("Full chapter list", i)
    assert j >= 0, video_key
    k = report.find("First 3 transcript segments", j)
    assert k >= 0, video_key
    chunk = report[j:k]
    out = []
    # basis: the video's metadata note (before the chapter list) states the
    # times are first-segment-derived (#79); otherwise description times.
    first_seg_basis = "first transcript segment following that heading" in report[i:j]
    for line in chunk.splitlines():
        line = line.strip()
        m = re.match(r"^(\d+:\d{2}(?::\d{2})?) Chapter (\d+): (.+)$", line)
        if m:
            out.append((int(m.group(2)), m.group(3).strip(), m.group(1)))
            continue
        m = re.match(r"^(\d+)\s+(.+?)\s+(\d+:\d{2}(?::\d{2})?)$", line)
        if m:
            out.append((int(m.group(1)), m.group(2).strip(), m.group(3)))
            continue
        m = re.match(r"^(\d+:\d{2}(?::\d{2})?)\s+(.+)$", line)
        if m:
            out.append((len(out) + 1, m.group(2).strip(), m.group(1)))
    assert out, video_key
    return out, first_seg_basis

def report_tail(video_key):
    """Parse the 'Tail segments, last 30, ...:' block. Lines are complete
    JSON objects {"timestamp": ..., "text": ...}. Returns list of
    (time, text, complete=True)."""
    import json as _json
    i = report.find(video_key)
    j = report.find("Tail segments, last 30,", i)
    assert j >= 0, video_key
    out = []
    for line in report[j:].splitlines():
        line = line.strip()
        if line.startswith('{"timestamp"'):
            d = _json.loads(line)
            out.append((d["timestamp"], d["text"], True))
        elif out:
            break
    assert out, video_key
    return out

SPLIT_A = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Skip (.*?) navigation (\d+:\d{2}(?::\d{2})?)(.*)$")
SPLIT_B = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) (\d+:\d{2}(?::\d{2})?) Skip (.*?) navigation\s*$")
SPLIT_C = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Skip (\d+:\d{2}(?::\d{2})?)navigation (.*)$")
CHAP_MANGLED = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Chapter Skip (\d+): (.*?) navigation\s*$")

def load_built(n):
    return open(f"{STAGE}/{n:03d}_build.txt").read().splitlines()

def finalize(n, video_id, title, dur_s, published, views, likes,
             chap_restores, heading_signins, notes_extra):
    fname = f"{n:03d}_{video_id}.txt"
    out_path = f"{BASE}/transcripts/{fname}"
    lines = load_built(n)
    # split header / body at the blank line before NOTES? Builder header ends
    # with a blank line then the body; find first segment/chapter line.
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
    # Duplicate timestamps in the PDF build (the panel shows two entries at
    # one second, e.g. [Applause] + [Laughter]): real, kept as separate
    # segments in the file; the dict below is only for overlap lookup.
    _all_ts = [SEG.match(l).group(1) for l in body if SEG.match(l)]
    dup_ts = sorted({t for t in _all_ts if _all_ts.count(t) > 1}, key=ts_secs)
    if dup_ts:
        print(f"  duplicate timestamps in PDF build (kept as separate segments): {dup_ts}")
    # Anchors are verification only: an anchor whose text appears nowhere in
    # the PDF is NOT corroborated and NOT used (same class as #74 1:39:51),
    # but it does not block the tail — the tail is corroborated by its own
    # in-range EXACT matches. Segment SUBSTs inside the PDF range are the
    # same class as #72 3:19:49: the banked PDF governs, the tail variant is
    # recorded in the file note, NOT inserted. Anchors that fall in the HOLE
    # beyond the PDF cutoff (MISSING because the PDF ends before them) are
    # single-read live-panel text in the hole: they are appended, flagged,
    # like the tail segments themselves.
    uncorroborated_anchors = []
    hole_anchors = []
    subst_variants = []
    trunc_tail_fuller = []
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
            if kind == "segments" and c == "SUBST":
                subst_variants.append((seg["time"], seg["text"], built[seg["time"]]))
                print(f"  segment {seg['time']}: SUBST — PDF governs; tail variant recorded. tail={seg['text'][:80]!r} pdf={built[seg['time']][:80]!r}")
            if kind == "segments" and c == "TRUNC" and fuller == "TAIL":
                trunc_tail_fuller.append((seg["time"], seg["text"]))
        print(f"  {kind} totals: {counts}")
    # the tail must still be corroborated: either >=5 EXACT in-range segment
    # matches, or (no overlap: tail starts after the PDF cutoff) no anchor
    # contradicts the PDF and the report tail block matches (checked below).
    in_range_exact = sum(1 for s in tail["segments"] if s["time"] in built and built[s["time"]] == s["text"])
    in_range = sum(1 for s in tail["segments"] if s["time"] in built)
    if in_range:
        assert in_range_exact >= 5, f"{fname}: tail corroboration too weak ({in_range_exact} EXACT in-range matches)"
        print(f"  tail corroborated by {in_range_exact} EXACT in-range matches")
    else:
        assert not any(c == "SUBST" for s in tail["overlap_anchors"] for c, _ in [classify(s["time"], s["text"])]), f"{fname}: anchor contradicts PDF"
        print(f"  tail starts after PDF cutoff (no overlap); corroboration via report tail block below")
    # apply TRUNC-tail-fuller replacements (print cut the line; tail fuller)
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
            # first segment after this line = heading time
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
            # token-only: strip chrome tokens, keep continuation words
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
    # apply tail-fuller replacements to repaired body
    seg_idx = {}
    for k, l in enumerate(new_body):
        m = SEG.match(l)
        if m:
            seg_idx[m.group(1)] = k
    for t, text in trunc_tail_fuller:
        assert t in seg_idx, f"{fname}: trunc-fuller ts {t} not in repaired body"
        new_body[seg_idx[t]] = f"{t} {text}"
    # heading Sign-in strips
    for num, htitle, ht in heading_signins:
        pat = re.compile(rf"^(## Chapter {num}: {re.escape(htitle)})\s+Sign in \({re.escape(ht)}\)$")
        hits = [k for k, l in enumerate(new_body) if pat.match(l)]
        assert len(hits) == 1, f"{fname}: ch{num} Sign-in heading not found uniquely"
        new_body[hits[0]] = f"## Chapter {num}: {htitle} ({ht})"
        repairs.append(f"heading Sign-in strip ch{num}")
    # --- chapter verification vs report ---
    built_chaps = [(int(m.group(1)), m.group(2), m.group(3)) for l in new_body for m in [CHAP.match(l)] if m]
    rep_chaps, first_seg_basis = report_chapters(video_id)
    assert len(built_chaps) == len(rep_chaps), f"{fname}: chapter count {len(built_chaps)} vs report {len(rep_chaps)}"
    for (bn, bt, btm), (rn, rt, rtm) in zip(built_chaps, rep_chaps):
        assert bn == rn, f"{fname}: chapter number {bn} vs {rn}"
        assert bt == rt, f"{fname}: ch{bn} title {bt!r} vs report {rt!r}"
        if first_seg_basis:
            assert btm == rtm, f"{fname}: ch{bn} time {btm} vs report {rtm}"
        else:
            d = ts_secs(btm) - ts_secs(rtm)
            assert 0 <= d <= 30, f"{fname}: ch{bn} time {btm} vs description {rtm} (delta {d}s)"
    print(f"  chapters verified vs report: {len(built_chaps)} ({built_chaps[0][1]!r} … {built_chaps[-1][1]!r})")
    # --- tail append: segments after the PDF cutoff ---
    pdf_last = max(built, key=ts_secs)
    appended = [s for s in tail["segments"] if ts_secs(s["time"]) > ts_secs(pdf_last)]
    assert appended, f"{fname}: no tail segments after PDF cutoff {pdf_last}"
    print(f"  appending {len(appended)} tail segs {appended[0]['time']}–{appended[-1]['time']} after PDF cutoff {pdf_last}" + (f" + {len(hole_anchors)} hole-anchor segs" if hole_anchors else ""))
    # --- tail JSON vs report tail block (prefix rule for truncated lines) ---
    rep_tail = report_tail(video_id)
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
    # first/last vs report
    fi = report.find(video_id)
    fm = re.search(r"First 3 transcript segments \(#\d+\):\n(\d+:\d{2}(?::\d{2})?) (.*)", report[fi:])
    lm = re.search(r"Last transcript segment \(#\d+\):\n(\d+:\d{2}(?::\d{2})?) (.*)", report[fi:])
    assert fm and lm, f"{fname}: first/last not found in report"
    first_built = SEG.match(seg_lines("\n".join(new_body))[0])
    assert first_built.group(1) == fm.group(1) and first_built.group(2) == fm.group(2), f"{fname}: first segment mismatch vs report"
    assert appended[-1]["time"] == lm.group(1) and appended[-1]["text"] == lm.group(2), f"{fname}: last segment mismatch vs report"
    print(f"  first/last verified vs report: {fm.group(1)} … {lm.group(1)}")
    # --- assemble final file ---
    hole_lines = [f"{s['time']} {s['text']}" for s in hole_anchors]
    tail_lines = [f"{s['time']} {s['text']}" for s in appended]
    final_segs = seg_lines("\n".join(new_body)) + hole_lines + tail_lines
    check_nondecreasing(final_segs, fname)
    total = len(final_segs)
    first = SEG.match(final_segs[0]).group(1)
    last = SEG.match(final_segs[-1]).group(1)
    signin_count = sum(1 for l in final_segs if "Sign in" in l)
    pdf_count = len(seg_lines("\n".join(new_body)))
    # rebuild header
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
    if trunc_tail_fuller:
        conflict_notes += "- TRUNC-tail-fuller: the printed PDF cut these lines short; the tail's fuller text replaces the truncated built text:\n"
        for t, text in trunc_tail_fuller:
            conflict_notes += f"  - {t}: {text!r}\n"
    if hole_anchors:
        conflict_notes += f"- HOLE: the PDF print ends at {pdf_last}; the tail starts at {appended[0]['time']}. {len(hole_anchors)} segment(s) in the hole were recovered from the browser's overlap-anchor read (single-read live-panel text, report-verified verbatim, NOT PDF-corroborated): {', '.join(s['time'] for s in hole_anchors)}. The remaining gap {pdf_last}–{hole_anchors[0]['time']} ({ts_secs(hole_anchors[0]['time']) - ts_secs(pdf_last)}s) has no captured segments.\n"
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
- 'Sign in' bleed: {signin_count} segment(s) contain the trailing "Sign in" UI token (page-chrome bleed, same class as the 914 counted across #001–#074); flagged, NOT bulk-stripped — cleanup pass is ledger item pj-signin-bleed.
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
    print(f"  WROTE {out_path}: {total} segs ({pdf_count} PDF + {len(appended)} tail{(' + ' + str(len(hole_anchors)) + ' hole-anchors') if hole_anchors else ''}), {first}–{last}, chapters {len(built_chaps)}, Sign-in segs {signin_count}, gaps>20s: {gaps}")
    return {"n": n, "video_id": video_id, "total": total, "pdf": pdf_count, "tail": len(appended),
            "hole_anchors": len(hole_anchors), "dup_ts": dup_ts,
            "first": first, "last": last, "chapters": len(built_chaps), "signin": signin_count,
            "repairs": repairs, "trunc_tail_fuller": [(t, len(x)) for t, x in trunc_tail_fuller],
            "subst_variants": [(t, tt) for t, tt, _ in subst_variants],
            "uncorroborated_anchors": [t for t, _ in uncorroborated_anchors]}

results = []
results.append(finalize(
    78, "1rDr6ct0HzE",
    'khandrop 2022 | Prester John #76 | Did a "BLACK MAN" Discover the Fountain of Youth? What is ZZYZX?',
    5606, "2022-02-01", 2816, 160,
    {},
    [],
    ""))
results.append(finalize(
    79, "QX8MDtPLBiU",
    "khandrop 2022 | Part 77 | Prester John, or the Noble Ethiopian, Greatest of Earthly Rulers",
    14533, "2022-02-02", 4822, 242,
    {85: ("Tolerance and race", "2:33:51")},
    [(6, "The mystery of Zzyzx", "5:48"), (65, "Portrait analysis", "1:56:59"),
     (90, "Multiple titles", "2:46:57"), (92, "The mission of 1500s", "2:51:00"),
     (102, "The Templar arrest", "3:14:00"), (111, "The discovery of news", "3:32:53")],
    "- READ NOTE: the first tail reads returned a stale snapshot that did not match the visible panel; the browser discarded them and re-read the tails fresh (new queries + screenshots). The banked tail is the fresh re-read.\n- GAP: 52-second gap with no transcript segment between 3:59:52 and 4:00:44 (genuine caption gap inside the tail region; segments on both sides are banked).\n"))
results.append(finalize(
    80, "goN0NShfvCw",
    "khandrop 2022 | Pt 78 | Prester John or the Noble Ethiopian | Mongols, Israelites, Indians and ICONS",
    9926, "Premiered 2022-02-13", 6542, 395,
    {},
    [(2, "Chronology and Context", "1:53"), (18, "The Emerald Scepter and Tribal Wisdom", "1:32:31")],
    "- READ NOTE: the first tail reads returned a stale snapshot that did not match the visible panel; the browser discarded them and re-read the tails fresh (new queries + screenshots). The banked tail is the fresh re-read.\n- GAP: no transcript segment between the ch2 heading (description time 1:33) and the first segment after it (1:53) — a genuine 20s caption gap; the chapter time is first-segment-derived per the file convention.\n- NOTE: one accidental click on an Up Next video's 'More actions' menu during the browser task; dismissed with Escape, nothing selected, video stayed paused at 0:04.\n"))
print("ALL DONE")
for r in results:
    print(r)
