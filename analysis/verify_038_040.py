#!/usr/bin/env python3
"""Independent verification of banked transcripts #38-#40 against the saved
panel PDFs + tail JSONs. Run 2026-11-27 ~06:35 PST. Checks:
1. File segment count vs header, first/last vs header.
2. Timestamps non-decreasing (duplicates allowed - legitimate panel artifacts).
3. Tail-beyond: last N file segments == last N tail JSON entries (ts + text).
4. Overlap: tail entries with ts <= PDF cutoff vs file segments at same ts.
5. Naive pdftotext timestamped-line count vs builder PDF count.
Usage: python3 analysis/verify_038_040.py
"""
import json, re, subprocess, sys

SEG = re.compile(r'^(\d+:\d{2}(?::\d{2})?) (.*)$')

def ts_to_s(ts):
    p = ts.split(':')
    return int(p[0]) * 60 + int(p[1]) if len(p) == 2 else int(p[0]) * 3600 + int(p[1]) * 60 + int(p[2])

def parse_file(path):
    segs = []
    header = {}
    with open(path) as f:
        for line in f:
            line = line.rstrip('\n')
            m = SEG.match(line)
            if m:
                segs.append((m.group(1), m.group(2)))
            elif line.startswith('segments: '):
                header['segments'] = line
            elif line.startswith('first_segment: '):
                header['first'] = line.split(': ', 1)[1]
            elif line.startswith('last_segment: '):
                header['last'] = line.split(': ', 1)[1]
    return segs, header

def norm(s):
    return ' '.join(s.split())

CASES = {
    '038': dict(vid='4e7eioqefnQ', total=941, pdf_region=929, tail_n=12,
                cutoff='2:00:18', overlap_claim=(153, 157)),
    '039': dict(vid='Div94tH2yGw', total=849, pdf_region=841, tail_n=8,
                cutoff='2:01:09', overlap_claim=(124, 145)),
    '040': dict(vid='SZh2ApSc9HY', total=848, pdf_region=837, tail_n=11,
                cutoff='1:59:24', overlap_claim=(128, 134)),
}

ok = True
for n, c in CASES.items():
    path = f'transcripts/{n}_{c["vid"]}.txt'
    segs, header = parse_file(path)
    print(f'== #{n} {c["vid"]}')
    print(f'  segments by grep: {len(segs)} header total: {c["total"]} -> {"OK" if len(segs)==c["total"] else "MISMATCH"}')
    if len(segs) != c['total']: ok = False
    print(f'  first: {segs[0][0]} (header {header.get("first")}) last: {segs[-1][0]} (header {header.get("last")})')
    if segs[0][0] != header.get('first') or segs[-1][0] != header.get('last'): ok = False
    # monotonic non-decreasing
    prev = -1; dec = []
    for ts, _ in segs:
        s = ts_to_s(ts)
        if s < prev: dec.append((prev, ts))
        prev = s
    print(f'  timestamp decreases: {len(dec)} {dec[:5]}')
    if dec: ok = False
    # tail-beyond
    tail = json.load(open(f'analysis/tails/{n}_tail.json'))['tail']
    tail_n = c['tail_n']
    beyond = tail[-tail_n:]
    file_tail = segs[-tail_n:]
    mism = []
    for (fts, ftext), tj in zip(file_tail, beyond):
        if fts != tj['ts'] or norm(ftext) != norm(tj['text']):
            mism.append((fts, tj['ts'], ftext[:60], tj['text'][:60]))
    print(f'  tail-beyond last {tail_n}: {tail_n - len(mism)}/{tail_n} exact; mismatches: {mism[:3]}')
    if mism: ok = False
    # overlap: tail entries with ts <= cutoff, compared to file segment(s) at same ts
    cutoff_s = ts_to_s(c['cutoff'])
    by_ts = {}
    for ts, text in segs:
        by_ts.setdefault(ts, []).append(norm(text))
    exact = 0; total = 0; diffs = []
    for tj in tail:
        if ts_to_s(tj['ts']) > cutoff_s: break
        total += 1
        cands = by_ts.get(tj['ts'], [])
        if norm(tj['text']) in cands:
            exact += 1
        else:
            diffs.append((tj['ts'], tj['text'][:50], cands[0][:50] if cands else '<none>'))
    print(f'  overlap vs PDF-verified (from ~1:40:00 to cutoff {c["cutoff"]}): {exact}/{total} exact; header claims {c["overlap_claim"][0]}/{c["overlap_claim"][1]}')
    for d in diffs[:6]: print('    diff:', d)
    # pdftotext naive count
    txt = subprocess.run(['pdftotext', '-layout', f'analysis/panel_pdfs/{n}_{c["vid"]}.pdf', '-'],
                         capture_output=True, text=True).stdout
    naive = sum(1 for line in txt.splitlines() if SEG.match(line.strip()))
    print(f'  pdftotext -layout timestamped lines: {naive} (builder PDF count pre-repair ~{c["pdf_region"] - (1 if n=="038" else 2)}; repair splits +{1 if n=="038" else 2})')
    print(f'  footer: {segs[-1][0]} {segs[-1][1][:40]}')
    print()

print('ALL CHECKS PASS' if ok else 'FAILURES ABOVE - DO NOT BANK')
sys.exit(0 if ok else 1)
