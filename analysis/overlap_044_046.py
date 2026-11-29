#!/usr/bin/env python3
"""Overlap check for #044-#046 (browser task ran 2026-11-28 00:14-00:33 PST).

Compares the browser report's live-panel tail text against the PDF-verified
segments at the same timestamps, with tolerant matching:
  exact       - identical text
  truncation  - one text is a prefix of the other (panel-print wrap) or they
                differ only by trailing words / one token
  substantive - different words (real disagreement; PDF governs)
Also tests whether a mismatched report phrase occurs in the PDF at a
DIFFERENT timestamp (shift test) for #44.

Writes a summary to analysis/overlap_044_046.txt. Run once.
"""
import re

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

def report_tail(lines, start_marker, end_marker=None):
    out = []
    on = False
    for l in lines:
        if l.startswith(start_marker):
            on = True
        if on:
            m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+—\s+(.*\S)\s*$', l)
            if m:
                out.append((m.group(1), m.group(2)))
            if end_marker and l.startswith(end_marker):
                break
    return out

def classify(rep_text, pdf_text):
    if rep_text == pdf_text:
        return 'exact'
    # truncation: shorter is a word-prefix of the longer (either direction)
    r, p = rep_text.split(), pdf_text.split()
    if len(r) < len(p) and r == p[:len(r)]:
        return 'truncation'
    if len(p) < len(r) and p == r[:len(p)]:
        return 'truncation'
    if rep_text and pdf_text.startswith(rep_text):
        return 'truncation'
    if pdf_text and rep_text.startswith(pdf_text):
        return 'truncation'
    # one-token trailing difference
    if r[:-1] == p[:-1] and len(r) == len(p):
        return 'truncation'
    return 'substantive'

rep = open(f"{BASE}/analysis/browser_report_044_046.txt").read().splitlines()
out = []

for n, part, start, end, cutoff in [
    (44, 'part044.txt', 'TAIL, VIDEO 1', 'Correction to the tail above', '2:16:53'),
    (46, 'part046.txt', 'TAIL, VIDEO 3', 'Note on video 3 tail', '2:26:11'),
]:
    tail = report_tail(rep, start, end)
    pdf, _ = segs_of(f"{BASE}/analysis/scratch/{part}")
    ov = [(ts, tx) for ts, tx in tail if parse_ts(ts) <= parse_ts(cutoff)]
    beyond = [(ts, tx) for ts, tx in tail if parse_ts(ts) > parse_ts(cutoff)]
    counts = {'exact': 0, 'truncation': 0, 'substantive': 0}
    subs = []
    for ts, tx in ov:
        c = classify(tx, pdf.get(ts, ''))
        counts[c] += 1
        if c == 'substantive':
            subs.append((ts, tx, pdf.get(ts, '')))
    out.append(f"#{n}: report tail {len(tail)} segs; overlap (ts <= PDF cutoff {cutoff}): "
               f"{len(ov)} — exact {counts['exact']}, truncation {counts['truncation']}, "
               f"substantive {counts['substantive']}; beyond cutoff: {len(beyond)} "
               f"({beyond[0][0]}->{beyond[-1][0]})" if beyond else
               f"#{n}: report tail {len(tail)} segs; overlap: {len(ov)} — exact "
               f"{counts['exact']}, truncation {counts['truncation']}, substantive {counts['substantive']}; beyond cutoff: 0")
    for ts, tx, pt in subs[:8]:
        out.append(f"  SUBST {ts} | report: {tx[:80]} | pdf: {pt[:80]}")
    # shift test: for the first few substantive report phrases, search the PDF
    if n == 44 and subs:
        pdf_text_all = ' '.join(pdf.values())
        out.append("  SHIFT TEST (#44): does the report phrase occur in the PDF at another timestamp?")
        for ts, tx, _ in subs[:5]:
            phrase = ' '.join(tx.split()[:6])
            found = [t for t, ptxt in pdf.items() if phrase in ptxt]
            out.append(f"    {ts} phrase {phrase!r}: found at {found[:4] if found else 'NOWHERE in PDF'}")

# #45: report gives only endpoints; check both against the PDF
tail45_first = ('1:40:02', 'in Egypt the pharaoh was also the king of the exiles')
tail45_last = ('2:30:47', 'all and depressed a child 45 coming in a Aloha')
pdf45, _ = segs_of(f"{BASE}/analysis/scratch/part045.txt")
out.append(f"#45: PDF 1:40:02 = {pdf45.get('1:40:02','MISSING')[:90]!r}")
out.append(f"#45: report endpoint 1:40:02 claims {tail45_first[1]!r} — "
           f"{'MATCHES PDF' if pdf45.get('1:40:02') == tail45_first[1] else 'CONTRADICTED by PDF (endpoint unreliable)'}")
out.append(f"#45: PDF ends 2:29:21; report last-segment text at 2:30:47 is beyond the PDF and "
           f"uncorroborated (its 1:40:02 endpoint is contradicted) — NOT used.")

open(f"{BASE}/analysis/overlap_044_046.txt", 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
