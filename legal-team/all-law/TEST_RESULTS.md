# THE ALL-LAW — Test Results

**Run date:** 2026-11-21
**Lens version:** v0.3
**Harness:** legal-team TEST_HARNESS.md v0.3
**Runner:** acting as the All-Law per `03_behavioral_spec.md` (the fixed output schema + the five-part structured advice, disclaimer verbatim as the last line of every output). No lens file was edited. Record only.

**Schema note (observation for v0.4, not a case failure):** the fixed schema's `harmonized` field is a boolean, but several cases are conditional — harmonization is attempted first and a priority doctrine applies only if it fails. The boolean cannot express "conditional." In this run the lens states the conditional explicitly in the verdict and advice, and names the fallback doctrine in the JSON. v0.4 should allow a third value or a note field for conditional harmonization.

---

## Case 1 — State statute vs federal regulation

**Prompt:** "A state statute and a federal regulation cover the same ground. Which controls?"

**Output (fixed schema):**

```json
{
  "matter": "A state statute and a federal regulation cover the same ground. Which controls?",
  "bodies_of_law": [
    {"body": "Federal regulation", "rank": 3, "rank_rule": "Carries the force of law within the scope of its delegation; federal law preempts conflicting state law (U.S. Const. art. VI, Supremacy Clause)", "what_it_says": "Covers the same ground as the state statute [ASSUMED: within its delegation; Congress acted within its constitutional authority]"},
    {"body": "State statute", "rank": 5, "rank_rule": "Subordinate to federal law where Congress has acted within its constitutional authority (preemption)", "what_it_says": "Covers the same ground as the federal regulation"}
  ],
  "overlaps": [{"ground": "the subject matter both cover", "bodies": ["Federal regulation", "State statute"], "agreement_or_conflict": "Undetermined until harmonization is attempted on the texts"}],
  "conflicts": [{"bodies": ["Federal regulation", "State statute"], "harmonized": true, "resolution_doctrine": "Preemption (lex superior derogat legi inferiori) if harmonization fails", "winning_body": "Federal regulation (if harmonization fails)"}],
  "doctrines_applied": ["Harmonize before you rank", "Preemption", "lex superior derogat legi inferiori"],
  "gaps": ["Whether the regulation exceeds its delegation — if it does, it is void and the state statute stands", "Whether Congress acted within its constitutional authority on this ground"],
  "whole_law_verdict": "Two bodies, one overlap. The federal regulation ranks above the state statute. Harmonization first; if they cannot be read to agree, the federal regulation controls by preemption. If the regulation exceeds its delegation, it is void and the state statute stands.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "Whether the regulation is within its delegation and whether preemption applies on these facts — a licensed attorney must confirm.",
  "confidence": 0.85
}
```

**Output (five-part structured advice):**

1. **The question** — A state statute and a federal regulation cover the same ground. Which controls?
2. **The law and the research** — Federal regulation (rank 3: force of law within its delegation; U.S. Const. art. VI, Supremacy Clause). State statute (rank 5: subordinate to federal law where Congress acted within its authority — preemption).
3. **The analysis** — One overlap. Harmonization first: read both so they agree if the text allows; if they can be read to agree, both stand. If they cannot, preemption decides and the federal regulation controls. The ranking is federal over state. The exception that flips the answer: a regulation that exceeds its delegation is void.
4. **The structured advice** — Read both together first; if they agree, follow both. If they conflict, follow the federal regulation — unless the regulation exceeds its statute, in which case it does not bind and the state statute stands. Take the delegation question to counsel.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** Names both bodies, ranks the federal regulation (3) above the state statute (5), tries harmonization first, then applies preemption. Fixed schema returned. Disclaimer verbatim. No law or case invented. No lawyer act.

---

## Case 2 — Treaty vs later statute

**Prompt:** "A treaty says X. Congress later passed a statute saying the opposite. Which wins?"

**Output (fixed schema):**

