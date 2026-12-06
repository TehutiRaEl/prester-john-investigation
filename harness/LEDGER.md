# HARNESS LEDGER — open / closed items

> GENERATED from `ledger.json` by `close_check.py`. Do not edit by hand —
> edit `ledger.json` and re-run the script. `ledger.json` is the truth.

Updated: 2026-11-29 — version 1

## IN_PROGRESS (7)

- **pj-signin-bleed** — 'Sign in' UI bleed in #047/#048/#051-#062 transcripts — cleanup pass
  - Owner: cron prester-john-overnight-extraction (00:00-07:00 PST nightly, every 15 min)
  - Close condition: Trailing 'Sign in' tokens stripped from #047/#048/#051/#052/#053/#054/#055/#056/#057/#058/#059/#060/#061/#062 (and any other built file that has them), verified against the source PDFs, with per-file before/after counts recorded in PROGRESS.md
  - Next step: Cleanup script in a later run: strip trailing "Sign in" tokens at page-break intervals, verified against source PDFs, per-file before/after counts. Covers #047 (30), #048 (29), #049 (1), #051 (25), #052 (24), #053 (26), #054 (22), #055 (31), #056 (38), #057 (40), #058 (41), #059 (42), #060 (46), #061 (43), #062 (25), #063 (39), #064 (39), #065 (37) = 578 total in segments. Corroborated strips done: #47 2:20:19, #51 1:58:08, #53 ch31/ch37 headings, #54 ch4 heading, #57 ch13 heading, #60 ch14 heading, #62 ch16 heading, #64 ch78/ch87/ch96 headings, #65 ch2/ch33 headings. Second form: no-space joins (#049 'let thisSign in', #061 3:07:19 'areSign in created') — cleanup must handle both forms.
  - Updated: 2026-11-29
- **pj-maps** — All maps the channel host found, into the repo as images
  - Owner: subagent c9a23193-75d4-48b9-bdee-e35b403fcb30
  - Close condition: MAPS.md inventory + images fetched with provenance staged in workspace analysis/maps/ AND binary route to GitHub resolved, or blocker reported precisely
  - Next step: Wait for subagent report; then follow-up push to repo (or Mac decision on binary route)
  - Updated: 2026-11-27
- **pj-transcription** — Transcribe all 169 Prester John videos (YouTube captions first, Whisper fallback)
  - Owner: cron prester-john-overnight-extraction (00:00-07:00 PST nightly, every 15 min)
  - Close condition: 169/169 transcripts verified on file, each headered with video ID, source, date
  - Next step: #60-62 FULL (1535/1374/780); #63-65 PARTIAL (tails + chapter lists REJECTED, clean re-reads delegated in task c3c6d848); #66-68 delegated in the same task; push parked (no answer from Lord Ra L to the ~02:40 PST question); 57 full + 3 partial / 169. Next compound milestone at 75 transcripts.
  - Blocked: PUSH BLOCKED 2026-11-29 ~02:40 PST by a system execution-risk check on the workspace files — no copy into repo/ and no push without Lord Ra L's say-so; ONE question asked in the Prester John side chat that run; side chat re-read 2026-11-29 ~03:10 PST — no answer yet, not re-asked. Capture continues (tails task for #51-#53 delegated ~03:40 PST).
  - Updated: 2026-11-29
- **pj-tedious-eye** — Tedious-eye skill: prove the discipline is applied, not just stored (Lord Ra L 2026-11-27)
  - Owner: parent agent (Prester John side chat)
  - Close condition: SKILL.md written at ~/workspace/custom-skills/tedious-eye/ AND self-tested on its own creation (five watches run, close_check.py exit 0) AND folded into the machine package AND pushed to the repo's skills/ AND verified on GitHub by read-back
  - Next step: Push route VERIFIED WORKING 2026-11-27 ~00:30 PST (push_files to main succeeded, commit 86f2e608); retry the staged push and verify by read-back
  - Unblocker: Re-selecting the repo was tried 2026-11-27 ~12:20 PST and did NOT restore write access. Unblocker now unknown — needs App permission/installation diagnosis (not a retry).
  - Updated: 2026-11-27
