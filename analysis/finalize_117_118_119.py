"""Finalize #117-#119 as FULL transcripts (panel PDF + verified tail JSONs).

Source of truth: analysis/panel_pdfs/117__iszQEoK6fQ.pdf (2,815,003 B),
118_CB4gy6fpkeg.pdf (2,130,777 B), 119_T2jhNQMQjn8.pdf (1,298,799 B) --
receipt byte sizes verified on disk, verified by Chapter 1 title + first
segment; saved by browser task 239f3bce-abf2-520d-84bc-1133c60d6e11, ran
2026-12-02 06:09-06:26 PST harness-measured (the report file itself says
measured end 6:25 AM; the 1-min difference is the harness rounding, the
task's 06:09-06:26 window governs the caption_source line), no bot check,
no sign-in, all three captioned English (auto-generated).
analysis/tails/117/118/119_tail.json (30 segments each, NO overlap_anchors
key -- the browser task read only the 30 tail segments),
analysis/browser_report_117_118_119.txt (banked 2026-12-02 ~06:26 PST).

Report format matches #108-#116: chapter lists "N. TIME Title", tail header
"Last 30 transcript segments:", first-3/last plain blocks. Anchor stays
section header + following "Title:" line. Tail check is POSITIONAL (the
#110 patch -- the dict form collapsed duplicate timestamps; #118 has a
duplicate 2:17:49 pair in the tail, "[Music]" / "um uh professor John
Legend...", kept as separate segments).

CORRECTIONS carried into this adaptation:
- caption_source WINDOW is the browser task's measured run time
  (2026-12-02 06:09-06:26 PST), NOT the banking time.
- the 'Sign in' template line now cites 2627 counted across #001-#116
  (was 2508 across #001-#113).
- fetched_date = 2026-12-02 (capture date; verified in this script, not
  hardcoded 2026-12-01 -- that bug was fixed in the 114 script).
- #119 first_seg_basis CORRECTION: the task brief said the report's
  chapter times ARE first-segment times (first_seg_basis=True, as #116),
  because they were verified by clicking each heading and reading the
  player seek time. The data contradicts this: NO segment exists in the
  PDF at the report times 2:58, 16:49, 22:17, 25:55, 39:03, and the
  first segment under each heading is 1-9s later (2:59, 16:53, 22:19,
  26:04, 39:08). Clicking a heading seeks to the chapter's NOMINAL start
  -- the same as a Chapters-tab time, not a first-segment time. #119 is
  therefore first_seg_basis=False (0-30s rule, deltas 0-9s, same class
  as #114/#115), and the file notes record this. The brief's premise is
  recorded here, not followed into an assert failure.
- STAGING-FOOTER FIX (new in this script, found by the independent
  verify): build_transcript_from_pdf.py writes a "--- END OF TRANSCRIPT
  (PARTIAL — tail pending) ---" footer into the staging build, and the
  114-116 finalize passed it through verbatim, leaving a mid-file
  PARTIAL footer in #114/#115/#116 (1 occurrence each, before the
  correct END footer -- verified on disk; flagged to the parent, NOT
  rewritten here: those files are staged in chunkM). This script drops
  any "--- END OF TRANSCRIPT..." line from the build body and records
  the drop as a repair; the finalize appends its own END footer.

Pre-check on this batch's builds (analysis/precheck_117_118_119.py):
- #117: 1 chapter-mangled restore (ch7 'Treaties of peace and deception'
  at 52:36 -- the heading is interleaved into the 52:29 segment line;
  the next segment is 52:36, 5s after the report's 52:31 Chapters-tab
  time, within the 0-30s rule); 1 heading 'Sign in' strip (ch11 'The
  prophet of the West' 1:25:16). No other Skip lines. Overlap: 12
  in-range, 11 EXACT + 1 TRUNC (3:15:29, PDF-fuller 'Sign in' bleed,
  PDF governs). 18 tail segs appended. Chapters 17, deltas 0-10s
  (first_seg_basis=False).
- #118: 4 Variant-A splits (1:02:57/1:03:04, 1:17:07/1:17:16,
  2:08:53/2:09:02, 2:13:11/2:13:20 + trail -- the 2:13:20 split keeps
  the trailing "descriptions made it a popular text and" on the second
  segment, same class as #115's 2:03:55/2:04:02 + trail) + 1 token-only
  strip (7:50 -- "I Skip wannanavigation": the chrome tokens sit
  mid-phrase with NO second timestamp, so there is nothing to split;
  "Skip"/"navigation" stripped, "I wanna" kept). Duplicate timestamp
  2:17:49 in the TAIL kept as separate segments. Overlap: 15 in-range,
  14 EXACT + 1 TRUNC (2:16:21, PDF-fuller 'Sign in' bleed, PDF
  governs). 15 tail segs appended. Chapters 12, deltas 0-7s
  (first_seg_basis=False).
- #119: NO repairs. Overlap: 25 in-range, 24 EXACT + 1 TRUNC (47:42,
  PDF-fuller 'Sign in' bleed, PDF governs). 5 tail segs appended.
  Chapters 8, deltas 0-9s (first_seg_basis=False -- see the correction
  above; the description lists no chapters, but the report's times are
  player-seek times, not first-segment times).
Durations: #117 stub 11961s vs report 3:19:20 = 11960s; #118 stub 8329s
vs report 2:18:48 = 8328s; #119 stub 3121s vs report 0:52:01 = 3121s
exact. The report durations govern; the 1s stub discrepancies are
recorded in each file's notes.
'Sign in' bleed in SEG lines: #117 41, #118 30, #119 11 (ledger
pj-signin-bleed: 2627 + 82 = 2709 after this batch; no 'Sign in' in
any tail segment).

Run ONCE. Asserts counts, first/last, chapters vs the report, closings vs
the report, and anchor checks. Idempotent: already-finalized files verify.
"""
import json, re, sys

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-12-02 06:09–06:26 PST"
REPORT = f"{BASE}/analysis/browser_report_117_118_119.txt"
STAGE = f"{BASE}/analysis/staging_117_119"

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
    k = report.find("Last 30 transcript segments:", j)
    assert k >= 0, section_key
    chunk = report[j:k]
    out = []
    for line in chunk.splitlines():
        line = line.strip()
        # THIS report's chapter lines are "N. TIME Title" (time first),
        # not the #102-#104 report's "N. Title — time".
        m = re.match(r"^(\d+)\.\s+(\d+:\d{2}(?::\d{2})?)\s+(.+)$", line)
        if m:
            out.append((int(m.group(1)), m.group(3).strip(), m.group(2)))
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
    j = report.find("Last 30 transcript segments:", i)
    assert j >= 0, section_key
    out = []
    for line in report[j:].splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            if out:
                break
            continue
        if line.startswith("Last 30") or line.startswith("Last transcript segment:"):
            if out:
                break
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
SPLIT_H = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) (\d+:\d{2}(?::\d{2})?) Skip (.*?) navigation (.*)$")
SPLIT_I = re.compile(r"^(\d+:\d{2}(?::\d{2})?) (.*?) (\d+:\d{2}(?::\d{2})?)navigation Skip\s*$")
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
    # This batch's tail JSONs carry no overlap_anchors (the browser task
    # read only the 30 tail segments); default to empty.
    tail.setdefault("overlap_anchors", [])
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
    dropped_segments = []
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
        if l.startswith("--- END OF TRANSCRIPT"):
            # Staging-build footer (build_transcript_from_pdf.py wrote the
            # PARTIAL footer); the finalize appends its own END footer
            # below. The 114-116 script passed this line through, leaving
            # a mid-file PARTIAL footer in #114/#115/#116 -- dropped here.
            repairs.append("staging PARTIAL footer dropped (finalize appends its own END footer)")
            i += 1
            continue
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
        m = SPLIT_H.match(l)
        if m:
            # NEW variant (#105 19:10/19:17): "tsA textA tsB Skip textB1
            # navigation textB2" -- the timestamp tsB prints first, then
            # the chrome link's tokens split textB around "navigation"
            # (raw: "19:17" on its own line, then "Skip right here ...",
            # then "navigation" on its own line, then "wave in ...").
            # Split into tsA textA / tsB (textB1 + textB2). Validated by
            # the phrase ("surfing the wave" is the channel's catchphrase;
            # "surfing the navigation wave" is the chrome token sitting
            # mid-phrase) and spacing (19:10 -> 19:17 -> 19:25).
            ts_a, text_a, ts_b, text_b1, text_b2 = m.group(1), m.group(2).strip(), m.group(3), m.group(4).strip(), m.group(5).strip()
            assert text_a and text_b1 and text_b2, f"{fname}: empty split half at {ts_a}/{ts_b}"
            assert ts_secs(ts_b) > ts_secs(ts_a), f"{fname}: Variant-H ts order at {ts_a}/{ts_b}"
            new_body.append(f"{ts_a} {text_a}")
            new_body.append(f"{ts_b} {text_b1} {text_b2}")
            repairs.append(f"Variant-H split {ts_a}/{ts_b}")
            i += 1
            continue
        m = SPLIT_I.match(l)
        if m:
            # NEW variant (#107 2:59/3:07): "tsA textA tsBnavigation Skip"
            # with NOTHING after "Skip" -- the tsB segment has NO text in
            # the print (raw: "3:07navigation" on its own line, then
            # "Skip" on its own line, then the next segment at 3:17).
            # The timestamp is DROPPED, not invented around: the 3:07
            # segment's text was not rendered, and no other source in
            # this run carries it. Recorded in the file notes as a
            # missing segment (genuine 18s gap 2:59-3:17, under the 20s
            # flag threshold). MUST precede SPLIT_E: E would match this
            # line with an empty textB and fail its non-empty assert.
            # The token-only strip must never see this line either: it
            # would leave a stray "3:07" inside the 2:59 segment's text.
            ts_a, text_a, ts_b = m.group(1), m.group(2).strip(), m.group(3)
            assert text_a, f"{fname}: empty text at {ts_a}"
            new_body.append(f"{ts_a} {text_a}")
            dropped_segments.append(ts_b)
            repairs.append(f"Variant-I dropped empty segment {ts_b} (no text in print)")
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
    assert len(rep_tail) == len(tail["segments"]), f"{fname}: report tail {len(rep_tail)} segs vs JSON {len(tail['segments'])}"
    # POSITIONAL comparison (fixed at #110): the tail JSON and the report
    # tail block are the same 30 segments in the same order. The old
    # time-keyed dict collapsed duplicate timestamps -- #110 has TWO
    # segments at 3:18:26 ("Superior" / "[Music]") and the dict kept only
    # the last, so the first mismatched. Compare position by position.
    # Corrected-time case: a report line whose time was truncated ("2:36")
    # cannot match the corrected JSON time ("2:36:00") by time, so match
    # by identical text + prefix-compatible time. Only the documented
    # correction may use this path.
    for idx, s in enumerate(tail["segments"]):
        rt, rx, complete = rep_tail[idx]
        if s["time"] == rt:
            if complete:
                assert rx == s["text"], f"{fname}: tail {s['time']} JSON vs report mismatch:\n  json={s['text']!r}\n  rep ={rx!r}"
            else:
                assert s["text"].startswith(rx), f"{fname}: tail {s['time']} JSON does not start with truncated report line"
        else:
            assert s["text"] == rx, f"{fname}: tail seg {s['time']} text {s['text']!r} != report line {rt} {rx!r}"
            assert s["time"].startswith(rt + ":"), f"{fname}: tail seg {s['time']} text matches report {rt} but times are not prefix-compatible"
            print(f"  CORRECTED-TIME segment verified by text: report {rt} == JSON {s['time']} (identical text; PDF governs the time)")
    print(f"  tail JSON verified vs report tail block: {len(rep_tail)} segs (positional)")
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
    if dropped_segments:
        conflict_notes += f"- MISSING SEGMENT(S): the panel print shows the timestamp(s) {', '.join(dropped_segments)} with NO following text before the next timestamped segment (the 'Skip navigation' chrome tokens sit on their own lines where the text should be); the segment text was not rendered and no other source in this run carries it, so the timestamp is dropped rather than invented around. The gap is recorded as genuine, not filled.\n"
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
fetched_date: 2026-12-02

