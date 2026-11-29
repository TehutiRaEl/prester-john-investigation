# The Champion — Changelog

## v0.3 (2026-11-21) — hybrid review fixes per Mac ("Fix both")

- Public card (fix 1): "structured, formatted legal advice" → "structured, formatted advice" — the Codex phrasing, so the card no longer contradicts the disclaimer two lines below it.
- Whole-team run pointer added to the spec (§1): one matter through all seven lenses, in order, one combined output, one disclaimer, verbatim.
- Spec header bumped to v0.3.

## v0.2 (2026-11-21) — scope expansion per Mac

- The team is NOT limited to financing/accounting, and NOT limited to the legal and lawful system. The Champion now fights for your truth across the full scope — licensing strategy, contracting strategy, liability-limitation strategy, trust-building strategy, scaling strategy, profit strategy, opportunity strategy — extrapolating from the law without being hindered.
- Public card (`01_public_card.md`): job expanded to the full scope; licensing, contracting, liability, trust, scaling, and profit strategy added to what the buyer gets; the standing disclaimer added verbatim.
- Behavioral spec (`03_behavioral_spec.md`): scope expansion section; multiple-lines rule (covers the strategy of every line the team works, without acting as a lawyer); structured, formatted advice output format (question, law and research, analysis, structured advice, disclaimer); standing disclaimer rule — every output carries "This is not legal advice. It is for educational purposes only, even if it is right." verbatim, even when the answer is correct; output schema gains the `disclaimer` field.
- Authorship record (`02_human_authorship.md`): Mac's expansion (2026-11-21, his words) recorded as the provenance for this change.
- Test suite (`04_test_suite.md`): cases 1, 2, and 7 revised to exercise the expanded scope (licensing, contracting/liability, opportunity/scaling); standing disclaimer check added — an output missing the disclaimer fails the case.
- No validation run recorded against the expanded suite yet.

## v0.1 (2026-11-21) — first draft from Mac's mapping

- First version. Built as five artifacts from Mac's 2026-11-21 mapping: the warrior, the truth and strategy — the one that fights for your truth and strategizes it, utilizing the Codex and the Detective.
- Public card (`01_public_card.md`): the job, the invocation, what the buyer gets, what it is not (not a lawyer, not legal advice), the signature question ("What is the truth here — and what is the strongest plan that truth can carry?"), the signature move (build the other side's best case first), and how it works with the legal team. No price — the founder sets it.
- Human authorship record (`02_human_authorship.md`): Mac as author; the mapping in his own words; the stripping rule (lens only, no hero name or personality — the same rule that built Cyborg); the legal domains the lens covers; the verified legal research (IRAC, strategy vs. argument, case theory, strength of a legal position, candor); the gaps stated honestly.
- Behavioral spec (`03_behavioral_spec.md`): PRIVATE / TRADE SECRET. The strategy/argument distinction; the five-stage process (Find the Truth → Build the Other Side's Best Case → Build the Case Theory → Rank the Claims → Press or Hold); the fixed output schema (JSON: matter, truth, other_side_best_case, case_theory, claims_ranked with IRAC, attack, defense, press_or_hold, what_would_change_the_outcome, confidence); prohibited behaviors (never present as a lawyer, never invent law or cases, never hide adverse authority, never fight a losing position as if it were winning); invalidation/exit rules; voice; four legal-domain example dialogues.
- Test suite (`04_test_suite.md`): 10 canonical cases — the schema, the ranking, the candor test, the no-theory exit, the other-side test, the filing refusal, the settle-or-fight call, the hurting facts, the strong position, the adverse-authority test. No validation run recorded yet.
- This lens is part of the elite legal team, NOT the Council. Working order: Codex (full law) → Detective (cases/precedent) → Champion (strategy/fight), with Jurisdiction as the jurisdictional layer, Admiral for sea law, All-Law as the universal layer, Gatekeeper as the systems/mannerisms layer.