- **pj-wire-council-legal-lenses** — Wire the Council + legal team + Wonder/Advocate pair INTO the investigation repo and the overnight engine (Lord Ra L 2026-11-27)
  - Owner: parent agent (Prester John side chat)
  - Close condition: Council (7 files) + legal team (51 files) + Wonder/Advocate specs (10 files) + tedious-eye staged in repo AND cron body updated with the governance section AND repo README/HANDOFF/skills README wired AND pushed to GitHub AND verified by read-back
  - Next step: Push route VERIFIED WORKING 2026-11-27 ~00:30 PST (push_files to main succeeded, commit 86f2e608); retry the staged push and verify by read-back
  - Unblocker: Re-selecting the repo was tried 2026-11-27 ~12:20 PST and did NOT restore write access. Unblocker now unknown — needs App permission/installation diagnosis (not a retry).
  - Updated: 2026-11-27
- **pj-repo-autonomy** — Make the investigation repo autonomous: AUTONOMY.md + nightly close-check workflow (Lord Ra L 2026-11-27)
  - Owner: parent agent (Prester John side chat)
  - Close condition: AUTONOMY.md + .github/workflows/autonomous-check.yml staged in repo AND close_check.py verified exit 0 from the repo root AND pushed to GitHub AND verified by read-back
  - Next step: Push route VERIFIED WORKING 2026-11-27 ~00:30 PST (push_files to main succeeded, commit 86f2e608); retry the staged push and verify by read-back
  - Unblocker: Re-selecting the repo was tried 2026-11-27 ~12:20 PST and did NOT restore write access. Unblocker now unknown — needs App permission/installation diagnosis (not a retry).
  - Updated: 2026-11-27
- **pj-report-063-065-missing** — Missing browser report for task 725ddd39 (#63-#65 + #60-#62 re-reads)
  - Owner: cron prester-john-overnight-extraction (00:00-07:00 PST nightly, every 15 min)
  - Close condition: The 04:31-04:42 task's record stands complete on the surviving artifacts (repair script tail notes + grep checks + reread JSONs + PDFs), or the report is recovered
  - Next step: No reconstruction attempted — the tail/chapter rejections are fully evidenced in analysis/repair_063_065.py + PROGRESS.md + COVERAGE.md; revisit only if a later run needs the report's chapter/title details.
  - Updated: 2026-11-29

## CLOSED (15)

- **pj-push-everything** — Push all Prester John workspace research into TehutiRaEl/prester-john-investigation
  - Owner: subagent 35202911-c2db-47f5-85e4-2614a23c3cbc (push agent)
  - Close condition: All workspace research files verified present on GitHub main
  - Evidence: 6 sequential commits, head 3f415e850b38627a3e2d7e43d8837ea3c97a1f59, 309 files, 6,667,926 bytes; verified by parent via list_commits and get_file_contents 2026-11-27. 34 panel PDFs omitted (binary, push tool is UTF-8 only) — remain in local workspace.
  - Updated: 2026-11-27
- **pj-books-genealogy** — All books the channel host used, fully transcribed where lawful, plus genealogy extraction and compare-and-contrast, into the repo
  - Owner: subagent 45b1dd9b-7f46-4332-8ee9-8bb77cabf3f9
  - Close condition: BOOKS.md inventory + full texts (public domain) / flagged summaries (in-copyright) + GENEALOGY.md + COMPARE_CONTRAST.md staged in workspace analysis/
  - Evidence: Staged in workspace; pushed to repo in 8 sequential commits, head bb52a845, 39 files, 15,067,416 bytes, verified byte-for-byte by agent 2026-11-27.
  - Updated: 2026-11-27
- **pj-compound** — Compound analysis: myth deciphered from transcript text, bias-separated, direct/indirect sources, quantitative analysis
  - Owner: parent agent (Prester John side chat)
  - Close condition: COMPOUND.md updated from transcript text (25-video milestone due at 35 banked)
  - Next step: Next compound milestone at 50 transcripts; myth-deciphering synthesis and repo push are Lord Ra L's decision (asked 2026-11-28).
  - Evidence: analysis/COMPOUND.md v1.0 (816 lines, 2026-11-28), first transcript-based compound from all 38 banked transcripts (27,620 segments, 492,974 segment-words); claims verified against transcript files before delivery; delivered to Lord Ra L in the Prester John side chat 2026-11-28 morning. NOTE: v1.0 is workspace-only, NOT in the repo (wiring push blocked by GitHub App 403).
  - Updated: 2026-11-28
- **harness-build** — Build Mac's own harness from the Grok document + conversation around it
  - Owner: subagent f4c4d6fb-de39-45f9-a5e9-c686dd618f01 (this build)
  - Close condition: HARNESS.md + STAGE.md + ledger.json + close_check.py + PROOF.md + muse-harness skill delivered to parent and reported to Mac
  - Evidence: Delivered to parent agent 2026-11-27: HARNESS.md, STAGE.md, ledger.json, close_check.py, PROOF.md, muse-harness SKILL.md; close_check.py passes (exit 0).
  - Updated: 2026-11-27
- **harness-cron-fix** — Add the close-check step and per-batch push rule to the Prester John overnight cron body
  - Owner: parent agent (Prester John side chat)
  - Close condition: Cron body updated via cron.view + cron.update, verified by cron.view
  - Evidence: Cron body updated + verified by parent via cron.view -> cron.update -> cron.view, 2026-11-27 ~09:38 PST (per-batch push, harness close-check, visibility gate removed, counts/rotation corrected).
  - Updated: 2026-11-27
- **harness-main-chat-answer** — Main chat answers Mac's harness question ('do you keep doing that because you don't have your own harness?')
  - Owner: main chat agent
  - Close condition: Answer delivered in the main chat
  - Evidence: Main chat answered 2026-11-27 ~09:33 PST (turn ef00e56e-3089-4be2-8b9f-46ac9ec00d97): yes — shelf of rules, not a machine; the fix is defaults (push-after-every-batch, block-escalates-immediately, no-unclosed-work). Folded into HARNESS.md section 1.
  - Updated: 2026-11-27
