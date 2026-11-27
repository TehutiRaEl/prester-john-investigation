#!/usr/bin/env python3
"""Append a browser-reported verbatim tail to a PARTIAL transcript file and
flip it to TRANSCRIBED (full). Verifies the file's current last segment
matches the expected cutoff before appending; updates header counts, status,
and notes. Tail text is reproduced EXACTLY as reported — never cleaned or
completed.

Usage: append_tail.py <transcript_file> <expected_last_ts> <total_segments>
       <tail_json_file>
tail_json_file: [{"ts": "1:45:25", "text": "..."}, ...] in panel order.
"""
import json, re, sys

path, expected_last, total, tail_path = sys.argv[1:5]
total = int(total)
earlier_claim = sys.argv[5] if len(sys.argv) > 5 else None
tail = json.load(open(tail_path))

text = open(path).read()
lines = text.split('\n')
# verify partial end marker + last segment
assert lines[-1] == '', f'{path}: unexpected trailing content'
assert lines[-2] == '--- END OF TRANSCRIPT (PARTIAL — tail pending) ---', f'{path}: not a PARTIAL file'
seg_lines = [l for l in lines if re.match(r'^([0-9]+:)?[0-9]+:[0-9]+ ', l)]
assert seg_lines, f'{path}: no segments found'
last_ts = seg_lines[-1].split(' ')[0]
assert last_ts == expected_last, f'{path}: last segment {last_ts} != expected {expected_last}'
# verify tail timestamps strictly increase and start after the cutoff
def secs(ts):
    p = [int(x) for x in ts.split(':')]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]
prev = secs(expected_last)
for t in tail:
    assert secs(t['ts']) > prev, f"{path}: tail timestamp {t['ts']} not after {prev}"
    prev = secs(t['ts'])
    assert t['text'] and not t['text'].startswith(' '), f"{path}: bad tail text {t!r}"

# drop the partial end marker, append tail + full end marker
body = lines[:-2]
for t in tail:
    body.append(f"{t['ts']} {t['text']}")
body.append('--- END OF TRANSCRIPT ---')
new_text = '\n'.join(body) + '\n'

# header updates
new_text = re.sub(
    r'transcript_status: PARTIAL — panel text as printed ends at [^;]+; video runs to [^.]+\. Tail after [^ ]+ NOT yet captured; file ends mid-sentence\.',
    'transcript_status: TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)',
    new_text, count=1)
m = re.search(r'segments: \d+ \(verified by count from the saved panel PDF; panel text only, [0-9:]+–[0-9:]+\)', new_text)
assert m, f'{path}: segments header line not found'
old_partial = int(re.search(r'segments: (\d+)', m.group(0)).group(1))
assert old_partial + len(tail) == total, f'{path}: {old_partial}+{len(tail)} != {total}'
new_text = new_text.replace(m.group(0),
    f"segments: {total} ({old_partial} verified from the saved panel PDF + {len(tail)} from the live-panel tail read, 2026-11-27 01:04-01:15 PST; last segment corroborated by two independent browser runs)")
m2 = re.search(r'last_segment: [0-9:]+', new_text)
assert m2
new_text = new_text.replace(m2.group(0), f"last_segment: {tail[-1]['ts']}", 1)
# notes: replace the PARTIAL note with the tail provenance note
partial_note = re.search(r'- PARTIAL: this file holds only the panel text.*?\n', new_text, re.DOTALL)
assert partial_note, f'{path}: PARTIAL note not found'
new_text = new_text.replace(partial_note.group(0),
    f"- TAIL: segments after {expected_last} come from the browser task's live-panel read (video paused, panel scrolled to the bottom, 2026-11-27 01:04-01:15 PST), reproduced verbatim from that task's report — the page print renders only the panel's loaded window (~770 segments), so the saved PDFs do NOT contain the tail. Last segment {tail[-1]['ts']} corroborated by two independent browser runs (same timestamp and text). Totals: {old_partial} PDF-verified + {len(tail)} tail = {total}" + (f"; an earlier browser run claimed {earlier_claim} total, a {int(earlier_claim) - total}-segment overcount, not used." if earlier_claim and int(earlier_claim) != total else "; an earlier browser run claimed the same total.") + "\n", 1)
# the summary-discrepancy note in the partial files refers to the first tail attempt; keep it (still true) but it now sits alongside the tail note.
open(path, 'w').write(new_text)
print(f'{path}: appended {len(tail)} tail segments, total {total}, last {tail[-1]["ts"]}')
