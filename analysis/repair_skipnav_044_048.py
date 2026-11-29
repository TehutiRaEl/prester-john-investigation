#!/usr/bin/env python3
"""Skip-navigation repair for #044-#048 (browser task ran 2026-11-29
00:15-00:27 PST, measured; #044-#046 PDFs from the 2026-11-28 00:31-00:54
PST run).

pdftotext interleaves YouTube's floating "Skip navigation" link into panel
lines, merging two segments. Split direction follows the #012 1:45:32
precedent: text after 'Skip' goes to the following bare timestamp. Token-only
lines (no second timestamp) have the UI tokens stripped.

Order: repair runs BEFORE the append (build -> repair -> append, the
#14/#15 resolved order), so the append script asserts post-repair counts.

#044 (PARTIAL): 2 lines, 2 splits -> 957 -> 959.
      1:25:15/1:25:27: A 8 words over 12s (~40 wpm), B 17 words over 8s
      (~128 wpm); whole 25 words over 20s (~75 wpm) is also plausible —
      rate-ambiguous, split rests on the bare-timestamp precedent only,
      recorded as a judgment call.
      2:13:46/2:13:55: A 21 words over 9s (~140 wpm), B 9 words over 4s
      (~135 wpm); whole ~138 wpm — RATE-NEUTRAL, precedent only,
      judgment call.
#045 (PARTIAL): 2 lines, 1 split + 1 token-only -> 1025 -> 1026.
      12:18/12:20: A is '[Music]' over 2s; B 16 words. Split rests on the
      bare-timestamp precedent, judgment call.
      25:45: TOKEN-ONLY strip (no second timestamp): 'pullnavigation Skip'
      -> 'pull it up pull it up' — the raw shows the segment wrapping
      ('...pull it up pull' / 'navigation Skip it up mounted...') and the
      next segment is 25:55. Text reads '...you get the legs pull it up
      pull it up mounted on a mighty and'.
#046 (TRANSCRIBED — already appended; repair corrects the completed file):
      3 lines, 1 split + 2 token-only -> 1035 -> 1036 (PDF-region 1019
      -> 1020; tail 16 unchanged). Header segments line updated.
      11:50/11:59: A 27 words over 9s (~180 wpm), B 21 words over ~?s;
      split rests on the bare-timestamp precedent, judgment call.
      35:43: TOKEN-ONLY: 'so it's Skip not navigation perfect' -> 'so
      it's not perfect'. 58:15: TOKEN-ONLY: 'withnavigation Skip you'
      -> 'with you'.
#047 (PARTIAL): 2 lines, 1 split + 1 chapter-heading repair -> 987 -> 988.
      42:48: the Chapter 16 heading got mangled INTO the segment line
      (raw: segment text, then 'Chapter' / 'Skip 16: Cartography and
      history' / 'navigation', then 42:58). Segment cleaned to '...the
      Cara Kat the Cara Kat'; '## Chapter 16: Cartography and history
      (42:58)' inserted before the 42:58 segment (first-segment-derived
      time, per file convention; the browser report says 42:50). The
      file had 34 chapter headings, not 35 — this restores the 35th.
      51:44/51:52: A 14 words over 8s (~105 wpm), B 'David or' 2 words.
      Split rests on the bare-timestamp precedent, judgment call.
      Header corrections (builder hardcodes the 2026-11-27 run):
      caption_source window -> 2026-11-29 00:15-00:27 PST; fetched_date
      -> 2026-11-29; the '~770 segments' boilerplate -> the actual 987
      segments to 2:20:19 (the print rendered far more than ~770 this
      run); the 'summary quoted a higher segment count' claim removed
      (this run's report quoted no total count).
#048 (PARTIAL): 3 lines, 3 splits -> 930 -> 933.
      28:15/28:22, 50:32/50:41, 1:53:03/1:53:08 — all rest on the
      bare-timestamp precedent, judgment calls (rates printed by this
      script). Genuine words left alone: 1:36:22 'Skipton' and 1:36:46
      'Skippy' (caption text, not UI tokens) — the final assertion
      checks standalone 'Skip'/'navigation' tokens, not substrings.
      Same header corrections as #047 (930 segments to 2:12:36; report
      last segment 2:15:23).

Run ONCE. Asserts exact source lines; fails loudly on mismatch.
"""
import re

