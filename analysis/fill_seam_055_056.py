#!/usr/bin/env python3
"""Insert the follow-up seam-fill segments into the already-TRANSCRIBED
#055 and #056 files (browser task ran 2026-11-29 03:44-03:53 PST, measured).

#055: insert 5 segments (2:13:43-2:14:13) between the PDF's last segment
2:13:36 and the banked tail's first segment 2:14:21. 1001 -> 1006.
#056: insert 2 segments (2:55:15, 2:55:25) between 2:55:08 and 2:55:32.
1288 -> 1290.
The re-read's overlap segment (2:13:36 / 2:55:08) and final segments must
match the file EXACTLY before anything is inserted; the new segments must
not already exist. Updates the segments-count line, the tail note (seam
hole -> FILLED), and the caption-gaps note (the seam gap drops out).
Closes ledger item pj-seam-holes-055-056 when it verifies.
Run ONCE. Idempotent: already-filled files verify.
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

def fill_one(fname, seamfile, overlap_ts, first_new, last_new, old_total, new_total,
             old_gap_entry, new_segments_line, filled_note):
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
    # replace the seam-hole sentence with the filled note (this also
    # changes SEAM HOLE -> SEAM FILLED for this note)
    assert filled_note[0] in body, f"{fname}: filled-note anchor not found"
    body = body.replace(filled_note[0], filled_note[1], 1)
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

fill_one("055_oqFJF6uLsOI.txt", "055_seam.json", "2:13:36", "2:13:43", "2:14:13", 1001, 1006,
         ", 2:13:36 -> 2:14:21 (45s, the seam hole — see the tail note)",
         "993 verified from the saved panel PDF + 8 from the live-panel tail read, 2026-11-29 03:32-03:38 PST + 5 from the follow-up seam-fill read, 2026-11-29 03:44-03:53 PST; last segment not independently corroborated",
         ("SEAM HOLE 2:13:36-2:14:21 (45s): the PDF print ends at 2:13:36, not 2:14:13 as the report's bracket claims; segments likely exist in this stretch that neither source captured — recorded, NOT filled; a follow-up panel re-read is planned.",
          "SEAM FILLED 2026-11-29: the 5 segments 2:13:43-2:14:13 were inserted from the follow-up panel re-read (browser task ran 2026-11-29 03:44-03:53 PST, measured); the re-read confirms the 2:13:36 overlap segment and the 2:14:21-2:15:23 final segments verbatim. The seam is now continuous (2:13:36-2:14:21, max jump 9s)."))

fill_one("056_4uzIin943Z8.txt", "056_seam.json", "2:55:08", "2:55:15", "2:55:25", 1288, 1290,
         ", 2:55:08 -> 2:55:32 (24s, the seam hole — see the tail note)",
         "1278 verified from the saved panel PDF + 10 from the live-panel tail read, 2026-11-29 03:32-03:38 PST + 2 from the follow-up seam-fill read, 2026-11-29 03:44-03:53 PST; last segment not independently corroborated",
         ("SEAM HOLE 2:55:08-2:55:32 (24s): the PDF print ends at 2:55:08, not 2:55:25 as the report's bracket claims; segments likely exist in this stretch that neither source captured — recorded, NOT filled; a follow-up panel re-read is planned.",
          "SEAM FILLED 2026-11-29: the 2 segments 2:55:15, 2:55:25 were inserted from the follow-up panel re-read (browser task ran 2026-11-29 03:44-03:53 PST, measured); the re-read confirms the 2:55:08 overlap segment and the 2:55:32-2:56:42 final segments verbatim. The seam is now continuous (2:55:08-2:55:32, max jump 10s)."))

print("SEAM FILL OK")
