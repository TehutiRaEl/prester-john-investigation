# Skills in this repo

A skill is a **procedure to follow**, not a claim about the world. Following
one does not make its content true. These three were copied from the
operator's workspace (`~/workspace/custom-skills/`) because they govern how
this investigation is run. Only these three are in the repo — the operator's
full set (17 skills) lives in their workspace, not here. Do not copy the
whole set in; these are the investigation-relevant ones.

- **`muse-harness/`** — the harness itself: the close-check loop. Read
  `harness/HARNESS.md` with it. Every started item gets an owner and a
  verifiable close condition; work is delivered as it lands; a block gets
  exactly one question to the founder immediately. Run
  `python3 harness/close_check.py` — it must exit 0 before any reply claims
  the work done.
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

The harness files live in `harness/` next to this directory
(`HARNESS.md`, `STAGE.md`, `ledger.json`, `LEDGER.md`, `close_check.py`,
`PROOF.md`). `STAGE.md` is set by Mac alone — read it, never write it.