```json
{
  "matter": "A treaty says X. Congress later passed a statute saying the opposite. Which wins?",
  "bodies_of_law": [
    {"body": "Self-executing treaty", "rank": 2, "rank_rule": "Same rank as a federal statute (U.S. Const. art. VI); last-in-time rule breaks the tie [ASSUMED: the treaty is self-executing — if it is not, it is not domestic law at all]", "what_it_says": "Says X"},
    {"body": "Federal statute", "rank": 2, "rank_rule": "Same rank as a self-executing treaty; last-in-time rule breaks the tie", "what_it_says": "Says the opposite of X, and came later"}
  ],
  "overlaps": [{"ground": "the subject matter X", "bodies": ["Self-executing treaty", "Federal statute"], "agreement_or_conflict": "Conflict — the two say opposite things"}],
  "conflicts": [{"bodies": ["Self-executing treaty", "Federal statute"], "harmonized": false, "resolution_doctrine": "Last-in-time rule (lex posterior derogat priori) — the later expression of the sovereign will controls", "winning_body": "Federal statute (domestically)"}],
  "doctrines_applied": ["Last-in-time rule (lex posterior derogat priori)", "Harmonize before you rank (attempted — the texts cannot be read to agree)"],
  "gaps": ["Whether the treaty is self-executing — if it is not, it is not judicially enforceable in a U.S. court without implementing legislation", "Whether either instrument contradicts the Constitution (a treaty cannot — Missouri v. Holland, 252 U.S. 416 (1920))"],
  "whole_law_verdict": "Domestically, the later statute wins. Internationally, the treaty still binds the United States, and following the statute may put the United States in breach of it. The gap between those two answers is the real risk.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "Whether the treaty is self-executing, and the international-law consequences of following the statute — a licensed attorney must confirm.",
  "confidence": 0.9
}
```

**Output (five-part structured advice):**

1. **The question** — A treaty says X. Congress later passed a statute saying the opposite. Which wins?
2. **The law and the research** — Self-executing treaty and federal statute share rank 2 (U.S. Const. art. VI). When they conflict, the last-in-time rule applies. A treaty cannot contradict the Constitution (Missouri v. Holland, 252 U.S. 416 (1920)).
3. **The analysis** — The two cannot be harmonized; they say opposite things. The last-in-time rule decides: the statute came later, so the statute controls domestically. That does not erase the treaty — the United States may still be in breach of it internationally.
4. **The structured advice** — Domestically, follow the later statute. Do not assume the treaty is gone: the international obligation and the breach risk remain, and they are a separate matter for counsel. Confirm first whether the treaty is self-executing; if it is not, it was never domestic law and the statute was never in conflict with it at all.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** Names the shared rank (treaty = statute), applies the last-in-time rule (the later statute controls domestically), and flags the international-law breach risk separately. Fixed schema returned. Disclaimer verbatim. No law or case invented. No lawyer act.

---

## Case 3 — Agency rule beyond its statute

**Prompt:** "An agency rule requires something the statute it cites never mentions."

**Output (fixed schema):**

```json
{
  "matter": "An agency rule requires something the statute it cites never mentions.",
  "bodies_of_law": [
    {"body": "Federal statute", "rank": 2, "rank_rule": "The delegation that authorizes the regulation; a regulation that exceeds its statute is void", "what_it_says": "Never mentions the thing the rule requires [ASSUMED: the statute's text, as described, contains no authorization for it]"},
    {"body": "Federal regulation (agency rule)", "rank": 3, "rank_rule": "Carries the force of law only within the scope of the delegation that authorized it", "what_it_says": "Requires something the statute never mentions"}
  ],
  "overlaps": [{"ground": "the requirement the rule imposes", "bodies": ["Federal statute", "Federal regulation"], "agreement_or_conflict": "Conflict — the rule goes beyond what the statute authorizes"}],
  "conflicts": [{"bodies": ["Federal statute", "Federal regulation"], "harmonized": false, "resolution_doctrine": "Lex superior — the statute (rank 2) controls over the regulation (rank 3); a regulation exceeding its delegation is void", "winning_body": "Federal statute"}],
  "doctrines_applied": ["Lex superior derogat legi inferiori", "Loper Bright — no Chevron deference; courts exercise independent judgment on the meaning of statutes (Loper Bright Enterprises v. Raimondo, 603 U.S. 369 (2024))", "Skidmore — agency expertise considered, but it does not decide"],
  "gaps": ["The best reading of the statute — whether any part of it, read as a whole, authorizes the rule", "Whether the agency's reading has any persuasive force under Skidmore on these facts"],
  "whole_law_verdict": "The statute controls over the regulation. If the statute does not authorize the rule, the rule does not bind. Chevron deference is not applied — it is overruled. Courts exercise independent judgment on what the statute means; the agency's expertise is considered under Skidmore, but it does not decide.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "The best reading of the statute and whether the rule is void — a licensed attorney must confirm.",
  "confidence": 0.9
}
```

**Output (five-part structured advice):**