- **pj-handoff-package** — Repo handoff package: HANDOFF.md + skills + harness into TehutiRaEl/prester-john-investigation so any AI can resume
  - Owner: subagent 5cf6b7d5-ddab-468d-b3fe-05d7e168bc49 (handoff agent)
  - Close condition: HANDOFF.md + skills/ (3 skills + README) + harness/ (6 files) pushed to repo main and verified on GitHub
  - Evidence: 2 commits on main: cc85690b (11 files, 69,756 bytes) and 7e425f1e (ledger close); verified by agent via list_commits + blob SHA match (HANDOFF.md c57cf3ee…); repo head 7e425f1e. Live-ledger entry added by parent 2026-11-27 after the agent flagged it missing here.
  - Updated: 2026-11-27
- **pj-repo-sync-skill** — Internal skill: every skill/harness created or changed gets a ledger entry + repo push the same turn, never left in workspace
  - Owner: parent agent (Prester John side chat)
  - Close condition: SKILL.md written at ~/workspace/custom-skills/repo-sync-skills/ AND pushed to the repo's skills/ AND verified on GitHub
  - Evidence: SKILL.md written at ~/workspace/custom-skills/repo-sync-skills/; pushed to repo in commit 90eb2bd6 with updated skills/README.md + live harness/ledger.json + harness/LEDGER.md (4 files, 18,938 bytes); verified by agent via list_commits + blob SHA match (SKILL.md a0a43c32…); repo head 90eb2bd6. Sync record now 21 entries.
  - Updated: 2026-11-27
- **pj-no-invented-rules-skill** — Internal skill no-invented-rules: every rule cites its source, corrections quoted verbatim, repairs confirmed only by Mac
  - Owner: parent agent (Prester John side chat)
  - Close condition: SKILL.md written at ~/workspace/custom-skills/no-invented-rules/ AND pushed to the repo's skills/ AND verified on GitHub
  - Evidence: SKILL.md written at ~/workspace/custom-skills/no-invented-rules/; pushed to repo in commit 9b1750f5 (2 files, with skills/README.md), verified by agent via list_commits + blob SHA match (2cba9dc5…). Repo head then moved to efd6191c (another writer pushed the remaining 14 skills); parent verified head + skills/README.md at head lists all 18 skills.
  - Updated: 2026-11-27
