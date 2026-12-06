#!/usr/bin/env python3
"""Overlap check for #060-#062 tails against the built PDF-region files.
#060: head 1:40:02-1:50:36 (77) + finals 3:39:09-3:39:56 (7). The PDF ends
at 3:36:32, so the head is overlap and the finals are beyond (seam hole
3:36:32-3:39:09, 157s).
#061: finals only 3:12:31-3:13:28 (9). PDF ends at 3:07:28; overlap 0
(seam hole 3:07:28-3:12:31, 303s).
#062: full tail 1:40:02-1:46:12 (48). PDF ends at 1:44:04; overlap is the
refrain up to 1:44:02, beyond is 1:44:10-1:46:12 (17). No seam hole.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"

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

TAILS = {
    "060": ("060_vthTNWjK6sA.txt", "3:36:32"),
    "061": ("061_r7PDZArmusM.txt", "3:07:28"),
    "062": ("062_PUZT8SqM-vE.txt", "1:44:04"),
}

for n, (fname, cutoff) in TAILS.items():
    text = open(f"{BASE}/transcripts/{fname}").read()
    segs = seg_lines(text)
    by_ts = {t: x for t, x in segs}
    tail = json.load(open(f"{BASE}/analysis/tails/{n}_tail.json"))['tail']
    overlap = [(s['ts'], s['text']) for s in tail if parse_ts(s['ts']) <= parse_ts(cutoff)]
    beyond = [(s['ts'], s['text']) for s in tail if parse_ts(s['ts']) > parse_ts(cutoff)]
    exact = trunc = subst = missing = 0
    for ts, tx in overlap:
        if ts not in by_ts:
            missing += 1
            print(f"  #{n} MISSING in PDF: {ts} {tx[:60]}")
            continue
        fx = by_ts[ts]
        if tx == fx:
            exact += 1
        elif fx.startswith(tx) or tx.startswith(fx):
            trunc += 1
        else:
            subst += 1
            print(f"  #{n} SUBST {ts}: tail={tx[:70]!r} file={fx[:70]!r}")
    print(f"#{n}: pdf_segs={len(segs)} cutoff={cutoff} overlap={len(overlap)} exact={exact} trunc={trunc} subst={subst} missing={missing} beyond={len(beyond)} beyond_first={beyond[0][0] if beyond else '-'} beyond_last={beyond[-1][0] if beyond else '-'}")
