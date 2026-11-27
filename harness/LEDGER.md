# HARNESS LEDGER — open / closed items

> GENERATED from `ledger.json` by `close_check.py`. Do not edit by hand —
> edit `ledger.json` and re-run the script. `ledger.json` is the truth.

Updated: 2026-11-27T10:13:00-08:00 — version 1

## IN_PROGRESS (2)

- **pj-maps** — All maps the channel host found, into the repo as images
  - Owner: subagent c9a23193-75d4-48b9-bdee-e35b403fcb30
  - Close condition: MAPS.md inventory + images fetched with provenance staged in workspace analysis/maps/ AND binary route to GitHub resolved, or blocker reported precisely
  - Next step: Wait for subagent report; then follow-up push to repo (or Mac decision on binary route)
  - Updated: 2026-11-27
- **pj-transcription** — Transcribe all 169 Prester John videos (YouTube captions first, Whisper fallback)
  - Owner: cron prester-john-overnight-extraction (00:00-07:00 PST nightly, every 15 min)
  - Close condition: 169/169 transcripts verified on file, each headered with video ID, source, date
  - Next step: Next midnight run continues at video #41. 5 videos (#002, #003, #005, #016, #029) have no captions — Whisper needs audio; the audio question was put to Mac (he could provide audio files himself) and is unanswered.
  - Updated: 2026-11-27

## BLOCKED (1)

- **pj-compound** — Compound analysis: myth deciphered from transcript text, bias-separated, direct/indirect sources, quantitative analysis
  - Owner: parent agent (Prester John side chat)
  - Close condition: COMPOUND.md updated from transcript text (25-video milestone due at 35 banked)
  - Next step: Build transcript-based compound once more transcripts bank
  - Blocked: Dependency: needs transcript text, not descriptions; 35/169 banked so far
  - Unblocker: pj-transcription reaching 50 transcripts
  - Updated: 2026-11-27

## CLOSED (9)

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