BASE = "/home/hatch/workspace/prester-john/transcripts"
WIN_OLD = "2026-11-27 00:31-00:54 PST"
WIN_NEW = "2026-11-29 00:15-00:27 PST"

def parse_ts(s):
    p = [int(x) for x in s.split(':')]
    return p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1]

def seg_lines(text):
    out = []
    for line in text.splitlines():
        m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*\S)\s*$', line)
        if m:
            out.append((m.group(1), m.group(2)))
    return out

def check_nondecreasing(text, label):
    segs = seg_lines(text)
    ts = [parse_ts(t) for t, _ in segs]
    bad = [(a, b) for a, b in zip(ts, ts[1:]) if b < a]
    assert not bad, f"{label}: decreasing timestamps {bad[:5]}"
    return len(ts)

def rate_report(text, ts_a, ts_b, label):
    segs = seg_lines(text)
    idx = {t: i for i, (t, _) in enumerate(segs)}
    if ts_a not in idx or ts_b not in idx:
        print(f"  {label}: rate n/a (timestamps not in file)")
        return
    i, j = idx[ts_a], idx[ts_b]
    a_words = len(segs[i][1].split())
    b_words = len(segs[j][1].split())
    a_dur = parse_ts(ts_b) - parse_ts(ts_a)
    b_dur = parse_ts(segs[j+1][0]) - parse_ts(ts_b) if j+1 < len(segs) else None
    whole_wpm = round((a_words + b_words) * 60 / (parse_ts(segs[j+1][0]) - parse_ts(ts_a)), 0) if j+1 < len(segs) else None
    print(f"  {label}: A {a_words} words/{a_dur}s (~{round(a_words*60/max(a_dur,1))} wpm); "
          f"B {b_words} words/{b_dur}s (~{round(b_words*60/max(b_dur or 1,1))} wpm); whole ~{whole_wpm} wpm")

def fix_file(fname, expected_before, expected_after, replacements, header_edits,
             status="PARTIAL", segments_re=None, extra_note=None):
    path = f"{BASE}/{fname}"
    text = open(path).read()
    assert f"transcript_status: {status}" in text, f"{fname}: not {status}, refusing"
    n0 = len(seg_lines(text))
    if n0 == expected_after:
        # Already repaired (e.g. a prior run of this script failed on a later
        # file after writing this one). Verify final state, do not re-apply.
        for old, new in replacements:
            assert new in text, f"{fname}: already-repaired check: replacement result missing: {new[:60]!r}"
            if old not in new:
                assert old not in text, f"{fname}: already-repaired check: source still present: {old[:60]!r}"
        for old, new in header_edits:
            assert new in text, f"{fname}: already-repaired check: header edit missing: {new[:60]!r}"
        if segments_re:
            m = re.search(r'(?m)^segments: (\d+)', text)
            assert m and int(m.group(1)) == expected_after, f"{fname}: already-repaired segments line mismatch"
        if extra_note:
            assert extra_note[1] in text, f"{fname}: already-repaired check: note missing"
        n1 = check_nondecreasing(text, fname)
        assert n1 == expected_after
        body = text.split("## Chapter")[1] if "## Chapter" in text else text.split("NOTES:")[1]
        assert not re.search(r'(?m)(^|\s)Skip(\s|$)', body), f"{fname}: standalone 'Skip' remains in body"
        assert not re.search(r'(?m)(^|\s)navigation(\s|$)', body), f"{fname}: standalone 'navigation' remains in body"
        print(f"{fname}: already repaired, verified {expected_after} segs OK")
        return
    assert n0 == expected_before, f"{fname}: expected {expected_before} segs before repair, got {n0}"
    for old, new in replacements:
        assert text.count(old) == 1, f"{fname}: replacement source not unique/found: {old[:60]!r}"
        text = text.replace(old, new, 1)
    for old, new in header_edits:
        assert text.count(old) == 1, f"{fname}: header edit source not unique/found: {old[:60]!r}"
        text = text.replace(old, new, 1)
    if segments_re:
        text2, n_sub = segments_re.subn(rf'\g<1>{expected_after}\g<2>', text, count=1)
        assert n_sub == 1, f"{fname}: segments count line not found"
        text = text2
    if extra_note:
        anchor, note = extra_note
        assert text.count(anchor) == 1, f"{fname}: note anchor not found"
        text = text.replace(anchor, anchor + "\n" + note, 1)
    n1 = check_nondecreasing(text, fname)
    assert n1 == expected_after, f"{fname}: expected {expected_after} segs after repair, got {n1}"
    body = text.split("## Chapter")[1] if "## Chapter" in text else text.split("NOTES:")[1]
    assert not re.search(r'(?m)(^|\s)Skip(\s|$)', body), f"{fname}: standalone 'Skip' remains in body"
    assert not re.search(r'(?m)(^|\s)navigation(\s|$)', body), f"{fname}: standalone 'navigation' remains in body"
    open(path, "w").write(text)
    print(f"{fname}: {expected_before} -> {expected_after} segs OK")

