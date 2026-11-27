# Prester John — Compound Analysis (v0.1, descriptions-only)

Date: 2026-11-26. Status: DRAFT — built from video descriptions + metadata only.
Transcripts: 0 real transcripts on file. Do NOT treat any claim below as
transcript-verified until a transcript file exists for that video.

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
- Descriptions with text on file: 147 of 169 (analysis/descriptions.jsonl).
  21 rows are fetch_failed (mostly HTTP 429) + 1 row unaccounted in the
  count — re-fetch queue: n=19, 20, 21, 55, 80, 81, 82, 83, 84, 85, 91, 92,
  93, 94, 112, 113, 114, 115, 144, 145, 146.
- Links: 4,949 occurrences, 1,217 unique URL strings, 547 normalized
  domains (analysis/all_links.md, link_stats.json). 3,785 URLs arrived
  truncated with "..." — flagged, never guessed.

## Top linked domains (by occurrence)
en.wikipedia.org 435; 432thedrop.com 386; books.google.com 221;
geni.com 174; gofundme.com 151; biblehub.com 138; paypal.com 103;
britannica.com 99; webstersdictionary1828.com 98; google.com 87;
streaming.radio.co 78; upload.wikimedia.org 76; jstor.org 57;
etymonline.com 53; serenityhome.wordpress.com 51; archive.org 50;
jewishencyclopedia.com 48; case.edu 47.

## Caption coverage (live-browser checks, 2026-11-26)
Checked: 7 videos. With captions: 1 (#1 only — English auto-generated,
~775 segments, 9 chapters). Without captions: 6 (#2–#7, verified).
Not yet checked: 162.
Implication (inference): captions are the exception, not the rule, in
this series. Whisper-from-audio is the main transcript route.
Blockers: Whisper small-model download incomplete (~2.6 MB on disk,
2026-11-26 evening, download running in background); audio cannot be
downloaded via yt-dlp in the sandbox (YouTube cloud-IP block + bot check).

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
1. Re-fetch the 21 failed descriptions.
2. Transcribe: live-browser captions where they exist; Whisper once
   audio + model are available. Never invent transcript text.
3. Re-resolve the 3,785 truncated URLs via a live browser.
4. Build the myth-deciphering synthesis only on transcript-verified
   claims, keeping Verified / Channel claim / Inference / Unverified
   separate throughout.
