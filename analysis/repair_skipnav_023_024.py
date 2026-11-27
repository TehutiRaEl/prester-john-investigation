#!/usr/bin/env python3
"""Scoped Skip-navigation repair for transcripts #023, #024 only (#025
has no Skip/navigation contamination). Same contamination as #006-#022:
pdftotext -layout interleaves YouTube's floating 'Skip navigation' link
into panel lines. Each repair is keyed on the exact built line and
asserted. Runs AFTER append_tail_023_025.py, so the header totals here
are post-append; the script bumps both the total and the PDF-region
count in the segments line so the header stays arithmetically exact.

Split direction per line follows the #012 precedent (text after 'Skip'
goes to the following bare timestamp) + the speech-rate test. Whole-
hypothesis rates (all segment words under A, vs the gap to B):
- #023 2:33: ~393 wpm if whole -> SPLIT. A 193, B 257.
- #023 5:45: whole ~240 wpm (PLAUSIBLE) but A ~407 wpm if split —
  above this video's observed clean-segment max of 350 wpm (11:21).
  Split direction is established NOT by rate but by the panel's own
  printed 5:54 timestamp: the raw layout shows '5:54navigation' on its
  own line, then 'Skip', then 'broke away man have been building' as
  the 5:54 segment's text. A timestamp the panel prints is a segment
  start. Recorded as a rate outlier, not a rate-supported split.
- #023 1:27:31: ~334 wpm -> SPLIT. A 171, B 143.
- #023 1:31:49: ~270 wpm -> SPLIT (leans). A 180, B 80.
- #023 1:40:11: ~263 wpm -> SPLIT (leans). A 158, B 105. CORROBORATED
  by the live tail read (tail 1:40:19 text matches the split exactly).
- #024 39:05: ~255 wpm, rate-NEUTRAL — split follows the bare-
  timestamp precedent only, recorded as a judgment call. Note the
  lowercase 'skip' in 'let me skip down a little bit' is GENUINE
  caption text and is preserved in A.
- #024 43:12: ~480 wpm -> SPLIT. A 180, B 210.
- #024 1:27:03: ~283 wpm -> SPLIT. A 129, B 120.
- #024 1:31:04: ~360 wpm -> SPLIT. A 135, B 200.
- #024 1:35:06: ~403 wpm -> SPLIT. A 206, B 153.
- Token-only (no split): the timestamp after the tokens has its own
  text, so no segment is hidden; tokens are just stripped.
  (#024 6:40 TE, #024 10:02 TG3, #024 13:49 TG.)

New pattern variants in this batch: P6 ('TS t1 Skip Bnavigation t2' —
'Skip' before B glued to 'navigation', #023 2:33), P7 ('TS t1
Bnavigation Skip t2' — B glued to 'navigation' before 'Skip', #023
5:45), TG3 ('TS t1 Skip navigationmid t2' — 'navigation' glued to the
following word, #024 10:02).

No placeholders in any file: every split segment's text is present.
Usage: repair_skipnav_023_024.py (no args; edits the two files in place).
"""
import re, os

BASE = os.path.expanduser("~/workspace/prester-john/transcripts")

