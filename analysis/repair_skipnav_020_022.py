#!/usr/bin/env python3
"""Scoped Skip-navigation repair for transcripts #020, #021, #022 only.

Same contamination as #006-#019: pdftotext -layout interleaves YouTube's
floating 'Skip navigation' link into panel lines. Each repair is keyed on
the exact built line and asserted. Runs AFTER append_tail_020_022.py, so
the header totals here are post-append; the script bumps both the total
and the PDF-region count in the segments line so the header stays
arithmetically exact.

Split direction per line follows the #012 precedent (text after 'Skip'
goes to the following bare timestamp) + the speech-rate test. Whole-
hypothesis rates (all segment words under A, vs the gap to B):
- #020 10:10: ~450 wpm if whole -> SPLIT. 1:19:32: ~285 -> SPLIT.
  1:35:27: ~270 -> SPLIT.
- #021 38:40: ~390 wpm -> SPLIT. 53:35: ~377 -> SPLIT. 1:41:17: ~840
  -> SPLIT, and CORROBORATED by the live tail read (tail 1:41:19 text
  matches the split exactly). 1:01:48: ~203 wpm, rate-NEUTRAL — split
  follows the bare-timestamp precedent only, recorded as a judgment call.
- #022 2:46: ~308 wpm -> SPLIT. 11:02: ~285 -> SPLIT. 41:20: ~330 ->
  SPLIT. 1:33:01: ~336 -> SPLIT.
- Token-only (no split): the timestamp after the tokens has its own
  text, so no segment is hidden; tokens are just stripped.
  (#020 17:57 'thatnavigation Skip' glued variant, #021 26:38
  'Thenavigation Skip' glued variant, #022 37:40 'Skip Davidnavigation'
  glued variant.)
- GENUINE word, not contamination: #020 1:04:23 'he wrote books on
  navigation and astronomy' — 'navigation' is real caption text with no
  'Skip' token anywhere near it. Left untouched; the verification below
  flags only lines containing 'Skip', and separately lists remaining
  'navigation' occurrences for the record.

New pattern variants in this batch: P5 ('TS t1 Skip t2 Bnavigation' —
B glued to 'navigation' at line end, #022 2:46) and TG2 ('TS t1 Skip
midnavigation t2' — 'Skip' before a word glued to 'navigation', #022
37:40).

No placeholders in any file: every split segment's text is present.
Usage: repair_skipnav_020_022.py (no args; edits the three files in place).
"""
import re, os

BASE = os.path.expanduser("~/workspace/prester-john/transcripts")

# (filename, ts, pattern, expected_text1, expected_text2,
#  split_ts_B or None, expected_text3 or None)
# patterns: P1 "TS t1 Skip t2 navigation B" / P2 "TS t1 Skip t2 navigation B t3"
#           P3 "TS t1 B Skip t2 navigation t3" / P4 "TS t1 B Skip t2 navigation"
#           P5 "TS t1 Skip t2 Bnavigation" (B glued to navigation at end)
#           TG "TS t1navigation Skip t2" (glued, token-only)
#           TG2 "TS t1 Skip midnavigation t2" (glued, token-only)
#           TE "TS t1 Skip t2 navigation" (token-only)
CASES = [
    ("020_-luC_r8j9LE.txt", "10:10", "P3",
     "because he is an information you know you know uh fiend so if he don't surf the wave he's going to be here just to",
     "try to get some info and then try to apply it in his way to his next book or something you know what I mean so whatever you",
     "10:18", "know it's all good keep"),
    ("020_-luC_r8j9LE.txt", "17:57", "TG",
     "Kings of Jerusalem and and that's what they were hiding so what did they hide in the money pit and why haven't they told us that",
     "the nights Templars were these",
     None, None),
    ("020_-luC_r8j9LE.txt", "1:19:32", "P1",
     "uh when uh Frederick the elector began to move on this alchemical revolution well then when Rudolph of bohemia the",
     "guy who bought the vonic manuscript when he died uh there he there was actually a",
     "1:19:40", None),
    ("020_-luC_r8j9LE.txt", "1:35:27", "P1",
     "plant and it's all smashed in there as you can",
     "see there just some of the root dried little uh pieces of it and then more of what you're seeing here I've got the",
     "1:35:35", None),
    ("021_zA_CauW__Ug.txt", "26:38", "TG",
     "rocking with your tribe. If they don't rock with your tribe, there is no salvation for the anyone outside of the creator's tribe. The",
     "creator is tribal and everyone's hiding that from you.",
     None, None),
    ("021_zA_CauW__Ug.txt", "38:40", "P1",
     "Euphrates.",
     "This is what they're calling a cynica or Mohawk Indian, right?",
     "38:42", None),
    ("021_zA_CauW__Ug.txt", "53:35", "P2",
     "deal for this bedroom right here.\" Or do you just make it happen? Either it is or it",
     "ain't. Either you got my house or you don't. Either you got my land or you don't. Who's making treaties unless it's not their",
     "53:42", "house?"),
    ("021_zA_CauW__Ug.txt", "1:01:48", "P1",
     "However, given the considerable reliance by Columbus upon",
     "Marco Polo's travel, we might also conjecture that this passage is an example of the Prester Khan hypothesis.",
     "1:01:56", None),
    ("021_zA_CauW__Ug.txt", "1:41:17", "P1",
     "Oh, here we go.",
     "We may assume this is from Otto. Good faith Otto. All right. We may assume that he had met the bishop Cabala in the",
     "1:41:19", None),
    ("022_R-i6dEJv29Q.txt", "2:46", "P5",
     "the biblo of De sevilia saying I'm coming to America to seize the holy city in Mount Zion in",
     "America so of course he knows he's coming to the third India the further India looking for this Israelite King this",
     "2:54", None),
    ("022_R-i6dEJv29Q.txt", "11:02", "P1",
     "the third India and that's what we got in part 20 go back and get that uh the presence of a powerful abian",
     "abian right remember we got that atmology it just means mixed or mixed multitude or you know",
     "11:10", None),
    ("022_R-i6dEJv29Q.txt", "37:40", "TG2",
     "those drops we'll be continuing that series but check out the parallel timelines and histories and you tell me where is King",
     "David",
     None, "hiding in the BCS or"),
    ("022_R-i6dEJv29Q.txt", "41:20", "P4",
     "the three Indians they're saying in 1122 so whether it's happening in the 1200s whether it's happening in 15 whether it's happening in both",
     "and the pressor John in the 1500s is just a descendant of the previous prestor John's all that can be play you",
     "41:28", None),
    ("022_R-i6dEJv29Q.txt", "1:33:01", "P2",
     "mazaka now you got this also in uh The Book of Jubilee Josephus I think it's in chapter 6 mentions mosak get that again",
     "when he uh goes into we might get a piece of it with the tribes of japet so they're hiding the tribe of Moses and the tribe of",
     "1:33:11", "japed and they're calling"),
]

