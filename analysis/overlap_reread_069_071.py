#!/usr/bin/env python3
"""Overlap-check the clean tail re-reads #69 / #71 against the banked
transcripts, plus the re-read PDFs rebuilt from the new prints.

Checks:
1. Re-read anchor == banked file's last segment (must be EXACT).
2. Pre-anchor context segments (from the browser report) == banked file.
3. Reread-PDF build segment count vs banked count (difference must equal the
   repair splits already applied to the banked file: #69 +4, #71 +3).
4. #71 refrain region 3:16:30-3:17:55: banked file vs reread-PDF build must
   be identical (the refrain belongs BEFORE the anchor, already banked).
"""
import json, re

SEG = re.compile(r'^(\d+:\d{2}(?::\d{2})?) (.*\S)\s*$')
BASE = '/home/hatch/workspace/prester-john'

def load_segs(path):
    out = {}
    for l in open(path):
        m = SEG.match(l)
        if m:
            out[m.group(1)] = m.group(2)
    return out

CONTEXT = {
    69: [('2:53:09', "clearly but he was gathering georgian troops in georgia you know i'm saying traitors right"),
         ('2:53:19', 'supporters led by guzon of came out to greet and brought him across the border crowned him king at the royal'),
         ('2:53:27', 'place so he was crowned king outside of tamar tomorrow was'),
         ('2:53:35', 'tamar was holding that time tamar initially sent negotiators but then had her loyalist army defeat the rebels')],
    71: [('3:19:26', 'not an army on earth no power on earth is strong enough to resist him he is believed to be the executor of'),
         ('3:19:35', 'divine vengeance the hammer of asia which one'),
         ('3:19:43', 'yeah man'),
         ('3:19:57', "let's get it from here this book is also in many ways in agreement with that which we made mentioned above"),
         ('3:20:05', 'the great many letters written about the victory of king david along with his common fame amongst christians and saracens'),
         ('3:20:15', "so he's famous among the christian and the muslim right but he's the hebrew that's not down with their christian jesus"),
         ('3:20:23', "or their muslim muhammad he's king david lend support to this prophecy right")],
}

for n, vid, reread_build, splits in [
        (69, 'Nt3AYn1CXTs', '/tmp/069r.txt', 4),
        (71, 'bubO9u4H-kY', '/tmp/071r.txt', 3)]:
    tail = json.load(open(f'{BASE}/analysis/tails/0{n}_tail_reread.json'))
    banked = load_segs(f'{BASE}/transcripts/0{n}_{vid}.txt')
    rebuild = load_segs(reread_build)
    print(f'== #{n} ({vid}): banked {len(banked)} segs, reread-PDF build {len(rebuild)} segs (diff {len(banked) - len(rebuild)}, expected splits {splits}) ==')
    a = tail['anchor']
    print(f"  anchor {a['t']}: {'EXACT' if banked.get(a['t']) == a['text'] else 'MISMATCH: banked=' + repr(banked.get(a['t']))}")
    ok = 0
    for t, text in CONTEXT[n]:
        match = banked.get(t) == text
        ok += match
        print(f"  context {t}: {'EXACT' if match else 'MISMATCH: banked=' + repr(banked.get(t))}")
    print(f'  context totals: {ok}/{len(CONTEXT[n])} exact')
    print(f"  reread segments: {len(tail['segments'])} (first {tail['segments'][0]['t']}, last {tail['segments'][-1]['t']})")
    print(f"  reread first == anchor: {tail['segments'][0] == a}")
    if n == 71:
        region = [t for t in banked if t.startswith('3:16:') or t.startswith('3:17:')]
        same = all(banked.get(t) == rebuild.get(t) for t in region)
        print(f'  refrain region 3:16-3:17 ({len(region)} segs): banked vs reread-PDF {"IDENTICAL" if same else "DIFFERS"}')
        for t in ('3:16:38', '3:17:19', '3:17:26', '3:17:34'):
            print(f'    {t}: {banked.get(t)}')
