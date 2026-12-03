#!/usr/bin/env python3
"""Independent v4.0 review (overnight cron, 2026-12-02): re-derive headline counts
from the 102 FULL transcript files on disk using only the file format itself
(SEG regex, '## Chapter' lines, duration_seconds header). No import of
count_terms_v4.py. Also: per-file header-vs-counted segment check; term-table
arithmetic check from term_counts_v4.json; independent re-counts of the
flagged terms (Hawah, Lady Hana, Meshach, Koba, Sheba, America file count);
'Sign in' bleed count (ledger says 2283, draft says 2286)."""
import json, os, re, glob

BASE = '/home/hatch/workspace/prester-john'
TR = os.path.join(BASE, 'transcripts')
SEG = re.compile(r'^\d+:\d{2}(?::\d{2})?\s')
CH = re.compile(r'^## Chapter')
DUR = re.compile(r'^duration_seconds:\s*(\d+)')
STAT = re.compile(r'^transcript_status:\s*(\S+)')

def read(n):
    p = glob.glob(os.path.join(TR, f'{n:03d}_*.txt'))
    assert len(p) == 1, (n, p)
    return open(p[0], encoding='utf-8').read().splitlines()

S51 = [1, 4] + list(range(6, 16)) + list(range(17, 29)) + list(range(30, 57))
S75 = S51 + list(range(57, 81))
S102 = S75 + list(range(81, 108))
S27 = list(range(81, 108))

def stats(ns):
    segs = words = chaps = dur = 0
    hdr_mismatch = []
    for n in ns:
        lines = read(n)
        # header check: status must be TRANSCRIBED
        st = [l for l in lines if STAT.match(l)]
        assert st and st[0].split(':', 1)[1].strip().startswith('TRANSCRIBED'), (n, st)
        d = [int(DUR.match(l).group(1)) for l in lines if DUR.match(l)]
        assert len(d) == 1, (n, d)
        dur += d[0]
        s = sum(1 for l in lines if SEG.match(l))
        w = sum(len(l.split()) for l in lines if SEG.match(l))
        c = sum(1 for l in lines if CH.match(l))
        segs += s; words += w; chaps += c
        # header 'segments: N' check
        hm = [l for l in lines if l.startswith('segments: ')]
        if hm:
            hn = int(hm[0].split(':')[1].strip().split()[0])
            if hn != s:
                hdr_mismatch.append((n, hn, s))
    return dict(files=len(ns), segments=segs, segment_words=words,
                caption_words=words - segs, chapters=chaps,
                seconds=dur, hours=round(dur/3600, 1),
                header_mismatches=hdr_mismatch)

for name, ns in [('S51 (v2.0 set)', S51), ('S75 (v3.0 set)', S75),
                 ('S102 (v4.0 set)', S102), ('S27 new', S27)]:
    r = stats(ns)
    print(f"{name}: files={r['files']} segments={r['segments']} seg_words={r['segment_words']} "
          f"caption_words={r['caption_words']} chapters={r['chapters']} hours={r['hours']}")
    if r['header_mismatches']:
        print('  HEADER MISMATCHES:', r['header_mismatches'])

# --- term-table arithmetic from term_counts_v4.json ---
tc = json.load(open(os.path.join(BASE, 'analysis/term_counts_v4.json')))
print('\nterm_counts_v4.json top-level keys:', list(tc.keys()) if isinstance(tc, dict) else type(tc))
