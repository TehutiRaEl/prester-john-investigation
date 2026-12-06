#!/usr/bin/env python3
"""Overlap check for #057-#059 tails against the built PDF-region files.
#057: full tail in the report; JSON holds overlap 3 + beyond 25.
#058/#059: finals only; overlap 0 (no report text at/near the cutoff).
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
    "057": ("057_Ld6Yck9wLaw.txt", "3:06:14"),
    "058": ("058_oUJt2Dgy-Ps.txt", "3:24:04"),
    "059": ("059_ZCKaPwnDxpc.txt", "3:15:55"),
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
