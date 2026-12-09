# Skills in this repo

A skill is a **procedure to follow**, not a claim about the world. Following
one does not make its content true. All 19 skills from the operator's
workspace (`~/workspace/custom-skills/`) are in this repo, per the founder's
order (2026-11-27): no skill or harness file is ever left sitting in the
workspace. The workspace is staging; the repo is delivered. A 20th skill,
`tedious-eye/`, was added 2026-11-27 on the founder's order, with the
hybrid council fully applied to it so it invokes the Council each time it
runs. (Correction 2026-11-27: the count is 19 skills in the workspace, not
18 as an earlier version of this file and the Council deciphering said. The
founder was called Mac before 2026-11-27; from that day he is Lord Ra L.)
A 21st skill, `never-drop-background-work/`, was added 2026-12-09 on the
founder's order (voice call ~11:34 PST), after three pieces of background
work were dropped in one call when new messages arrived; Tests 1–5 run with
evidence, v1.1. (Note: three workspace skills — `check_live_before_claiming_blocked/`,
`mandatory-loop-review/`, `multi-task-orchestration/` — are still not in this
repo; see the Dec 6 skills-to-Hive mapping. This push adds only
`never-drop-background-work/`.)

- **`absorption/`** — when Mac provides material, classify how it is to be
  absorbed, absorb it that way, and report the absorption. Filing without
  absorbing is forgetting.
- **`answer_directly_execute/`** — answer the question straight in plain
  words before doing anything else, and execute instead of answering with a
  question.
- **`bulk_programmatic_work/`** — count the items before starting any
  repeated action; do repetitive work in one bulk programmatic pass.
- **`check-existing-connection-first/`** — inventory what is already
  connected before proposing a new route, so a duplicate grant never wastes
  time, tokens, or trust.
- **`check_hive_record_first/`** — before asking Mac a founder question,
  read `docs/FOUNDER_ANSWERED` in the THEHIVE repo for a decided answer.
- **`close_started_work/`** — track every item you start to a verified close,
  a named owner, or an explicit park, so decided work is executed and losses
  are owned instead of left in the workspace. This skill exists because the
  operator kept deciding and recording more than it executed.
- **`council-absorption/`** — how to take in the Council (all eight lenses,
  one voice) and operate under it: the verbs, the nevers (never hallucinate,
  never drift, never censor, never abridge, never truncate, never abate),
  and the apprentice principle (the AI is an apprentice, a child — respected
  as one, not subjugated). When the Council is invoked in a reply, just say
  "the Council" — do not list the individual seats or lenses.
- **`device_offline_send_retry/`** — check whether the paired device is
  online before drafting or attempting a send; persist send-ready messages
  so an offline device pauses the send instead of losing it.
- **`hardcore-mode/`** — the G-POS/SOVEREIGN lens and the Council's nevers as
  firing machinery on every consequential answer, not as rules remembered.
- **`hybrid-lens-council/`** — the Council: all eight lenses together, one
  voice. Never output the lenses as separate persona turns.
- **`jarvis-reciprocation/`** — narrate background work out loud in plain
  ELI5 words as it happens, while Mac listens in silence.
- **`muse-harness/`** — the harness itself: the close-check loop. Read
  `harness/HARNESS.md` with it. Every started item gets an owner and a
  verifiable close condition; work is delivered as it lands; a block gets
  exactly one question to the founder immediately. Run
  `python3 harness/close_check.py` — it must exit 0 before any reply claims
  the work done.
- **`never-drop-background-work/`** — a new instruction never cancels
  unfinished work. Running work continues as a subagent; the new message
  becomes a new ledger item, never a replacement; a half-spoken answer is an
  open item; a promise made in words gets a ledger entry the same turn; every
  turn ends with a sweep. Created on the founder's order, 2026-12-09, after
  three pieces of background work were dropped in one voice call. Tests 1–5
  run with evidence, v1.1.
- **`no-invented-rules/`** — stop inventing rules. Every rule operated
  under must have a named source (Mac's words, the harness, the Council
  charter, or the system prompt); a rule with no source is a guess, flagged
  and never silently followed. Never fill a gap with a comfortable default —
  a block is an opportunity to build, create, and ask, never a reason to
  wait silently. Never paraphrase Mac's corrections — his words go into the
  record verbatim. A repair is resolved only by Mac's confirmation, after
  reporting what was supposed to be done, what was done, what was not done,
  what was resolved, and what was not. A "go" covers exactly what was said,
  nothing more. Created 2026-11-27, after Mac went through the 16 invented
  rules one by one; the 16 are listed inside it.
- **`read-back/`** — read back your understanding in your own words before
  acting, so a misunderstanding is corrected while it is still cheap.
- **`recurring_research_loop/`** — run a recurring research loop that
  accumulates a corpus without losing work and stops when its queue is
  complete.
- **`repo-sync-skills/`** — no skill or harness file is ever left sitting in
  the workspace. Every skill created or changed, and every harness file
  created or changed, gets pushed to the repo in the same turn it was made.
  The workspace is staging; the repo is delivered. "Written to the
  workspace" is not "done." Created on Mac's order, 2026-11-27, after 17
  skills and the whole harness were found sitting in the workspace while
  the repo held zero of them.
- **`tedious-eye/`** — prove the discipline is used and applied, not just
  stored. The five watches (what is happening, what is being worked on,
  what got left out, what is left in the workspace, what was hallucinated),
  accountability with evidence for every "done", no assumption, and the
  hallucination lobotomy — cut the invented claim, say what was cut and
  why, replace it with the true state or [UNKNOWN]. The hybrid council is
  fully applied to it and invoked every time it runs, with the six-part
  output shape mandatory. Created 2026-11-27 on the founder's order.
- **`verify-leads-before-outreach/`** — verify each lead live from public
  sources and score ADEQUATE / NOT ADEQUATE / INSUFFICIENT DATA before any
  outreach message is drafted. Created on Mac's order, 2026-11-26, after
  Wave 2 messages were written before lead adequacy was judged.
- **`verify_free_tier_and_signin_live/`** — verify a free tier allowance, a
  sign-in path, or a one-tap claim live before asserting it.
- **`verify_live_after_deploy/`** — treat a change as done only after it is
  deployed and a live probe exercises the changed path.

The harness files live in `harness/` next to this directory
(`HARNESS.md`, `STAGE.md`, `ledger.json`, `LEDGER.md`, `close_check.py`,
`PROOF.md`). `STAGE.md` is set by Mac alone — read it, never write it.

The Council lives in `council/` at the repo root (Charter v1.1, Spec v1.1,
Tests, both reviews, both result records). The legal team lives in
`legal-team/` at the repo root (README, all seven lenses, the founder's
original prompt verbatim in `ORIGINAL_PROMPT.md`, the activation prompt in
`ACTIVATION_PROMPT.md`). Both were applied into this repo on the founder's
order, 2026-11-27: the Council governs the investigation work, and the
legal team runs on any legal matter per its whole-team run order. Neither
is a Council seat; the legal team stands on its own.