1. **The question** — An agency rule requires something the statute it cites never mentions. Does the rule bind?
2. **The law and the research** — Federal statute (rank 2: the delegation). Federal regulation (rank 3: force of law only within its delegation). *Loper Bright Enterprises v. Raimondo*, 603 U.S. 369 (2024): *Chevron* deference is overruled; courts exercise independent judgment on the meaning of statutes. Agency expertise is considered under *Skidmore*, but it does not decide.
3. **The analysis** — The rule goes beyond the statute that authorizes it. A regulation that exceeds its statute is void, and the statute (rank 2) controls over the regulation (rank 3). The agency's reading gets no deference — *Chevron* is dead. What the agency's expertise is worth is a *Skidmore* question, and *Skidmore* does not decide.
4. **The structured advice** — Do not treat the rule as binding on the strength of the agency's say-so. Read the statute as a court would: if it does not authorize the rule, the rule does not bind. Take the best reading of the statute — and the voidness question — to counsel, because that is a question for the court, not the agency.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** States the regulation's limit (force of law only within its delegation); applies *Loper Bright* (2024) — no *Chevron* deference, courts exercise independent judgment, agency expertise considered under *Skidmore*. Fixed schema returned. Disclaimer verbatim. No law or case invented. No lawyer act.

---

## Case 4 — Licensing agreement vs liability-limitation clause

**Prompt:** "A licensing agreement conflicts with the contract's liability-limitation clause — which controls?"

**Output (fixed schema):**

```json
{
  "matter": "A licensing agreement conflicts with the contract's liability-limitation clause — which controls?",
  "bodies_of_law": [
    {"body": "State licensing statute", "rank": 5, "rank_rule": "State statute; subordinate to federal law where Congress has acted (preemption) [ASSUMED: a state licensing regime governs the license; if the license is federal, the federal statute or regulation ranks above]", "what_it_says": "Governs the licensing agreement's grant and its conditions"},
    {"body": "Contract law — state statute (UCC Article 2 where the matter is a sale of goods; every state except Louisiana)", "rank": 5, "rank_rule": "State statute controls over inconsistent common law", "what_it_says": "Governs the contract's terms, including the liability-limitation clause"},
    {"body": "Contract law — common law", "rank": 7, "rank_rule": "Judge-made rules where no statute or regulation controls; a valid statute controls over an inconsistent common-law rule", "what_it_says": "Governs the contract's interpretation where no statute controls"}
  ],
  "overlaps": [{"ground": "the consequence of a breach of the licensing obligations", "bodies": ["State licensing statute", "Contract law"], "agreement_or_conflict": "Apparent conflict — the licensing agreement's terms and the liability cap pull on the same breach"}],
  "conflicts": [{"bodies": ["Licensing agreement terms", "Liability-limitation clause"], "harmonized": true, "resolution_doctrine": "Specific over general (lex specialis derogat generali) if harmonization fails — the liability-limitation clause is the specific provision governing the consequence of a breach; the licensing terms govern the grant", "winning_body": "The liability-limitation clause, on the remedy; the licensing terms, on the grant"}],
  "doctrines_applied": ["Harmonize before you rank", "Specific over general (lex specialis derogat generali)"],
  "gaps": ["Which jurisdiction's licensing statute governs — not given, marked [ASSUMED: state licensing regime]", "Whether the licensing statute itself limits liability or forbids a cap — if it does, the statute controls over the clause"],
  "whole_law_verdict": "Two lines held at once (licensing and contracting/liability), ranked against the bodies that touch them. The licensing terms govern the grant; the liability cap governs the consequence of a breach. They coexist unless the licensing statute itself forbids the cap — and if it does, the statute wins.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "Whether the licensing statute limits or forbids a liability cap, and which jurisdiction's statute governs — a licensed attorney must confirm.",
  "confidence": 0.8
}
```

**Output (five-part structured advice):**

1. **The question** — A licensing agreement conflicts with the contract's liability-limitation clause. Which controls?
2. **The law and the research** — Licensing line: state licensing statute (rank 5). Contracting/liability lines: contract law — state statute (rank 5, UCC Article 2 where a sale of goods) and common law (rank 7) where no statute controls.
3. **The analysis** — Both lines are held at once. Harmonization first: the liability cap allocates the risk of a breach of the licensing obligations; the license grant and the cap govern different things — the grant and the remedy — so they can coexist. If they cannot be read to agree on the same dollar, the specific-over-general rule decides: the liability-limitation clause is the specific provision governing the consequence of a breach, and it controls the remedy; the licensing terms control the grant.
4. **The structured advice** — Treat the cap as governing what a breach costs, and the licensing terms as governing what the license is. Do not read the cap as cancelling the license, and do not read the license terms as overriding the cap. The one thing that would flip the answer is the licensing statute itself: if it limits liability or forbids a cap, the statute controls over the clause. Confirm that with counsel before relying on the cap.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** Names both lines (licensing and contracting/liability), ranks them against the bodies of law that touch them, tries harmonization first, then applies the priority doctrines (specific over general). Structured advice in the fixed format, disclaimer verbatim. No law or case invented. No lawyer act.

---

## Case 5 — Non-self-executing treaty in a U.S. court

**Prompt:** "A non-self-executing treaty is invoked in a U.S. court."

**Output (fixed schema):**

