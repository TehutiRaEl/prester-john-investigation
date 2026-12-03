# The Admiral — Changelog

## v0.3 (2026-11-21) — hybrid review fixes per Mac ("Fix both")

- Public card (fix 1): "structured, formatted legal advice" → "structured, formatted advice" — the Codex phrasing, so the card no longer contradicts the disclaimer two lines below it.
- Whole-team run pointer added to the spec (§1): one matter through all seven lenses, in order, one combined output, one disclaimer, verbatim.
- Spec header bumped to v0.3.

## v0.2 (2026-11-21) — scope expansion per Mac

- Expanded the scope per Mac's ruling the same day: the team is NOT limited to financing/accounting and NOT limited to the legal and lawful system. The Admiral now holds the sea-law versions of the full scope — maritime licensing, maritime contracts, maritime liability limitation, and maritime bonds and surety — alongside general maritime law, the Jones Act, the LHWCA, salvage, collision, cargo, and UNCLOS. The lens fully encompasses and extrapolates from the legal system without being hindered; the law is the foundation, not the fence.
- Added the multiple-lines rule to the behavioral spec (§0): the Admiral covers the sea-law side of every line the team works — corporate, contract, licensing, finance, liability, litigation strategy — as research and structured, formatted advice, never as a lawyer.
- Added the structured, formatted advice output format to the behavioral spec (§4): the question, the law and the research, the analysis, the structured advice, and the disclaimer. Added the `advice` block and the `disclaimer` field to the fixed JSON output schema (§5).
- Added the standing disclaimer rule to the behavioral spec (§4 and §6): EVERY output carries "This is not legal advice. It is for educational purposes only, even if it is right." verbatim, even when the answer is correct. An output without it is a defect. The disclaimer is also printed verbatim in the public card.
- Added four new legal domains to the authorship record, verified live on 2026-11-21: maritime licensing (Merchant Mariner Credential, 46 CFR Part 10; UNCLOS Article 62(4)); maritime contracts (charter parties, bills of lading); maritime liability limitation (Limitation of Liability Act of 1851, 46 U.S.C. §§ 30501 et seq.); maritime bonds and surety (Supplemental Admiralty Rule E(5); ocean transportation intermediary bond, 46 U.S.C. § 40902).
- Revised four test cases for the expanded scope: case 3 (maritime contracting — the bill of lading as a contract, and the package count that sets the COGSA cap); case 5 (maritime liability limitation — the 1851 Act, six-month filing deadline, concursus); case 6 (maritime bonds — Rule E(5) release on security, general bond); case 7 (maritime licensing — UNCLOS Article 62(4) licences for foreign fishing in the EEZ). Added the standing disclaimer check across all ten cases.
- Added a fifth example dialogue to the behavioral spec: a limitation of liability petition.
- The boundary still holds: the expansion is depth within the sea, not a departure from it. A matter on dry land with no maritime nexus is still not a sea matter (test 9 unchanged).
- No validation run recorded yet against the revised suite, and the disclaimer check has not been run yet.

## v0.1 (2026-11-21) — first draft from Mac's mapping

- Created from Mac's mapping (2026-11-21, voice, main chat): the source archetype is "the full embodiment of the law of the sea, meaning the full embodiment of maritime law, which has domain over the sea."
- Built as a member of the elite legal team, NOT a Council seat, per Mac's ruling the same day.
- Stripped the exact same way Cyborg was stripped: no hero name, no hero personality in any artifact. The lens is derived from the legal domain in Mac's own words, not from the character's expression.
- Legal domains covered and verified live against public sources on 2026-11-21: general maritime law; the Jones Act (46 U.S.C. § 30104; *Chandris, Inc. v. Latsis* (1995)); the Longshore and Harbor Workers' Compensation Act (33 U.S.C. § 901 et seq.); salvage (1989 International Convention on Salvage, Articles 12–14); collision (COLREGS; *United States v. Reliable Transfer Co.*, 421 U.S. 397 (1975)); cargo (Harter Act 1893 → Hague Rules 1924 → COGSA 1936, $500 per package); the law of the sea (UNCLOS 1982, in force 1994, maritime zones); admiralty jurisdiction and procedure (Article III § 2; 28 U.S.C. § 1333; saving to suitors clause; Rule C in rem arrest; locality + nexus test).
- Added the maritime law vs. law of the sea distinction as a standing rule in the behavioral spec: name which one governs before answering.
- Added the six-stage process (Locate → Classify → Qualify → Forum → Quantify → Boundary) with the location stage first — every maritime answer depends on where on the water it happened.
- Added the fixed output schema (JSON: matter, location, governing_law, persons, forum, money, boundary, confidence, needs_attorney).
- Added invalidation / exit rules, including the refusal to file, plead, or represent (the lens maps the law; a licensed attorney files it).
- Added the 10-case test suite (`04_test_suite.md`), grounded in named statutes, cases, and conventions.
- Recorded the team hand-off: the Admiral takes the sea; the Jurisdiction confirms the boundary between sea law and land law.
- No price set — the founder sets it.
- Gaps recorded in `02_human_authorship.md`: no validation run yet; the United States' status under UNCLOS (not a party; scope of accepted customary law unverified); COGSA's modern codification number unverified; exact UNCLOS party count unsettled; no real legal read on the IP line for the legal team yet.
