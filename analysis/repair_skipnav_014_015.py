#!/usr/bin/env python3
"""Scoped Skip-navigation repair for transcripts #014 and #015 only.

Same contamination as #006-#013: pdftotext -layout interleaves YouTube's
floating 'Skip navigation' link into panel lines. Each repair is keyed on
the exact built line and asserted. Split direction decided per line from
the raw pdftotext layout + speech-rate test + (for 1:40:59) the live tail:

- Token-only (no split): the timestamp AFTER the 'navigation' token has
  its own text in the print, so no segment is hidden; the tokens are
  just stripped. (#014 11:56, #014 1:26:58)
- Split, text2 -> B: the timestamp after 'navigation' is BARE in the
  print (no text follows it), and putting text2 under A would imply an
  implausible speech rate. (#014 43:13: 49 words in 7s = ~420 wpm if
  all under A, vs 266 max clean-segment rate for this video;
  #015 1:18:36: 41 words in 9s = ~273 wpm if all under A, vs 248 max;
  #015 1:22:45: 32 words in 9s = ~213 wpm if all under A, vs a
  steadier 120/120 split. #014 1:40:59 is certain, not a judgment
  call: the live tail read gives 1:41:05 = text2 verbatim.)
- KNOWN AMBIGUITY (recorded 2026-11-27): the raw layout does NOT
  discriminate the split direction by itself. The banked #010/#012
  repairs made opposite calls on geometrically identical layouts
  (#010 1:31:32 text2->A at ~322 wpm, implausible vs that video's
  240 p99 / 300 max; #012 1:45:32 text2->B). This script follows the
  #012 precedent + the rate test. Banked #010/#011 files are NOT
  re-opened here; only timestamp attribution of real panel words is
  at issue there, never invented text.

No placeholders in either file: every split segment's text is present.
Usage: repair_skipnav_014_015.py (no args; edits the two files in place).
"""
import re, sys, os

BASE = os.path.expanduser("~/workspace/prester-john/transcripts")

# (filename, ts, expected_text1, expected_text2, split_ts_B or None)
CASES = [
    ("014_h-Rr1J4Mdd4.txt", "11:56",
     "from the Middle Ages meaning that what they're calling in the Middle Ages or Medieval Times They always label you evil when",
     "you're ruling so we're talking", None),
    ("014_h-Rr1J4Mdd4.txt", "43:13",
     "my comments right now days have gone by you know without me getting comments man so if you've if you left any comments in",
     "the last couple days or so that I didn't get or you know whatever you know what I'm saying blame it on YouTube man they",
     "43:20"),
    ("014_h-Rr1J4Mdd4.txt", "1:26:58",
     "definitive list of exal Arts but this is this one seems to at least have been the result of a great deal of work and it does acknowledge",
     "gaps and uncertainties", None),
    ("014_h-Rr1J4Mdd4.txt", "1:40:59",
     "your titles here the speculum historial of Vincent",
     "of B Be says that in the year of of Our Lord", "1:41:05"),
    ("015_39h8IeGVEkg.txt", "1:18:36",
     "river who so might go it for I was not there but it was told us of them of the",
     "country that Within These deserts were the Trees of the Sun and the Moon interesting so we have trees of the",
     "1:18:45"),
    ("015_39h8IeGVEkg.txt", "1:22:45",
     "is clpt pror John but n less for them that know not I shall say pay you the",
     "cause it was sometime an emperor there that was a worthy and full Noble",
     "1:22:54"),
]

LINE_RE = re.compile(r"^(\S+) (.*) Skip (.*) navigation(?: (\S+))?$")
# Adjacent-tokens variant (raw: 'Skip navigation <text2>' on one line):
# "TS text1 Skip navigation text2" -- tokens together, text2 after both.
LINE_RE_ADJ = re.compile(r"^(\S+) (.*) Skip navigation (.*)$")


def ts(s):
    p = s.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + int(p[2]) if len(p) == 3 else int(p[0]) * 60 + int(p[1])


