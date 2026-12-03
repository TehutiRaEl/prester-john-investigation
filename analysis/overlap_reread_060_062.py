#!/usr/bin/env python3
"""Overlap check for the #060-#062 CLEAN tail re-reads (browser task ran
2026-11-29 04:31-04:42 PST, measured) against the repaired PARTIAL files.
#060: pre-anchor 3:36:00/3:36:13/3:36:21 (expected MISSING — their text
appears nowhere in the PDF; the PDF governs the overlap region) + anchor
3:36:32 (expected EXACT) + 25 beyond (3:36:41-3:40:18).
#061: anchor 3:07:28 (expected EXACT) + 27 beyond (3:07:36-3:13:28).
#062: anchor 1:44:04 (EXACT — the re-read's segment matches the PDF's
1:44:04 verbatim, raw scratch line 1770; an earlier summary had quoted the
PDF's last segment truncated) + 16 beyond (1:44:11-1:46:12).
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
    tail = json.load(open(f"{BASE}/analysis/tails/{n}_reread.json"))['tail']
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