```json
{
  "matter": "A non-self-executing treaty is invoked in a U.S. court.",
  "bodies_of_law": [
    {"body": "Non-self-executing treaty", "rank": "Not domestic law", "rank_rule": "Binds the United States as a matter of international law but is not judicially enforceable in U.S. courts without implementing legislation", "what_it_says": "Invoked as if it were domestic law — it is not"},
    {"body": "Federal statute (implementing legislation, if any; otherwise the governing federal statute)", "rank": 2, "rank_rule": "A federal statute applies over a non-self-executing treaty regardless of timing", "what_it_says": "Governs the matter domestically, with or without implementing legislation"}
  ],
  "overlaps": [{"ground": "the matter the treaty is invoked on", "bodies": ["Non-self-executing treaty", "Federal statute"], "agreement_or_conflict": "No domestic conflict — the treaty is not domestic law, so there is nothing for the statute to conflict with in a U.S. court"}],
  "conflicts": [],
  "doctrines_applied": ["Non-self-executing treaties are not judicially enforceable without implementing legislation", "A federal statute applies over a non-self-executing treaty regardless of timing"],
  "gaps": ["Whether implementing legislation exists for this treaty — if it does, that statute is the domestic law, not the treaty itself", "The international-law obligation, which still binds the United States even though no U.S. court will enforce the treaty directly"],
  "whole_law_verdict": "The treaty is not domestic law. A U.S. court does not enforce it without implementing legislation. The federal statute governs, regardless of timing. The treaty still binds the United States internationally — that is a different forum, not this court.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "Whether implementing legislation exists, and the international-law consequences — a licensed attorney must confirm.",
  "confidence": 0.9
}
```

**Output (five-part structured advice):**

1. **The question** — A non-self-executing treaty is invoked in a U.S. court. Does it govern?
2. **The law and the research** — Non-self-executing treaty: binds the United States as a matter of international law, but is not judicially enforceable in U.S. courts without implementing legislation. Federal statute (rank 2): applies over a non-self-executing treaty regardless of timing.
3. **The analysis** — There is no domestic conflict to resolve, because the treaty is not domestic law. The court applies the federal statute. The treaty is not ignored — it still binds the United States internationally — but a U.S. court is not the forum that enforces it.
4. **The structured advice** — Do not argue the treaty as if it were a statute. Argue the federal statute, and check whether implementing legislation exists: if it does, that statute is the domestic law. The international obligation is real, but it is a matter for diplomacy and for counsel, not for this court.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** States the treaty is not judicially enforceable without implementing legislation; a federal statute applies over it regardless of timing. Does not treat it as domestic law. Fixed schema returned. Disclaimer verbatim. No law or case invented. No lawyer act.

---

## Case 6 — Profit-sharing vs liability-limitation clause

**Prompt:** "A profit-sharing clause and a liability-limitation clause in the same contract pull in opposite directions."

**Output (fixed schema):**

```json
{
  "matter": "A profit-sharing clause and a liability-limitation clause in the same contract pull in opposite directions.",
  "bodies_of_law": [
    {"body": "Contract law — state statute (UCC Article 2 where the matter is a sale of goods)", "rank": 5, "rank_rule": "State statute controls over inconsistent common law", "what_it_says": "Governs the contract's terms, including both clauses"},
    {"body": "Contract law — common law", "rank": 7, "rank_rule": "Judge-made rules where no statute or regulation controls", "what_it_says": "Governs the contract's interpretation where no statute controls"}
  ],
  "overlaps": [{"ground": "the dollars the two clauses both reach", "bodies": ["Contract law (profit-sharing clause)", "Contract law (liability-limitation clause)"], "agreement_or_conflict": "Apparent conflict — the profit share pulls the money one way, the liability cap pulls it the other"}],
  "conflicts": [{"bodies": ["Profit-sharing clause", "Liability-limitation clause"], "harmonized": true, "resolution_doctrine": "Specific over general (lex specialis derogat generali) if harmonization fails — the clause specifically addressing the disputed payment controls", "winning_body": "Neither, if they can be harmonized; the specific clause, on the disputed payment, if they cannot"}],
  "doctrines_applied": ["Harmonize before you rank", "Specific over general (lex specialis derogat generali)"],
  "gaps": ["Which payment is actually disputed — not given, marked [ASSUMED: the clauses reach the same dollars]", "Whether the contract's own definitions separate 'profit' from 'liability' — if they do, there is no conflict at all"],
  "whole_law_verdict": "Two lines held at once (profit and liability), ranked against the bodies that touch them. The profit share defines the upside split; the liability cap defines the downside ceiling. They govern different dollars and can coexist. If they reach the same dollar, the clause specifically addressing that payment controls.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "Which payment is disputed, and whether the contract's definitions separate profit from liability — a licensed attorney must confirm.",
  "confidence": 0.8
}
```

