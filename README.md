# Prester John Investigation

Private research repository for the systematic, evidence-first study of the
"Priest King Prester John" video series by **432 The Drop Radio**.

## Scope — ONLY Prester John (Mac, 2026-11-26)
Everything in this repo comes from one place and one place only: the
"Priest King Prester John" playlist by 432 The Drop Radio — 169 videos.
The channel has 2,361 videos; the other 2,192 do NOT belong here.
Nothing from the channel outside this playlist is collected, and nothing
unrelated to Prester John is added. What DOES belong: the playlist itself,
every description and link in those 169 videos, every real transcript of
them, and the sources those videos cite — books, PDFs, websites, citations
— because those sources are part of the Prester John research, not
separate material. Playlist membership is the boundary.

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

## Status (2026-11-27 morning — full workspace pushed, overnight run)

- Transcripts: **35 of 169 real transcripts on file** — #1, #4, #6–#15,
  #17–#28, #30–#37, #38–#40. The other 134 files in `transcripts/` are stubs
  marked NOT TRANSCRIBED; they are included so the inventory is complete, and
  they are NOT transcripts — a stub is never presented as a real transcript.
  Caption coverage: 35 of the 40 videos checked have captions; 5 confirmed
  without captions (#2, #3, #5, #16, #29 — all panel-verified). Captions are
  the rule, not the exception — the early "most videos have no captions"
  assumption is overturned. Whisper is ready but audio acquisition is blocked.
- Descriptions: **165 of 169 rows hold description text**, 3 failed
  (n=144, 145, 146) and queued for re-fetch by the overnight cron
  (12:00 AM–7:00 AM Pacific nightly). See `PROGRESS.md` for the queue.
  Note: n=1's description text lives in
  `analysis/template_description_video001.md`; its descriptions.jsonl row
  holds the extracted links but no description_text.
- Links: **5,746 occurrences, 1,282 unique URL strings, 568 normalized
  domains** — see `analysis/all_links.md`. Top domains: en.wikipedia.org (435),
  432thedrop.com (386), books.google.com (221), geni.com (174), gofundme.com (151).
- Template finding: only video #1 matches the video #1 template exactly;
  n=125 and n=126 reuse its tail; every other fetched video has its own
  per-video description. n=167 announces the FINAL Prester John on YouTube,
  redirecting viewers to Patreon.
- Free-tool rotation for transcripts (`analysis/TRANSCRIPT_ROTATION.md`):
  live-tested 2026-11-26 — Tactiq FAILED silently on #1 (empty panel,
  0 lines), NoteGPT stopped at a sign-in wall on #2. Neither produced
  text. The rotation's other caption tools must each be live-tested
  before they are trusted.
- Compound analysis (`analysis/COMPOUND.md`) is v0.2: counts corrected after
  the overnight run; term-count, top-domain, and format sections are still
  on the old 147-description base and are labelled as such. The
  transcript-based compound is still pending.

## Repo layout

- `PROGRESS.md` — the checkpoint log: every batch, every blocker, every
  decision, in order.
- `playlist_index.csv` / `playlist_index.txt` / `playlist.json` — full index
  (n, video_id, title, duration).
- `playlist.err` — the yt-dlp error log from the index pull.
- `batches/batch_01.txt` … `batch_10.txt` — the 10 batch work lists.
- `transcripts/` — 35 real transcripts + 134 stubs marked NOT TRANSCRIBED,
  one file per video (`NNN_<video_id>.txt`).
- `transcripts/COVERAGE.md` — caption coverage log and the block record.
- `analysis/descriptions.jsonl` — one JSON object per video (description + links).
- `analysis/descriptions_batch_01.jsonl` … `_10.jsonl` — the raw per-batch
  description files behind the merge.
- `analysis/links_batch_01.md` … `_10.md` — the raw per-batch link lists.
- `analysis/build_batch_01.py`, `_08.py`, `_10.py` — builder scripts.
- `analysis/all_links.md` — deduplicated link list with occurrence counts.
- `analysis/link_stats.json` — link statistics.
- `analysis/template_description_video001.md` — the channel's reused link-dump
  description (video #1), used as the diff baseline.
- `analysis/COMPOUND.md` — running compound analysis (v0.2, counts corrected),
  bias-separated: Verified / Channel claim / Inference / Unverified.
- `analysis/PERIPHERAL_VISION.md` — what the repo can be used for, and what
  the edges of the data show.
- `analysis/TRANSCRIPT_ROTATION.md` — the free-tool rotation plan for
  transcripts, with live-test results.
- `council/` — the hybrid Council (Charter v1.1, Spec v1.1, Tests, both
  reviews, both result records). Governs every consequential output: run
  it before any batch push or compound version, with the six-part output
  shape mandatory. Just say "the Council" — never list the seats.
- `legal-team/` — the elite legal team (seven lenses, the founder's
  original prompt verbatim in `ORIGINAL_PROMPT.md`). Runs on any legal
  matter, whole-team order, disclaimer verbatim. Not part of any Council.
- `lens-library/` — Childlike Wonder and Devil's Advocate behavioral
  specs — the pair that balances each other. Wonder opens first, the
  Advocate follows; if Wonder's output is all-positive, re-invoke the
  Advocate; if the Advocate's verdict destroys everything, re-invoke
  Wonder. Applied on every consequential step.
- `skills/` — twenty operating procedures, including `tedious-eye/` (the
  five watches that prove the discipline is applied, not just stored).
- `harness/` — the close-check loop: HARNESS.md, STAGE.md, ledger.json,
  LEDGER.md, close_check.py, PROOF.md. Run
  `python3 harness/close_check.py` — it must exit 0 before any reply
  claims the work done.
- `.github/workflows/autonomous-check.yml` — the repo's own autonomous
  run: every night it checks the ledger and re-renders LEDGER.md. See
  `AUTONOMY.md` for what the repo can and cannot do on its own.

Not in the repo (tooling, not research): the Python venv and the 464 MB
Whisper model — they are tools, not sources. Panel PDFs (`analysis/panel_pdfs/`,
34 files, 74 MB) are binary proof artifacts kept in the local workspace only;
the snapshot push supports UTF-8 files only, so they are not in this push.

## License / visibility

Intended as a PRIVATE repository. **Warning: GitHub still reports this repo
as public (`private: false`) as of 2026-11-26 evening — flip it to private
in repo Settings before treating anything here as private.** Not for
redistribution. Channel content is quoted for research and analysis only.