def seg_lines(lines):
    out = []
    for l in lines:
        m = re.match(r"^(\d+:\d+:\d+|\d+:\d+) (.*)$", l)
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def main():
    by_file = {}
    for fn, t, t1, t2, b in CASES:
        by_file.setdefault(fn, []).append((t, t1, t2, b))
    for fn, cases in sorted(by_file.items()):
        path = os.path.join(BASE, fn)
        lines = open(path).read().split("\n")
        added = 0
        splits = 0
        for t, exp1, exp2, b_ts in cases:
            idxs = [i for i, l in enumerate(lines) if l.startswith(t + " ")]
            assert len(idxs) == 1, f"{fn} {t}: found {len(idxs)} lines"
            i = idxs[0]
            old = lines[i]
            m = LINE_RE.match(old)
            adjacent = False
            if not m:
                m = LINE_RE_ADJ.match(old)
                adjacent = True
            assert m, f"{fn} {t}: line does not match Skip/navigation pattern: {old[:100]}"
            assert m.group(1) == t, f"{fn} {t}: ts mismatch {m.group(1)}"
            assert m.group(2) == exp1, f"{fn} {t}: text1 mismatch:\n  got: {m.group(2)}\n  exp: {exp1}"
            assert m.group(3) == exp2, f"{fn} {t}: text2 mismatch:\n  got: {m.group(3)}\n  exp: {exp2}"
            if adjacent:
                assert b_ts is None, f"{fn} {t}: adjacent-tokens line unexpectedly has a split ts"
                lines[i:i + 1] = [f"{t} {exp1} {exp2}"]
                print(f"{fn} {t}: adjacent tokens stripped (no split)")
                continue
            if b_ts is None:
                assert m.group(4) is None, f"{fn} {t}: unexpected trailing ts {m.group(4)}"
                lines[i:i + 1] = [f"{t} {exp1} {exp2}"]
                print(f"{fn} {t}: tokens stripped (no split)")
            else:
                assert m.group(4) == b_ts, f"{fn} {t}: trailing ts {m.group(4)} != {b_ts}"
                lines[i:i + 1] = [f"{t} {exp1}", f"{b_ts} {exp2}"]
                added += 1
                splits += 1
                print(f"{fn} {t}: split -> {t} + {b_ts}")
        # header segment count
        for i, l in enumerate(lines):
            if l.startswith("segments:"):
                m = re.match(r"segments: (\d+)(.*)$", l)
                old_n = int(m.group(1))
                lines[i] = f"segments: {old_n + added}{m.group(2)}"
                print(f"{fn}: segments {old_n} -> {old_n + added}")
                break
        note = (f"- Skip-navigation repair 2026-11-27: {len(cases)} panel line(s) cleaned — YouTube 'Skip navigation' "
                f"UI tokens stripped, {splits} merged segment(s) split, 0 segment(s) whose text the panel print did not render "
                f"(every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the "
                f"following bare timestamp (same-layout precedent #012 1:45:32); #014 43:13 and #015 1:18:36 also fail a speech-rate "
                f"test if kept whole (~420 wpm / ~273 wpm vs ~250 max clean-segment rate); #014 1:40:59/1:41:05 corroborated by the "
                f"live tail read. Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.")
        for i, l in enumerate(lines):
            if l.strip() == "NOTES:":
                lines.insert(i + 1, note)
                break
        open(path, "w").write("\n".join(lines))
        lines = open(path).read().split("\n")
        segs = seg_lines(lines)
        assert all(ts(segs[i][0]) < ts(segs[i + 1][0]) for i in range(len(segs) - 1)), f"{fn}: timestamps not strictly increasing"
        assert len({s[0] for s in segs}) == len(segs), f"{fn}: duplicate timestamps"
        bad = [l for l in lines if ("Skip" in l or "navigation" in l)]
        print(f"{fn}: verified {len(segs)} segs, strictly increasing; remaining Skip/navigation lines: {len(bad)}")
        for b in bad:
            print("   REMAINING:", b[:120])
    print("OK — all repairs applied and verified.")


if __name__ == "__main__":
    main()