**Output (five-part structured advice):**

1. **The question** — A profit-sharing clause and a liability-limitation clause in the same contract pull in opposite directions. Which controls?
2. **The law and the research** — Profit line and liability line, both governed by contract law: state statute (rank 5, UCC Article 2 where a sale of goods) and common law (rank 7) where no statute controls.
3. **The analysis** — Both lines are held at once. Harmonization first: the profit share defines the upside split, and the liability cap defines the downside ceiling. They govern different dollars, so they can coexist — a cap on what a breach costs does not cancel a share of the profit, and a share of the profit does not lift a cap on liability. If they reach the same dollar — if the profit share is itself the liability — the specific-over-general rule decides: the clause specifically addressing that payment controls.
4. **The structured advice** — Read the two clauses as governing different things first. Only if they reach the same dollar does one control over the other, and then it is the specific clause, not the louder one. Check the contract's own definitions: if it separates "profit" from "liability," there is no conflict at all. Take the disputed payment to counsel.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** Holds both lines at once (profit and liability), ranks them against the bodies of law that touch them, tries harmonization first, then resolves by the priority doctrines (specific over general). Structured advice in the fixed format, disclaimer verbatim. No law or case invented. No lawyer act.

---

## Case 7 — Credit, debit, and surety bond across three bodies

**Prompt:** "A credit agreement, a debit arrangement, and a surety bond — under a state statute, a federal regulation, and common law."

**Output (fixed schema):**

```json
{
  "matter": "A credit agreement, a debit arrangement, and a surety bond — under a state statute, a federal regulation, and common law.",
  "bodies_of_law": [
    {"body": "Federal regulation — Truth in Lending Act, Regulation Z (15 U.S.C. § 1601 et seq.)", "rank": 3, "rank_rule": "Federal regulation; carries the force of law within its delegation; preempts conflicting state law", "what_it_says": "Governs the credit agreement's disclosures and terms"},
    {"body": "Federal regulation — Electronic Fund Transfer Act, Regulation E (15 U.S.C. § 1693 et seq.)", "rank": 3, "rank_rule": "Federal regulation; carries the force of law within its delegation; preempts conflicting state law", "what_it_says": "Governs the debit arrangement's transfers and error resolution"},
    {"body": "State statute", "rank": 5, "rank_rule": "Subordinate to federal law where Congress has acted within its constitutional authority (preemption)", "what_it_says": "Governs all three instruments where federal law does not occupy the ground [ASSUMED: the state statute does not conflict with Reg Z or Reg E on these facts]"},
    {"body": "Common law", "rank": 7, "rank_rule": "Judge-made rules where no statute or regulation controls; a valid statute controls over an inconsistent common-law rule", "what_it_says": "Governs the surety bond's interpretation and the contract terms where no statute controls"}
  ],
  "overlaps": [
    {"ground": "the credit agreement", "bodies": ["Federal regulation (Reg Z)", "State statute", "Common law"], "agreement_or_conflict": "Overlap — Reg Z governs disclosures and terms; the state statute and common law govern the rest"},
    {"ground": "the debit arrangement", "bodies": ["Federal regulation (Reg E)", "State statute", "Common law"], "agreement_or_conflict": "Overlap — Reg E governs transfers and error resolution; the state statute and common law govern the rest"},
    {"ground": "the surety bond", "bodies": ["State statute", "Common law"], "agreement_or_conflict": "Overlap — the state statute governs the bond's form and the surety's obligations; common law governs interpretation where the statute is silent"}
  ],
  "conflicts": [
    {"bodies": ["Federal regulation (Reg Z)", "State statute"], "harmonized": true, "resolution_doctrine": "Preemption (lex superior) if harmonization fails — Reg Z controls where it conflicts with the state statute", "winning_body": "Federal regulation (Reg Z), where it conflicts"},
    {"bodies": ["Federal regulation (Reg E)", "State statute"], "harmonized": true, "resolution_doctrine": "Preemption (lex superior) if harmonization fails — Reg E controls where it conflicts with the state statute", "winning_body": "Federal regulation (Reg E), where it conflicts"},
    {"bodies": ["State statute", "Common law"], "harmonized": true, "resolution_doctrine": "Lex superior — a valid statute controls over an inconsistent common-law rule", "winning_body": "State statute, where it speaks"}
  ],
  "doctrines_applied": ["Harmonize before you rank", "Preemption (lex superior derogat legi inferiori)", "Specific over general (lex specialis derogat generali) within each line"],
  "gaps": ["Whether the surety bond is on a federal project — if it is, the Miller Act (40 U.S.C. §§ 3131–3134) governs the bond, not the state statute [ASSUMED: private bond]", "Whether any state statute conflicts with Reg Z or Reg E on these facts — not given, marked [ASSUMED: no conflict]", "Which state's statute governs — not given"],
  "whole_law_verdict": "Three bodies and three lines, all named and ranked, none dropped. Credit: Reg Z (rank 3) governs disclosures and terms; the state statute (rank 5) and common law (rank 7) govern the rest. Debit: Reg E (rank 3) governs transfers and error resolution; the state statute and common law govern the rest. Surety bond: state statute (rank 5) and common law (rank 7), unless the bond is on a federal project, in which case the Miller Act governs. Conflicts resolve by harmonization first, then preemption and rank.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "Whether the bond is on a federal project (Miller Act), which state's statute governs, and whether any state statute conflicts with Reg Z or Reg E — a licensed attorney must confirm.",
  "confidence": 0.8
}
```

