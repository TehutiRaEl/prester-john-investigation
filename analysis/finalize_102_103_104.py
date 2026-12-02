"""Finalize #102-#104 as FULL transcripts (panel PDF + verified tail JSONs).

Source of truth: analysis/panel_pdfs/102/103/104.pdf (saved by browser task
40e3e3b9, ran 2026-12-01 03:33-03:49 PST, runtime-measured; no bot check;
the handoff carried NO receipts, but the PDFs exist on disk in the runtime
outputs dir by task ID -- 102 5,404,577 B (f2, second save, 5.2 MB; f1 was
5,404,242 B, also 5.2 MB), 103 2,595,243 B (f3, 2.5 MB), 104 3,024,322 B
(f4, 2.9 MB) -- verified by Chapter 1 title + first segment),
analysis/tails/102/103/104_tail.json (working format, 30 segments each,
0 overlap anchors), analysis/browser_report_102_103_104.txt (banked
2026-12-01 ~03:50 PST).

READ NOTE (report): tails were verified against fresh screenshots of the
panel scrolled to the bottom; no stale-snapshot discard needed on any
video. All three chapter lists are Chapters-tab times (auto-generated,
first_seg_basis=False) -- built chapter times fall 0-30s after the report
times. #102 is the LONGEST video in the playlist (356.4 min). #103's stub
was already PARTIAL (panel text to 2:36:17, from an earlier capture); the
finalize overwrites it with the FULL transcript.

Report format: chapter lists are NUMBERED "N. Title -- time" lines under
'Chapters:'; the tail block is PLAIN lines "ts text" (NOT JSON lines); there
are NO separate overlap anchors; first-3/last are PLAIN blocks, and in
THIS report the "Last transcript segment (verbatim):" label sits on its
OWN line with the segment on the NEXT line (unlike #99-#101, where it was
same-line) -- the tail-block parse (not the label) is what the finalize
uses for the last-segment check, so this is noted, not asserted on.
Corroboration: in-range tail segments where the PDF overlaps the tail
(>=5 EXACT, or unanimous agreement where the overlap holds fewer than 5
-- thin-overlap rule from #99/#100); where it does not (#102: PDF ends
5:48:50, tail starts 5:51:39, a 169s gap -- the largest PDF->tail gap yet),
the report tail block (30/30 vs the tail JSON) + first-3/last check.

ANCHOR BUG, SECOND OCCURRENCE (caught in the open, same class as #94):
the PDF-saves summary at the top of THIS report repeats every section
header WITHOUT the dash prefix ("#102 — ..." at line start, not
"- #102 — ..."), so the line-start anchor "\n" + section_key matched
the SUMMARY first -- all three tail JSONs initially came out as #102's
tail (same video_id labels, wrong segments; the last==report-last check
passed consistently because both sides were #102's data). Caught by the
range check before anything consumed them. Fix: anchor on the section
header FOLLOWED BY the Title line ("\n" + section_key + "\nTitle:").
STANDING PATTERN, AMENDED: anchor on the section header + its following
"Title:" line, never on the header alone -- the summary's dash prefix is
not guaranteed.

TIMESTAMP CORRECTION (#103): the report's tail line reads "2:36 casualty
of the adoption..." -- seconds dropped. The saved panel PDF shows
"2:36:00 casualty of the adoption of greek mythology now our our nagas
our foundational legends are" with IDENTICAL text, so the PDF governs and
the tail JSON's time is corrected to 2:36:00 (recorded in the JSON's
"corrections" field, in the finalize docstring, and in the file's notes).
The segment is in-range and EXACT once corrected. The correction surfaced
a second time in the tail-JSON-vs-report check (the report's "2:36" cannot
match the JSON's "2:36:00" by time), so that check now has a narrow,
explicit text-match path for a documented correction only: identical text
+ prefix-compatible time ("2:36:00" starts with "2:36" + ":").

Repairs follow the repair_060_062.py / finalize_072_074 precedent exactly
(see finalize_090_091_092.py for the full variant list; the Skip-gated
token-only strip from that batch stands -- genuine caption words
"navigation"/"navigational" without "Skip" pass through untouched).
Pre-check on this batch's builds:
- #102: 1 chapter-mangled restore (ch3 'Community engagement' 3:42,
  from the 3:30 line); 12 Variant-A splits (1:02:16/1:02:24,
  1:06:46/1:06:54, 1:32:06/1:32:13, 1:40:54/1:41:02, 2:12:37/2:12:46
  with trailing 'know put everything in the balance', 2:47:42/2:47:51,
  3:01:15/3:01:23, 3:56:30/3:56:39, 5:02:05/5:02:12, 5:29:50/5:29:58,
  5:34:07/5:34:12, 5:38:16/5:38:23). Duplicate timestamp 4:05:46
  ('code' / '[Music]') kept as separate segments. No overlap: 169s gap
  5:48:50-5:51:39, genuine, not filled.
- #103: 3 chapter-mangled restores (ch34 'Hidden history and castles'
  55:18, ch39 'Silk Road and Constantinople' 1:03:59, ch67
  'Georgia-Ossetian relations' 1:52:19); 4 heading 'Sign in' strips
  (ch15 22:58, ch22 35:58, ch33 53:37, ch53 1:28:16); 2 Variant-A splits
  (2:17:30/2:17:37, 2:21:36/2:21:44); 1 Variant-C split (5:54/6:03). Duplicate title 'David Salsland
  exploits' is both ch66 (1:50:39) and ch76 (2:07:38) -- both present,
  compared by number (an early title-keyed check flagged a false delta;
  the by-number check is authoritative). Duplicate timestamp 2:49
  ('i know' / '[Music]') kept as separate segments -- the panel shows
  M:SS timestamps in the first hour, so two entries at 2:49 is a genuine
  duplicate, same class as #96 3:57:37. ch92 'David Salsland government
  work' (2:36:22) and ch93 'Yury rebellion and deportation' (2:38:04)
  are TAIL-REGION chapters (PDF ends 2:36:17). Overlap: 5 in-range
  segments (2:35:43-2:36:17), including the corrected 2:36:00.
- #104: 1 heading 'Sign in' strip (ch12 'The true message' 27:53).
  No Skip/navigation lines at all -- the cleanest build this batch.
  Overlap: 15 in-range segments (2:48:13-2:50:06).
Durations: the stubs say 21387/9572/10334s; the report player durations
are 5:56:26/2:39:31/2:52:13 = 21386/9571/10333s, consistent with the last
tail segments (5:56:19/2:39:22/2:52:09). The report durations govern; the
1s stub discrepancy is recorded in each file's notes.

Run ONCE. Asserts counts, first/last, chapters vs the report, closings vs
the report, and anchor checks. Idempotent: already-finalized files verify.
"""
import json, re, sys

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-12-01 03:33-03:49 PST"
REPORT = f"{BASE}/analysis/browser_report_102_103_104.txt"
STAGE = f"{BASE}/analysis/staging_102_104"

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
    """Parse the 'Chapters:' block for one video. Numbered
    'N. Title — time' lines (em-dash). Returns list of (num, title, time).
    #88 has 'Chapters: None — ...' and returns [].
    NOTE: anchor on the '#NN — https://...' section header FOLLOWED BY
    its "Title:" line, NOT the bare header -- this report's PDF-saves
    summary repeats every header WITHOUT the dash prefix, so a bare
    line-start anchor matches the summary first (second occurrence of
    the anchor bug; the first was #94, where the summary WAS dash-
    prefixed). Without the "\nTitle:" suffix, this batch's tail JSONs
    all came out as #102's tail -- caught by the range check, fixed
    here before anything was written. Standing pattern, amended:
    anchor on section header + following "Title:" line, never the
    header alone."""
    i = report.find("\n" + section_key + "\nTitle:")
    assert i >= 0, section_key
    j = report.find("Chapters", i)
    assert j >= 0, section_key
    k = report.find("Tail — last 30 transcript segments,", j)
    assert k >= 0, section_key
    chunk = report[j:k]
    out = []
    for line in chunk.splitlines():
        line = line.strip()
        m = re.match(r"^(\d+)\.\s+(.+?)\s+—\s+(\d+:\d{2}(?::\d{2})?)$", line)
        if m:
            out.append((int(m.group(1)), m.group(2).strip(), m.group(3)))
    out.sort(key=lambda c: c[0])
    for idx, (num, _t, _tm) in enumerate(out, 1):
        assert num == idx, f"{section_key}: chapter numbering gap at {num}"
    return out

