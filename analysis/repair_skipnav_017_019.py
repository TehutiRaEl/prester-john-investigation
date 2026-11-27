#!/usr/bin/env python3
"""Scoped Skip-navigation repair for transcripts #017, #018, #019 only.

Same contamination as #006-#015: pdftotext -layout interleaves YouTube's
floating 'Skip navigation' link into panel lines. Each repair is keyed on
the exact built line and asserted. Runs AFTER append_tail_017_019.py, so
the header totals here are post-append; the script bumps both the total
and the PDF-region count in the segments line so the header stays
arithmetically exact (unlike #014/#015, where the repair ran before the
append and the append's pdf_n was already post-repair).

Split direction per line follows the #012 precedent (text after 'Skip'
goes to the following bare timestamp) + the speech-rate test. Whole-
hypothesis rates (all segment words under A, vs the gap to B):
- #017 45:54: 38 words / 6s = 380 wpm if whole -> SPLIT.
- #018 43:05: 54 / 6s = 540 wpm -> SPLIT. 1:18:07: 45 / 8s = 338 wpm
  -> SPLIT. 1:29:36: 45 / 9s = 300 wpm -> SPLIT.
- #019 28:48: 44 / 10s = 264 wpm -> SPLIT. 37:28: 39 / 7s = 334 wpm
  -> SPLIT.
- Rate-NEUTRAL splits (whole hypothesis plausible; precedent decides):
  #019 16:05 (150 wpm), 51:06 (186 wpm), 1:39:05 (200 wpm). The bare
  timestamp after 'navigation' exists precisely because a new segment
  starts there; the #014 1:40:59 case with the same geometry was
  corroborated by a live tail read. Recorded as judgment calls, not
  certainties — see PROGRESS.md 2026-11-27.
- Token-only (no split): the timestamp after the tokens has its own
  text, so no segment is hidden; tokens are just stripped.
  (#018 15:00 'whonavigation Skip', #018 54:43.)

#018 has a legitimate duplicate timestamp 4:46 ('[Music]' then
'[Applause]') — same class as #010's duplicate 1:37:13; kept as shown,
allowed in the verification below.

No placeholders in any file: every split segment's text is present.
Usage: repair_skipnav_017_019.py (no args; edits the three files in place).
"""
import re, os

BASE = os.path.expanduser("~/workspace/prester-john/transcripts")

# (filename, ts, pattern, expected_text1, expected_text2,
#  split_ts_B or None, expected_text3 or None)
# patterns: P1 "TS t1 Skip t2 navigation B" / P2 "TS t1 Skip t2 navigation B t3"
#           P3 "TS t1 B Skip t2 navigation t3" / P4 "TS t1 B Skip t2 navigation"
#           TG "TS t1navigation Skip t2" (glued, token-only)
#           TE "TS t1 Skip t2 navigation" (token-only)
CASES = [
    ("017_MEa_RFwi5s0.txt", "45:54", "P1",
     "sympathy is the enemy of Law and Justice it is the evil of our Natures that crith",
     "out for evil the laws must be maintained the decrees must be maintained the king's word must be maintained no matter",
     "46:00", None),
    ("018_u6DucqifIUo.txt", "15:00", "TG",
     "of India were worshiped and are worshiped in some areas on the whole continent. This was the work of the Hindu pioneers who",
     "visited the American",
     None, None),
    ("018_u6DucqifIUo.txt", "43:05", "P3",
     "They're looking for President John in the furthest India. They're looking for President John. Columbus is looking for President John as soon as he got here.",
     "according to lost tribes and promised land. He thought Press John, you know, or or looking for the great Khan, which might",
     "43:11", "be the Israelite king across from"),
    ("018_u6DucqifIUo.txt", "54:43", "TE",
     "formerly the boost of the ancient city of Binarees, demolished in the 17th century, was constructed in the figure of the colossal",
     "cross.",
     None, None),
    ("018_u6DucqifIUo.txt", "1:18:07", "P2",
     "solution of the legend. The narrative of Riquis, for instance, is still the starting point. And we have another",
     "document basically saying uh saying straight up, you know what I'm saying, that they finally exhausted all their efforts to",
     "1:18:15", "try to connect this with the"),
    ("018_u6DucqifIUo.txt", "1:29:36", "P4",
     "you got to go up some high waters to get there that is in that is in all the world and it is so high that it toucheth",
     "nigh to the circle of the moon there as the moon maketh their turn. For she is",
     "1:29:45", None),
    ("019_ieJ70x1P6W0.txt", "16:05", "P1",
     "here not just some scattered oh that's the tribe of God no the kingdom the whole",
     "pie this America is sandwiched by two enormous sunken",
     "16:15", None),
    ("019_ieJ70x1P6W0.txt", "28:48", "P2",
     "bigger when we get into this small print we get the three indas three indias",
     "all right the exploits of the Apostle Thomas Bartholomew and Matthew and each of the three indias this later concept",
     "28:58", "became a standard one in the Middle Ages"),
    ("019_ieJ70x1P6W0.txt", "37:28", "P1",
     "the Cur alar Rock eventually were not Christians but their purported relationship with some of the Lost tries",
     "resembles that of prester John and could have had something to do with the making of the latter's",
     "37:35", None),
    ("019_ieJ70x1P6W0.txt", "51:06", "P1",
     "Shea which is El Yen and diar kala and the land of Aram naram",
     "Mesopotamia so the authority of the head of captivity or this King David or this prester",
     "51:16", None),
    ("019_ieJ70x1P6W0.txt", "1:39:05", "P1",
     "South America in America with Columbus at the Orono river running out of South America was connected to the terrestrial",
     "Paradise all right now when we're talking about this uh",
     "1:39:14", None),
]