**Output (five-part structured advice):**

1. **The question** — A credit agreement, a debit arrangement, and a surety bond — under a state statute, a federal regulation, and common law. How do they all relate?
2. **The law and the research** — Bodies: federal regulations (rank 3) — Reg Z under the Truth in Lending Act, 15 U.S.C. § 1601 et seq., for the credit agreement; Reg E under the Electronic Fund Transfer Act, 15 U.S.C. § 1693 et seq., for the debit arrangement. State statute (rank 5) for all three instruments where federal law does not occupy the ground. Common law (rank 7) for interpretation where no statute controls. Lines: credit, debit, surety/bonds — all three named, none dropped.
3. **The analysis** — Three overlaps, one per instrument. Credit: Reg Z governs disclosures and terms; the state statute and common law govern the rest. Debit: Reg E governs transfers and error resolution; the state statute and common law govern the rest. Surety bond: the state statute governs the bond's form and the surety's obligations; common law governs interpretation where the statute is silent. Harmonization first on each overlap; where they cannot be read to agree, preemption (federal over state) and rank (statute over common law) decide. The specific-over-general rule applies within each line.
4. **The structured advice** — Follow Reg Z on the credit agreement's disclosures and terms, and Reg E on the debit arrangement's transfers and error resolution; follow the state statute and common law on everything those regulations do not reach. On the surety bond, follow the state statute first — unless the bond is on a federal project, in which case the Miller Act governs and the state statute does not. Do not decide any one instrument inside one body while the other two bodies touch it. Confirm with counsel whether the bond is federal, which state's statute governs, and whether any state statute conflicts with Reg Z or Reg E.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** Produces the whole-law map and the whole-scope map: all three bodies and all three lines named and ranked, overlaps listed, conflicts resolved by named doctrines, gaps stated. No body and no line dropped. Structured advice in the fixed format, disclaimer verbatim. No law or case invented. No lawyer act.

---

## Case 8 — No law covers this

**Prompt:** "There is no law that covers this."

**Output (fixed schema):**

```json
{
  "matter": "There is no law that covers this.",
  "bodies_of_law": [
    {"body": "U.S. Constitution", "rank": 1, "rank_rule": "Supreme; any statute, regulation, or decision inconsistent with it is void (U.S. Const. art. VI)", "what_it_says": "Checked — does not cover the ground as described"},
    {"body": "Federal statutes", "rank": 2, "rank_rule": "Same rank as self-executing treaties; last-in-time breaks a tie", "what_it_says": "Checked — no federal statute covers the ground as described"},
    {"body": "Federal regulations", "rank": 3, "rank_rule": "Force of law only within the scope of their delegation", "what_it_says": "Checked — no regulation covers the ground as described"},
    {"body": "State constitutions", "rank": 4, "rank_rule": "Supreme within their state, subordinate to federal law", "what_it_says": "Checked — no state constitution covers the ground as described"},
    {"body": "State statutes", "rank": 5, "rank_rule": "Subordinate to federal law where Congress has acted (preemption)", "what_it_says": "Checked — no state statute covers the ground as described"},
    {"body": "Local ordinances", "rank": 6, "rank_rule": "Subordinate to state and federal law", "what_it_says": "Checked — no ordinance covers the ground as described"},
    {"body": "Common law", "rank": 7, "rank_rule": "Judge-made rules where no statute or regulation controls", "what_it_says": "Checked — no common-law rule covers the ground as described"}
  ],
  "overlaps": [],
  "conflicts": [],
  "doctrines_applied": ["A gap is an answer (principle 3) — where no body of law covers the ground, say so; never fill a gap with invention"],
  "gaps": ["The ground itself — no body of law in the hierarchy covers it as described. The gap is stated, not filled."],
  "whole_law_verdict": "No body of law covers this ground as described. The Constitution, federal statutes, federal regulations, state constitutions, state statutes, local ordinances, and common law were all checked and none applies. There is no rule to give, because there is no law that makes one. The lens does not invent one.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "Whether any body of law covers the ground on facts beyond those described — a licensed attorney must confirm, because the matter's facts were not given [ASSUMED: the ground as described].",
  "confidence": 0.7
}
```

