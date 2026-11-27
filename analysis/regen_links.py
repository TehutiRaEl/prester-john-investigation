#!/usr/bin/env python3
"""Regenerate analysis/all_links.md + analysis/link_stats.json from
analysis/descriptions.jsonl (the merged description file).

Conventions (matching the 2026-11-26 merge):
- total_links counts every links[] entry, including url-null YouTube refs.
- complete = url present and not truncated; truncated = truncated flag True;
  null_url = url is None.
- unique_urls = distinct url strings as fetched (nulls excluded).
- Domains: scheme stripped, first '/'-segment, 'www.' stripped. Empty first
  segment (relative paths, file:/// paths) buckets as
  '<no-host / relative / fragment>'; a netloc containing '...' buckets as
  '<truncated host>'. url-null YouTube refs count in null_url only, not as
  domains. Order for ties = first-encounter order (Counter).
"""
import json, re
from collections import Counter
from urllib.parse import urlparse

BASE = '/home/hatch/workspace/prester-john/analysis'

def main():
    import sys
    in_path = sys.argv[1] if len(sys.argv) > 1 else f'{BASE}/descriptions.jsonl'
    out_dir = sys.argv[2] if len(sys.argv) > 2 else BASE
    rows = [json.loads(l) for l in open(in_path)]
    fetched = sum(1 for r in rows if r.get('description_text') or r.get('template_ref'))
    failed = sorted(r['n'] for r in rows if r.get('fetch_failed'))
    total = complete = truncated = null_url = 0
    url_counts = Counter()
    dom_counts = Counter()
    for r in rows:
        for lk in r.get('links') or []:
            total += 1
            u = lk.get('url')
            if u is None:
                null_url += 1
                continue
            if lk.get('truncated'):
                truncated += 1
            else:
                complete += 1
            url_counts[u] += 1
            # Domain = scheme stripped, first '/'-segment, 'www.' stripped.
            # Empty first segment (relative '/...' paths, file:/// paths) buckets
            # as '<no-host / relative / fragment>'. Bare fragments with no
            # scheme ('www.baytephraim.com/Book...', '$432TheDropRadio',
            # 'since-1776/5565946') count under their first segment as a domain.
            # url-null YouTube refs are NOT counted as domains at all.
            d = re.sub(r'^[a-zA-Z][a-zA-Z0-9+.-]*://', '', u).split('/')[0]
            if d.startswith('www.'):
                d = d[4:]
            if not d:
                dom_counts['<no-host / relative / fragment>'] += 1
            elif '...' in d:
                dom_counts['<truncated host>'] += 1
            else:
                dom_counts[d] += 1
    top20 = dom_counts.most_common(20)
    top_urls = url_counts.most_common(30)

    stats = {
        'total_rows': len(rows),
        'fetched': fetched,
        'failed': failed,
        'total_links': total,
        'complete': complete,
        'truncated': truncated,
        'null_url': null_url,
        'unique_urls': len(url_counts),
        'unique_domains': len(dom_counts),
        'top20_domains': [list(x) for x in top20],
        'top_urls': [list(x) for x in top_urls],
    }
    with open(f'{out_dir}/link_stats.json', 'w') as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)

    failed_str = ', '.join(str(n) for n in failed)
    lines = []
    lines.append('# All links — Priest King Prester John playlist (deduplicated)')
    lines.append('')
    lines.append('Channel: 432 The Drop Radio (@432thedropradio). Playlist: "Priest King Prester John" (169 videos).')
    lines.append('Source: video descriptions fetched 2026-11-26/27 via text-fetch of each video page (youtu.be short URLs; the fetcher strips `?v=` from watch URLs).')
    lines.append(f'Coverage: {fetched} of 169 videos fetched. NOT fetched ({len(failed)}): {failed_str} — re-fetch pending (overnight cron).')
    lines.append('')
    lines.append('## Totals (computed from descriptions.jsonl, 2026-11-27)')
    lines.append('')
    lines.append(f'- Total link occurrences: **{total}**')
    lines.append(f'- Complete URLs (as fetched, not ending in `...`): **{complete}**')
    lines.append(f'- Truncated URLs (ending in `...`, as fetched): **{truncated}** — NOT complete working links; do not present them as such until re-resolved in a live browser.')
    lines.append(f'- YouTube video/playlist references with no URL exposed in the fetch: **{null_url}** (title only, url null in the JSONL)')
    lines.append(f'- Unique URL strings as fetched: **{len(url_counts)}** (truncated variants of the same target count separately — the true unique-target count is lower and can only be settled once truncated URLs are re-resolved)')
    lines.append(f'- Unique domains, normalized (www. stripped; truncated hosts bucketed together): **{len(dom_counts)}**')
    lines.append('')
    lines.append('## Top 20 linked domains (by occurrence; www. stripped)')
    lines.append('')
    lines.append('| Rank | Domain | Occurrences |')
    lines.append('|---|---|---|')
    for i, (d, c) in enumerate(top20, 1):
        lines.append(f'| {i} | `{d}` | {c} |')
    lines.append('')
    lines.append('Notes on the top 20: `<no-host / relative / fragment>` covers relative paths and bare fragments pasted in descriptions (e.g. `/ membership`, `/ 511017888949917088`) plus local `file:///` paths and YouTube refs with no URL exposed; `<truncated host>` covers URLs whose hostname itself was cut off by the fetcher (e.g. `warlockasyluminternationalnew...`) — the full host is unknown, not guessed.')
    lines.append('')
    lines.append(f'## Deduplicated URLs (all {len(url_counts):,} as-fetched strings, most frequent first)')
    lines.append('')
    lines.append('Format: `count × URL` — `TRUNCATED` means the fetched text ends in `...` and the URL is incomplete.')
    lines.append('')
    trunc_set = {u for u, c in url_counts.items() if '...' in u}
    for u, c in url_counts.most_common():
        flag = ' TRUNCATED' if u in trunc_set else ''
        lines.append(f'- {c} × `{u}`{flag}')
    lines.append('')
    lines.append('## Method / caveats')
    lines.append('')
    lines.append('- Per-video records (including full differing description text and per-link truncated flags) are in `descriptions.jsonl`.')
    lines.append('- The video #1 template description is in `template_description_video001.md`. Only n=1 matches it exactly; n=125 and n=126 reuse its tail. All other fetched videos have per-video descriptions.')
    lines.append('- PayPal donate URLs arrived with the token redacted by the fetcher (`?token=<redacted>`) — recorded as fetched, not usable as complete links.')
    lines.append('- No URL in this file was completed, guessed, or invented. Anything marked TRUNCATED needs a live-browser re-fetch to resolve.')
    with open(f'{out_dir}/all_links.md', 'w') as f:
        f.write('\n'.join(lines) + '\n')
    print(json.dumps(stats, indent=2)[:1200])
    print('wrote all_links.md + link_stats.json')

if __name__ == '__main__':
    main()