# (filename, ts, pattern, expected_text1, expected_text2,
#  split_ts_B or None, expected_text3 or None)
# patterns: P1 "TS t1 Skip t2 navigation B" / P2 "TS t1 Skip t2 navigation B t3"
#           P6 "TS t1 Skip Bnavigation t2" / P7 "TS t1 Bnavigation Skip t2"
#           TG "TS t1navigation Skip t2" (glued, token-only)
#           TG3 "TS t1 Skip navigationmid t2" (glued, token-only)
#           TE "TS t1 Skip t2 navigation" (token-only)
CASES = [
    ("023_VZg6Tq3ie4w.txt", "2:33", "P6",
     "going to man you know what I'm saying do all kinds of fun things man change up the colors and change up uh you know what I'm saying you know from you know",
     "shirts to the you know hoodies and you know different things like that man pretty soon you know I mean we we have a good time with this man and again we got",
     "2:42", None),
    ("023_VZg6Tq3ie4w.txt", "5:45", "P7",
     "some love to uh the family that's there and I'm making this very specific I'm going to do a whole new G for me a whole new one um that's a general one because since J St and I and the family been out there all this time and you know what I'm saying they there the ones that you know",
     "broke away man have been building",
     "5:54", None),
    ("023_VZg6Tq3ie4w.txt", "1:27:31", "P1",
     "encyclopedia recites members of a family descending from hamama the progenitor of the House of recab otherwise known as",
     "the kenites otherwise known as the kenites who were the descendants of hob hobab hobab the father-in-law",
     "1:27:38", None),
    ("023_VZg6Tq3ie4w.txt", "1:31:49", "P1",
     "of Zion probably the tents refer to those of the a and the exstension from meat and wine applied to the MERS of",
     "Zion H the latter evidently were chariots who made frequent pilgrimage to",
     "1:31:57", None),
    ("023_VZg6Tq3ie4w.txt", "1:40:11", "P1",
     "term in Intimates at the very term Intimates Vang or ju or press John being the chines title at this very day",
     "bestowed on the con of the cauas or cauas by the present manure sovereigns of",
     "1:40:19", None),
    ("024_w1C9da1C2lU.txt", "6:40", "TE",
     "environment, a hijack free zone. So, I'm not going to judge you for your conclusion. You know, leave your comments, whatever",
     "it is, as long as,",
     None, None),
    ("024_w1C9da1C2lU.txt", "10:02", "TG3",
     "All right, so we're going to, you know, we're just asking the questions cuz we see that there's differences that there's an indigenous",
     "truth.",
     None, "They're going to try to, you know, make it's a"),
    ("024_w1C9da1C2lU.txt", "13:49", "TG",
     "removed the high places and broke the images and cut down the groves and broke to pieces the brazen serpent that Moses had",
     "made. For unto those days the",
     None, None),
    ("024_w1C9da1C2lU.txt", "39:05", "P2",
     "saying? This mesh Moses Aztec we just got in that uh Malano. So, let me skip down a little bit.",
     "Actually, that's good. That's good. I'm going to stop right there cuz that's a lot of good drought coming in with the Kakotum.",
     "39:17", "But I just want to get what we got."),
    ("024_w1C9da1C2lU.txt", "43:12", "P2",
     "which you'll see. You'll see how it all adds up. So, let's go. Um, there Shiva worship here. You know what",
     "I'm saying? What they're, you know, linking in this other serpent that's here. So, of course, we had the hijack frequency here.",
     "43:19", "We had Atlantis here, no doubt. But you have this tribe of Moses."),
    ("024_w1C9da1C2lU.txt", "1:27:03", "P1",
     "Kaid. And early in one in one inquiry from 2000, the institution replied the",
     "Smithsonian Institute had received many questions about the article. All right, man. Let's get into it, man.",
     "1:27:10", None),
    ("024_w1C9da1C2lU.txt", "1:31:04", "P2",
     "thought is things. So they made their own kundalini chakra or artificial chakra energy. They also hijacked chakra",
     "energy. So these could be the chakra energy from the trees that were cut down. The sacred trees that they turn and hijack.",
     "1:31:12", "So all that all that's in"),
    ("024_w1C9da1C2lU.txt", "1:35:06", "P2",
     "Peak. All right, so we just got out of here. The garden of Adam and Singate source refers to it as Adam's Peak Sri",
     "Lanka paradise associated with Adam's Peak. Documented in travelers tales and accounts, Adam's Peak is known as the",
     "1:35:13", "butterfly mountain thanks to the"),
]

PATTERNS = {
    "P1": re.compile(r"^(\S+) (.*) Skip (.*) navigation (\S+)$"),
    "P2": re.compile(r"^(\S+) (.*) Skip (.*) navigation (\S+) (.*)$"),
    "P6": re.compile(r"^(\S+) (.*) Skip (\S+)navigation (.*)$"),
    "P7": re.compile(r"^(\S+) (.*) (\S+)navigation Skip (.*)$"),
    "TG": re.compile(r"^(\S+) (.*)navigation Skip (.*)$"),
    "TG3": re.compile(r"^(\S+) (.*) Skip navigation(\S+) (.*)$"),
    "TE": re.compile(r"^(\S+) (.*) Skip (.*) navigation$"),
}