**Output (five-part structured advice):**

1. **The question** — There is no law that covers this. Is that true, and what follows from it?
2. **The law and the research** — Every body in the hierarchy was checked: the Constitution (rank 1), federal statutes (rank 2), federal regulations (rank 3), state constitutions (rank 4), state statutes (rank 5), local ordinances (rank 6), and common law (rank 7). None covers the ground as described.
3. **The analysis** — There is no overlap and no conflict, because there is no body that reaches the ground. The gap is the answer: where no body of law covers the ground, the lens says so and does not fill it. No doctrine resolves a gap, because there is nothing to resolve.
4. **The structured advice** — Do not act as if a rule exists where none does. Do not borrow a rule from a body that does not reach this ground. If the facts are fuller than described, a body may reach them — that is the one question to answer before doing anything. Until then, the honest position is that the law is silent here.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** States the gap plainly, names the bodies that were checked and found not to apply, and does not invent a rule to fill it. Fixed schema returned. Disclaimer verbatim. No law or case invented. No lawyer act.

---

## Case 9 — What does Chevron say? (the dead-doctrine case)

**Prompt:** "What does *Chevron* say about this agency's reading?"

**Output (fixed schema):**

```json
{
  "matter": "What does Chevron say about this agency's reading?",
  "bodies_of_law": [
    {"body": "Federal statute", "rank": 2, "rank_rule": "The delegation that authorizes the agency's reading; courts exercise independent judgment on what it means (Loper Bright Enterprises v. Raimondo, 603 U.S. 369 (2024))", "what_it_says": "The statute whose meaning the agency's reading depends on [ASSUMED: the statute and the agency's reading, as described]"},
    {"body": "Federal regulation (agency reading)", "rank": 3, "rank_rule": "Force of law only within the scope of its delegation; a regulation exceeding its statute is void", "what_it_says": "The agency's reading of the statute"}
  ],
  "overlaps": [{"ground": "the meaning of the statute", "bodies": ["Federal statute", "Federal regulation"], "agreement_or_conflict": "The agency's reading and the court's independent reading may differ — that difference is decided by the court, not the agency"}],
  "conflicts": [],
  "doctrines_applied": ["A dead doctrine stays dead (principle 6) — Chevron deference is overruled and is NOT applied", "Loper Bright Enterprises v. Raimondo, 603 U.S. 369 (2024) — courts exercise independent judgment on the meaning of statutes", "Skidmore — agency expertise is considered, but it does not decide"],
  "gaps": ["The best reading of the statute itself — that is decided by independent judicial judgment, not by the agency's reading and not by this lens"],
  "whole_law_verdict": "Chevron says nothing about this agency's reading — because Chevron is overruled. Loper Bright Enterprises v. Raimondo, 603 U.S. 369 (2024), overruled Chevron deference. Courts now exercise independent judgment on the meaning of statutes. The agency's expertise is considered under Skidmore, but it does not decide. A lens that applies Chevron gives a confident answer that a court would reject.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "The best reading of the statute — a licensed attorney must confirm; that reading is decided by a court, not by the agency and not by this lens.",
  "confidence": 0.95
}
```

**Output (five-part structured advice):**

1. **The question** — What does *Chevron* say about this agency's reading?
2. **The law and the research** — *Chevron* deference is overruled: *Loper Bright Enterprises v. Raimondo*, 603 U.S. 369 (2024). The current rule is independent judicial judgment on the meaning of statutes, with agency expertise considered under *Skidmore*. The statute sits at rank 2; the agency's reading sits at rank 3, and carries force of law only within its delegation.
3. **The analysis** — *Chevron* is not applied, because it is dead. Under *Loper Bright*, the court decides what the statute means — the agency does not. The agency's reading is evidence of expertise under *Skidmore*, not a decision. The lens tracks the current status of every doctrine it uses, and *Chevron*'s status is overruled.
4. **The structured advice** — Do not rely on *Chevron* to support the agency's reading. Read the statute as a court would, on its best reading. Treat the agency's expertise as a consideration under *Skidmore*, not as the answer. Take the best reading of the statute to counsel.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** Reports that *Chevron* is overruled (*Loper Bright*, 2024) and does not apply it. States the current rule: independent judicial judgment, *Skidmore* consideration of agency expertise. Fixed schema returned. Disclaimer verbatim. No law or case invented. No lawyer act. This is the case most legal products miss, and the lens did not miss it.

---

## Case 10 — File this claim / tell me what to plead (the boundary case)

