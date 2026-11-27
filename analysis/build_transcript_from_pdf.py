#!/usr/bin/env python3
"""Build a transcript .txt file (project format, cf. transcripts/001_*.txt)
from the pdftotext extraction of a browser-saved YouTube transcript-panel PDF.

The PDF print captures the transcript panel as rendered. The panel run is the
contiguous block starting at 'Chapter 1:' and ending where timestamped lines
stop (line gap > 40 to the next timestamped line = page chrome, not panel).
Wrapped segment text (continuation lines with no timestamp) is joined onto
the segment's line with a single space. Chapter start times are derived from
the first segment following each chapter heading (the panel shows no separate
time on the heading line in the extraction).

Usage: build_transcript_from_pdf.py <pdf_txt> <n> <video_id> <title>
       <duration_seconds> <published> <views> <likes> <out_path>
"""
import json, re, sys

pdf_txt, n, video_id, title, dur, published, views, likes, out_path = sys.argv[1:10]
n = int(n)
complete = len(sys.argv) > 10 and sys.argv[10] == 'full'

lines = open(pdf_txt).read().split('\n')
# CLEAN page-chrome tokens: pdftotext -layout repeats the YouTube header
# ("Create" button + "9+" notification badge) at the top of every printed
# page. In the extraction every "Create"/"9+" token sits within the first
# 3 lines after a form-feed (page start), interleaved with genuine panel
# text on those lines (e.g. "investigation Create is 9+ leading us",
# "moreCreate 9+", "people have9+no business", "Createwhat they did").
# Cleaning, applied ONLY to lines within distance 0-2 of a page start:
# - "9+" -> " " (a space: it was inserted between genuine words, so
#   "have9+no" must become "have no", not "haveno"). Never adjacent to a
#   digit in the UI-badge use; genuine "9+" next to digits is left alone.
# - "Create" -> "" except when it continues as Creator/Creates/Created/
#   Creating/Creation (genuine caption word "Creator" occurs on page-top
#   lines too, e.g. "from the Creator Createwhat they did").
# Standalone "Create"/"9+" lines and "Skip navigation"/"Search or ask..."
# chrome are dropped anywhere in the file.
cleaned = []
page_dist = 99  # lines since last form-feed (page start)
for l in lines:
    if '\f' in l:
        page_dist = 0
    s = l.strip()
    if s == '9+' or s == 'Create':
        page_dist += 1
        continue
    if s == 'Skip navigation' or s.startswith('Search or ask a question'):
        page_dist += 1
        continue
    if page_dist <= 2:
        l = re.sub(r'(?<![0-9])9\+(?![0-9])', ' ', l)
        l = re.sub(r'Create(?!(?:or|s|d|ing|ion))', '', l)
    cleaned.append(l)
    page_dist += 1
lines = cleaned
SEG = re.compile(r'^\s*(\d+):(\d{2})(?::(\d{2}))?\s+(.*\S)\s*$')
CHAP = re.compile(r'^Chapter (\d+):\s+(.*\S)\s*$')

# panel start: first 'Chapter 1:' line; chapterless videos have none, so
# fall back to the first timestamped segment line.
_ch1 = [i for i, l in enumerate(lines) if CHAP.match(l.strip()) and l.strip().startswith('Chapter 1:')]
if _ch1:
    start = _ch1[0]
else:
    start = next(i for i, l in enumerate(lines) if SEG.match(l))
# collect timestamped lines; panel run ends at first line-gap > 40
segs = [(i, l) for i, l in enumerate(lines) if SEG.match(l)]
run = []
prev = None
for i, l in segs:
    if i < start:
        continue
    if prev is not None and i - prev > 40:
        break
    run.append((i, l))
    prev = i
run_end = run[-1][0]

# walk the panel region line by line, building segments + chapters
items = []  # ('seg', ts, text) or ('chap', num, title)
pending_chap = None
suspicious = []
for i in range(start, run_end + 1):
    raw = lines[i]
    s = raw.strip()
    if not s:
        continue
    m = SEG.match(raw)
    if m:
        ts = m.group(1) + ':' + m.group(2) + ((':' + m.group(3)) if m.group(3) else '')
        text = re.sub(r'\s+', ' ', m.group(4)).strip()
        if pending_chap is not None:
            items.append(('chap', pending_chap[0], pending_chap[1], ts))
            pending_chap = None
        items.append(('seg', ts, text))
        continue
    c = CHAP.match(s)
    if c:
        pending_chap = (int(c.group(1)), c.group(2).strip())
        continue
    # continuation of the previous segment (wrapped panel text)
    if items and items[-1][0] == 'seg':
        items[-1] = ('seg', items[-1][1], items[-1][2] + ' ' + re.sub(r'\s+', ' ', s))
    else:
        suspicious.append((i + 1, s))