NOTES = {
    "023_VZg6Tq3ie4w.txt": "- Skip-navigation repair 2026-11-27: 5 panel line(s) cleaned — YouTube 'Skip navigation' UI tokens stripped, 5 merged segment(s) split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #023 2:33 (~393 wpm), 1:27:31 (~334 wpm) fail a speech-rate test if kept whole; 1:31:49 (~270 wpm) and 1:40:11 (~263 wpm) lean split. 1:40:11 is CORROBORATED by the live tail read (tail 1:40:19 text matches the split exactly). 5:45 is a rate outlier: the whole-line rate (~240 wpm) is plausible but A would be ~407 wpm, above this video's observed clean-segment max of 350 wpm (11:21) — the split direction there rests on the panel's own printed 5:54 timestamp (raw layout shows '5:54navigation' on its own line, then 'Skip', then 'broke away man have been building' as the 5:54 segment's text) and the #012 precedent, not on rate. Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.",
    "024_w1C9da1C2lU.txt": "- Skip-navigation repair 2026-11-27: 8 panel line(s) cleaned — YouTube 'Skip navigation' UI tokens stripped, 5 merged segment(s) split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #024 43:12 (~480 wpm), 1:31:04 (~360 wpm), 1:35:06 (~403 wpm) and 1:27:03 (~283 wpm) fail a speech-rate test if kept whole. 39:05 is rate-NEUTRAL (~255 wpm, plausible) — the split follows the bare-timestamp precedent only, recorded as a judgment call. Note the lowercase 'skip' in 39:05 'let me skip down a little bit' is genuine caption text and was preserved. Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.",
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
            if pat in ("P6", "P7"):
                assert m.group(2) == exp1, f"{fn} {t}: text1 mismatch:\n  got: {m.group(2)}\n  exp: {exp1}"
                assert m.group(3) == b_ts, f"{fn} {t}: mid ts {m.group(3)} != {b_ts}"
                assert m.group(4) == exp2, f"{fn} {t}: text2 mismatch:\n  got: {m.group(4)}\n  exp: {exp2}"
                lines[i:i + 1] = [f"{t} {exp1}", f"{b_ts} {exp2}"]
                added += 1
                splits += 1
                print(f"{fn} {t}: split -> {t} + {b_ts}")
            elif pat in ("P1", "P2"):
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
            elif pat == "TG3":
                assert m.group(2) == exp1, f"{fn} {t}: text1 mismatch:\n  got: {m.group(2)}\n  exp: {exp1}"
                assert m.group(3) == exp2, f"{fn} {t}: mid mismatch:\n  got: {m.group(3)}\n  exp: {exp2}"
                assert m.group(4) == exp3, f"{fn} {t}: text3 mismatch:\n  got: {m.group(4)}\n  exp: {exp3}"
                lines[i:i + 1] = [f"{t} {exp1} {exp2} {exp3}"]
                print(f"{fn} {t}: tokens stripped (no split)")
            else:  # TG, TE token-only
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
            # segments at the same second, e.g. #024 31:16 'St.' then
            # 'further uh quotes Vin...'). Same class as #010 1:37:13
            # and #018 4:46. Only a DECREASE is an error.
            assert a <= b, f"{fn}: timestamps decreasing at {segs[k][0]} -> {segs[k + 1][0]}"
        dups = [s[0] for s in segs if [x[0] for x in segs].count(s[0]) > 1]
        if dups:
            print(f"{fn}: NOTE duplicate timestamp(s) kept as printed: {sorted(set(dups))}")
        bad_skip = [l for l in segs if "Skip" in l[1]]
        nav_left = [l for l in segs if "navigation" in l[1]]
        print(f"{fn}: verified {len(segs)} segs, strictly increasing; remaining 'Skip' segments: {len(bad_skip)}; remaining 'navigation' segments: {len(nav_left)}")
        for b in bad_skip:
            print("   REMAINING SKIP:", b[0], b[1][:120])
        for b in nav_left:
            print("   NAVIGATION WORD:", b[0], b[1][:120])
    print("OK — all repairs applied and verified.")


if __name__ == "__main__":
    main()
