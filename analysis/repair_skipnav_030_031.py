#!/usr/bin/env python3
"""Scoped Skip-navigation repair for transcripts #030, #031 only.
Same contamination as #006-#028: pdftotext -layout interleaves YouTube's
floating 'Skip navigation' link into panel lines. Each repair is keyed on
the exact built line and asserted. Runs AFTER append_tail_030_031.py, so
the header totals here are post-append; the script bumps both the total
and the PDF-region count in the segments line so the header stays
arithmetically exact.

Split direction per line follows the #012 precedent (text after 'Skip'
goes to the following bare timestamp) + the speech-rate test. Whole-
hypothesis rates (all segment words under A, vs the gap to B):
- #030 15:11: ~308 wpm -> SPLIT. 19:14: ~368 wpm -> SPLIT. 40:44:
  ~278 wpm -> SPLIT. 49:21: ~276 wpm -> SPLIT.
- #031 11:30: ~323 wpm -> SPLIT. 44:36: ~420 wpm -> SPLIT. 53:25:
  ~315 wpm -> SPLIT. 1:25:46: ~373 wpm -> SPLIT, and CORROBORATED by
  the live tail read (tail 1:25:55 text matches the split exactly).
  1:09:31: ~245 wpm, rate-NEUTRAL — split follows the bare-timestamp
  precedent only, recorded as a judgment call.
- Token-only (no split): the timestamp after the tokens has its own
  text, so no segment is hidden; tokens are just stripped.
  (#030 53:45 TG, #031 23:21 TG2, #031 1:01:42 TG.)
- '9+' BADGE STRIP (#031 1:16:39): the panel print interleaved the
  YouTube 'Create 9+' button badge into a wrapped caption line —
  'dragons in 9+1828 dictionary' — where the speech is 'in the 1828
  Webster dictionary' (the speaker says so at 1:16:28 and 1:16:48).
  The '9+' is UI text, not caption text; stripped, no split, no count
  change. Same class as the 'Skip navigation' interleaving; first
  '9+'-only instance (the builder stripped the badge everywhere else).

No new Skip/navigation pattern variants in this batch (P4 returns,
last seen #022 41:20).
Verification is non-decreasing, not strictly increasing: the panel
itself prints legitimate duplicate timestamps (two different segments
at the same second, e.g. #024 31:16, #010 1:37:13, #018 4:46). Only a
DECREASE is an error.

No placeholders in any file: every split segment's text is present.
Usage: repair_skipnav_030_031.py (no args; edits the two files in place).
"""
import re, os

BASE = os.path.expanduser("~/workspace/prester-john/transcripts")

# (filename, ts, pattern, expected_text1, expected_text2,
#  split_ts_B or None, expected_text3 or None)
# patterns: P1 "TS t1 Skip t2 navigation B" / P2 "TS t1 Skip t2 navigation B t3"
#           P4 "TS t1 B Skip t2 navigation"
#           TG "TS t1navigation Skip t2" (glued, token-only)
#           TG2 "TS t1 Skip midnavigation t2" (glued, token-only)
#           STRIP9 "TS t1 9+t2" (badge strip, token-only)
CASES = [
    ("030_IJNyrQEZwNM.txt", "15:11", "P1",
     "our harbor or journey on the world's great dragons of the world's great dragons Bar Harbor Maine this is the",
     "home to the Acadian national dragon preserve a large stretch of coastal land protected for the Acadian dragon to use",
     "15:19", None),
    ("030_IJNyrQEZwNM.txt", "19:14", "P4",
     "safety and we're in the breath of our mother we're in that safe breath again we're secure and our breath you haven't been securing your breath in",
     "a long time my god I'm talking to my Naga you see all this stuff is relative you",
     "19:22", None),
    ("030_IJNyrQEZwNM.txt", "40:44", "P1",
     "Leviathan or Moby Dick was which was originally mocha dick mocha dick before it was Moby Dick it was all about this",
     "great white whale or a well is also a Leviathan that is all about slang",
     "40:52", None),
    ("030_IJNyrQEZwNM.txt", "49:21", "P1",
     "[Music]",
     "the Bishop of a curry was correct in thinking that a great king at Concord person now this is over here not over",
     "49:26", None),
    ("030_IJNyrQEZwNM.txt", "53:45", "TG",
     "so man we need we need help in our Crusades against these against Islam we need help against Islam we already hearing that",
     "President John",
     None, None),
    ("031_MXct2n5mNCg.txt", "11:30", "P1",
     "lived in New York for over a century. In 19 or excuse me, 1857, PT Barnum acquired four Aadian green dragon",
     "hatchlings which he placed in his American Museum in New York. When the museum burned down in 1865, two of the",
     "11:38", None),
    ("031_MXct2n5mNCg.txt", "23:21", "TG2",
     "This is Sir Lancelot's dragon. You know what I'm saying? Quite possibly. which means that he's still alive. Ephenius is still",
     "alive",
     None, "if you know what I'm saying."),
    ("031_MXct2n5mNCg.txt", "44:36", "P1",
     "That is, it shows what should be the true chronology of historical events.",
     "It became apparent that in the traditional chronology there are three major time shifts. Listen up my naga my neg.",
     "44:41", None),
    ("031_MXct2n5mNCg.txt", "53:25", "P1",
     "emperor of the abbiscinius emperor of the indas the three indas President John a king mentioned in passing as ruling",
     "over a spiritual domain spiritual domain in the far away east and who quite fittingly is said to come from Davididic",
     "53:33", None),
    ("031_MXct2n5mNCg.txt", "1:01:42", "TG",
     "However, San Fosty Sab and his had his hands full taking care of things in his own region and was in no position to offer any real",
     "assistance. However,",
     None, None),
    ("031_MXct2n5mNCg.txt", "1:09:31", "P2",
     "in the Dutch Lancelot. Prester John is the son of Parzville in the Dutch Lancelot. Prester John is the son of Parzival.",
     "Now Phenas, there's a cartoon called Phenas and he's the dragon of Fancelot which is Lancelot. So, is this Lancelas",
     "1:09:44", "Dragon? That's an honest damn question."),
    ("031_MXct2n5mNCg.txt", "1:16:39", "STRIP9",
     "All that he said meteors, it's just a flying body. We don't really know what it is. Some fiery thing. You look at dragons in",
     "1828 dictionary, it says",
     None, None),
    ("031_MXct2n5mNCg.txt", "1:25:46", "P2",
     "illustrates many of the definitions with folk beliefs and sayings. Thus, the shooting star is linked with the belief that a young girl could determine her",
     "future husband where her future husband lived by watching the direction taken by a star at Christmas. All right, so here's",
     "1:25:55", "their hijack. So, they're making"),
]

