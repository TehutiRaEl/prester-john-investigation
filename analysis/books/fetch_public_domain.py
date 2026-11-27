#!/usr/bin/env python3
"""Fetch public-domain full texts from archive.org into analysis/books/<slug>/.
For each identifier: read metadata, find the DjVu TXT file, download it to
full-text.txt, write PROVENANCE.md. Prints first 300 chars for verification.
Polite: 1s pause between requests. Fails loudly per item, continues with rest.
"""
import json, os, sys, time, urllib.request

BASE = os.path.expanduser('~/workspace/prester-john/analysis/books')
ITEMS = [
    ("americannations02rafigoog", "american-nations"),
    ("cu31924088174754", "book-of-jasher"),
    ("CharlesEthiopicJubilees", "book-of-jubilees"),
    ("queenofshebahero00kebr", "kebra-nagast"),
    ("booksermarcopol01cordgoog", "marco-polo-vol1"),
    ("bookofsermarcopo21903polo", "marco-polo-vol2"),
    ("book-of-enoch_202611", "book-of-enoch"),
    ("genuineworksoffl00joserich", "josephus"),
    ("bub_gb_hfs3AQAAIAAJ", "parzival"),
    ("popolvuhlelivres00bras", "popol-vuh"),
    ("EgyptianBookOfTheDeadBudgeWtransl", "book-of-the-dead"),
]

def get_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Muse-research/1.0 (public-domain text fetch)'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def main():
    for ident, slug in ITEMS:
        d = os.path.join(BASE, slug)
        os.makedirs(d, exist_ok=True)
        try:
            meta = get_json(f'https://archive.org/metadata/{ident}')
        except Exception as e:
            print(f'{slug}: METADATA FAIL {e}'); continue
        m = meta.get('metadata', {})
        files = meta.get('files', [])
        txt = [f for f in files if f.get('format') in ('DjVuTXT', 'DjVu TXT')]
        if not txt:
            print(f'{slug}: NO DjVu TXT file. formats={[f.get("format") for f in files][:12]}')
            continue
        fname = txt[0]['name']
        from urllib.parse import quote
        url = f'https://archive.org/download/{ident}/{quote(fname)}'
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Muse-research/1.0 (public-domain text fetch)'})
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
        except Exception as e:
            print(f'{slug}: DOWNLOAD FAIL {e}'); continue
        with open(os.path.join(d, 'full-text.txt'), 'wb') as fh:
            fh.write(data)
        prov = (
            f"# Provenance — {slug}\n\n"
            f"- Archive.org identifier: `{ident}`\n"
            f"- Details page: https://archive.org/details/{ident}\n"
            f"- File downloaded: `{fname}` ({len(data)} bytes)\n"
            f"- Title (archive.org metadata): {m.get('title')}\n"
            f"- Creator: {m.get('creator')}\n"
            f"- Date: {m.get('date')}\n"
            f"- License URL (archive.org metadata): {m.get('licenseurl')}\n"
            f"- Fetched: 2026-11-27 (UTC) via archive.org public read API, no key\n"
            f"- Status: PUBLIC DOMAIN per the book's publication/translation date; see BOOKS.md\n"
        )
        with open(os.path.join(d, 'PROVENANCE.md'), 'w') as fh:
            fh.write(prov)
        head = data[:300].decode('utf-8', errors='replace').replace('\n', ' | ')
        print(f'{slug}: OK {len(data)} bytes | HEAD: {head[:280]}')
        time.sleep(1)

if __name__ == '__main__':
    main()
