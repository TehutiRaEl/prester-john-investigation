# Prester John Investigation

Private research repository for the systematic, evidence-first study of the
"Priest King Prester John" video series by **432 The Drop Radio**.

## What this is

A source-collection and analysis project, not a conclusion. The playlist retells the
Prester John myth across 169 long-form videos (471.1 hours). This repo collects:

- the full playlist index (titles, video IDs, durations),
- every video description and every link/book/source named in it,
- transcripts — **only when they are real** (YouTube captions or Whisper runs),
  never invented, never summarized from a title,
- a bias-separated analysis: what is **Verified**, what is a **Channel claim**,
  what is an **Inference**, and what is **Unverified**.

## Verified playlist facts

- Channel: 432 The Drop Radio — @432thedropradio — UCInS9NQEpFedHXP0lyuzPgQ
- Playlist: "Priest King Prester John" — PLgUAWdp3QxDNQZIrxRcUsIg4w2bDn-rS1
- URL: https://www.youtube.com/playlist?list=PLgUAWdp3QxDNQZIrxRcUsIg4w2bDn-rS1
- Scale: **169 videos, 1,696,033 seconds (471.1 hours), avg 167.3 min each**
- Playlist description (Hosea 3:4-5): "For the children of Israel shall dwell many
  days without king or prince, without sacrifice or pillar, without ephod or
  household gods. Afterward the children of Israel shall return and seek the Lord
  their God, and David their king..."

## Method

1. Playlist index pulled with yt-dlp (2026-11-26) — `playlist_index.csv`.
2. Captions attempted with youtube-transcript-api and yt-dlp auto-subs.
   **Blocked in the sandbox** (YouTube IP block + bot check). Live-browser
   checks (2026-11-26) then proved the real picture: video #1 HAS captions
   (English auto-generated, ~775 segments, 9 chapters); videos #2–#7 have
   NO captions at all (verified). Caption status for the other 162 is still
   unknown. See `transcripts/COVERAGE.md`.
3. Whisper fallback: faster-whisper 1.2.1 installed and the small model
   downloaded (464 MB, 2026-11-26). Whisper is ready; audio acquisition is
   still blocked (yt-dlp audio download: proxy drop + "sign in to confirm
   you're not a bot", re-tested 2026-11-26). See `transcripts/COVERAGE.md`.
4. Descriptions + links collected by text-fetch of each video page
   (`analysis/descriptions.jsonl`, `analysis/all_links.md`). Long URLs arrive
   truncated with "..." in that route and are flagged as truncated until
   re-resolved in a live browser.

## Bias-separation rules (binding for all analysis in this repo)

- **Verified** — checked against an independent primary or authoritative source,
  cited with a link and a retrieval date.
- **Channel claim** — the channel asserts it; recorded as the channel's claim only,
  never adopted as fact. Includes the channel's own framing of history, scripture,
  and identity.
- **Inference** — a conclusion drawn from the material; labelled as inference, with
  the evidence it rests on and what would falsify it.
- **Unverified** — stated in the material or elsewhere but not yet checked.
- No channel claim is ever restated as fact. No belief, narrative, or theme is
  adopted without evidence. Where the evidence is thin, say so.

## Status (2026-11-26 — all 10 description batches complete)

- Transcripts: **0 of 169 real transcripts on file.** All 169 videos are
  NOT TRANSCRIBED. Captions exist for video #1 only (of 7 checked); videos
  #2–#7 have none. Whisper is ready but audio acquisition is blocked.
- Descriptions: **147 of 169 with description text on file**, 21 failed
  (HTTP 429 rate limit, plus n=55 placeholder) and queued for re-fetch by the
  overnight cron starting Fri Nov 27 00:00 PST. See `PROGRESS.md` in the
  workspace (not pushed) for the exact 21-video queue.
- Links: **4,949 occurrences, 1,217 unique URL strings, 547 normalized
  domains** — see `analysis/all_links.md`. Top domains: en.wikipedia.org (435),
  432thedrop.com (386), books.google.com (221), geni.com (174), gofundme.com (151).
- Template finding: only video #1 matches the video #1 template exactly;
  n=125 and n=126 reuse its tail; every other fetched video has its own
  per-video description. n=167 announces the FINAL Prester John on YouTube,
  redirecting viewers to Patreon.

## Repo layout

- `playlist_index.csv` — full index (n, video_id, title, duration).
- `transcripts/` — real transcripts ONLY, one file per video
  (`NNN_<video_id>.txt`), each with a header (n, title, video_id, URL, duration,
  caption source, fetched date). Placeholder stubs are NOT pushed here.
- `transcripts/COVERAGE.md` — caption coverage log and the block record.
- `analysis/descriptions.jsonl` — one JSON object per video (description + links).
- `analysis/all_links.md` — deduplicated link list with occurrence counts.
- `analysis/template_description_video001.md` — the channel's reused link-dump
  description (video #1), used as the diff baseline.
- `analysis/COMPOUND.md` — running compound analysis (v0.1, descriptions-only),
  bias-separated: Verified / Channel claim / Inference / Unverified.

## License / visibility

Private repository. Not for redistribution. Channel content is quoted for
research and analysis only.
