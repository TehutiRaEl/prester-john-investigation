#!/usr/bin/env python3
"""Overlap-check the #72-#74 tail JSONs (anchors + closings) against the
transcripts built from the saved panel PDFs (/tmp/0NN_build.txt).

Classification per timestamp: EXACT / TRUNC (one side is a prefix of the
other; note which is fuller) / SUBST (same timestamp, different text) /
MISSING (timestamp absent from the built file). Closings are EXPECTED to be
MISSING: they sit beyond the PDF cutoff (072 ends 3:16:39, 073 ends 3:34:32,
074 ends 3:39:04) and are live reads only.
"""
import json, re

SEG = re.compile(r'^(\d+:\d{2}(?::\d{2})?) (.*\S)\s*$')

def load_segs(path):
    out = {}
    for l in open(path):
        m = SEG.match(l)
        if m:
            out[m.group(1)] = m.group(2)
    return out

def classify(t, text, built):
    if t not in built:
        return 'MISSING', ''
    b = built[t]
    if b == text:
        return 'EXACT', ''
    if b.startswith(text) or text.startswith(b):
        fuller = 'PDF' if len(b) > len(text) else 'TAIL'
        return 'TRUNC', fuller
    return 'SUBST', ''

for n, build in [(72, '/tmp/072_build.txt'), (73, '/tmp/073_build.txt'), (74, '/tmp/074_build.txt')]:
    tail = json.load(open(f'/home/hatch/workspace/prester-john/analysis/tails/0{n}_tail.json'))
    built = load_segs(build)
    print(f'== #{n} ({tail["video_id"]}): built file has {len(built)} segments ==')
    for kind in ('anchors', 'closing'):
        counts = {}
        for seg in tail[kind]:
            c, fuller = classify(seg['t'], seg['text'], built)
            counts[c] = counts.get(c, 0) + 1
            note = f' ({fuller} fuller)' if fuller else ''
            print(f"  {kind} {seg['t']}: {c}{note}")
            if c in ('SUBST', 'MISSING'):
                print(f"    tail: {seg['text'][:100]}")
                if seg['t'] in built:
                    print(f"    pdf : {built[seg['t']][:100]}")
        print(f'  {kind} totals: {counts}')
