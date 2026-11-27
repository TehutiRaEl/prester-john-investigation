#!/usr/bin/env python3
"""Fix a builder mis-parse in #028 (Dl3DLMxN3RA): the panel print broke
the 9:41 segment across a page boundary, and the continuation line
happened to start with the spoken time '7:00 o'clock Pacific'. The
builder read it as a new segment at 7:00, which is impossible (a panel
segment at 7:00 cannot follow 9:41 in a chronological list) and broke
the non-decreasing check in repair_skipnav_026_028.py.

Evidence (raw /tmp/028.txt lines 183-189): the 9:41 segment's text ends
'...make sure you're catching every Sunday', then a form feed + the
'Create 9+' UI tokens, then the continuation line '7:00 o'clock
Pacific man you know', then the 9:50 segment. The speech is 'catching
every Sunday 7:00 o'clock Pacific' — the speaker announcing the show
time. The '7:00' is the speech's own words, not a segment timestamp.

Discriminator vs real segments: a continuation line starts with the
speech's next words; a segment line starts with the panel's timestamp.
'12:37 limit yourself let's go' and '9:50 where they do talk F...' are
REAL segments — their timestamps are not words in the speech. A scan of
all three files for segments whose timestamp + first words form a spoken
time expression (o'clock / am / pm) found ONLY this 7:00 line, so #026
and #027 are clean of this error class.

Fix: merge the 7:00 line into the 9:41 segment, drop the false segment,
bump the header counts down by 1 (387 -> 386 total, PDF-region 378 ->
377), and record the fix in the file's NOTES. Asserted throughout.
"""
import re

PATH = "transcripts/028_Dl3DLMxN3RA.txt"
A = "9:41 saying it man you gotta catch that Yosef the real even though we're gonna leave uh make sure you're catching every Sunday"
B = "7:00 o'clock Pacific man you know"
MERGED = A + " " + B  # "9:41 ... Sunday 7:00 o'clock Pacific man you know" (the 7:00 is spoken text, kept)

lines = open(PATH).read().split("\n")
ia = [i for i, l in enumerate(lines) if l == A]
ib = [i for i, l in enumerate(lines) if l == B]
assert len(ia) == 1 and len(ib) == 1, f"lines not found uniquely: {ia} {ib}"
assert ib[0] == ia[0] + 1, f"lines not adjacent: {ia} {ib}"
lines[ia[0]:ib[0] + 1] = [MERGED]
text = "\n".join(lines)
m = re.search(r"segments: 387 \(378 verified from the saved panel PDF \+ 9 from the live-panel tail read", text)
assert m, "segments header not in expected form"
text = text.replace(m.group(0), "segments: 386 (377 verified from the saved panel PDF + 9 from the live-panel tail read", 1)
note = "- BUILDER MIS-PARSE FIXED 2026-11-27: the panel print broke the 9:41 segment across a page boundary and the continuation line began with the spoken time '7:00 o'clock Pacific'; the builder had read it as a separate segment at 7:00. Merged back into 9:41 ('...catching every Sunday 7:00 o\'clock Pacific man you know'). Segment total 387 -> 386 (PDF-region 378 -> 377). A scan of #026/#027/#028 for segments whose timestamp + first words form a spoken time expression found only this one, so #026 and #027 are clean of this error class.\n"
assert "BUILDER MIS-PARSE" not in text
anchor = "- Skip-navigation repair 2026-11-27:"
assert anchor in text
text = text.replace(anchor, note + anchor, 1)
open(PATH, "w").write(text)

# re-verify
lines = open(PATH).read().split("\n")
segs = [l for l in lines if re.match(r"^\d+:\d{2}(?::\d{2})? ", l)]
def ts(s):
    p = s.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + int(p[2]) if len(p) == 3 else int(p[0]) * 60 + int(p[1])
tss = [s.split(" ")[0] for s in segs]
assert len(segs) == 386, f"segs {len(segs)} != 386"
assert all(ts(tss[k]) <= ts(tss[k + 1]) for k in range(len(tss) - 1)), "still decreasing"
assert not [t for t in tss if tss.count(t) > 1], "duplicates"
assert not [s for s in segs if "Skip" in s or "navigation" in s], "Skip/navigation left"
hdr = [l for l in lines if l.startswith("segments:")][0]
print("OK:", hdr[:110])
print("merged 9:41 line:", [s for s in segs if s.startswith("9:41")][0][:140])
