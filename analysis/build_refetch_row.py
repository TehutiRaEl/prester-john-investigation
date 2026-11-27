#!/usr/bin/env python3
"""Re-fetch row builder: parse a raw browser.open description dump into a
descriptions.jsonl row, following the batch conventions (n=1, n=18).
Usage: build_refetch_row.py <raw_txt> <n> <video_id> <title> <duration_sec> <diff_note>
Writes the row JSON to stdout; caller replaces the row in descriptions.jsonl."""
import json, re, sys

raw_path, n, video_id, title, duration_sec, diff_note = sys.argv[1:7]
n = int(n); duration_sec = int(duration_sec)

with open(raw_path) as f:
    text = f.read().rstrip('\n')
lines = text.split('\n')

URL_RE = re.compile(r'https?://[^\s,]+')

def clean_label(s):
    s = s.strip()
    s = re.sub(r'^[\u2022\*]+\s*', '', s)   # leading bullets
    s = s.rstrip(':').strip()
    return s

links = []
prev_label = ''
prev_was_label = False   # previous non-blank line was a label (no URL), no blank gap
for line in lines:
    urls = URL_RE.findall(line)
    if urls:
        before = line.split(urls[0])[0].strip()
        label = clean_label(before) if before else prev_label
        if before:
            prev_label = clean_label(before)
        prev_was_label = False
        for k, u in enumerate(urls):
            if u == 'https://www.paypal.com/donate/?token=<redacted>':
                links.append({'url': u, 'truncated': False,
                              'context': 'PayPal donate (token shown as <redacted> in fetch)'})
            else:
                c = f'{label} (link {k+1} of {len(urls)})' if len(urls) > 1 else label
                links.append({'url': u, 'truncated': ('...' in u), 'context': c})
    elif line.strip():
        lbl = clean_label(line)
        if prev_was_label:
            prev_label = re.sub(r'\s+', ' ', prev_label + ' ' + lbl)
        else:
            prev_label = lbl
        prev_was_label = True
    else:
        prev_was_label = False

row = {
    'n': n,
    'video_id': video_id,
    'title': title,
    'duration_seconds': duration_sec,
    'url': f'https://www.youtube.com/watch?v={video_id}',
    'fetched_date': '2026-11-27',
    'source': 'browser.open text fetch',
    'fetch_url': f'https://youtu.be/{video_id}',
    'template_match': False,
    'diff_note': diff_note,
    'description_text': text,
    'template_ref': None,
    'links': links,
}
print(json.dumps(row, ensure_ascii=False))
print(f'LINKS: {len(links)}', file=sys.stderr)
