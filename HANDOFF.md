# HANDOFF — Resume the Prester John investigation here

**Written:** 2026-11-27 ~10:00 PST. **Purpose:** any AI picking up this repo must be
able to continue exactly where the last one left off, WITHOUT re-reading
everything first. Read this file, then the files in the order below, then do
the next step. Do not re-derive the facts on this page — they were verified
on the dates stated.

## What this repo is

The systematic, evidence-first study of ONE playlist: **"Priest King Prester
John"** by **432 The Drop Radio** (@432thedropradio, `UCInS9NQEpFedHXP0lyuzPgQ`),
playlist ID `PLgUAWdp3QxDNQZIrxRcUsIg4w2bDn-rS1`.
169 videos, 471.1 hours, avg 167.3 min. The channel has 2,361 videos; the
other 2,192 do NOT belong here. Playlist membership is the boundary.
Repo: `TehutiRaEl/prester-john-investigation`, branch `main`.

## Where the investigation stands (2026-11-27 ~10:00 PST)

| Piece | State |
|---|---|
| Transcripts | **35 FULL** on file (#1, #4, #6–#15, #17–#28, #30–#40); **134 stubs** remain (marked NOT TRANSCRIBED). 5 videos verified to have NO captions: #2, #3, #5, #16, #29 — Whisper-from-audio is the only route for these. 129 videos' caption status unchecked. |
| Descriptions | **166/169 fetched** (165 with description text; #1's full text lives in `analysis/template_description_video001.md`). Still failed: **n=144, 145, 146 only.** |
| Links | 5,746 occurrences, 1,282 unique URLs, 568 domains (`analysis/all_links.md`, `analysis/link_stats.json`). **4,443 URLs arrived truncated with "..."** — flagged, never guessed or completed. |
| Books | 26 inventoried (`analysis/books/BOOKS.md`). **11 full public-domain texts in this repo** (American Nations 1836, Jasher, Jubilees, Kebra Nagast, Marco Polo vols 1–2, Enoch, Josephus, Parzival, Popol Vuh, Book of the Dead). 5 in-copyright works are flagged with sourced notes, NOT reproduced (notably *Behold a Pale Horse*, 1991). |
| Genealogy | 6 claimed lines + 478 segments (`analysis/genealogy/GENEALOGY.md`, `segments_index.md`); compare-and-contrast in `analysis/genealogy/COMPARE_CONTRAST.md`. **Family tree: 77 nodes, 84 edges** (`analysis/genealogy/FAMILY_TREE.md`, `tree.json`); 26 Verified / 53 Channel claim / 5 Unverified. **Timeline: 21 events**, each with who/what/when/where/why/how (`analysis/genealogy/TIMELINE.md`). Gaps and anomalies in `analysis/genealogy/GAPS.md` (M-1..M-12, A-1..A-12). |
| Maps | 45 images fetched with provenance (`analysis/maps/MAPS.md`, `analysis/maps/PROVENANCE.md`) — **the images themselves are NOT in this repo** (see Limits). Two corrections: the much-linked imgur image is a photo of an icon of Prophet David, not a map; the Hyborian War map is a modern fantasy map (Conan), presented by the host as real geography — recorded as a Channel claim. |
| Compound analysis | `analysis/COMPOUND.md` v0.2 (counts corrected 2026-11-27). Term-count / top-domain / format sections are STILL descriptions-only (147-description base). The transcript-based compound (25-video milestone, due at 35 banked) is NOT done. |
| Money plan + machine | `analysis/MONEY_PLAN.md` (one page, four lanes). The sellable machine package is a SEPARATE product and is NOT in this repo (`~/workspace/prester-john-machine/` in the operator's workspace). |

## Read order for a new AI

1. **This file** (state + next step).
2. **`PROGRESS.md`** (the run log — what each overnight run did, in reverse order; the top entry is the latest).
3. **`transcripts/COVERAGE.md`** (per-video caption/transcript status with segment counts).
4. **`analysis/COMPOUND.md`** (the running synthesis — remember it is still descriptions-only in places; see the header).
5. Then the workstream files for the job at hand: `analysis/books/`, `analysis/genealogy/`, `analysis/maps/`, `analysis/TRANSCRIPT_ROTATION.md` (transcript tool rotation).

## What is next (in order)

1. **Transcripts #41, #42, #43** (`2NdNs_5fZwU`, `Xt5CYelKLr8`, `l9I66MytixQ`), then continue in order through #169. Method: live-browser "Show transcript" panel first (panel PDF + verbatim tail text), then the rotation in `analysis/TRANSCRIPT_ROTATION.md`. Work happens ONLY **12:00 AM–7:00 AM Pacific nightly** (an overnight cron runs every 15 min in that window; outside it, do nothing). **Push each batch to GitHub as it lands** — never end-only. See `harness/PROOF.md` for why.
2. **Descriptions n=144, 145, 146** — the last three failed fetches.
3. **39 truncated Geni URLs** (`analysis/genealogy/CONFLICT_RESEARCH.md`) and **10 truncated map URLs** (`analysis/maps/MAPS.md`) — need a live browser to re-resolve. Never guess a truncated URL.
4. **Transcript-based compound** once the count reaches 50 — rebuild from transcript text, not descriptions.

## Standing rules (do not break these)

- **Bias separation is binding.** Every claim is tagged **Verified** (checked against a live source, with link) / **Channel claim** (what the channel says — recorded, not adopted) / **Inference** (labelled deduction) / **Unverified** (no check yet). Never adopt the channel's beliefs as fact. Never present emotional/narrative framing as fact.
- **Never invent transcript text.** A video without a real transcript stays NOT TRANSCRIBED. Real = YouTube captions pulled directly, or a Whisper run on real audio — each file headered with video ID, source, and date.
- **Never pay, never sign up, never enter a card** on any transcription tool or site.
- **Conflict principle (Mac, 2026-11-27):** a conflict in the genealogy does NOT mean the tree is wrong. It means real stuff happened and real life became a conflict — and nine times out of ten the record diverged because people got emotionally charged and changed things on purpose (Mac's analogy: the burning of the Library of Alexandria). Keep both sides of every fork. Research the real event behind the fork first, then the alteration (who changed the record, when, why) — motive is Inference unless a source states it.
- **Scope:** only Prester John material from this playlist. Nothing else goes in.
- **Harness loop (`harness/`):** every started item gets an owner and a verifiable close condition; work is delivered as it lands; a block gets exactly ONE question to the founder immediately — a self-invented wait is a question, not a block. Nothing ends a run with an open item unowned. Read `harness/STAGE.md` first (the stage is set by Mac, never by the AI). Run `python3 harness/close_check.py` — it must exit 0 before any reply claims the work done. `harness/ledger.json` is the truth; `harness/LEDGER.md` is generated from it, never edited by hand.

## Limits of this repo (know them before you trust it)

- **Text only.** The GitHub push route takes UTF-8 files only. The 45 map images and the 34 transcript panel PDFs (74 MB) are NOT in this repo — they live in the operator's local workspace (`analysis/maps/`, `analysis/panel_pdfs/`). No binary route exists through the connector; the routes that work are a real `git` push from a credentialed machine or GitHub web upload. Never use `gh auth login`, PATs, or tokens in chat.
- **The repo reads as PUBLIC** although Mac created it as private. Mac decided 2026-11-27: push regardless — visibility is not a gate. Do not hold work on it; do not "fix" it without his say-so.
- **Truncated links are the biggest blind spot.** 4,443 of 5,746 link occurrences arrived cut off. The genealogy's main source (Geni, 193 occurrences) cannot be checked from the record — every Geni-backed edge is Unverified until a live browser opens the profile.
- **Transcription is sandbox-blocked** for downloads (YouTube cloud-IP block + bot check). Captions come from the live browser only; audio for Whisper cannot be downloaded here. Mac was asked whether he can provide audio files himself — unanswered as of this writing.
- **Skills are procedures, not facts.** `skills/` holds twenty operating procedures copied from the operator's workspace (see `skills/README.md`). Following one does not make its content true about the world.
- **The Council governs this work.** `council/` holds the Charter v1.1, Spec v1.1, Tests, both reviews, and both result records. Before any consequential output, run the Council (the hybrid council — all eight lenses, one voice; just say "the Council", never list the seats). The six-part output shape is mandatory; the six nevers hold.
- **The legal team runs on any legal matter.** `legal-team/` holds the seven lenses, the founder's original prompt verbatim (`ORIGINAL_PROMPT.md`), and the activation prompt (`ACTIVATION_PROMPT.md`). Whole-team run order: Jurisdiction → Gatekeeper → Codex → Detective → Champion → Admiral (sea only) → All-Law. Every output carries, verbatim: "This is not legal advice. It is for educational purposes only, even if it is right." The legal team is not part of any Council; it stands on its own.
- **The tedious eye watches the discipline.** `skills/tedious-eye/` proves the discipline is applied, not just stored: the five watches, accountability with evidence, no assumption, the hallucination lobotomy, the Council invoked every time. Run it before any reply claims work done.

## Open questions for Mac (do not decide these yourself)

- Audio for Whisper (his own files/route vs. continued attempts)?
- Binary route for images + panel PDFs (git from a credentialed machine, or web upload)?
- Money plan decisions: pricing, demo playlist pick, first-buyer profile (`analysis/MONEY_PLAN.md`).
- Repo visibility: leave as-is (his decision stands) unless he says otherwise.
