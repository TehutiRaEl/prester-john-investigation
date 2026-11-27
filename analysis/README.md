# Analysis — status 2026-11-26 (all 10 description batches complete)

- `descriptions.jsonl` — merged, 169 rows (n=1–169): 148 fetched, 21 failed (re-fetch pending, see ../PROGRESS.md for the exact queue).
- `all_links.md` — deduplicated links: 4,949 occurrences, 1,217 unique URL strings as fetched, 547 normalized domains. Top domains: en.wikipedia.org (435), 432thedrop.com (386), books.google.com (221).
- `template_description_video001.md` — the channel's reused link-dump description (video #1), the diff baseline. Only n=1 matches it exactly.
- `link_stats.json` — machine-readable counts behind all_links.md.

Caveat: URLs fetched by text-fetch arrive truncated with "..." and are flagged
as truncated until re-resolved in a live browser. Nothing here was invented or
completed by guessing.