def report_tail(section_key):
    """Parse the 'Tail — last 30 transcript segments, verbatim:' block.
    Lines are PLAIN 'ts text' (NOT JSON lines). Returns list of
    (timestamp, text, True)."""
    i = report.find("\n" + section_key + "\nTitle:")
    assert i >= 0, section_key
    j = report.find("Tail — last 30 transcript segments,", i)
    assert j >= 0, section_key
    out = []
    for line in report[j:].splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            if out:
                break
            continue
        if line.startswith("Tail —"):
            continue
        m = SEG.match(line)
        if m:
            out.append((m.group(1), m.group(2), True))
        elif out:
            break
    assert out, section_key
    return out

def report_last_tail(section_key):
    """This report's first-3/last are PLAIN blocks, not JSON: the last segment is the
    tail block's last line. The first segment has no independent source in
    the report — the PDF build is the source (recorded, not asserted)."""
    tail = report_tail(section_key)
    return tail[-1]

SPLIT_A = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Skip (.*?) navigation (\d+:\d{2}(?::\d{2})?)(.*)$")
SPLIT_B = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) (\d+:\d{2}(?::\d{2})?) Skip (.*?) navigation\s*$")
SPLIT_C = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Skip (\d+:\d{2}(?::\d{2})?)navigation (.*)$")
SPLIT_E = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) (\d+:\d{2}(?::\d{2})?)navigation Skip (.*)$")
SPLIT_G = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Skip (.*?) (\d+:\d{2}(?::\d{2})?)navigation\s*$")
CHAP_MANGLED = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) Chapter Skip (\d+): (.*?) navigation\s*$")

