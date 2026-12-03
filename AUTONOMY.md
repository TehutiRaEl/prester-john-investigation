# AUTONOMY.md — how this repo continues the investigation on its own

Written 2026-11-27, on Lord Ra L's question: "How is the investigation repo
supposed to be an autonomous repo in which can continue the investigation if
you're not building it autonomously?" The honest answer, as of this writing:

## What is true right now

- **This repo is not yet autonomous.** It is a complete, resumable record:
  the full playlist index, 35 real transcripts, descriptions, links, books,
  genealogy, maps inventory, the compound analysis, the harness, the skills,
  the Council, the legal team, the Wonder/Advocate pair, and the handoff
  instructions (HANDOFF.md) any AI can pick up and continue from. That is
  resumability, not autonomy. If the operator stops, the investigation stops.
- **The engine that does the work lives outside the repo.** The overnight
  extraction runs on the operator's runtime as a scheduled job
  (`prester-john-overnight-extraction`, every 15 minutes, working only
  12:00 AM–7:00 AM Pacific), reading PROGRESS.md and pushing batches back
  here. The repo holds the record; the operator's runtime holds the clock.

## What runs on its own inside the repo — starting now

- **`.github/workflows/autonomous-check.yml`** — a nightly workflow that
  runs on the repo itself, with no operator: it checks out the repo, runs
  `python3 harness/close_check.py`, and commits `harness/LEDGER.md` back
  if the render changed. If the close check fails, the workflow fails —
  that is the repo guarding its own discipline. Verified 2026-11-27:
  `close_check.py` runs from the repo root and exits 0.
- **The governance is wired into the engine, not just filed in it.** The
  overnight job's instructions now require, before any consequential
  output: the Council (six-part output), the tedious eye's five watches,
  Wonder first then Advocate, and the legal team on any legal matter. The
  wiring is in the job body and in HANDOFF.md, not only in the folders.

## What the repo cannot do on its own — the honest limit

- **Transcript capture cannot run in GitHub Actions.** YouTube blocks
  cloud IPs, and Actions runners are cloud IPs. The sandbox hit the same
  block, which is why captions come from the live browser's "Show
  transcript" panel and audio for Whisper cannot be downloaded here. No
  workflow in this repo can capture a transcript until a server-side route
  that YouTube does not block exists, or the founder provides audio files.
- **What the repo CAN do on its own:** close-check the ledger, re-render
  LEDGER.md, rebuild the compound from banked transcripts, regenerate the
  link lists, rebuild the genealogy tree from its data. Those are the
  automatable parts, and they are the ones wired into the workflow.

## What would make it fully autonomous

1. A transcript route that works from a server (unblocked), or audio files
   provided by the founder for the 5 uncaptioned videos and any video
   whose captions fail.
2. A workflow per automatable part (compound rebuild, link regen, tree
   rebuild), each committing its own output back, each guarded by the
   close check.
3. The capture engine moved from the operator's runtime into the repo's
   workflows once (1) exists — the repo then keeps its own clock.

Until then: the repo is the record and the rules; the operator's runtime is
the hands. Both are wired to the same governance, and the wiring is
verifiable — run `python3 harness/close_check.py` in the repo and it exits
0, or the repo fails its own check.
