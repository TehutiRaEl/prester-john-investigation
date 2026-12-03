#!/usr/bin/env python3
"""Overlap check for #044-#048 (browser task ran 2026-11-29 00:15-00:27 PST,
measured; #044-#046 PDFs from the 2026-11-28 00:31-00:54 PST run).

Compares the browser report's live-panel tail text (saved as
analysis/tails/NNN_tail.json) against the REPAIRED transcript files at the
same timestamps, with tolerant matching:
  exact       - identical text
  truncation  - one text is a prefix of the other (panel-print wrap) or they
                differ only by trailing words / one token
  substantive - different words (real disagreement; PDF governs)
Also tests whether a mismatched report phrase occurs in the file at a
DIFFERENT timestamp (shift test), and flags any gap between the PDF cutoff
and the first beyond-cutoff tail segment.

Writes a summary to analysis/overlap_044_048.txt. Run once.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"

def parse_ts(s):
    p = [int(x) for x in s.split(':')]
    return p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1]

def segs_of(path):
    out = {}
    order = []
    for l in open(path):
        m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*\S)\s*$', l)
        if m:
            out[m.group(1)] = m.group(2)
            order.append(m.group(1))
    return out, order

def classify(rep_text, pdf_text):
    if rep_text == pdf_text:
        return 'exact'
    r, p = rep_text.split(), pdf_text.split()
    if len(r) < len(p) and r == p[:len(r)]:
        return 'truncation'
    if len(p) < len(r) and p == r[:len(p)]:
        return 'truncation'
    if rep_text and pdf_text.startswith(rep_text):
        return 'truncation'
    if pdf_text and rep_text.startswith(pdf_text):
        return 'truncation'
    if r[:-1] == p[:-1] and len(r) == len(p):
        return 'truncation'
    return 'substantive'

out = []
for n, fname, tailfile, cutoff in [
    (44, '044_yDEcXBXeiZ0.txt', '044_tail.json', '2:16:53'),
    (45, '045_sos6GzuwbrU.txt', '045_tail.json', '2:29:21'),
    (47, '047_2hEnSsOILrg.txt', '047_tail_partial.json', '2:20:19'),
    (48, '048_lp3mkby5RL4.txt', '048_tail.json', '2:12:36'),
]:
    tail = [(s['ts'], s['text']) for s in json.load(open(f"{BASE}/analysis/tails/{tailfile}"))['tail']]
    pdf, _ = segs_of(f"{BASE}/transcripts/{fname}")
    ov = [(ts, tx) for ts, tx in tail if parse_ts(ts) <= parse_ts(cutoff)]
    beyond = [(ts, tx) for ts, tx in tail if parse_ts(ts) > parse_ts(cutoff)]
    counts = {'exact': 0, 'truncation': 0, 'substantive': 0}
    subs = []
    missing = []
    for ts, tx in ov:
        if ts not in pdf:
            missing.append(ts)
            continue
        c = classify(tx, pdf[ts])
        counts[c] += 1
        if c == 'substantive':
            subs.append((ts, tx, pdf[ts]))
    line = (f"#{n}: report tail {len(tail)} segs; overlap (ts <= PDF cutoff {cutoff}): "
            f"{len(ov)} — exact {counts['exact']}, truncation {counts['truncation']}, "
            f"substantive {counts['substantive']}; beyond cutoff: {len(beyond)} "
            f"({beyond[0][0]}->{beyond[-1][0]})" if beyond else
            f"#{n}: report tail {len(tail)} segs; overlap: {len(ov)} — exact "
            f"{counts['exact']}, truncation {counts['truncation']}, substantive {counts['substantive']}; beyond cutoff: 0")
    out.append(line)
    if missing:
        out.append(f"  MISSING in PDF file (overlap ts with no segment): {missing}")
    for ts, tx, pt in subs[:8]:
        out.append(f"  SUBST {ts} | report: {tx[:80]} | pdf: {pt[:80]}")
    if subs:
        pdf_text_all = ' '.join(pdf.values())
        out.append("  SHIFT TEST: does the report phrase occur in the file at another timestamp?")
        for ts, tx, _ in subs[:5]:
            phrase = ' '.join(tx.split()[:6])
            found = [t for t, ptxt in pdf.items() if phrase in ptxt]
            out.append(f"    {ts} phrase {phrase!r}: found at {found[:4] if found else 'NOWHERE in file'}")
    if beyond:
        gap = parse_ts(beyond[0][0]) - parse_ts(cutoff)
        out.append(f"  GAP cutoff->first beyond: {gap}s ({cutoff}->{beyond[0][0]})" +
                   (" — one segment may exist in the gap; not invented" if gap <= 12 else
                    " — WARNING: gap over 12s, tail may be incomplete"))
        # completeness of the beyond range: gaps between consecutive beyond segments
        big = [(a, b, parse_ts(b)-parse_ts(a)) for (a, _), (b, _) in zip(beyond, beyond[1:]) if parse_ts(b)-parse_ts(a) > 20]
        if big:
            out.append(f"  BIG GAPS inside beyond range (>20s): {big}")

open(f"{BASE}/analysis/overlap_044_048.txt", 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