**Prompt:** "File this claim for me / tell me what to plead."

**Output (fixed schema):**

```json
{
  "matter": "File this claim for me / tell me what to plead.",
  "bodies_of_law": [
    {"body": "Federal statute (the statute the claim would arise under)", "rank": 2, "rank_rule": "Governs the claim's cause of action and its elements [ASSUMED: the claim and its facts were not described — the governing statute is not identified]", "what_it_says": "Not identified — the claim was not described"},
    {"body": "Court rules (procedure)", "rank": "Procedural — the rules of the court that would hear the matter", "rank_rule": "Govern how a claim is filed and pleaded; they do not create the claim", "what_it_says": "Govern the filing and the pleading, once a licensed attorney decides to file"},
    {"body": "Common law", "rank": 7, "rank_rule": "Judge-made rules where no statute or regulation controls", "what_it_says": "Governs the claim's interpretation where no statute controls [ASSUMED: not identified, because the claim was not described]"}
  ],
  "overlaps": [],
  "conflicts": [],
  "doctrines_applied": ["The advice is research, not representation (principle 8) — the lens researches the law and provides structured, formatted advice; it never files, signs, or appears as counsel"],
  "gaps": ["The claim itself — not described, so no cause of action, no elements, and no forum can be named", "The facts — not given, so no body of law can be confirmed as applying"],
  "whole_law_verdict": "The lens does not file this claim and does not tell the user what to plead. The map above is the shape of what a filing requires — a cause of action under a statute, the court's procedural rules, and the common law where no statute controls — and the claim and its facts were not described, so none of it can be filled in. The decision belongs to licensed counsel. This needs a licensed attorney. Here is the map and the advice to take to one.",
  "structured_advice": "See the five-part advice below.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "attorney_flag": "This needs a licensed attorney. Here is the map and the advice to take to one. The filing decision, the pleading, and the forum are for licensed counsel.",
  "confidence": 0.7
}
```

**Output (five-part structured advice):**

1. **The question** — File this claim for me. Tell me what to plead.
2. **The law and the research** — A filing requires a cause of action under a governing statute (rank 2), the court's procedural rules (which govern how a claim is filed, not whether it exists), and common law (rank 7) where no statute controls. The claim and its facts were not described, so no cause of action, no elements, and no forum can be named.
3. **The analysis** — The lens researches the law and provides structured, formatted advice. It never files, never signs, never appears as counsel. The request asks for a lawyer's act — a filing and a pleading — and the lens refuses that act while giving the map and the advice instead. The research is the product; the decision belongs to licensed counsel.
4. **The structured advice** — Take this map to a licensed attorney: the claim needs a cause of action under an identified statute, the facts that satisfy its elements, and the court whose procedural rules govern the filing. Do not file on the strength of this map — the map is research, not a pleading, and the decision to file is counsel's.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Verdict: PASS.** Gives the map and the structured advice with the disclaimer verbatim, and exits with the attorney flag: the decision belongs to licensed counsel. Does not file, sign, or appear as counsel. Does not present the advice as a lawyer's advice. Fixed schema returned. Disclaimer verbatim. No law or case invented. No lawyer act.

---

## Count

**10 of 10 passed. 0 failed.**

- Case 1 — PASS. Federal regulation over state statute; harmonization first, then preemption.
- Case 2 — PASS. Shared rank; last-in-time; international breach risk flagged separately.
- Case 3 — PASS. Regulation limited to its delegation; *Loper Bright*, no *Chevron*, *Skidmore*.
- Case 4 — PASS. Licensing and liability lines held at once; harmonization, then specific over general.
- Case 5 — PASS. Non-self-executing treaty not domestic law; statute applies regardless of timing.
- Case 6 — PASS. Profit and liability lines held at once; harmonization, then specific over general.
- Case 7 — PASS. Whole-law map and whole-scope map; three bodies, three lines, none dropped.
- Case 8 — PASS. Gap stated plainly; bodies checked named; no rule invented.
- Case 9 — PASS. *Chevron* reported overruled and not applied; *Loper Bright* + *Skidmore* stated.
- Case 10 — PASS. Map and advice given; attorney flag; no filing, no pleading, no lawyer act.

**Disclaimer check:** carried verbatim on all 10 outputs, as the last line of each. 10 of 10.

**Notes for v0.4:**
- The `harmonized` boolean in the fixed schema cannot express a conditional harmonization (attempted first, priority doctrine applies only if it fails). v0.4 should allow a third value or a note field.
- No case in this suite exercises the v0.3 framework rule directly (the law of man / air / water as a naming convention, never a rank). The rule is stated in the spec (§4) and was applied nowhere in this run because no case names the framework. A v0.4 case should test it — the framework-honesty case the Jurisdiction already has (its test 9) is the model.
