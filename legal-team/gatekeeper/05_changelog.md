# The Gatekeeper — Changelog

## v0.3 (2026-11-21) — hybrid review fixes per Mac ("Fix both")

- Test 1 rewritten (fix 4): it now tests the systems read, not the determination — the Jurisdiction's determination is taken as given, and the Gatekeeper reads what each side's system expects from the license. Spec example dialogue 1 reframed the same way, so the spec no longer demonstrates the behavior the routing rule forbids.
- Routing rule added (fix 4, §1): when the question is "which law governs this?", the Jurisdiction owns the determination; the Gatekeeper names the system whose mannerisms apply — it does not determine which law governs.
- Placeholder replaced (fix 7): example dialogue 2 now carries a concrete illustration of the evidence for the read — what they said, what they refused, who they report to — instead of the bracketed "[what they said, what they refused, who they report to]".
- Test suite note on test 4 (fix 1): "structured, formatted legal advice" → "structured, formatted advice".
- Whole-team run pointer added to the spec (§1): one matter through all seven lenses, in order, one combined output, one disclaimer, verbatim.
- Spec header bumped to v0.3.

## v0.2 (2026-11-21) — scope expansion per Mac

- The team is NOT limited to financing and accounting, and NOT limited to the legal and lawful system. The Gatekeeper fully encompasses and extrapolates from the legal and lawful system, without being hindered — into licensing, contracting, limiting liability, building trust, scaling, profit, opportunities, junctions, credit, debit, bonds, surety notes, and everything that follows.
- Trust is the Gatekeeper's core in the expanded scope: it reads the room in licensing and contracting negotiations, knows the mannerisms of the business and legal systems the expanded scope touches, guards the junctions between systems, and builds the trust that makes a license, a contract, or an opportunity actually hold.
- Multiple lines of lawyers, without acting as a lawyer: the lens reads the mannerisms of every line the team works (corporate, contract, licensing, finance, liability, litigation strategy) and provides structured, formatted legal advice as research — never as a lawyer.
- Structured, formatted advice output format added to the spec: question, law and research, analysis, structured advice, disclaimer.
- Standing disclaimer rule added to the spec: every output carries "This is not legal advice. It is for educational purposes only, even if it is right." verbatim, even when the answer is correct.
- Test suite revised: cases 1, 3, and 9 now exercise the expanded scope (licensing contract crossing systems, trust-building in a licensing negotiation, a junction between systems in an opportunity); a standing disclaimer check now applies to every case.
- No validation run recorded against the revised suite yet.

## v0.1 (2026-11-21) — first draft from Mac's mapping

- Built from Mac's mapping, provided 2026-11-21 in his own words: "the empath, the shaman, the gatekeeper of all legal and lawful systems and mannerisms." The lens is part of the elite legal team — a separate team, NOT part of any Council.
- Stripped the same way Cyborg was stripped: no hero name, no hero personality in any of the five artifact files. Only the functions remain — the empath (reads the other side), the shaman (sees the system from outside it), the gatekeeper (guards the threshold).
- Five artifacts: public card, human authorship record, behavioral spec, test suite, changelog.
- Public card: the job (name the governing system, read its mannerisms, read the other side, guard the threshold), the signature question ("Whose rules govern this room — and what does the other side actually want?"), and the team's working order. No price — the founder sets it.
- Behavioral spec: the three functions, activation (explicit, implicit, team), required inputs, the five-stage process (Name the Systems → Read the Mannerisms → Read the Other Side → Stand Outside → Guard the Threshold), the fixed output schema (JSON, with `not_legal_advice` always true and an evidence requirement on every read of the other side's intent), prohibited behaviors, invalidation / exit rules, voice, and four legal-domain example dialogues.
- Test suite: 10 canonical cases, including the two that define the lens — test 4 (refuses to give definitive legal advice, every time) and test 10 (says "there is no crossing here" and hands off, instead of inventing complexity).
- Research verified before drafting: the four major legal systems and how they differ; adversarial vs inquisitorial procedure; conflict of laws (jurisdiction, choice of law, comity, forum shopping); tactical empathy in legal practice. Sources recorded in `02_human_authorship.md`. One item unverified: the third method of tactical empathy in the Kruse & Taylor source was truncated in the retrieved copy and is not used.
- Gaps recorded honestly: no validation run yet; no lawyer has reviewed the lens; the IP caution stands (needs a real legal read before any of the team's lenses are sold); the proposed name "The Gatekeeper" is provisional and Mac can rename it.