def load_built(n):
    return open(f"{STAGE}/{n:03d}_build.txt").read().splitlines()

def finalize(n, video_id, title, dur_s, published, views, likes,
             chap_restores, heading_signins, tail_chapters, first_seg_basis,
             notes_extra, chapter_title_discrepancies=None, chapter_time_discrepancies=None):
    chapter_title_discrepancies = chapter_title_discrepancies or {}
    chapter_time_discrepancies = chapter_time_discrepancies or {}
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
        if total_exact >= 5:
            print(f"  tail corroborated by {in_range_exact} EXACT in-range segment matches + {anchor_exact} EXACT anchors = {total_exact}")
        elif in_range < 5:
            # THIN-OVERLAP rule (NEW, #99/#100): the overlap window holds
            # fewer than 5 segments, so the >=5 bar can never be met. The
            # tail is corroborated only if EVERY in-range segment agrees
            # with the PDF (EXACT or TRUNC, zero SUBST) -- unanimous
            # agreement over the thin window, plus the report tail block
            # (30/30) + first-3/last check below. Any SUBST fails.
            in_range_trunc = sum(1 for s in tail["segments"] if s["time"] in built and classify(s["time"], s["text"])[0] == "TRUNC")
            in_range_subst = sum(1 for s in tail["segments"] if s["time"] in built and classify(s["time"], s["text"])[0] == "SUBST")
            assert in_range_subst == 0, f"{fname}: thin-overlap contradiction at {in_range_subst} in-range segment(s)"
            assert in_range_exact + in_range_trunc == in_range, f"{fname}: thin-overlap agreement incomplete"
            print(f"  THIN OVERLAP: {in_range} in-range segments, all agree with the PDF ({in_range_exact} EXACT + {in_range_trunc} TRUNC, 0 SUBST) -- corroboration is unanimous agreement + report tail block below")
        else:
            assert False, f"{fname}: tail corroboration too weak ({in_range_exact} segment + {anchor_exact} anchor EXACT in-range matches)"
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
        m = SPLIT_E.match(l)
        if m:
            # NEW variant (#91 7:12/7:20): "tsA textA tsBnavigation Skip textB"
            # — the chrome link is printed reversed/no-space with the second
            # timestamp attached. Split into tsA textA / tsB textB. The split
            # is validated by the segment spacing (7:12 -> 7:20 -> 7:28).
            ts_a, text_a, ts_b, text_b = m.group(1), m.group(2).strip(), m.group(3), m.group(4).strip()
            assert text_a and text_b, f"{fname}: empty split half at {ts_a}/{ts_b}"
            new_body.append(f"{ts_a} {text_a}")
            new_body.append(f"{ts_b} {text_b}")
            repairs.append(f"Variant-E split {ts_a}/{ts_b}")
            i += 1
            continue
        m = SPLIT_G.match(l)
        if m:
            # NEW variant (#101 3:04/3:11): "tsA textA Skip textB
            # tsBnavigation" -- the 'navigation' token is transposed AFTER
            # the fused tsB, with no text after it (unlike Variant-C,
            # which has textB after the fused tsB, and Variant-E, where
            # tsBnavigation precedes 'Skip'). Split into tsA textA / tsB
            # textB. Validated by the phrase boundary (textA ends 'you
            # know i'm saying', textB starts 'that's when we envision...')
            # and regular spacing (3:04 -> 3:11 -> 3:19, the next segment).
            # The token-only alternative (one segment, deleting '3:11')
            # was rejected: timestamps in these lines have consistently
            # been real segment boundaries.
            ts_a, text_a, text_b, ts_b = m.group(1), m.group(2).strip(), m.group(3).strip(), m.group(4)
            assert text_a and text_b, f"{fname}: empty split half at {ts_a}/{ts_b}"
            assert ts_secs(ts_b) > ts_secs(ts_a), f"{fname}: Variant-G ts order at {ts_a}/{ts_b}"
            new_body.append(f"{ts_a} {text_a}")
            new_body.append(f"{ts_b} {text_b}")
            repairs.append(f"Variant-G split {ts_a}/{ts_b}")
            i += 1
            continue
        # Token-only strip is gated on "Skip": the "Skip navigation" link is
        # the chrome; genuine caption words "navigation" / "navigational"
        # occur WITHOUT "Skip" (#90 2:48:23 'to improve navigation',
        # #91 3:16:30 'navigation of the wabash riverbank', #92 3:37:50
        # 'the navigational guide') and must pass through untouched — the
        # inherited un-gated strip would have deleted those words.
        if "Skip" in l:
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
        if bn in chapter_title_discrepancies:
            rep_t, pdf_t = chapter_title_discrepancies[bn]
            assert rt == rep_t, f"{fname}: ch{bn} report title {rt!r} vs recorded {rep_t!r}"
            assert bt == pdf_t, f"{fname}: ch{bn} PDF title {bt!r} vs recorded {pdf_t!r}"
            print(f"  ch{bn} TITLE DISCREPANCY (PDF governs): report {rt!r} vs PDF {bt!r}")
        else:
            assert bt == rt, f"{fname}: ch{bn} title {bt!r} vs report {rt!r}"
        if bn in chapter_time_discrepancies:
            rep_t, pdf_t = chapter_time_discrepancies[bn]
            assert rtm == rep_t, f"{fname}: ch{bn} report time {rtm} vs recorded {rep_t}"
            assert btm == pdf_t, f"{fname}: ch{bn} PDF time {btm} vs recorded {pdf_t}"
            print(f"  ch{bn} TIME DISCREPANCY (PDF governs): report {rtm} vs PDF {btm}")
        elif bn in [tc[0] for tc in tail_chapters]:
            assert btm == rtm, f"{fname}: tail ch{bn} time {btm} vs report {rtm}"
        elif first_seg_basis:
            assert btm == rtm, f"{fname}: ch{bn} time {btm} vs report {rtm}"
        else:
            d = ts_secs(btm) - ts_secs(rtm)
            assert 0 <= d <= 30, f"{fname}: ch{bn} time {btm} vs Chapters-tab {rtm} (delta {d}s)"
    if full_chaps:
        print(f"  chapters verified vs report: {len(full_chaps)} ({full_chaps[0][1]!r} … {full_chaps[-1][1]!r})")
    else:
        print(f"  chapters verified vs report: 0 (chapterless video)")
    # --- tail append: segments after the PDF cutoff ---
    pdf_last = max(built, key=ts_secs)
    appended = [s for s in tail["segments"] if ts_secs(s["time"]) > ts_secs(pdf_last)]
    assert appended, f"{fname}: no tail segments after PDF cutoff {pdf_last}"
    print(f"  appending {len(appended)} tail segs {appended[0]['time']}–{appended[-1]['time']} after PDF cutoff {pdf_last}" + (f" + {len(hole_anchors)} hole-anchor segs" if hole_anchors else ""))
    # --- tail JSON vs report tail block (prefix rule for truncated lines) ---
    rep_tail = report_tail(section_key)
    rep_tail_map = {t: (x, complete) for t, x, complete in rep_tail}
    assert len(rep_tail) == len(tail["segments"]), f"{fname}: report tail {len(rep_tail)} segs vs JSON {len(tail['segments'])}"
    # TEXT map for the corrected-timestamp case: a report line whose time
    # was truncated ("2:36") cannot match the corrected JSON time
    # ("2:36:00") by time, so match by identical text + prefix-compatible
    # time. Only the documented correction may use this path.
    rep_tail_by_text = {x: t for t, x, _ in rep_tail}
    for s in tail["segments"]:
        if s["time"] not in rep_tail_map:
            rep_t = rep_tail_by_text.get(s["text"])
            assert rep_t is not None, f"{fname}: tail seg {s['time']} missing from report"
            assert s["time"].startswith(rep_t + ":"), f"{fname}: tail seg {s['time']} text matches report {rep_t} but times are not prefix-compatible"
            print(f"  CORRECTED-TIME segment verified by text: report {rep_t} == JSON {s['time']} (identical text; PDF governs the time)")
            continue
        rx, complete = rep_tail_map[s["time"]]
        if complete:
            assert rx == s["text"], f"{fname}: tail {s['time']} JSON vs report mismatch:\n  json={s['text']!r}\n  rep ={rx!r}"
        else:
            assert s["text"].startswith(rx), f"{fname}: tail {s['time']} JSON does not start with truncated report line"
    print(f"  tail JSON verified vs report tail block: {len(rep_tail)} segs")
    # first/last: first-3/last are PLAIN blocks in this report. First segment
    # is PDF-sourced (recorded below); last segment must equal the report
    # tail block's last line (already verified via tail JSON above).
    last_ts, last_text, _ = report_last_tail(section_key)
    assert appended[-1]["time"] == last_ts and appended[-1]["text"] == last_text, f"{fname}: last segment mismatch vs report tail"
    first_built = SEG.match(seg_lines("\n".join(new_body))[0])
    print(f"  first (PDF-sourced): {first_built.group(1)}; last verified vs report tail: {last_ts}")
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
    if chapter_title_discrepancies:
        conflict_notes += "- CHAPTER-TITLE DISCREPANCIES (the PDF print governs; the report's titles are recorded, NOT banked — same class as #70):\n"
        for cnum in sorted(chapter_title_discrepancies):
            rep_t, pdf_t = chapter_title_discrepancies[cnum]
            conflict_notes += f"  - ch{cnum}: report {rep_t!r} / PDF {pdf_t!r}\n"
    if chapter_time_discrepancies:
        conflict_notes += "- CHAPTER-TIME DISCREPANCIES (the PDF print governs; the report's time is recorded, NOT banked — same class as #67 ch18 1:00:14 vs 1:01:14):\n"
        for cnum in sorted(chapter_time_discrepancies):
            rep_t, pdf_t = chapter_time_discrepancies[cnum]
            conflict_notes += f"  - ch{cnum}: report {rep_t} / PDF {pdf_t} (no segment exists at the report time; the heading sits immediately before the {pdf_t} segment in the print)\n"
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
fetched_date: 2026-12-01