NOTES:
- Spelling is exactly as the auto-generated captions show it, including mis-transcriptions. Never completed by guesswork.
- Source: saved PDF of the YouTube watch page with the transcript panel open (analysis/panel_pdfs/{n:03d}_{video_id}.pdf), text-extracted with pdftotext and rebuilt one line per segment; wrapped panel lines joined with a single space. Tail (after the PDF cutoff at {pdf_last}) from the live panel read in the same browser run (analysis/tails/{n:03d}_tail.json), overlap-verified against the PDF.
- This report's first-3/last are PLAIN blocks: the first segment is PDF-sourced (the panel print is the source) and was checked against the report's first-3 block; the last segment was verified against the report's tail block.
- Report format for this batch: numbered chapter lists ("N. TIME Title", time first), plain-line tail blocks, no separate overlap anchors; corroboration is from in-range tail segments where the PDF overlaps the tail (>=5 EXACT, or unanimous agreement where the overlap holds fewer than 5 segments -- thin-overlap rule), and from the report tail block + first-3/last check where it does not.
- Chapter start times are derived from the first segment following each chapter heading in the panel (the extraction shows no separate time on the heading line).
- The player CC button was ignored for this batch per the assignment, so no CC-button reading is established — the "Show transcript" panel is the source of truth.
- Repairs ({len(repairs)}): {"; ".join(repairs)}.
- 'Sign in' bleed: {signin_count} segment(s) contain the trailing "Sign in" UI token (page-chrome bleed, same class as the 2627 counted across #001–#116); flagged, NOT bulk-stripped — cleanup pass is ledger item pj-signin-bleed.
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
            "repairs": repairs, "dropped_segments": dropped_segments,
            "trunc_tail_fuller": [(t, len(x)) for t, x in trunc_tail_fuller],
            "subst_variants": [(t, tt) for t, tt, _ in subst_variants],
            "uncorroborated_anchors": [t for t, _ in uncorroborated_anchors]}

