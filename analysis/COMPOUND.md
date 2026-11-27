# Prester John — Compound Analysis (v0.2, counts corrected 2026-11-27)

Date: 2026-11-27. Status: DRAFT — counts corrected after the overnight
extraction run; the term-count, top-domain, and format sections below are
STILL descriptions-only (147-description base) and have NOT yet been
re-run on transcripts. The transcript-based compound is still pending.
Transcripts: 35 FULL on file (#1, #4, #6–#15, #17–#28, #30–#37, #38–#40),
134 stubs. Do NOT treat any claim below as transcript-verified until a
transcript file exists for that video — the claims below are still
descriptions-only unless marked otherwise.

## Method and bias separation
Every claim is tagged one of:
- **Verified** — checked against a live source (YouTube page, archive.org, Google Books, etc.) with a link.
- **Channel claim** — what 432 The Drop Radio says in a title/description. Recorded, not adopted.
- **Inference** — a deduction from verified facts, labelled as such.
- **Unverified** — stated in the material with no check yet.

No channel belief is adopted as fact. No emotional/narrative framing is
presented as fact.

## Verified scale
- Channel: 432 The Drop Radio, @432thedropradio, UCInS9NQEpFedHXP0lyuzPgQ.
  45.6K subscribers, 2,361 videos, joined July 2014, music@432thedrop.com.
- Playlist: "Priest King Prester John", PLgUAWdp3QxDNQZIrxRcUsIg4w2bDn-rS1.
  169 videos, 471.1 hours total, avg 167.3 min, 81,706 views (screenshot).
  Description: Hosea 3:4-5.
- Series span: kingdrop 2016 pt 1 through Prester John #164 (2026-era posts).
- Descriptions with text on file: 165 of 169 (analysis/descriptions.jsonl,
  counted directly 2026-11-27 ~07:50 PST). Row n=1 holds links but null
  description text — its full text lives separately in
  analysis/template_description_video001.md — so link_stats.json counts
  166 fetched. Still failed: n=144, 145, 146 only.
- Links: 5,746 occurrences, 1,282 unique URLs, 568 domains
  (analysis/all_links.md, link_stats.json, updated 2026-11-27 07:01 PST).
  4,443 URLs arrived truncated with "..." — flagged, never guessed.

## Top linked domains (by occurrence)
en.wikipedia.org 435; 432thedrop.com 386; books.google.com 221;
geni.com 174; gofundme.com 151; biblehub.com 138; paypal.com 103;
britannica.com 99; webstersdictionary1828.com 98; google.com 87;
streaming.radio.co 78; upload.wikimedia.org 76; jstor.org 57;
etymonline.com 53; serenityhome.wordpress.com 51; archive.org 50;
jewishencyclopedia.com 48; case.edu 47.

## Caption coverage (live-browser checks, 2026-11-26–27)
Checked: 40 videos. With captions: 35. Without captions (panel-verified):
5 (#2, #3, #5, #16, #29). Not yet checked: 129.
CORRECTION (2026-11-27): the v0.1 inference is OVERTURNED — captions are
the rule, not the exception, in the videos checked so far (35 of 40).
The live-browser "Show transcript" panel is the main transcript route;
Whisper-from-audio is needed only for the 5 confirmed no-caption videos
(plus any future no-caption finds). The earlier CC-button sweep that
found "no captions" on #2–#7 was method-flawed and is retired.
Blockers: audio cannot be downloaded via yt-dlp in the sandbox (YouTube
cloud-IP block + bot check); faster-whisper 1.2.1 installed as the
Whisper fallback.

## Description-text term counts (147 descriptions; titles excluded)
Prester 92; Khan 86; America 70; Dragon 50; David 43; Patreon 32;
India 13; Qum 9; Antarctica 5; Solomon 5; Voynich 4; Moses 4;
Mongol 2; Tamar 2; Georgia 1; Ethiopia 0.
Note: "Ethiopia 0" counts description text only — "Ethiopian" appears
in many titles. Do not read term counts as transcript content.

## Format evolution (channel claim, from descriptions)
- Early: template link-dump, progressively truncated.
- Middle: cumulative "Featured Links" research dumps.
- Later: support/promo blocks, then Qum / Patreon-redirect era (n=160–169).
- n=167 announces "This will be our FINAL PRESTER JOHN presented here
  on YouTube!" and redirects to Patreon.
- Only n=1 matches the video #1 description template exactly; n=125
  and n=126 partially reuse its tail.

## External flags (verified)
- Rebuilt 432thedrop.com claims 392 Prester John transmissions vs 169
  videos in the playlist — discrepancy, unresolved.
- Old drop-chat / drop-shop pages are 404. New site gates community
  behind sign-in + $10/mo. Nothing paid or signed up for.
- Video #1 full description links (~35, untruncated via live browser)
  include William Cooper, Behold a Pale Horse (PDF) and Rafinesque,
  American Nations (1836) on archive.org (full text, no sign-in).

## What remains
1. Re-fetch the 3 failed descriptions (n=144, 145, 146); fill n=1's
   description_text from the template file so the count is unambiguous.
2. Transcribe: live-browser captions where they exist (35 of 40 checked
   have them); Whisper for the 5 confirmed no-caption videos. Next videos
   #41–#43 resume at midnight, 12:00–7:00 AM window. Never invent
   transcript text.
3. Re-resolve the 4,443 truncated URLs via a live browser.
4. Build the myth-deciphering synthesis only on transcript-verified
   claims, keeping Verified / Channel claim / Inference / Unverified
   separate throughout. The every-25-videos milestone is now due (35
   transcripts banked) — the next compound version must be
   transcript-based, not descriptions-only.