PATTERNS = {
    "P1": re.compile(r"^(\S+) (.*) Skip (.*) navigation (\S+)$"),
    "P2": re.compile(r"^(\S+) (.*) Skip (.*) navigation (\S+) (.*)$"),
    "P3": re.compile(r"^(\S+) (.*) (\S+) Skip (.*) navigation (.*)$"),
    "P4": re.compile(r"^(\S+) (.*) (\S+) Skip (.*) navigation$"),
    "TG": re.compile(r"^(\S+) (.*)navigation Skip (.*)$"),
    "TE": re.compile(r"^(\S+) (.*) Skip (.*) navigation$"),
}

NOTES = {
    "017_MEa_RFwi5s0.txt": "- Skip-navigation repair 2026-11-27: 1 panel line(s) cleaned — YouTube 'Skip navigation' UI tokens stripped, 1 merged segment(s) split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #017 45:54 fails a speech-rate test if kept whole (38 words in 6s = ~380 wpm vs ~250 max clean-segment rate). Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.",
    "018_u6DucqifIUo.txt": "- Skip-navigation repair 2026-11-27: 5 panel line(s) cleaned — YouTube 'Skip navigation' UI tokens stripped, 3 merged segment(s) split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #018 43:05 (54 words in 6s = ~540 wpm), 1:18:07 (~338 wpm) and 1:29:36 (~300 wpm) all fail a speech-rate test if kept whole. Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.",
    "019_ieJ70x1P6W0.txt": "- Skip-navigation repair 2026-11-27: 5 panel line(s) cleaned — YouTube 'Skip navigation' UI tokens stripped, 5 merged segment(s) split, 0 segment(s) whose text the panel print did not render (every split segment's text was present in the print). Split direction per line: text after 'Skip' goes to the following bare timestamp (same-layout precedent #012 1:45:32); #019 28:48 (~264 wpm) and 37:28 (~334 wpm) fail a speech-rate test if kept whole. #019 16:05, 51:06 and 1:39:05 are rate-NEUTRAL (whole-hypothesis 150/186/200 wpm, plausible) — the split follows the bare-timestamp precedent only, recorded as a judgment call, not a certainty. Known limit: the raw layout alone does not discriminate split direction — see PROGRESS.md 2026-11-27.",
}

KNOWN_DUPS = {("018_u6DucqifIUo.txt", "4:46")}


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
        if fn == "018_u6DucqifIUo.txt":
            for i, l in enumerate(lines):
                if l.startswith("- Skip-navigation repair"):
                    lines.insert(i + 1, "- Note: two segments share timestamp 4:46 (\"[Music]\" and \"[Applause]\") — a legitimate panel artifact, same class as #010's duplicate 1:37:13; kept as shown.")
                    break
        open(path, "w").write("\n".join(lines))
        lines = open(path).read().split("\n")
        segs = seg_lines(lines)
        for k in range(len(segs) - 1):
            a, b = ts(segs[k][0]), ts(segs[k + 1][0])
            assert a <= b, f"{fn}: timestamps decrease at {segs[k][0]} -> {segs[k + 1][0]}"
            if a == b:
                assert (fn, segs[k][0]) in KNOWN_DUPS, f"{fn}: unexpected duplicate timestamp {segs[k][0]}"
        bad = [l for l in segs if ("Skip" in l[1] or "navigation" in l[1])]
        print(f"{fn}: verified {len(segs)} segs, non-decreasing; remaining Skip/navigation segments: {len(bad)}")
        for b in bad:
            print("   REMAINING:", b[0], b[1][:120])
    print("OK — all repairs applied and verified.")


if __name__ == "__main__":
    main()