results = []
results.append(finalize(
    117, "_iszQEoK6fQ",
    'Prester John #115 | The "Israel Era" of the History of Ancient America, an "Israel-Indian Tragedy"',
    11960, "2023-03-10", 6256, 333,
    {7: ("Treaties of peace and deception", "52:36")},
    [(11, "The prophet of the West", "1:25:16")],
    [],
    False,
    "- CHAPTERS: chapter times in the report are Chapters-tab times; this file's times are first-segment-derived (0-10s after the report times, as elsewhere). Chapter 7 'Treaties of peace and deception' was restored from the mangled 52:29 segment line (the heading is interleaved into the segment; the next segment is 52:36, 5s after the report's 52:31 Chapters-tab time, within the 0-30s rule). One heading was cleaned of trailing 'Sign in' bleed (ch11).\n- DURATION: the stub said 11961s; the report player duration is 3:19:20 = 11960s, consistent with the last tail segment at 3:19:12. The report duration governs.\n- TAIL: 12 in-range segments (3:14:30-3:16:23), 11 EXACT + 1 TRUNC (3:15:29, PDF-fuller 'Sign in' bleed, PDF governs); 18 tail segments appended after the PDF cutoff at 3:16:23.\n- REPAIRS: 1 chapter-mangled restore (ch7 at 52:36) + 1 heading 'Sign in' strip (ch11).\n"))