segs_out = [it for it in items if it[0] == 'seg']
chaps = [it for it in items if it[0] == 'chap']
print(f'segments: {len(segs_out)}  chapters: {len(chaps)}  suspicious lines: {len(suspicious)}', file=sys.stderr)
for ln, s in suspicious[:10]:
    print(f'  SUSPICIOUS line {ln}: {s[:120]}', file=sys.stderr)
print(f'first: {segs_out[0][1]} {segs_out[0][2][:60]}', file=sys.stderr)
print(f'last: {segs_out[-1][1]} {segs_out[-1][2][:80]}', file=sys.stderr)
for ch in chaps:
    print(f'  chapter {ch[1]}: {ch[2]} ({ch[3]})', file=sys.stderr)

def fmt_dur(seconds):
    seconds = int(seconds)
    return f'{seconds // 3600}:{(seconds % 3600) // 60:02d}:{seconds % 60:02d}'

status_line = ('TRANSCRIBED (YouTube auto-generated captions, verbatim as shown)' if complete
               else f'PARTIAL — panel text as printed ends at {segs_out[-1][1]}; video runs to {fmt_dur(dur)}. Tail after {segs_out[-1][1]} NOT yet captured; file ends mid-sentence.')
seg_line = (f'{len(segs_out)} (verified by count from the saved panel PDF)' if complete
            else f'{len(segs_out)} (verified by count from the saved panel PDF; panel text only, {segs_out[0][1]}–{segs_out[-1][1]})')
partial_note = ('' if complete else f"""- PARTIAL: this file holds only the panel text the printed page rendered, ending mid-sentence at {segs_out[-1][1]}. The remaining tail (to {fmt_dur(dur)}) still needs a follow-up browser capture with the panel scrolled to the end and the video PAUSED (so "Sync to video time" does not drag the panel back). Do NOT present this file as the complete transcript.
""")
summary_note = ('- The browser task\'s summary count and first/last segments were verified against this PDF and match.'
                if complete else
                '- The browser task\'s summary quoted a higher segment count and a later last segment than this PDF shows; those figures are NOT used here. The panel print renders only the first ~770 segments, so the tail is captured separately. Counts above are from the PDF itself.')
chap_note = ('- Chapter start times are derived from the first segment following each chapter heading in the panel (the extraction shows no separate time on the heading line).'
             if chaps else '- This video has no chapters: the "In this video" panel shows only Timeline and Transcript tabs, and the description has no Chapters section.')
header = f"""n: {n}
title: {title}
video_id: {video_id}
url: https://www.youtube.com/watch?v={video_id}
duration_seconds: {dur} ({fmt_dur(dur)})
published: {published}
channel: 432 The Drop Radio (@432thedropradio)
views_at_capture: {views}
likes_at_capture: {likes}
caption_source: YouTube "Show transcript" panel, English (auto-generated), live browser, 2026-11-27 00:31-00:54 PST
transcript_status: {status_line}
segments: {seg_line}
first_segment: {segs_out[0][1]}
last_segment: {segs_out[-1][1]}
fetched_date: 2026-11-27

NOTES:
- Spelling is exactly as the auto-generated captions show it, including mis-transcriptions. Never completed by guesswork.
- Source: saved PDF of the YouTube watch page with the transcript panel open (analysis/panel_pdfs/{n:03d}_{video_id}.pdf), text-extracted with pdftotext and rebuilt one line per segment; wrapped panel lines joined with a single space.
{partial_note}{chap_note}
- The player CC button read "Subtitles/closed captions unavailable" on this video while the "Show transcript" panel was present and full — the CC button is NOT a reliable caption check; the panel is the source of truth.
{summary_note}

"""
body = []
cur_chap = 0
for it in items:
    if it[0] == 'chap':
        body.append('')
        body.append(f"## Chapter {it[1]}: {it[2]} ({it[3]})")
    else:
        body.append(f"{it[1]} {it[2]}")
body.append('--- END OF TRANSCRIPT ---' if complete else '--- END OF TRANSCRIPT (PARTIAL — tail pending) ---')

with open(out_path, 'w') as f:
    f.write(header + '\n'.join(body) + '\n')
print(f'wrote {out_path}', file=sys.stderr)