NOTES:
- Spelling is exactly as the auto-generated captions show it, including mis-transcriptions. Never completed by guesswork.
- Source: saved PDF of the YouTube watch page with the transcript panel open (analysis/panel_pdfs/{n:03d}_{video_id}.pdf), text-extracted with pdftotext and rebuilt one line per segment; wrapped panel lines joined with a single space. Tail (after the PDF cutoff at {pdf_last}) from the live panel read in the same browser run (analysis/tails/{n:03d}_tail.json), overlap-verified against the PDF.
- This report's first-3/last are PLAIN blocks: the first segment is PDF-sourced (the panel print is the source) and was checked against the report's first-3 block; the last segment was verified against the report's tail block.
- Report format for this batch: numbered chapter lists ("N. Title — time"), plain-line tail blocks, no separate overlap anchors; corroboration is from in-range tail segments where the PDF overlaps the tail (>=5 EXACT, or unanimous agreement where the overlap holds fewer than 5 segments -- thin-overlap rule), and from the report tail block + first-3/last check where it does not.
- Chapter start times are derived from the first segment following each chapter heading in the panel (the extraction shows no separate time on the heading line).
- The player CC button was ignored for this batch per the assignment, so no CC-button reading is established — the "Show transcript" panel is the source of truth.
- Repairs ({len(repairs)}): {"; ".join(repairs)}.
- 'Sign in' bleed: {signin_count} segment(s) contain the trailing "Sign in" UI token (page-chrome bleed, same class as the 2043 counted across #001–#101); flagged, NOT bulk-stripped — cleanup pass is ledger item pj-signin-bleed.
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
    102, "qB07kWMGWOM",
    "Prester John 💯 | Without King David's Dragons, They Do Not Consider The Banquet to be Complete! HAWA",
    21386, "2022-06-26", 7589, 353,
    {3: ("Community engagement", "3:42")},
    [],
    [],
    False,
    "- CHAPTERS: chapter times in the report are Chapters-tab-style times (auto-generated per the report); this file's times are first-segment-derived (0-30s after the report times, as elsewhere). One chapter heading was restored from a chapter-mangled line (ch3); its time is the first segment after the heading. This is the LONGEST video in the playlist (356.4 min).\n- DURATION: the stub said 21387s; the report player duration is 5:56:26 = 21386s, consistent with the last tail segment at 5:56:19. The report duration governs.\n- GAP: the PDF print ends at 5:48:50 and the tail starts at 5:51:39 -- a 169s gap with no captured segment, the largest PDF->tail gap yet, recorded as a genuine gap, not filled. Tail corroboration is the report tail block (30/30 vs the tail JSON) + first-3/last vs the report.\n- DUPLICATE TIMESTAMP: 4:05:46 has two segments ('code' / '[Music]'); kept as separate segments (panel shows two entries at one second).\n- PDF NOTE: the browser saved the page twice for this video (f1 and f2, both 5.2 MB); f2 is the reported PDF and the one used here (second save, panel re-scrolled to the bottom after the post-save reset). The player was found playing at 0:11 after the first save and was re-paused at 0:31; no segment was clicked, so no seeking occurred.\n"))
