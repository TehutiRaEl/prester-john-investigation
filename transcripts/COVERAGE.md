# Transcript Coverage — Priest King Prester John playlist

Date: 2026-11-26
Total videos: 169 (471.1 hours)

## Caption coverage (live-browser checks, 2026-11-26)

| Status | Count | % |
|---|---|---|
| Videos with captions confirmed (manual or auto) | 1 | 0.6% |
| Videos confirmed to have NO captions | 6 | 3.6% |
| Videos where caption status could NOT be determined | 162 | 95.9% |
| Videos transcribed (real transcript text on file) | 1 | 0.6% |
| Videos marked NOT TRANSCRIBED (stub placeholders) | 168 | 99.4% |

- #1 CmJBFdpvS1s: captions YES — English auto-generated, **768 segments** (not ~775), 0:03–1:55:03, 9 chapters (live browser, 2026-11-26 20:34–20:39 PST). **FULL TRANSCRIPT NOW ON FILE** — transcripts/001_CmJBFdpvS1s.txt, 12,492 words, verified segment count 768 by grep. Direct timedtext download failed (all endpoints blank); text came from the "Show transcript" panel. A few long segments are truncated mid-word by the panel itself, reproduced as shown, not completed.
- #2 bsYAterFClA: captions NO — verified 5 ways in live browser 2026-11-26 20:12-20:14 PST (CC unavailable, no Subtitles in Settings, no Show transcript, timedtext list + endpoints blank). Whisper-from-audio is the only route. Chapters: none.

## Why coverage is unknown (not zero)

Caption retrieval was attempted from this sandbox on 2026-11-26 and blocked at the
network/IP level before any per-video caption check could run:

- `youtube-transcript-api` (video #1, CmJBFdpvS1s): `RequestBlocked` — "YouTube is
  blocking requests from your IP... IP belonging to a cloud provider."
- `yt-dlp --write-auto-subs --write-subs --skip-download` (same video): proxy
  `RemoteDisconnected`, then "Sign in to confirm you're not a bot."
- Direct `curl` without proxy to youtube.com: no connectivity (HTTP 000).
- `youtube.com/api/timedtext` via text fetch: empty response body.
- Invidious mirrors (privacyredirect, yewtu.be, inv.nadeko.net): 000 / 403 / endpoint disabled.

Per the task's stop rule, the blocked route was stopped and logged, not retried in a loop.
A blocked check is NOT evidence that captions do not exist. Every video therefore
carries caption_source UNKNOWN in its stub file at transcripts/NNN_<video_id>.txt.

## Whisper pilot (videos #1-3): NOT RUN — updated 2026-11-26 ~20:41 PST
Blocker remaining, in order:
1. Audio cannot be obtained — yt-dlp download is blocked by the same bot-check/proxy failure above.
CORRECTED: faster-whisper 1.2.1 IS installed in the project venv (approved by Mac, 2026-11-26), and the small model download COMPLETED ~20:20 PST (model.bin, 464 MB, at ~/workspace/models/whisper-small/). The earlier lines below saying it is not installed and no model exists are OUTDATED.

No Whisper transcript exists for any video. No transcript text has been invented or
summarized from titles anywhere in this project.

## What IS on file instead

- 168 stub files (transcripts/NNN_<video_id>.txt) with header metadata only + the
  block notice. These are placeholders, NOT transcripts, and must NOT be pushed to
  GitHub as transcripts. **#1 is no longer a stub** — transcripts/001_CmJBFdpvS1s.txt
  now holds the full 768-segment transcript (2026-11-26 20:41 PST).
- Video descriptions + links are being collected separately (browser.open text fetch,
  which does work for video pages) into analysis/descriptions_batch_NN.jsonl and
  analysis/all_links.md. Long URLs in that route arrive truncated with "..." and are
  flagged as truncated — they are not complete working links until re-resolved in a
  live browser.

## What would unblock real transcription

- A live browser session (Mac's own signed-in browser, or a browser task) fetching
  each video's caption track, or YouTube cookies passed to yt-dlp; or
- A machine/IP YouTube does not block, for youtube-transcript-api / yt-dlp; or
- Audio files obtained outside this sandbox + a local Whisper model, for the pilot
  and then the full 471.1 hours (at real-time-ish CPU speed this is a multi-day job,
  not a single session).

- #3 9bSXSSm36ic, #4 Tuh7DVWBgMw, #5 Ja4Aob91CJk, #6 AqnZ6lcG1mY, #7 k4ZPjIScjiE: captions NO — live-browser sweep 2026-11-26 20:14-20:16 PST, CC button 'Subtitles/closed captions unavailable' on each. #6 has a seek-bar chapter marker and #4/#7 have burned-in on-screen text — neither is a caption track.
- Running total checked: 7 videos — 1 with captions (#1), 6 without (#2-#7).
