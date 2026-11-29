#!/usr/bin/env python3
"""Insert the follow-up seam-fill segments into the already-TRANSCRIBED
#058 and #059 files (browser task ran 2026-11-29 04:07-04:16 PST, measured).

#058: insert 14 segments (3:24:12-3:25:54) between the PDF's last segment
3:24:04 and the banked tail's first segment 3:25:55. 1418 -> 1432.
The re-read's overlap segment (3:24:04) must match the file EXACTLY.
The re-read confirms the 8 final segments 3:26:03-3:26:55 verbatim (the
3:25:55 final was NOT re-read) — so the last segment IS now independently
corroborated by the second browser run.
#059: insert 16 segments (3:16:02-3:17:58) between 3:15:55 and 3:18:08.
1387 -> 1403. The re-read's overlap (3:15:55) AND boundary (3:18:08)
segments must match the file EXACTLY. The re-read confirms the 6 final
segments 3:18:16-3:18:57 verbatim (the 3:18:32 re-read is a truncation of
the banked text, which is fuller and stands) — so the last segment IS now
independently corroborated by the second browser run.
Updates the segments-count line, the tail note (seam hole -> FILLED),
the last-segment corroboration sentence, and the caption-gaps note (the
seam gap drops out). Closes ledger item pj-seam-holes-058-059 when it
verifies. Run ONCE. Idempotent: already-filled files verify.
NOTE: the confirmed finals are recorded in the seam JSONs' notes and in
the 04:07-04:16 task's report (verified against the banked tails in the
previous run); the seam JSONs' segment lists hold only the overlap + new
+ boundary segments, not the confirmed finals.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"

def parse_ts(s):
    p = [int(x) for x in s.split(':')]
    return p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1]

def fmt(s):
    h = s // 3600; m = (s % 3600) // 60; sec = s % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"

def seg_lines(text):
    out = []
    for line in text.splitlines():
        m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*\S)\s*$', line)
        if m:
            out.append((m.group(1), m.group(2)))
    return out

def caption_gaps(segs):
    ts = [parse_ts(t) for t, _ in segs]
    return [(fmt(a), fmt(b), b - a) for a, b in zip(ts, ts[1:]) if b - a > 20]

def fill_one(fname, seamfile, overlap_ts, boundary_ts, first_new, last_new, old_total, new_total,
             old_gap_entry, new_segments_line, filled_note, last_seg_old, last_seg_new):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    seam = [(s['ts'], s['text']) for s in json.load(open(f"{BASE}/analysis/tails/{seamfile}"))['seam']]
    by_ts = {t: x for t, x in seg_lines(text)}
    new = [s for s in seam if s[0] not in by_ts]
    if "SEAM FILLED" in text:
        final = seg_lines(text)
        assert len(final) == new_total, f"{fname}: already-filled count {len(final)} != {new_total}"
        assert old_gap_entry not in text, f"{fname}: seam gap still in gaps note"
        assert all(g[0] != overlap_ts for g in caption_gaps(final)), f"{fname}: seam gap still in computed gaps"
        print(f"{fname}: already filled, verified {new_total} segs OK")
        return
    assert "transcript_status: TRANSCRIBED" in text, f"{fname}: not TRANSCRIBED"
    assert len(seg_lines(text)) == old_total, f"{fname}: expected {old_total} segs before fill, got {len(seg_lines(text))}"
    # overlap segment must match exactly
    ov = [s for s in seam if s[0] == overlap_ts]
    assert len(ov) == 1 and by_ts[overlap_ts] == ov[0][1], f"{fname}: overlap {overlap_ts} mismatch: file={by_ts.get(overlap_ts)!r} seam={ov[0][1]!r}"
    # boundary segment (if given) must match exactly
    if boundary_ts:
        bd = [s for s in seam if s[0] == boundary_ts]
        assert len(bd) == 1 and by_ts[boundary_ts] == bd[0][1], f"{fname}: boundary {boundary_ts} mismatch: file={by_ts.get(boundary_ts)!r} seam={bd[0][1]!r}"
    # new segments must be strictly between the overlap and the next file segment
    assert new, f"{fname}: no new segments"
    assert new[0][0] == first_new and new[-1][0] == last_new, f"{fname}: new range {new[0][0]}->{new[-1][0]}, expected {first_new}->{last_new}"
    for ts, _ in new:
        assert parse_ts(overlap_ts) < parse_ts(ts), f"{fname}: new segment {ts} not after overlap"
    # insert in timestamp order
    lines = text.splitlines(keepends=True)
    out = []
    inserted = {ts: tx for ts, tx in new}
    done = set()
    for line in lines:
        m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s', line)
        if m and m.group(1) == overlap_ts:
            out.append(line)
            for ts, tx in new:
                out.append(f"{ts} {tx}\n")
                done.add(ts)
            continue
        out.append(line)
    assert done == {ts for ts, _ in new}, f"{fname}: not all inserted: {done}"
    body = "".join(out)
    # update segments line
    body, n = re.subn(r'(?m)^segments: \d+ \(.*$',
                      f"segments: {new_total} ({new_segments_line})", body, count=1)
    assert n == 1, f"{fname}: segments line not replaced"
    # replace the seam-hole sentence with the filled note
    assert filled_note[0] in body, f"{fname}: filled-note anchor not found"
    body = body.replace(filled_note[0], filled_note[1], 1)
    # update the last-segment corroboration sentence
    assert last_seg_old in body, f"{fname}: last-seg sentence not found"
    body = body.replace(last_seg_old, last_seg_new, 1)
    # drop the seam gap from the gaps note
    assert old_gap_entry in body, f"{fname}: gaps-note seam entry not found"
    body = body.replace(old_gap_entry, "", 1)
    open(path, "w").write(body)
    final_text = open(path).read()
    final = seg_lines(final_text)
    assert len(final) == new_total, f"{fname}: final count {len(final)} != {new_total}"
    ts = [parse_ts(t) for t, _ in final]
    assert all(b >= a for a, b in zip(ts, ts[1:])), f"{fname}: decreasing timestamps"
    assert "PARTIAL" not in final_text
    assert final_text.rstrip("\n").endswith("--- END OF TRANSCRIPT ---"), f"{fname}: footer not at end"
    assert old_gap_entry not in final_text
    print(f"{fname}: {old_total} + {len(new)} = {new_total} segs OK")

LAST_SEG_OLD = "Last segment NOT independently corroborated by a second browser run."
LAST_SEG_NEW = "Last segment IS now independently corroborated by the second browser run (the seam-fill re-read, 2026-11-29 04:07-04:16 PST)."

fill_one("058_oUJt2Dgy-Ps.txt", "058_seam.json", "3:24:04", None, "3:24:12", "3:25:54", 1418, 1432,
         ", 3:24:04 -> 3:25:55 (111s, the seam hole — see the tail note)",
         "1409 verified from the saved panel PDF + 9 from the live-panel tail read, 2026-11-29 03:44-03:53 PST + 14 from the follow-up seam-fill read, 2026-11-29 04:07-04:16 PST; the seam-fill re-read confirms the 8 finals 3:26:03-3:26:55 verbatim (the 3:25:55 final was NOT re-read)",
         ("SEAM HOLE 3:24:04-3:25:55 (111s): the report's 3:25:48 placeholder claims the text is in the PDF, but the PDF's actual last segment is 3:24:04 (verified in the raw extraction — the print ends and the comments begin). Segments likely exist in this stretch that neither source captured — recorded, NOT filled. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report.",
          "SEAM FILLED 2026-11-29: the 14 segments 3:24:12-3:25:54 were inserted from the follow-up panel re-read (browser task ran 2026-11-29 04:07-04:16 PST, measured); the re-read confirms the 3:24:04 overlap segment verbatim and confirms the 8 final segments 3:26:03-3:26:55 verbatim (the 3:25:55 final was NOT re-read). The seam is now continuous (3:24:04-3:25:55, max jump 9s)."),
         LAST_SEG_OLD, LAST_SEG_NEW)

fill_one("059_ZCKaPwnDxpc.txt", "059_seam.json", "3:15:55", "3:18:08", "3:16:02", "3:17:58", 1387, 1403,
         ", 3:15:55 -> 3:18:08 (133s, the seam hole — see the tail note)",
         "1380 verified from the saved panel PDF + 7 from the live-panel tail read, 2026-11-29 03:44-03:53 PST + 16 from the follow-up seam-fill read, 2026-11-29 04:07-04:16 PST; the seam-fill re-read confirms the 6 finals 3:18:16-3:18:57 verbatim (the 3:18:32 re-read is a truncation of the banked text, which is fuller)",
         ("SEAM HOLE 3:15:55-3:18:08 (133s): segments likely exist in this stretch that neither source captured — recorded, NOT filled. Final segments use the fuller wording visible in the panel screenshot at the bottom, per the report.",
          "SEAM FILLED 2026-11-29: the 16 segments 3:16:02-3:17:58 were inserted from the follow-up panel re-read (browser task ran 2026-11-29 04:07-04:16 PST, measured); the re-read confirms the 3:15:55 overlap segment and the 3:18:08 boundary segment verbatim, and confirms the 6 final segments 3:18:16-3:18:57 verbatim (the 3:18:32 re-read is a truncation of the banked text, which is fuller and stands). The seam is now continuous (3:15:55-3:18:08, max jump 11s)."),
         LAST_SEG_OLD, LAST_SEG_NEW)

print("SEAM FILL OK")
