#!/usr/bin/env python3
"""Overlap check for #054-#056 tails against the built PDF-region files.
Prints per-file: overlap segments found, exact / truncation / substantive,
and any tail timestamp with no matching PDF segment.
#54: full tail from the report (1:39:59-1:45:44). #55/#56: head + final
segments only (the middle is PDF-covered); the head segments are inside
the PDF region and anchor the tail read to the same panel.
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
    "054": ("054_PtmOZ14Xj3Q.txt", "1:44:05"),
    "055": ("055_oqFJF6uLsOI.txt", "2:13:36"),
    "056": ("056_4uzIin943Z8.txt", "2:55:08"),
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
            print(f"  #{n} TRUNC {ts}: tail={tx[:70]!r} file={fx[:70]!r}")
        else:
            subst += 1
            print(f"  #{n} SUBST {ts}: tail={tx[:70]!r} file={fx[:70]!r}")
    print(f"#{n}: pdf_segs={len(segs)} cutoff={cutoff} overlap={len(overlap)} exact={exact} trunc={trunc} subst={subst} missing={missing} beyond={len(beyond)} beyond_first={beyond[0][0] if beyond else '-'} beyond_last={beyond[-1][0] if beyond else '-'}")