PARTIAL_SEG_RE = re.compile(r'(?m)^(segments: )\d+( \(verified by count from the saved panel PDF; panel text only, )')

# ---- #044 ----
fix_file("044_yDEcXBXeiZ0.txt", 957, 959, [
 ("1:25:15 back we don't get that poeple vote let's Skip go so we just getting back in our pre-hispanic flow our pre-invasion flow navigation 1:25:27",
  "1:25:15 back we don't get that poeple vote let's\n1:25:27 go so we just getting back in our pre-hispanic flow our pre-invasion flow"),
 ("2:13:46 definite code of his order the sefirot MIT SWAT the book of proofread he wrote the cold oh this David wrote Skip the code whoa we got a dig on this Adnan navigation 2:13:55",
  "2:13:46 definite code of his order the sefirot MIT SWAT the book of proofread he wrote the cold oh this David wrote\n2:13:55 the code whoa we got a dig on this Adnan"),
], [], segments_re=PARTIAL_SEG_RE)

# ---- #045 ----
fix_file("045_sos6GzuwbrU.txt", 1025, 1026, [
 ("12:18 [Music] Skip you can dig on that Cusco sucks a human drop love to care mail has been kicking navigation 12:20",
  "12:18 [Music]\n12:20 you can dig on that Cusco sucks a human drop love to care mail has been kicking"),
 ("25:45 translations so you got to keep keep the water flowing so there's not the New Living Translation you get the legs pull it up pullnavigation Skip it up mounted on a mighty and",
  "25:45 translations so you got to keep keep the water flowing so there's not the New Living Translation you get the legs pull it up pull it up mounted on a mighty and"),
], [], segments_re=PARTIAL_SEG_RE)

# ---- #046 (TRANSCRIBED; segments line format differs) ----
fix_file("046_zM8T48ETxac.txt", 1035, 1036, [
 ("11:50 you're just picking up all the story with him you know I mean the three other you know pure pure youths you know that Skip are being taken them with this king or king of Babylon and I mean who wanted wisest most unblemished youth you know navigation 11:59",
  "11:50 you're just picking up all the story with him you know I mean the three other you know pure pure youths you know that\n11:59 are being taken them with this king or king of Babylon and I mean who wanted wisest most unblemished youth you know"),
 ("35:43 this one seems to at least have been the result of a great deal of work and it does acknowledge gaps in uncertainties so it's Skip not navigation perfect it's not perfect not",
  "35:43 this one seems to at least have been the result of a great deal of work and it does acknowledge gaps in uncertainties so it's not perfect it's not perfect not"),
 ("58:15 know cuz we already know how to bob and weave but I'm just kind of giving it to you straight up so I could break the spell withnavigation Skip you so you got Solomon here he's a",
  "58:15 know cuz we already know how to bob and weave but I'm just kind of giving it to you straight up so I could break the spell with you so you got Solomon here he's a"),
], [("segments: 1035 (1019 verified from the saved panel PDF + 16 from the live-panel tail read, 2026-11-28 00:31\u201300:54 PST; single browser run, last segment not independently corroborated)",
     "segments: 1036 (1020 verified from the saved panel PDF + 16 from the live-panel tail read, 2026-11-28 00:31\u201300:54 PST; single browser run, last segment not independently corroborated)")],
 status="TRANSCRIBED",
 extra_note=("- CHAPTERS: 27, titles match the browser report 27/27; times are first-segment-derived.",
              "- Skip-navigation repair 2026-11-29: 3 panel lines cleaned — 1 merged segment split (11:50/11:59, bare-timestamp precedent, judgment call) + 2 token-only strips (35:43 'so it\\'s not perfect', 58:15 'break the spell with you'). PDF-region count 1019 -> 1020; tail 16 unchanged; total 1035 -> 1036. The banking run had not run the repair on this file."))