PATTERNS = {
    "P1": re.compile(r"^(\S+) (.*) Skip (.*) navigation (\S+)$"),
    "P2": re.compile(r"^(\S+) (.*) Skip (.*) navigation (\S+) (.*)$"),
    "P4": re.compile(r"^(\S+) (.*) (\S+) Skip (.*) navigation$"),
    "TG": re.compile(r"^(\S+) (.*)navigation Skip (.*)$"),
    "TG2": re.compile(r"^(\S+) (.*) Skip (.*)navigation (.*)$"),
    "STRIP9": re.compile(r"^(\S+) (.*) 9\+(.*)$"),
}

NOTES = {
    "030_IJNyrQEZwNM.txt": "- Skip-navigation repair 2026-11-27: 5 panel lines cleaned — YouTube 'Skip navigation' UI tokens stripped, 4 merged segments split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #030 15:11 (~308 wpm), 19:14 (~368 wpm), 40:44 (~278 wpm) and 49:21 (~276 wpm) fail a speech-rate test if kept whole. Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.",
    "031_MXct2n5mNCg.txt": "- Skip-navigation repair 2026-11-27: 8 panel lines cleaned — YouTube 'Skip navigation' UI tokens stripped, 5 merged segments split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #031 11:30 (~323 wpm), 44:36 (~420 wpm), 53:25 (~315 wpm) and 1:25:46 (~373 wpm) fail a speech-rate test if kept whole. 1:25:46 is CORROBORATED by the live tail read (tail 1:25:55 text matches the split exactly). 1:09:31 is rate-NEUTRAL (~245 wpm, plausible) — the split follows the bare-timestamp precedent only, recorded as a judgment call. Also stripped the 'Create 9+' button badge from 1:16:39 ('dragons in 9+1828 dictionary' -> 'dragons in 1828 dictionary'; the speech is 'in the 1828 Webster dictionary', said at 1:16:28 and 1:16:48). Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.",
}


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
    for fn, t, pat, t1, t2, b, t3 in CASES:
        by_file.setdefault(fn, []).append((t, pat, t1, t2, b, t3))
    for fn, cases in sorted(by_file.items()):
        path = os.path.join(BASE, fn)
        lines = open(path).read().split("\n")
        added = 0
        splits = 0
        for t, pat, exp1, exp2, b_ts, exp3 in cases:
            idxs = [i for i, l in enumerate(lines) if l.startswith(t + " ")]
            assert len(idxs) == 1, f"{fn} {t}: found {len(idxs)} lines"
            i = idxs[0]
            old = lines[i]
            m = PATTERNS[pat].match(old)
            assert m, f"{fn} {t}: line does not match {pat} pattern: {old[:100]}"
            assert m.group(1) == t, f"{fn} {t}: ts mismatch {m.group(1)}"
            if pat in ("P1", "P2"):
                assert m.group(2) == exp1, f"{fn} {t}: text1 mismatch:\n  got: {m.group(2)}\n  exp: {exp1}"
                assert m.group(3) == exp2, f"{fn} {t}: text2 mismatch:\n  got: {m.group(3)}\n  exp: {exp2}"
                assert m.group(4) == b_ts, f"{fn} {t}: trailing ts {m.group(4)} != {b_ts}"
                if pat == "P2":
                    assert m.group(5) == exp3, f"{fn} {t}: text3 mismatch:\n  got: {m.group(5)}\n  exp: {exp3}"
                    lines[i:i + 1] = [f"{t} {exp1}", f"{b_ts} {exp2} {exp3}"]
                else:
                    lines[i:i + 1] = [f"{t} {exp1}", f"{b_ts} {exp2}"]
                added += 1
                splits += 1
                print(f"{fn} {t}: split -> {t} + {b_ts}")
            elif pat == "P4":
                assert m.group(2) == exp1, f"{fn} {t}: text1 mismatch:\n  got: {m.group(2)}\n  exp: {exp1}"
                assert m.group(3) == b_ts, f"{fn} {t}: mid ts {m.group(3)} != {b_ts}"
                assert m.group(4) == exp2, f"{fn} {t}: text2 mismatch:\n  got: {m.group(4)}\n  exp: {exp2}"
                lines[i:i + 1] = [f"{t} {exp1}", f"{b_ts} {exp2}"]
                added += 1
                splits += 1
                print(f"{fn} {t}: split -> {t} + {b_ts}")
            elif pat == "TG2":
                assert m.group(2) == exp1, f"{fn} {t}: text1 mismatch:\n  got: {m.group(2)}\n  exp: {exp1}"
                assert m.group(3) == exp2, f"{fn} {t}: mid mismatch:\n  got: {m.group(3)}\n  exp: {exp2}"
                assert m.group(4) == exp3, f"{fn} {t}: text3 mismatch:\n  got: {m.group(4)}\n  exp: {exp3}"
                lines[i:i + 1] = [f"{t} {exp1} {exp2} {exp3}"]
                print(f"{fn} {t}: tokens stripped (no split)")
            elif pat == "STRIP9":
                assert m.group(2) == exp1, f"{fn} {t}: text1 mismatch:\n  got: {m.group(2)}\n  exp: {exp1}"
                assert m.group(3) == exp2, f"{fn} {t}: text2 mismatch:\n  got: {m.group(3)}\n  exp: {exp2}"
                lines[i:i + 1] = [f"{t} {exp1} {exp2}"]
                print(f"{fn} {t}: '9+' badge stripped (no split)")
            else:  # TG token-only
                assert m.group(2) == exp1, f"{fn} {t}: text1 mismatch:\n  got: {m.group(2)}\n  exp: {exp1}"
                assert m.group(3) == exp2, f"{fn} {t}: text2 mismatch:\n  got: {m.group(3)}\n  exp: {exp2}"
                lines[i:i + 1] = [f"{t} {exp1} {exp2}"]
                print(f"{fn} {t}: tokens stripped (no split)")
        # header segment counts: total and PDF-region count both +added
        for i, l in enumerate(lines):
            if l.startswith("segments:"):
                m = re.match(r"segments: (\d+) \((\d+) verified from the saved panel PDF \+ (\d+) from the live-panel tail read(.*)$", l)
                assert m, f"{fn}: segments line not in expected form: {l[:100]}"
                old_n, old_pdf, old_tail = int(m.group(1)), int(m.group(2)), int(m.group(3))
                assert old_n == old_pdf + old_tail, f"{fn}: header arithmetic off: {old_n} != {old_pdf}+{old_tail}"
                lines[i] = f"segments: {old_n + added} ({old_pdf + added} verified from the saved panel PDF + {old_tail} from the live-panel tail read{m.group(4)}"
                print(f"{fn}: segments {old_n} -> {old_n + added} (PDF {old_pdf} -> {old_pdf + added})")
                break
        for i, l in enumerate(lines):
            if l.strip() == "NOTES:":
                lines.insert(i + 1, NOTES[fn])
                break
        open(path, "w").write("\n".join(lines))
        lines = open(path).read().split("\n")
        segs = seg_lines(lines)
        for k in range(len(segs) - 1):
            a, b = ts(segs[k][0]), ts(segs[k + 1][0])
            # Non-decreasing, not strictly increasing: the panel itself
            # prints legitimate duplicate timestamps (two different
            # segments at the same second). Only a DECREASE is an error.
            assert a <= b, f"{fn}: timestamps decreasing at {segs[k][0]} -> {segs[k + 1][0]}"
        dups = sorted({s[0] for s in segs if [x[0] for x in segs].count(s[0]) > 1})
        if dups:
            print(f"{fn}: NOTE duplicate timestamp(s) kept as printed: {dups}")
        bad_skip = [l for l in segs if "Skip" in l[1]]
        nav_left = [l for l in segs if "navigation" in l[1]]
        bad_9 = [l for l in segs if "9+" in l[1]]
        print(f"{fn}: verified {len(segs)} segs, non-decreasing; remaining 'Skip' segments: {len(bad_skip)}; remaining 'navigation' segments: {len(nav_left)}; remaining '9+' segments: {len(bad_9)}")
        for b in bad_skip:
            print("   REMAINING SKIP:", b[0], b[1][:120])
        for b in nav_left:
            print("   NAVIGATION WORD:", b[0], b[1][:120])
        for b in bad_9:
            print("   REMAINING 9+:", b[0], b[1][:120])
    print("OK — all repairs applied and verified.")


if __name__ == "__main__":
    main()
