# The Codex — Changelog

## v0.3 (2026-11-21) — hybrid review fixes per Mac ("Fix both")

- Whole-team run pointer added to the spec (§1): one matter through all seven lenses, in order — the Jurisdiction determines which law governs, the Gatekeeper reads the room, the Codex states the law, the Detective finds the cases, the Champion builds the strategy, the Admiral covers the sea, the All-Law checks the whole. One combined output, one disclaimer, verbatim.
- Spec header bumped to v0.3. No other change — the Codex public card already carried the safe phrasing ("structured, formatted advice"), so fix 1 needed nothing here.

## v0.2 (2026-11-21) — scope expansion per Mac

- The team is NOT limited to financing and accounting, and NOT limited to the legal and lawful system. The Codex fully encompasses and extrapolates FROM the legal and lawful system, without being hindered. The corpus now includes the law of the expanded scope: licensing law, contract law, liability and entity law, and the law of financial instruments (credit, debit, bonds, surety notes).
- The Codex covers the law of every line the team works (multiple lines of lawyers, without acting as a lawyer). It researches and provides structured, formatted advice: the question, the law and the research, the analysis, the structured advice, and the disclaimer.
- Standing disclaimer rule added to the spec: EVERY output carries "This is not legal advice. It is for educational purposes only, even if it is right." verbatim — even when the answer is correct. An output without it is a failed run.
- Output schema extended with the structured advice object and the required disclaimer field.
- Test suite revised: cases 3, 5, 8, and 10 now exercise the expanded scope (licensing, contracting, bonds/credit, liability), and a standing check requires the disclaimer verbatim on every output. The concurrent-resolution test (former case 5) was retired to make room; the resolution distinction is still specified in the spec and documented in the authorship file, and the joint-resolution test (case 6) remains.
- New legal facts verified live 2026-11-21: TILA (15 U.S.C. § 1601 et seq., Regulation Z, 12 C.F.R. Part 1026); EFTA (15 U.S.C. § 1693 et seq., Regulation E, 12 C.F.R. Part 1005); Miller Act (40 U.S.C. §§ 3131–3134, performance and payment bonds on federal construction contracts over $100,000; FAR requires bonds only above $150,000); UCC Article 2 (sale of goods, adopted in every state except Louisiana, which uses its Civil Code for sales). Licensing law and entity/liability law are stated structurally; the specific state statute is verified against the state code before being presented as fact.
- The disclaimer is new (v0.2). No output has been validated against it yet — the test suite now checks for it, and the check has not been run.

## v0.1 (2026-11-21) — first draft from Mac's mapping

- Built from Mac's mapping (2026-11-21): the Codex is "the full encompassing of the United States and all its laws and codes and statutes." The working order is Codex (full law) → Detective (cases/precedent) → Champion (strategy/fight), with Jurisdiction as the jurisdictional layer, the Admiral for sea law, All-Law as the universal layer, and the Gatekeeper as the systems/mannerisms layer.
- Five artifacts: public card, human authorship record, behavioral spec (PRIVATE / TRADE SECRET), test suite, changelog.
- Legal facts verified live 2026-11-21: U.S. Code (54 titles, 27 positive law titles, section as basic unit, Office of the Law Revision Counsel); CFR (50 titles); statute / code / regulation / rule distinctions; hierarchy of laws (Constitution → federal statutes and treaties → federal regulations → state constitutions → state statutes → state regulations → local ordinances; executive orders below federal statutes); resolutions (only signed joint resolutions are law); executive orders (cannot create new law; authority from statute or Article II).
- Stripped the same way the Cyborg lens was stripped: no archetype name, no personality, no mannerisms in any file. Only the way of seeing, mapped into function.
- Recorded as part of the elite legal team, NOT the Council. The Codex is not a Council seat.
- No validation run recorded yet. The test suite in `04_test_suite.md` is the plan for that validation, not a record of it.