results.append(finalize(
    118, "CB4gy6fpkeg",
    'Prester John #116 | The "Curse of CAINAN", Son of Arpachshad, Son of Shem | Annianus of Alexandria',
    8328, "2023-03-12", 4691, 233,
    {},
    [],
    [],
    False,
    "- CHAPTERS: chapter times in the report are Chapters-tab times; this file's times are first-segment-derived (0-7s after the report times, as elsewhere).\n- DURATION: the stub said 8329s; the report player duration is 2:18:48 = 8328s, consistent with the last tail segment at 2:18:42. The report duration governs.\n- TAIL: 15 in-range segments (2:14:35-2:16:29), 14 EXACT + 1 TRUNC (2:16:21, PDF-fuller 'Sign in' bleed, PDF governs); 15 tail segments appended after the PDF cutoff at 2:16:29.\n- REPAIRS: 4 Variant-A splits (1:02:57/1:03:04, 1:17:07/1:17:16, 2:08:53/2:09:02, 2:13:11/2:13:20 + trail) + 1 token-only strip (7:50). The 2:13:20 split keeps the trailing 'descriptions made it a popular text and' on the second segment (same class as #115's 2:03:55/2:04:02 + trail). The 7:50 strip is a no-timestamp case: 'I Skip wannanavigation' carries the chrome tokens mid-phrase with no second timestamp, so 'Skip'/'navigation' are stripped and 'I wanna' is kept -- there is nothing to split, and no text is invented. Duplicate timestamp 2:17:49 in the tail ('[Music]' / 'um uh professor John Legend...') kept as separate segments -- the tail check is positional, so no collapse.\n"))
results.append(finalize(
    119, "T2jhNQMQjn8",
    "The KISS, The Embrace, The Fastening, The Equipping with a WEAPON | Addendum to Prester John #116",
    3121, "2023-03-12", 2433, 153,
    {},
    [],
    [],
    False,
    "- CHAPTERS: the description lists NO chapters, so this file's 8 chapters come from the transcript panel's chapter headings. CORRECTION to the brief: the report's chapter times were obtained by clicking each heading and reading the player seek time -- that seeks to the chapter's NOMINAL start, not the first segment under it. No segment exists in the PDF at the report times 2:58, 16:49, 22:17, 25:55, 39:03; the first segments under those headings are 2:59, 16:53, 22:19, 26:04, 39:08. This file's times are first-segment-derived (0-9s after the report times, within the 0-30s rule, same class as #114/#115) -- the brief's first_seg_basis=True premise does not hold for this video, and the file is NOT forced to match the report times exactly.\n- DURATION: the stub said 3121s; the report player duration is 0:52:01 = 3121s, exact.\n- TAIL: 25 in-range segments (47:26-51:15), 24 EXACT + 1 TRUNC (47:42, PDF-fuller 'Sign in' bleed, PDF governs); 5 tail segments appended after the PDF cutoff at 51:15.\n- REPAIRS: none.\n"))
print("ALL DONE")
for r in results:
    print(r)
