#!/usr/bin/env python3
"""Fill n=1 description_text from analysis/template_description_video001.md.
Guard: row n=1 must have template_match True and description_text None/'None'.
Only description_text is changed; links[] untouched (regen counts links only).
"""
import json, shutil, datetime

BASE = '/home/hatch/workspace/prester-john/analysis'
p = f'{BASE}/descriptions.jsonl'
stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M')
shutil.copy(p, f'{p}.bak-{stamp}')
rows = [json.loads(l) for l in open(p)]
assert rows[0]['n'] in (1, '1'), rows[0]['n']
r = rows[0]
assert r.get('template_match') in (True, 'True'), r.get('template_match')
assert r.get('description_text') in (None, 'None'), repr(r.get('description_text'))
tmpl = open(f'{BASE}/template_description_video001.md').read()
lines = tmpl.splitlines()
# Strip the leading '#' comment header; body starts at first non-comment line.
body_lines = []
started = False
for ln in lines:
    if not started and ln.startswith('#'):
        continue
    started = True
    body_lines.append(ln)
body = '\n'.join(body_lines).strip('\n')
assert body.startswith('Please support our new Go Fund Me'), body[:60]
assert body.endswith('keywords: video, sharing, camera phone, video phone, free, upload'), body[-80:]
r['description_text'] = body
r['description_filled_from'] = 'analysis/template_description_video001.md (body, comment header stripped)'
with open(p, 'w') as f:
    for row in rows:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
print('n=1 filled; chars:', len(body), 'backup:', f'{p}.bak-{stamp}')