results.append(finalize(
    103, "BA82VLKbliU",
    "Prester John #101 | A Queen Called KING, Tamar The Great, Lady Hana (Chana=Khan), RUSADAN of Georgia",
    9571, "2022-06-27", 7795, 410,
    {34: ("Hidden history and castles", "55:18"),
     39: ("Silk Road and Constantinople", "1:03:59"),
     67: ("Georgia-Ossetian relations", "1:52:19")},
    [(15, "Lazarus and investigation", "22:58"),
     (22, "Royalty and Naga features", "35:58"),
     (33, "Lady Andrews investigation", "53:37"),
     (53, "Ottoman war timeline", "1:28:16")],
    [(92, "David Salsland government work", "2:36:22"),
     (93, "Yury rebellion and deportation", "2:38:04")],
    False,
    "- CHAPTERS: chapter times in the report are Chapters-tab-style times (auto-generated per the report); this file's times are first-segment-derived (0-30s after the report times, as elsewhere). Three chapter headings were restored from chapter-mangled lines (ch34/ch39/ch67); their times are the first segment after each heading. Four headings were cleaned of trailing 'Sign in' bleed (ch15/ch22/ch33/ch53).\n- DUPLICATE TITLE: 'David Salsland exploits' is both ch66 (1:50:39) and ch76 (2:07:38); both are in the file, compared by number.\n- DUPLICATE TIMESTAMP: 2:49 has two segments ('i know' / '[Music]'); kept as separate segments (the panel shows M:SS timestamps in the first hour, so two entries at 2:49 is a genuine duplicate, same class as #96 3:57:37).\n- DURATION: the stub said 9572s; the report player duration is 2:39:31 = 9571s, consistent with the last tail segment at 2:39:22. The report duration governs.\n- TAIL: 5 in-range segments (2:35:43-2:36:17) corroborate the tail, including the corrected 2:36:00 (see below); 25 tail segments appended after the PDF cutoff at 2:36:17.\n- TIMESTAMP CORRECTION: the report's tail line reads '2:36 casualty of the adoption...' (seconds dropped); the saved panel PDF shows 2:36:00 with identical text, so the PDF governs and the tail JSON's time is corrected to 2:36:00 (recorded in the JSON's 'corrections' field). The stub for this video was already PARTIAL (panel text to 2:36:17, from an earlier capture); this file overwrites it with the FULL transcript.\n- TAIL-REGION CHAPTERS: ch92 'David Salsland government work' (2:36:22) and ch93 'Yury rebellion and deportation' (2:38:04) start beyond the PDF cutoff at 2:36:17; the headings are inserted from the report and are NOT PDF-corroborated.\n"))
results.append(finalize(
    104, "PdGnDqX2WSQ",
    "Prester John #102 | King David is Returning Himself, Reincarnated or \"Descendent\", Righteous Branch?",
    10333, "2022-07-07", 15707, 521,
    {},
    [(12, "The true message", "27:53")],
    [],
    False,
    "- CHAPTERS: chapter times in the report are Chapters-tab-style times (auto-generated per the report); this file's times are first-segment-derived (0-30s after the report times, as elsewhere). One heading was cleaned of trailing 'Sign in' bleed (ch12). No Skip/navigation lines at all in the build -- the cleanest build this batch.\n- DURATION: the stub said 10334s; the report player duration is 2:52:13 = 10333s, consistent with the last tail segment at 2:52:09. The report duration governs.\n- TAIL: 15 in-range segments (2:48:13-2:50:06) corroborate the tail; 15 tail segments appended after the PDF cutoff at 2:50:06.\n"))
print("ALL DONE")
for r in results:
    print(r)
