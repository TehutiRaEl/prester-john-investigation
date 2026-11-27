# Prester John Transcription Project — Progress Log

Channel: 432 The Drop Radio (@432thedropradio, UCInS9NQEpFedHXP0lyuzPgQ)
Playlist: "Priest King Prester John" (PLgUAWdp3QxDNQZIrxRcUsIg4w2bDn-rS1)
https://www.youtube.com/playlist?list=PLgUAWdp3QxDNQZIrxRcUsIg4w2bDn-rS1
Total: 169 videos, 1,696,033 seconds = 471.1 hours, avg 167.3 min each.
Playlist description (Hosea 3:4-5): "For the children of Israel shall dwell many days without king or prince, without sacrifice or pillar, without ephod or household gods. Afterward the children of Israel shall return and seek the Lord their God, and David their king..."

## 2026-11-26 — Batch 0: setup + caption attempt (coordinator)
- Playlist index verified: 169 entries in playlist.json / playlist_index.csv / playlist_index.txt.
- 169 transcript stub files written to transcripts/NNN_<video_id>.txt — all marked NOT TRANSCRIBED, caption_source UNKNOWN. These are placeholders, NOT transcripts. They must NOT be pushed to GitHub until replaced by verified real transcripts.
- Caption attempt on video #1 (CmJBFdpvS1s): youtube-transcript-api → RequestBlocked (YouTube blocking this cloud-provider IP). yt-dlp → proxy RemoteDisconnected + "Sign in to confirm you're not a bot". Direct curl (no proxy) → no connectivity (000). Timedtext endpoint via browser fetch → empty response. Invidious mirrors → 000 / 403 / endpoint disabled.
- DECISION per task rule 6: caption route STOPPED, logged, no retry loop. Caption availability for all 169 videos is UNKNOWN (not "none").
- Whisper pilot (#1-3): NOT RUN. Blockers: (1) audio cannot be downloaded — yt-dlp blocked as above; (2) faster-whisper not installed, no whisper model in ~/workspace/models/ (dir does not exist), transcribe_chunks.py helper requires a local model. No transcript text has been invented.
- Descriptions route: browser.open text fetch WORKS for individual video pages (video #1 fetched OK, description + links recovered, though long URLs are truncated with "..."). 10 batch workers spawned (17 videos each, last batch 16) to fetch all 169 descriptions and extract links. Template description from video #1 saved to analysis/template_description_video001.md.
- Repo: PRIVATE per Mac 2026-11-26 19:54 PST. Suggested name: prester-john-investigation (search 2026-11-26: 0 existing repos with that name — appears available; fallback prester-john-432-drop-radio). Scaffold local at repo/. Do NOT push transcript stubs. GitHub connected as TehutiRaEl.

## 2026-11-26 19:55 PST — Mac decision: FULL extraction, overnight cron
- Mac does NOT want the fast route / captions-only shortcut. He wants FULL extraction of every last video, compounded as originally prescribed.
- Overnight run: a 15-minute cron starting midnight Fri Nov 27 00:00 PST, firing automatically and continuing where this work left off. Parent is creating that cron.
- Coordinator job now: finish the description batches already in flight, checkpoint everything cleanly in this file (done / pending / exact next video+batch / all blockers), do NOT start a second overnight run that would collide with the cron. Cron runs pick up from this checkpoint.
- No-invention rule unchanged: no transcript text invented, stubs stay NOT TRANSCRIBED.
- Repo creation (private, prester-john-investigation) is deferred to after the scaffold is complete — NOT pushed yet; transcript stubs are never pushed.

## 2026-11-26 ~19:59 PST — Batch 05 DONE (n=69-85) — first batch back
- Files verified on disk: analysis/descriptions_batch_05.jsonl (17 rows, 57,904 bytes), analysis/links_batch_05.md (371 lines).
- Fetched 11/17 (n=69-79). FAILED 6/17 (n=80 goN0NShfvCw, 81 O4FOdzIHWm4, 82 A5JUrQ8UiBc, 83 WTz5KOjMJGU, 84 w-nXRY5_DU4, 85 YqjEih2K52g) — browser.open HTTP 429 rate limit after 11 rapid fetches; n=85 never attempted. Hard stop observed, no retry loop. These 6 need re-fetching in a later run (overnight cron) once the limit clears. Marked fetch_failed in JSONL.
- Template matches: 0/11. All fetched videos differ from the video #1 template — batch uses two newer description formats (short "Drop" format n=69-72; JoiWorld / 500 Code Keepers format n=73-79) and none of the template's research links appear.
- Links: 223 occurrences across 11 fetched videos (162 truncated, 61 complete). Per video: 69:9, 70:7, 71:9, 72:9, 73:12, 74:21, 75:44, 76:11, 77:43, 78:29, 79:29. Unique domains in batch: 54 (incl. jstor.org, academia.edu, books.google.com, archive-adjacent domains, biblehub.com, sacred-texts.com, gofund.me, paypal.com, 432thedrop.com; full list in the worker report / links_batch_05.md). One truncated host unresolvable (warlockasyluminternationalnew... in n=75 — NOT guessed).
- Method note: literal youtube.com/watch?v= URLs were rejected by browser.open (user_url_changed — query stripped); worker used youtu.be/<id> form, which worked. JSONL records canonical watch?v= URL per schema. Cron runs should use youtu.be form for fetches.
## 2026-11-26 ~20:00 PST — Batch 04 DONE (n=52-68)
- Files verified on disk: analysis/descriptions_batch_04.jsonl (17 rows, 98,150 bytes), analysis/links_batch_04.md (729 lines).
- Fetched 16/17. FAILED 1 (n=55 oqFJF6uLsOI, "ELIJAH 'John The Baptist' King of Kings") — two attempts both returned only generic YouTube placeholder text with empty title; no description retrievable. Marked fetch_failed. Retry in a later run (overnight cron); failure mode differs from batch 05's 429 — this one is a fetch-content failure, not rate-limit.
- Template matches: 0/16. Every video has its own description; none reuses the video #1 template verbatim. Formats evolve: sponsor/CashApp intro + Featured Links (n=52-54), own Featured Links sets (56-57), Etha/Prester order blocks (58-62), links-only descriptions (63-65), support-only with links moved to Drop Chatroom (66-68).
- Links: 500 occurrences across 16 fetched videos (400 truncated, 100 complete). Per video: 52:40, 53:47, 54:49, 56:28, 57:41, 58:31, 59:48, 60:28, 61:14, 62:25, 63:20, 64:50, 65:52, 66:9, 67:9, 68:9. Unique domains: 131 distinct netlocs as parsed (www vs bare counted separately; incl. 3 bare URL fragments with no host, 6 truncated hostnames not guessed). Notables: jstor.org, academia.edu, books.google.com, archive.org, web.archive.org, biblehub.com, jewishencyclopedia.com, geni.com, sacred-texts-adjacent, gofundme.com, paypal.com, cash.app.
## 2026-11-26 ~20:01 PST — Batch 01 DONE (n=1-17) — 17/17, zero failures
- Files verified on disk: analysis/descriptions_batch_01.jsonl (17 rows, 126,173 bytes), analysis/links_batch_01.md (633 lines), plus builder script analysis/build_batch_01.py (auditability).
- Fetched 17/17, failed 0. One 429 hit mid-batch (videos 6-9, parallel batch of 4); after a 90-second wait the rest were done sequentially and all succeeded. No page needed its one retry.
- Template matches: 1/17 — n=1 only (the template source itself). Differing 16/17, mostly small variations on the template: added GoFundMe paragraph (n=2-4), prepended Featured Links (n=5,7,9,12), one-line "Thank you" GoFundMe form (n=8,10,11), PayPal donate + "Peace & Power" (n=12,13,15-17). Radical outlier: n=14 — template entirely absent, description is only "Featured Links:" + 2 links + keywords.
- Links: 490 occurrences (102 complete, 388 truncated). Per video: mostly 30-31 each; n=14: 2. Unique domains: 39 (incl. case.edu, archive.org, books.google.com, britannica.com, geni.com, academia.edu, gofundme.com, paypal.com — PayPal donate tokens redacted by the fetch tool, recorded as fetched but NOT complete usable URLs; one truncated host unresolvable: moorishnationpublicrecords).
## 2026-11-26 ~20:01 PST — Batches 07 + 09 DONE (n=103-119, n=137-153)
- Batch 07 files verified: descriptions_batch_07.jsonl (17 rows, 79,338 bytes), links_batch_07.md (513 lines). Fetched 13/17. FAILED 4 (n=112 kx0DRcZwUIc, 113 iDfCX0oi4r0, 114 TiFHL5I4Y0Q, 115 wfFY-7dd2R8) — 429 rate limit, no retry per hard-stop rule. Template matches 0/13. Each video has its own per-episode "Featured Links" / "Prester NNN Links" dump; n=108 and n=109 descriptions identical verbatim. Links: 424 occurrences (337 truncated, 87 complete). Unique domains: 98 (most frequent: en.wikipedia.org 61, geni.com 39, 432thedrop.com 27, biblehub.com 25, books.google.com 25). Bare ID "/ 511017888949917088" appears in n=116-119, not counted as a link.
- Batch 09 files verified: descriptions_batch_09.jsonl (17 rows, 84,981 bytes), links_batch_09.md (558 lines). Fetched 14/17. FAILED 3 (n=144 YJ0h7tqLbDU, 145 Ck3fsIjg2jg, 146 xg-VaIdMNQk) — 429 rate limit, no retry. Template matches 0/14. Each video has its own Featured Links list + support block (JoiWorld GoFundMe, MHOE, CashApp, PayPal). Longest list: n=151 with 64 links. Links: 461 occurrences (76 complete, 385 truncated). Unique domains: 100 (+ 7 bare path fragments with no domain, recorded as fetched).
## 2026-11-26 ~20:02 PST — Batch 08 DONE (n=120-136) — 17/17, zero failures
- Files verified on disk: descriptions_batch_08.jsonl (17 rows, 98,189 bytes), links_batch_08.md (768 lines), plus builder script analysis/build_batch_08.py. (Worker record shows 2 failed exec calls during its run; files verified complete and parseable anyway — 17 rows, n=120-136 all present.)
- Fetched 17/17, failed 0. Template matches 0/17 — but n=125 and n=126 PARTIALLY reuse the template tail (Columbus' Book of Prophesies → Virginia Health Bulletin + subscribe line verbatim) under new per-video heads. All other 15 are entirely per-video Featured Links descriptions.
- Links: 527 occurrences (405 truncated, 122 complete). Of those: 29 YouTube video/playlist links with no URL exposed in the fetch (url null, title as fetched), 12 relative paths as fetched. Oddity preserved verbatim: n=120 pastes a chrome-extension:// link among its Featured Links. Unique domains: 126 (www stripped; top: en.wikipedia.org 64, biblehub.com 36, 432thedrop.com 26, google.com 24).
## 2026-11-26 ~20:03 PST — Batch 03 DONE (n=35-51) — 17/17, zero failures
- Files verified on disk: descriptions_batch_03.jsonl (17 rows, 167,536 bytes), links_batch_03.md (735 entries).
- Fetched 17/17, failed 0. One 429 hit mid-batch (n=40-43 parallel fetch); after a 90-second wait the rest were fetched one at a time with no further failures.
- Template matches 0/17. Pattern here: template body progressively truncated (most videos' template text ends after Henry Brown / Real History WW / Anasazi) under new per-video Featured Links headers (Vanessa GoFundMe, Guardian Hiram Art, ETHER SQUAD, "Drakhan on the Wall", "PJ #50!!!!!!!!!"). Most divergent: n=51.
- Links: 735 occurrences — largest batch so far. Per video: 35:37, 36:35, 37:36, 38:43, 39:45, 40:48, 41:36, 42:36, 43:49, 44:45, 45:45, 46:47, 47:46, 48:46, 49:50, 50:47, 51:44. Unique domains: 110 raw netloc strings as fetched. Oddities preserved verbatim: a local Chromebook file:/// path to a Scientific American 1883 PDF pasted in n=45 and n=46 (not a web URL), a bare /anatoly_fomenko_... fragment (n=46, 47), a bare books.google.com/books? with no book id (n=48).
## 2026-11-26 ~20:05 PST — Batch 02 DONE (n=18-34) — 14/17 fetched
- Files verified on disk: descriptions_batch_02.jsonl (17 rows, 107,053 bytes), links_batch_02.md (566 lines). IDs cross-checked against batches/batch_02.txt — exact match (worker caught and fixed its own episode-number misalignment during validation; n=23 fetched separately).
- Fetched 14/17. FAILED 3 (n=19 ieJ70x1P6W0, 20 -luC_r8j9LE, 21 zA_CauW__Ug) — 429 rate limit on one parallel batch call, not retried per hard-stop rule. (Worker record shows 2 failed exec calls during its run; files verified complete and parseable anyway.)
- Template matches 0/14. Pattern: template progressively truncated under new Featured Links headers; n=22 closest to template (only GoFundMe reword + header); n=28 entirely new-style (no template links at all); n=33 and n=34 descriptions identical.
- Links: 476 occurrences (119 complete, 357 truncated). Unique domains: 99 as fetched (93 full + 5 truncated + 1 local file:/// path — n=26 pastes a local ChromeOS Downloads PDF path). Top hosts: 432thedrop.com 55, books.google.com 52, gofundme.com 23. PayPal donate tokens redacted by the fetcher (recorded as fetched, not complete usable URLs).
## 2026-11-26 ~20:07 PST — Batch 10 DONE (n=154-169) — 16/16, zero failures
- Files verified on disk: descriptions_batch_10.jsonl (16 rows, 103,644 bytes), links_batch_10.md (579 lines), plus builder script analysis/build_batch_10.py. (Worker record shows 1 failed exec call during its run; files verified complete and parseable anyway.)
- Fetched 16/16, failed 0. Mid-batch 429 hit (after n=162); worker waited ~2 min, then retried the remaining 7 one at a time with 45-second pauses — all 7 succeeded. Nothing marked fetch_failed.
- Template matches 0/16. Late-series formats: Natural By Law promo (154), TRIBE FIRE RELIEF FUND GoFundMe + KHANglomerate Pak (157), Altadena fire GoFundMe (158-159), "Qum" descriptions (160-166, incl. Qum Drop Nation GPT + spoken activation phrase "I am Tribe. I walk in Law. Speak only what is true."), n=161/n=162 identical, n=163 a 4-line description with ZERO links. n=167 announces "This will be our FINAL PRESTER JOHN presented here on YouTube!" and redirects viewers to Patreon; "Get Prester 1-162" Pak offer.
- Links: 495 occurrences — 76 complete URLs, 285 truncated, 57 YouTube video links with URL not exposed (url null + title), 77 relative paths (target domain not shown). Unique domains: 91 host strings (87 complete + 4 truncated mid-hostname); most frequent: en.wikipedia.org 46, google.com 20, 432thedrop.com 19, paypal.com 18, cash.app 17, geni.com 17.
## 2026-11-26 ~20:09 PST — Batch 06 DONE (n=86-102) — ALL 10 BATCHES COMPLETE
- Files verified on disk: descriptions_batch_06.jsonl (17 rows, 114,280 bytes), links_batch_06.md (60,477 bytes).
- Fetched 13/17. FAILED 4 (n=91 wjEmdsCdJbU, 92 r87F3nDMbeU, 93 75I7QntTzK8, 94 XR0f7aFLXBY) — 429 rate limit, no retry per hard-stop rule. The limit was transient (later fetches succeeded after pauses), so a later retry should work.
- Template matches 0/13. Pattern flagged by worker: descriptions are CUMULATIVE — each episode prepends a new head block and carries prior blocks forward (e.g. #86/#87 share an identical block; #94-#100 share a growing Daniel/Chileab tail).
- Links: 618 occurrences (534 truncated, 84 complete; 12 domain-less fragments among them). Unique domains: 156 (www stripped; most frequent en.wikipedia.org 94, 432thedrop.com 40, books.google.com 24).

## 2026-11-26 ~20:09 PST — MERGE COMPLETE (all 10 batches)
- Merged file verified: analysis/descriptions.jsonl — 169 rows, n=1-169 complete, 1,038,990 bytes.
- FINAL description coverage: 148/169 fetched (87.6%), 21 failed (12.4%).
- FAILED QUEUE (21 videos — exact next work for the overnight cron, in order): n=19 ieJ70x1P6W0, 20 -luC_r8j9LE, 21 zA_CauW__Ug, 55 oqFJF6uLsOI (placeholder, not 429), 80 goN0NShfvCw, 81 O4FOdzIHWm4, 82 A5JUrQ8UiBc, 83 WTz5KOjMJGU, 84 w-nXRY5_DU4, 85 YqjEih2K52g, 91 wjEmdsCdJbU, 92 r87F3nDMbeU, 93 75I7QntTzK8, 94 XR0f7aFLXBY, 112 kx0DRcZwUIc, 113 iDfCX0oi4r0, 114 TiFHL5I4Y0Q, 115 wfFY-7dd2R8, 144 YJ0h7tqLbDU, 145 Ck3fsIjg2jg, 146 xg-VaIdMNQk. Re-fetch via youtu.be/<id> (watch?v= URLs are stripped by the fetcher), one at a time with ~45s pauses after any 429; do NOT parallel-fetch.
- Merged link totals (from descriptions.jsonl): 4,949 occurrences — 1,078 complete, 3,785 truncated, 86 YouTube refs with no URL exposed. Unique URL strings as fetched: 1,217. Unique domains normalized (www stripped): 547 (incl. 111 no-host/relative/fragment + 107 truncated-host, bucketed).
- Top 20 domains: en.wikipedia.org 435, 432thedrop.com 386, books.google.com 221, geni.com 174, gofundme.com 151, biblehub.com 138, <no-host> 111, <truncated host> 107, paypal.com 103, britannica.com 99, webstersdictionary1828.com 98, google.com 87, streaming.radio.co 78, upload.wikimedia.org 76, jstor.org 57, etymonline.com 53, serenityhome.wordpress.com 51, archive.org 50, jewishencyclopedia.com 48, case.edu 47.
- Deduplicated list: analysis/all_links.md (1,270 lines) + per-batch stats in analysis/link_stats.json.
- Template finding (all batches): only n=1 matches the video #1 template exactly; n=125, n=126 partially reuse its tail; every other fetched video has its own per-video description. Description formats evolve across the series: template link-dump (n=1-~30, progressively truncated) → Featured Links research dumps (n=~35-~100, cumulative) → support/promo blocks + Featured Links (n=~66-~150) → Qum / Patreon-redirect era (n=160-169; n=167 announces the FINAL Prester John on YouTube, redirecting to Patreon).
- Transcripts: STILL 0/169 real transcripts. Caption status UNKNOWN for all 169 (sandbox IP-blocked); Whisper pilot NOT RUN (no audio, no model). 471.1 hours still untranscribed. Stubs stay NOT TRANSCRIBED; never push them as transcripts.
- Repo: scaffold at repo/ updated with merged files. Private repo creation (prester-john-investigation) — see final report for URL/status.

## Batches (descriptions via browser.open) — ALL DONE
- Batch 01: n 1-17 — DONE 17/17 fetched, 0 failed
- Batch 02: n 18-34 — DONE 14/17 fetched, 3 failed (429: n=19-21)
- Batch 03: n 35-51 — DONE 17/17 fetched, 0 failed
- Batch 04: n 52-68 — DONE 16/17 fetched, 1 failed (n=55 placeholder)
- Batch 05: n 69-85 — DONE 11/17 fetched, 6 failed (429: n=80-85)
- Batch 06: n 86-102 — DONE 13/17 fetched, 4 failed (429: n=91-94)
- Batch 07: n 103-119 — DONE 13/17 fetched, 4 failed (429: n=112-115)
- Batch 08: n 120-136 — DONE 17/17 fetched, 0 failed
- Batch 09: n 137-153 — DONE 14/17 fetched, 3 failed (429: n=144-146)
- Batch 10: n 154-169 — DONE 16/16 fetched, 0 failed

## 2026-11-26 ~20:10 PST — REPO CREATION BLOCKED (not a name problem)
- Attempted: create private repo `prester-john-investigation` via the connected GitHub App (account TehutiRaEl, confirmed via get_me). Result: FAILED — `POST https://api.github.com/user/repos: 403 Resource not accessible by integration []`. The App token cannot create repositories under this account.
- Confirmed after the failure: search for `prester-john-investigation` still returns 0 repos — nothing was created.
- Scaffold is ready locally at repo/ (1.2 MB, 8 files) and can be pushed once the repo exists. Do NOT start a separate auth flow (no `gh auth login`, no PATs) — per connector rules. Fix path for parent/Mac: create the private repo on github.com (or another authorized route) named `prester-john-investigation`, install/select it for the Muse GitHub App, then push the scaffold (transcript stubs NEVER pushed).
- Repo URL: NONE YET — no repo exists. This is the one deliverable from the original task that could not be completed in this run, and the reason is the 403 above, not the name (name verified available).

## 2026-11-26 ~20:10 PST — HANDOFF NOTES FROM PARENT (recorded in MEMORY.md, not verified by this coordinator)
- Mac APPROVED installing faster-whisper as the Whisper fallback (parent record: 1.2.1 installed, small model downloading). The overnight cron can use it once the model download completes. My Whisper pilot remains NOT RUN (recorded blockers stand for this run).
- Live-browser transcript route WORKS (parent record): video #1 "Show transcript" gives English auto captions, ~775 timestamped segments, full 1h55m, 9 chapters. Transcripts are obtainable one page visit at a time via the live browser — that is the cron's transcription path, not the sandbox.
- Channel facts (live browser check, parent record): 45.6K subscribers, 2,361 videos, joined July 2014, music@432thedrop.com. Flag: rebuilt 432thedrop.com claims 392 Prester John transmissions vs 169 in the playlist; old drop-chat/drop-shop pages are 404; new site gates community behind sign-in + $10/mo — nothing paid or signed up for.
- Overnight cron name: `prester-john-overnight-extraction`, every 15 min from midnight Fri Nov 27 00:00 PST, resuming from this checkpoint.

## NEXT FOR THE OVERNIGHT CRON (starts Fri Nov 27 00:00 PST, every 15 min)
1. Re-fetch the 21 failed videos above (one at a time, ~45s pauses, youtu.be form). Append results to analysis/descriptions.jsonl (replace the fetch_failed rows, keep n order) and regenerate analysis/all_links.md + link_stats.json.
2. Transcription is still the open frontier: captions need a live browser session or an unblocked IP; Whisper needs audio obtained outside the sandbox + a local model. Do NOT invent transcript text; keep stubs NOT TRANSCRIBED.
3. Re-resolve truncated URLs only via a live browser (never guess completions).
4. After the 21 re-fetches land, push the updated scaffold to the private repo (transcript stubs NEVER pushed).
5. Do NOT start a second overnight run; the cron is the single runner.

## 2026-11-26 ~20:41 PST — CORRECTIONS (Mac asked what was left out)
- Repo EXISTS and scaffold is PUSHED (commit 1966fd9c, 20:28 PST) + PERIPHERAL_VISION.md pushed (commit 665f9f4c). The "REPO CREATION BLOCKED / no repo exists" section above is OUTDATED. Remaining repo issue: it still read as PUBLIC when created as private — re-check before pushing transcripts.
- Whisper: faster-whisper 1.2.1 INSTALLED and small model COMPLETE (464 MB, ~20:20 PST). Remaining Whisper blocker is audio acquisition only.
- Description count discrepancy: merged file has 169 rows, but only 147 rows carry description text; PROGRESS above says 148 fetched. 1 row unaccounted — do not overclaim 148 until re-counted.
- Overnight cron updated 2026-11-26 ~20:38 PST: works ONLY 12:00 AM–7:00 AM Pacific nightly (window rule in job body); rotation plan added (analysis/TRANSCRIPT_ROTATION.md) cycling Tactiq, YouTubeTranscript.io, Eden, DownSub, Kome, NoteGPT, TurboScribe, Notta, local Whisper.
- Browser tasks still open with no result yet: video #1 full transcript capture; Tactiq (#1) + NoteGPT (#2) live test.
- TRANSCRIPT_ROTATION.md and PERIPHERAL_VISION.md written 2026-11-26 evening; rotation file is in workspace only so far, not yet pushed to GitHub.

## 2026-11-26 ~20:09 PST — LIVE BROWSER PILOT BREAKTHROUGH (video #1, browser task 8:02-8:09 PM PST)
- TRANSCRIPT YES via live signed-in cloud browser: YouTube "Show transcript" panel works, no bot check / sign-in wall on YouTube. English auto-generated captions, ~775 timestamped segments 0:03-1:55:03, 9 chapters. First 20 lines captured verbatim in browser report (starts "she wouldn't sleep I tried to put my baby to sleep..."). Scales to all 169, one page visit per video, no rate limit hit in ~35 reads.
- FULL DESCRIPTION LINKS recovered untruncated (via YouTube redirect URLs): 28,757 views, Sep 23 2016, 46K likes, ~35 links incl. gofundme, 432thedrop.com, Patreon, Case.edu Ruiz PDF, Webster's 1828, books.google.com Thorowgood/La Peyrere, William Cooper Behold a Pale Horse PDF, archive.org Rafinesque American Nations 1836, Britannica Cuzco, NASA PDF, etc. One link UNRECOVERABLE (amerique-latine.com truncated inside redirect).
- PLAYLIST + CHANNEL: playlist renders all 169, updated Nov 18 2026. Channel About: 45.6K subs, 2,361 videos, 8,204,715 views, US, joined Jul 10 2014, email music@432thedrop.com (revealed after reCAPTCHA crosswalk challenge cleared by bot-challenge agent). Discrepancy noted: rebuilt 432thedrop.com claims "392 Prester John transmissions" vs playlist 169.
- LINKED SOURCES resolve: books.google.com = Isaac La Peyrere (Popkin, BRILL) p.67 limited preview; archive.org = Rafinesque American Nations 1836 full text, no sign-in. NO JSTOR link in video #1 description; JSTOR link appears in #108 snippet, untested.
- GATED SITES: old drop-chat.html / drop-shop.html = 404. Rebuilt 432thedrop.com alive, 1,302 transmissions / 42 series, membership $10/mo, Community requires Clerk email sign-in, old password 1234 gone, no shop visible. Nothing paid/signed up.
- faster-whisper 1.2.1 INSTALLED in project venv 2026-11-26 ~20:08 PST per Mac approval. Model download still pending — live-browser captions are now the PRIMARY transcript route; Whisper is fallback for videos with no captions.
- NEXT: overnight cron (midnight, every 15 min) must use LIVE BROWSER route per video for transcript + full links, NOT sandbox yt-dlp/transcript-api (blocked). Update cron instructions accordingly.

## 2026-11-26 ~20:14 PST — Video #2 caption check (live browser)
- #2 bsYAterFClA: NO captions exist — verified 5 ways (see transcripts/002_bsYAterFClA.txt). No transcript invented. Whisper-from-audio is the only route for #2.
- #1 vs #2 split matters: caption coverage is per-video, not series-wide. Do NOT assume the rest have captions.
- Caption sweep running for #3-#7 in the same live-browser window; results pending.

## 2026-11-26 ~20:16 PST — Caption sweep #3-#7 (live browser)
- #3, #4, #5, #6, #7: ALL NO captions. Running total: 7 checked, 1 with captions (#1 only), 6 without.
- Implication: Whisper-from-audio is the MAIN transcript route for most of the series, not captions. Audio acquisition + completing the Whisper small-model download are now the critical blockers for the overnight cron.

## 2026-11-26 ~20:19 PST — Audio re-test + Whisper model
- yt-dlp audio test, video #4 (shortest, 9 min): STILL BLOCKED — proxy RemoteDisconnected + "Sign in to confirm you're not a bot". No audio file obtained. Stop this route; do not loop.
- Whisper small-model download: progressing in background — 259 MB on disk at 20:19 PST (large blob ~256 MB incomplete, ~55% of ~466 MB model). faster-whisper 1.2.1 installed.
- COMPOUND.md v0.1 drafted (descriptions-only, bias-separated).
- Whisper small model: COMPLETE 2026-11-26 ~20:20 PST — model.bin present, 464 MB, snapshots dir has README/config/model.bin/tokenizer/vocabulary. faster-whisper 1.2.1 ready. Remaining Whisper blocker is audio acquisition only.

## 2026-11-26 ~20:41 PST — FIRST REAL TRANSCRIPT ON FILE: video #1 (1 of 169)
- Browser task (cloud, Environment 1, 20:34–20:39 PST) returned the COMPLETE transcript of #1 CmJBFdpvS1s from YouTube's "Show transcript" panel: **768 segments, 0:03–1:55:03, 9 chapters**, English (auto-generated), 12,492 words.
- Chapters: 1 Introduction and context 0:00; 2 Reading Isaiah chapter 40 2:24; 3 Discussion on faith and Zion 7:28; 4 Drop Nation mission and funds 13:59; 5 Understanding vibration and sound 17:51; 6 Role of women in the exodus 33:33; 7 Ancient Maya texts and creation 39:42; 8 Midwife, patriarch, and law 53:12; 9 Prester John and historical analysis 1:03:24.
- Direct timedtext download FAILED (all 6 endpoint variants returned blank pages); the panel was the working route. A few long segments are truncated mid-word by the panel itself — reproduced as shown, never completed by guesswork. Spelling kept exactly as auto-captions show it.
- File saved: transcripts/001_CmJBFdpvS1s.txt (66,082 bytes, 808 lines), copied to repo/transcripts/001_CmJBFdpvS1s.txt. Segment count verified by grep: 768 timestamped lines, first 0:03, last 1:55:03.
- COVERAGE.md updated: transcribed 1/169 (0.6%), stubs 168. The earlier "~775 segments" estimate is corrected to 768.
- What video #1's transcript shows (summary only, no quoting): the first ~63 minutes are NOT about Prester John — Isaiah 40 reading, Drop Nation / GoFundMe ($25 → $60, $10K goal, $160 emergency pot for J St), a 432 Hz cymatics/water experiment, a segment by Camila/Camia on women in the Exodus, and a long Popol Vuh reading (Framer and Shaper). Prester John analysis starts only at 1:03:24 (chapter 9, ~52 min) and reads from a book on the legend: Catalan map, Prince Henry / Zurara, Bishop Hugh of Jabala, the Prester John letter, Genghis Khan, Marco Polo, Cathay/Tartaria, the Dum Diversas bull (1452), and the Andrews/Clan Ross genealogy thread. Books named in the audio include Behold a Pale Horse and Protocols of the Wise Men of Zion. This structure — long preamble, late myth segment — is a finding for how the series is built; do not assume other videos follow the same shape.
- NOT yet pushed to GitHub (repo visibility still reads public — re-check before pushing transcripts). The overnight cron (midnight, every 15 min) picks up from here: next videos in order, live-browser transcript route first, rotation tools second, Whisper when audio exists.
