#!/usr/bin/env python3
"""Survey the 27 new transcripts (#81-#107) for the v4.0 compound.
Outputs analysis/survey_v4_new.txt: per-video metadata, chapter list,
first-3 + last-3 segments, and targeted verbatim quote extraction.
Also prints the per-video metadata table for the compound.
"""
import glob, os, re
SEG = re.compile(r'^(\d+:\d{2}(?::\d{2})?)\s(.*)$')
S27 = list(range(81, 108))
TOPICS = ['harrison', 'moroni', 'harmonic', 'glaciation', 'glacier', 'garland',
          'wabash', 'chickasaw', 'tippecanoe', 'delaware', 'kiva', 'taha',
          'kamehameha', 'indianapolis', 'philippine', 'shawnee', 'gomorrah',
          'morgan', 'orleans', 'danville', 'davida', 'lazar', 'pizarro',
          'ishmael', 'karakawa', 'mercurius', 'maroney', 'muskogee', 'androgyny',
          'gamora', 'amora', 'kumsay', 'slytherin', 'hibernation', 'mitochondria',
          'tacoma', 'kawada', 'tupac', 'amaru', 'algiers', 'voynich', 'qum',
          'patreon', 'tusayan', 'nehushta', 'g.birah', 'cathayan', 'saracen',
          'rusadan', 'anian', 'reubeni', 'black saracen', 'david reubeni',
          'mormon', 'book of mormon', 'golden plates', 'cumorah', 'nephi',
          'lamanite', 'jaredite', 'harrison', 'tecumseh', 'prophetstown',
          'ice age', 'flood', 'atlantis', 'lemuria', 'mu ', 'shambhala',
          'templar', 'emerald', 'fountain of youth', 'sambatyon', 'zzyzx',
          'dante', 'noble image', 'prester', 'david', 'genghis', 'khan']
files = {}
for p in sorted(glob.glob('transcripts/*.txt')):
    n = int(os.path.basename(p)[:3])
    if n not in S27:
        continue
    hdr = {}
    segs, chaps = [], []
    with open(p, encoding='utf-8', errors='replace') as fh:
        for line in fh:
            if line.startswith('## Chapter'):
                chaps.append(line.strip())
            elif SEG.match(line):
                m = SEG.match(line)
                segs.append((m.group(1), m.group(2).strip()))
            elif ':' in line and len(hdr) < 14 and not line.startswith((' ', '-')):
                k, _, v = line.partition(':')
                hdr[k.strip()] = v.strip()
    files[n] = {'path': p, 'hdr': hdr, 'segs': segs, 'chaps': chaps}

out = []
out.append("SURVEY OF THE 27 NEW TRANSCRIPTS (#81-#107) — v4.0 compound")
out.append("=" * 80)
out.append("")
out.append("## Per-video metadata")
out.append("| # | Video ID | Published | Duration | Segments | Chapters | Title |")
out.append("|---|---|---|---|---|---|---|")
for n in S27:
    f = files[n]
    h = f['hdr']
    title = h.get('title', '')
    out.append(f"| {n} | {h.get('video_id','')} | {h.get('published','')} | {h.get('duration_seconds','')} | {len(f['segs'])} | {len(f['chaps'])} | {title} |")
out.append("")
for n in S27:
    f = files[n]
    h = f['hdr']
    out.append(f"## #{n} {h.get('video_id','')} — {h.get('title','')}")
    out.append(f"Published {h.get('published','')}, duration {h.get('duration_seconds','')}, "
               f"{len(f['segs'])} segments, {len(f['chaps'])} chapters, "
               f"first {f['segs'][0][0] if f['segs'] else '?'}, last {f['segs'][-1][0] if f['segs'] else '?'}")
    out.append("")
    out.append("Chapters:")
    for c in f['chaps']:
        out.append(f"  {c}")
    out.append("")
    out.append("First 3 segments:")
    for ts, tx in f['segs'][:3]:
        out.append(f"  {ts} {tx}")
    out.append("Last 3 segments:")
    for ts, tx in f['segs'][-3:]:
        out.append(f"  {ts} {tx}")
    out.append("")
    out.append("Topic hits (verbatim, max 3 per topic):")
    low = [(ts, tx) for ts, tx in f['segs']]
    for t in TOPICS:
        rx = re.compile(re.escape(t), re.I)
        hits = [(ts, tx) for ts, tx in low if rx.search(tx)]
        if hits:
            out.append(f"  [{t}] {len(hits)} hits")
            for ts, tx in hits[:3]:
                out.append(f"    {ts} {tx}")
    out.append("")
    out.append("-" * 80)
    out.append("")
open('analysis/survey_v4_new.txt', 'w').write("\n".join(out))
print(f"wrote analysis/survey_v4_new.txt ({len(out)} lines)")
print()
print("| # | Video ID | Published | Duration | Segments | Chapters | Title (short) |")
for n in S27:
    f = files[n]
    h = f['hdr']
    print(f"| {n} | {h.get('video_id','')} | {h.get('published','')} | {h.get('duration_seconds','')} | {len(f['segs'])} | {len(f['chaps'])} | {h.get('title','')[:95]} |")