# ---- #047 ----
fix_file("047_2hEnSsOILrg.txt", 987, 988, [
 ("42:48 precepts coincidence we just talking about the Cara the Cara Kat the Cara Kat Chapter Skip 16: Cartography and history navigation",
  "42:48 precepts coincidence we just talking about the Cara the Cara Kat the Cara Kat"),
 ("42:58 oh come on",
  "## Chapter 16: Cartography and history (42:58)\n42:58 oh come on"),
 ("51:44 1168 all right 1168 is damn near 1170 here you got 770 a non B Skip David or navigation 51:52",
  "51:44 1168 all right 1168 is damn near 1170 here you got 770 a non B\n51:52 David or"),
], [(f"live browser, {WIN_OLD}", f"live browser, {WIN_NEW}"),
    ("fetched_date: 2026-11-27", "fetched_date: 2026-11-29"),
    ("- The browser task's summary quoted a higher segment count and a later last segment than this PDF shows; those figures are NOT used here. The panel print renders only the first ~770 segments, so the tail is captured separately. Counts above are from the PDF itself.",
     "- The browser task quoted no total segment count (the panel displays none); its last segment (2:22:31) is later than this PDF's last segment (2:20:19) because the tail was read separately. The panel print renders only part of the transcript (987 segments, to 2:20:19), so the tail is captured separately. Counts above are from the PDF itself.")],
 segments_re=PARTIAL_SEG_RE)

# ---- #048 ----
fix_file("048_lp3mkby5RL4.txt", 930, 933, [
 ("28:15 Daniel destroyed that I'm David destroyed the item Skip hmm so now we're really linking this Ganga Singh his George yeah that's navigation 28:22",
  "28:15 Daniel destroyed that I'm David destroyed the item\n28:22 hmm so now we're really linking this Ganga Singh his George yeah that's"),
 ("50:32 in the hands of the Christians oh well let's see we got we could be talking Ganga's I don't know as I have told you Skip but there are also plenty of idolaters and worshippers of my army navigation 50:41",
  "50:32 in the hands of the Christians oh well let's see we got we could be talking Ganga's I don't know as I have told you\n50:41 but there are also plenty of idolaters and worshippers of my army"),
 ("1:53:03 when you see how they're connecting again you got the scared to your situation Skip cecilia syria switzerland denmark clans navigation 1:53:08",
  "1:53:03 when you see how they're connecting again you got the scared to your situation\n1:53:08 cecilia syria switzerland denmark clans"),
], [(f"live browser, {WIN_OLD}", f"live browser, {WIN_NEW}"),
    ("fetched_date: 2026-11-27", "fetched_date: 2026-11-29"),
    ("- The browser task's summary quoted a higher segment count and a later last segment than this PDF shows; those figures are NOT used here. The panel print renders only the first ~770 segments, so the tail is captured separately. Counts above are from the PDF itself.",
     "- The browser task quoted no total segment count (the panel displays none); its last segment (2:15:23) is later than this PDF's last segment (2:12:36) because the tail was read separately. The panel print renders only part of the transcript (930 segments, to 2:12:36), so the tail is captured separately. Counts above are from the PDF itself.")],
 segments_re=PARTIAL_SEG_RE)

print("REPAIR OK")