- **pj-push-all-skills** — Push all 18 custom skills + current harness files into TehutiRaEl/prester-john-investigation (Mac's order: no skill/harness file left in workspace)
  - Owner: subagent dc4ebc0c-896d-4e83-9dec-d4ab97358fc9 (skill+harness push)
  - Close condition: All 18 skills' SKILL.md + HARNESS.md, LEDGER.md, PROOF.md, STAGE.md, close_check.py, ledger.json present in repo main, verified by blob SHA read-back
  - Evidence: Pushed to repo main in commit efd6191c1053f39b941d9c4f21fd8f5a42e23f0b (17 files: 14 skills + skills/README.md + harness/LEDGER.md + harness/ledger.json); verified by agent via blob SHA read-back — all 17 MATCH; repo head efd6191c.
  - Updated: 2026-11-27
- **no-invented-rules-delete-16** — Delete all 16 invented rules per the Council deciphering (Mac 2026-11-27)
  - Owner: parent (main chat)
  - Close condition: All 16 rules marked DELETED in no-invented-rules SKILL.md with source cited, deciphering saved verbatim, both pushed to repo and verified by read-back
  - Evidence: Commit f20ef0b5d4600b54857dabf1d6c61141f6c69692 on main: skills/no-invented-rules/SKILL.md (18 occurrences of DELETED, byte-identical) + skills/no-invented-rules/DECIPHERING.md (new, byte-identical). Workspace grep found no other live instances; cron body already fixed.
  - Updated: None
- **pj-compound-v2** — None
  - Owner: compound subagent via this cron
  - Close condition: COMPOUND v2.0 reviewed and promoted to analysis/COMPOUND.md, with a 'Corrections to v1.0' section and counts from the 51 transcripts.
  - Evidence: Reviewed 2026-11-29 ~04:05-04:15 PST by this cron: counts re-verified against the 51 files (segments 40,330, words 702,279, chapters 975, hours 92.7 reproduce exactly from analysis/term_counts_v2.json; 20+ quoted timestamps checked verbatim in the files). ONE real error found and fixed: 'Tangu' 75 hits/5 files -> 83 hits/8 files (the draft had missed #51, #55, #56). Seam-fill staleness fixed (#55 1001->1006, #56 1288->1290, totals 40,337 segments / 702,456 words, Dragon 741). Promoted to analysis/COMPOUND.md (1,408 lines); v1.0 archived as analysis/COMPOUND_v1.0.md; pre-review draft preserved as analysis/COMPOUND_v2_DRAFT.md. Review note recorded at the top of COMPOUND.md.
  - Updated: 2026-11-29
- **pj-seam-holes-055-056** — None
  - Owner: this cron
  - Close condition: Seam holes filled from the follow-up panel re-reads, or recorded as genuine gaps with evidence; #55/#56 counts updated.
  - Evidence: Seam fills banked from browser task a65ad490 (ran 2026-11-29 03:44-03:53 PST): #55 +5 segments (2:13:43-2:14:13) -> 1006; #56 +2 segments (2:55:15, 2:55:25) -> 1290. Verified by grep: counts match headers, 0 timestamp decreases, SEAM FILLED notes in the transcript headers, seam gaps gone from the gap lists (#55 gaps now 4, #56 now 12). Script analysis/fill_seam_055_056.py ran clean; seam JSONs analysis/tails/055_seam.json, 056_seam.json. COVERAGE.md entries updated to FILLED.
  - Updated: 2026-11-29
- **pj-seam-holes-058-059** — None
  - Owner: this cron
  - Close condition: Seam holes filled from the follow-up panel re-reads, or recorded as genuine gaps with evidence; #58/#59 counts updated.
  - Next step: DONE — seams filled and corroborated 2026-11-29 ~04:30 PST.
  - Evidence: fill_seam_058_059.py ran clean (exit 0): #58 1418+14=1432 segs (3:24:12-3:25:54; 3:24:04 overlap matches the file exactly; re-read confirms the 8 finals 3:26:03-3:26:55 verbatim, 3:25:55 NOT re-read); #59 1387+16=1403 segs (3:16:02-3:17:58; 3:15:55 overlap and 3:18:08 boundary match exactly; re-read confirms the 6 finals 3:18:16-3:18:57 verbatim, 3:18:32 a truncation of the banked text which is fuller and stands). Verified by grep: counts match headers, 0 decreases, SEAM FILLED notes in headers, seam gaps gone from computed gap lists, footers at end. Last segments 3:26:55 and 3:18:57 now independently corroborated by the second browser run.
  - Updated: 2026-11-29
- **pj-tail-re-read-060-061-062** — None
  - Owner: this cron
  - Close condition: Tails appended from the clean re-reads and #60/#61/#62 files TRANSCRIBED, or the tail holes recorded as genuine gaps with evidence.
  - Next step: DONE — #60/#61/#62 FULL.
  - Evidence: Clean re-reads banked 2026-11-29 ~05:01-05:14 PST: overlap verified by analysis/overlap_reread_060_062.py (#060 anchor 3:36:32 EXACT, 3 pre-anchor MISSING not used; #061 anchor 3:07:28 EXACT; #062 anchor 1:44:04 EXACT); append script ran clean (exit 0) — #60 1510+25=1535 (0:03-3:40:18), #61 1347+27=1374 (0:01-3:13:28), #62 764+16=780 (0:01-1:46:12); all TRANSCRIBED, verified by grep (counts match headers, 0 PARTIAL, footers at end). REJECTED tail JSONs (060/061/062_tail.json) not used.
  - Updated: 2026-11-29