PATTERNS = {
    "P1": re.compile(r"^(\S+) (.*) Skip (.*) navigation (\S+)$"),
    "P2": re.compile(r"^(\S+) (.*) Skip (.*) navigation (\S+) (.*)$"),
    "P3": re.compile(r"^(\S+) (.*) (\S+) Skip (.*) navigation (.*)$"),
    "P4": re.compile(r"^(\S+) (.*) (\S+) Skip (.*) navigation$"),
    "P5": re.compile(r"^(\S+) (.*) Skip (.*) (\S+)navigation$"),
    "TG": re.compile(r"^(\S+) (.*)navigation Skip (.*)$"),
    "TG2": re.compile(r"^(\S+) (.*) Skip (.*)navigation (.*)$"),
    "TE": re.compile(r"^(\S+) (.*) Skip (.*) navigation$"),
}

NOTES = {
    "020_-luC_r8j9LE.txt": "- Skip-navigation repair 2026-11-27: 4 panel line(s) cleaned — YouTube 'Skip navigation' UI tokens stripped, 3 merged segment(s) split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #020 10:10 (~450 wpm), 1:19:32 (~285 wpm) and 1:35:27 (~270 wpm) all fail a speech-rate test if kept whole. Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27. Note: 1:04:23 'books on navigation and astronomy' is genuine caption text ('navigation' as a word, no 'Skip' token) and was left untouched.",
    "021_zA_CauW__Ug.txt": "- Skip-navigation repair 2026-11-27: 5 panel line(s) cleaned — YouTube 'Skip navigation' UI tokens stripped, 4 merged segment(s) split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #021 38:40 (~390 wpm), 53:35 (~377 wpm) and 1:41:17 (~840 wpm) fail a speech-rate test if kept whole. 1:41:17 is CORROBORATED by the live tail read (tail 1:41:19 text matches the split exactly). 1:01:48 is rate-NEUTRAL (~203 wpm, plausible) — the split follows the bare-timestamp precedent only, recorded as a judgment call. Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.",
    "022_R-i6dEJv29Q.txt": "- Skip-navigation repair 2026-11-27: 5 panel line(s) cleaned — YouTube 'Skip navigation' UI tokens stripped, 4 merged segment(s) split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #022 2:46 (~308 wpm), 11:02 (~285 wpm), 41:20 (~330 wpm) and 1:33:01 (~336 wpm) all fail a speech-rate test if kept whole. Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.",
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
            if pat in ("P1", "P2", "P5"):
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
            elif pat in ("P3", "P4"):
                assert m.group(2) == exp1, f"{fn} {t}: text1 mismatch:\n  got: {m.group(2)}\n  exp: {exp1}"
                assert m.group(3) == b_ts, f"{fn} {t}: mid ts {m.group(3)} != {b_ts}"
                assert m.group(4) == exp2, f"{fn} {t}: text2 mismatch:\n  got: {m.group(4)}\n  exp: {exp2}"
                if pat == "P3":
                    assert m.group(5) == exp3, f"{fn} {t}: text3 mismatch:\n  got: {m.group(5)}\n  exp: {exp3}"
                    lines[i:i + 1] = [f"{t} {exp1}", f"{b_ts} {exp2} {exp3}"]
                else:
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
            assert a < b, f"{fn}: timestamps not strictly increasing at {segs[k][0]} -> {segs[k + 1][0]}"
        assert len({s[0] for s in segs}) == len(segs), f"{fn}: duplicate timestamps"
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
