# Transcript rotation — cycling free tools overnight so no single quota caps the run

Date: 2026-11-26. Status: PLAN, verified against vendor pages as searched
2026-11-26 (see sources in text). Live-browser tests of Tactiq (#1) and
NoteGPT (#2) were started 2026-11-26 ~20:36 PST; their results are NOT in
yet and must be recorded here when they land.

## LIVE TEST RESULTS — 2026-11-26 20:36–20:42 PST (browser task, both FAILED)
- **Tactiq on video #1 (HAS captions): FAILED SILENTLY.** Pasted URL twice + reload; result page loaded the embed correctly but the transcript panel stayed empty: 0 lines, no error, no download. Do NOT trust Tactiq as step 2 without a live check each time — it advertises "free, no sign-up" and silently returns nothing.
- **NoteGPT on video #2 (NO captions): STOPPED AT SIGN-IN WALL.** "Oops, the current video has no subtitles, please log in to transcribe." No transcript without an account, contradicting its "No Sign-up" claim. Quota confirmed from policy page: 15 quotas/mo; with subtitles 1/video, without subtitles 1/10 min (150 min/mo max); Pro $9/mo annual, no-subtitle cap 120 min/video. No account created, nothing paid.
- Neither tool produced any transcript text. The rotation still stands for the OTHER caption tools (YouTubeTranscript.io, Eden, DownSub, Kome) — each must be live-tested the same way before it is trusted.

## The idea (Mac, 2026-11-26 voice call)
Compound the free tools in utility and versatility: cycle through them
overnight so the run behaves as if it were one universal transcriber.
No single free quota is allowed to be the bottleneck.

## Honest math first
- Playlist: 169 videos, 471.1 hours, average 167 minutes each.
- Caption-only tools (unlimited free) can cover every video that HAS
  captions. Caption coverage checked so far: 1 of 7 (#1 yes, #2–#7 no).
  If that ratio holds, most videos have no captions — and no
  caption-only tool can help them.
- Real speech-to-text free quotas are tiny against 471 hours:
  NoteGPT 15 quotas/mo, 1 quota per 10 min = 150 min/mo.
  TurboScribe free: 3 files/day, 30 min each = 90 min/day, but our
  videos average 167 min, so most videos do not fit one file.
  Notta free: 120 min/mo. Happy Scribe free: 10 min, once.
  No rotation of these covers 471 hours. They are a supplement, not
  the engine. The engine for uncaptioned videos remains local
  faster-whisper once audio is obtainable (browser download or files
  from Mac).

## Rotation order (per video, in order — stop at first success)
1. **YouTube "Show transcript" (live browser)** — free, unlimited,
   any captioned video. Source of truth for captions.
2. **Tactiq free YouTube transcript tool** — no signup, .txt download.
   Captions only.
3. **YouTubeTranscript.io / youtubetranscript.com** — no signup, 25
   free transcripts (io) / unlimited (com, per tests). Captions only.
4. **Eden transcript generator** — no signup, .txt download.
   Captions only for YouTube.
5. **DownSub** — SRT/VTT/TXT per language, auto-translation.
   Captions only.
6. **Kome AI** — caption grab, 120+ languages, daily limit.
   Captions only.
7. **NoteGPT (free quota)** — ONLY for videos with no captions.
   15 quotas/mo, 1 per 10 min, up to 120 min on the free route
   (Pro 120 min, Unlimited 210 min). A 167-min average video does
   not fit; use it on the shortest uncaptioned videos first, and
   log every quota spent. NEVER pay, never start a trial.
8. **TurboScribe (free)** — 3 files/day, 30 min each. Only for
   uncaptioned videos under 30 min, or the first 30 min of one.
   Never pay.
9. **Notta (free)** — 120 min/mo, 5 files, first 30 min each.
   Reserve for uncaptioned videos under 30 min. Never pay.
10. **Local faster-whisper (small model, installed)** — no quota,
    no cap. Used when audio exists. This is the engine.

## Overnight loop (cron, every 15 min from 2026-11-27 00:00 PST)
Each run: read PROGRESS.md, take the next unfinished video, run the
rotation above for that video, save the transcript to
transcripts/NNN_<video_id>.txt with header (video ID, source tool,
date, method), mark the tool + quota spent in the log, update
PROGRESS.md, push verified batches only (re-check repo visibility
first). A video with no real transcript stays NOT TRANSCRIBED —
never invented, never filled from a summary.

## What "exactly the same as NoteGPT" means
None are exactly the same. NoteGPT's exact shape — paste a YouTube
link, get transcript + summary + mind map + chat, with a speech-to-text
fallback for uncaptioned video — has no identical twin. The closest
cousins, by function:
- Same job, captions only: Tactiq, YouTubeTranscript.io,
  youtubetranscript.com, Kome AI, Eden, DownSub, TubeAlfred,
  TranscribeYT, YouTubeToTranscript, Transkripe.
- Same job, speech-to-text fallback: NoteGPT, TurboScribe, Notta,
  Maestra, ScreenApp, Happy Scribe (tiny free tiers).
- Same job, summary-first (transcript is a means, not the product):
  Glasp, Eightify, Summarize.tech, Recall, Monica, MyMap.AI,
  Decopy, NoteAI, Gemini Notebook.
Count: ~10 caption tools + ~6 speech-to-text tools + ~9
summary-first tools = roughly 25 named tools in the 2026 roundups,
of which about 8–10 do the same core job as NoteGPT's transcript
generator, and none matches it feature-for-feature.
