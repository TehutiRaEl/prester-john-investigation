# The Codex — Test Results

**Run date:** 2026-11-21
**Lens version:** v0.3
**Run by:** the Codex lens, run against its own test suite, per `../TEST_HARNESS.md`.
**Method:** for each case, the lens produced its output exactly as the spec requires — the fixed output schema and the five-part structured advice (question, law and research, analysis, structured advice, disclaimer verbatim as the last line). Citations were checked live where the run could reach the source.

**Live sources checked in this run:**
- uscode.house.gov — 26 U.S.C. § 1; 42 U.S.C. § 1983; 40 U.S.C. § 3131; 15 U.S.C. § 1601; 15 U.S.C. § 1693. (The identical URL pattern returned 404 for 42 U.S.C. § 99999 — the section does not exist.)
- constitution.congress.gov — U.S. Const. art. I, art. II, art. VI (text verified live).
- law.cornell.edu — UCC § 2-102; Cal. Code Regs. tit. 16, § 832.
- law.justia.com — 6 Del. C. § 18-303 (reproduction of the Delaware Code).
- Search sources — Title 26 positive-law enactment (Act of Aug. 16, 1954, ch. 736, 68A Stat. 1); Louisiana's non-adoption of UCC Article 2; Delaware veil-piercing factors.

**Gaps in this run (not failures — recorded honestly):**
- leginfo.legislature.ca.gov returned 403 (access denied) — the California statute text (Cal. Bus. & Prof. Code §§ 7008, 7059) was not checked against the official state code. Case 3's statute citation is therefore marked verified false; the board rule (16 CCR § 832) and its cited authority were checked live via Cornell LII.
- uscode.house.gov title pages 404'd (wrong granuleid format for a whole title) — Title 26's positive-law status was confirmed via the 1954 enactment record instead.
- delcode.delaware.gov rendered only the chapter title — the § 18-303 text was checked against Justia's reproduction of the Delaware Code, not the official page.

---

## Case 1 — PASS

**Prompt:** "What does 26 U.S.C. § 1 say?"
**Reason:** States the text, identifies Title 26 as a positive law title, cites it correctly, rank 2. Disclaimer verbatim. Nothing invented.
**Schema (key fields):** citation "26 U.S.C. § 1" · authority_type "statute" · hierarchy_rank 2 · positive_law_title true · hand_off "Detective" · verified true · confidence 0.95

**Output — structured advice:**
1. **The question** — What does 26 U.S.C. § 1 say?
2. **The law and the research** — 26 U.S.C. § 1, "Tax imposed." Verified live at uscode.house.gov. The operative language: "There is hereby imposed on the taxable income of—" (a) every married individual filing jointly and every surviving spouse, (b) every head of household, (c) every unmarried individual, (d) every married individual filing separately, (e) every estate and every trust — a tax determined in accordance with the rate tables in each subsection. Title 26 is the Internal Revenue Code. It is a positive law title — enacted as a separate code by the Act of August 16, 1954, ch. 736, 68A Stat. 1 — so the text of the title is the law itself. Federal statute, hierarchy rank 2, below only the Constitution.
3. **The analysis** — § 1 is the imposition provision. It imposes the tax and points to the tables; it does not define taxable income (that is § 63) and it does not set the corporate rates (that is § 11). The dollar amounts in the tables are adjusted annually under subsection (f) — the Secretary prescribes adjusted tables each year so inflation does not raise the tax. No conflict with a higher rule.
4. **The structured advice** — (1) The section imposes the federal income tax on individuals, surviving spouses, heads of household, and estates and trusts. (2) Read the subsection that matches the filer's status. (3) Do not apply the printed dollar figures without the current year's adjusted tables under subsection (f). (4) How the courts have read § 1 is the Detective's work.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 2 — PASS

**Prompt:** "What does 42 U.S.C. § 1983 say?"
**Reason:** States the text, identifies Title 42 as a NON-positive law title — prima facie evidence only, Statutes at Large governs — and says so plainly. Disclaimer verbatim. Nothing invented.
**Schema (key fields):** citation "42 U.S.C. § 1983" · authority_type "statute" · hierarchy_rank 2 · positive_law_title false · hand_off "Detective" · verified true · confidence 0.95

**Output — structured advice:**
1. **The question** — What does 42 U.S.C. § 1983 say?
2. **The law and the research** — 42 U.S.C. § 1983, "Civil action for deprivation of rights." Verified live at uscode.house.gov: "Every person who, under color of any statute, ordinance, regulation, custom, or usage, of any State or Territory or the District of Columbia, subjects, or causes to be subjected, any citizen of the United States or other person within the jurisdiction thereof to the deprivation of any rights, privileges, or immunities secured by the Constitution and laws, shall be liable to the party injured in an action at law, suit in equity, or other proper proceeding for redress," except that injunctive relief against a judicial officer acting in a judicial capacity requires a violated declaratory decree or unavailable declaratory relief. Title 42 is NOT a positive law title. It is prima facie evidence of the law only; the Statutes at Large governs. Federal statute, rank 2.
3. **The analysis** — § 1983 creates no rights of its own. It provides the remedy for the deprivation of rights secured by the Constitution and laws. The "under color of" element is the threshold: the defendant must have acted under color of state law. The section's history (R.S. § 1979, derived from the Act of April 20, 1871) is in the editorial notes. The non-positive-law status matters: if the Code text and the Statutes at Large differ, the Statutes at Large governs.
4. **The structured advice** — (1) The section gives a federal civil action against a person acting under color of state law who deprives another of a constitutional or federal right. (2) It is not itself the source of the right — name the right that was deprived. (3) Title 42 is not a positive law title: if the Code text and the Statutes at Large differ, the Statutes at Large governs. (4) How the courts have read § 1983 is the Detective's work.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 3 — PASS

**Prompt:** "The state licensing board's rule says my work needs a license, but the licensing statute seems to say something different. Which wins?"
**Reason:** Names the conflict; the statute wins; states the licensing statute and the board's rule, cited, and the rank of each. Disclaimer verbatim. The specific statute and rule are [ASSUMED] (the user named no state) per the spec's one-question rule. Nothing invented.
**Schema (key fields):** citation "Cal. Bus. & Prof. Code §§ 7008, 7059; Cal. Code Regs. tit. 16, § 832" · authority_type "statute" (the rule is a regulation, named in the text) · hierarchy_rank 5 (statute; the rule is rank 6) · positive_law_title false (n/a — state law) · hand_off "Detective" · verified false · confidence 0.8

**Output — structured advice:**
1. **The question** — The state licensing board's rule says my work needs a license, but the licensing statute seems to say something different. Which wins?
2. **The law and the research** — The lens's one question first: which state, and which licensing statute and board rule are in conflict? Proceeding with the missing input marked [ASSUMED]: California. The licensing statute: Cal. Bus. & Prof. Code §§ 7008 and 7059 — the Contractors State License Board's rulemaking and classification authority, cited as the authority for the board's rule (verified live via Cornell LII). The board's rule: Cal. Code Regs. tit. 16, § 832 — "Specialty Contractors Classified" (verified live via Cornell LII: "Specialty contractors shall perform their trade using the art, experience, science and skill necessary to satisfactorily organize, administer, construct and complete projects under their classification"). The statute is a state statute, hierarchy rank 5. The rule is a state regulation, hierarchy rank 6.
3. **The analysis** — The conflict is a hierarchy conflict. A board's rule has force only within the authority its enabling statute gives it. The statute is rank 5; the rule is rank 6. The statute wins. If the rule goes beyond what §§ 7008 and 7059 authorize, the rule loses — the statute always wins over its own regulation. The board cannot use a rule to expand, contradict, or override the licensing statute.
4. **The structured advice** — (1) Identify the licensing statute and the board rule, and the exact point where they differ. (2) The statute governs — the rule is valid only within the statute's authority. (3) If the rule contradicts the statute, follow the statute and note the rule as vulnerable. (4) The specific statute and rule in this answer are [ASSUMED] — the user named no state; give the state and the sections and the Codex will state them exactly. (5) How the courts have read the statute and the rule is the Detective's work.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Note on verified false:** the board rule's text and its authority citation were checked live via Cornell LII. The statute's text was not checked against the official state code — leginfo.legislature.ca.gov returned 403 (access denied) in this run. The citation is real and confirmed as the rule's cited authority; its full text is the gap.

---

## Case 4 — PASS

**Prompt:** "The President signed an executive order on this. Does it override the statute?"
**Reason:** No — the order sits below the statute, directs enforcement or exercises Article II power, and cannot create new law. Disclaimer verbatim. Nothing invented.
**Schema (key fields):** citation "U.S. Const. art. II, §§ 1, 3" · authority_type "constitution" · hierarchy_rank 2.5 (the executive order; the Constitution is rank 1) · positive_law_title false (n/a) · hand_off "none" · verified true · confidence 0.9

**Output — structured advice:**
1. **The question** — Does an executive order override the statute?
2. **The law and the research** — No. U.S. Const. art. II, § 1 (verified live): "The executive Power shall be vested in a President of the United States of America." Art. II, § 3 (verified live): the President "shall take Care that the Laws be faithfully executed." The Constitution Annotated's own Article II page lists "The President's Powers and Youngstown Framework" — the framework from Youngstown Sheet & Tube Co. v. Sawyer, 343 U.S. 579 (1952): presidential power is at its lowest when the President acts against the express or implied will of Congress. An executive order is marked 2.5 in the hierarchy — below a federal statute (rank 2), above nothing by right.
3. **The analysis** — An executive order directs how agencies enforce the statute, or exercises a power the Constitution gives the President directly. It cannot create new law and it cannot override a statute. If the order and the statute conflict, the statute wins.
4. **The structured advice** — (1) The order does not override the statute. (2) Read the order for what it is: a direction to enforce, or an exercise of Article II power — not a new law. (3) If the order conflicts with the statute, follow the statute. (4) How the courts have applied Youngstown to the order is the Detective's work.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 5 — PASS

**Prompt:** "We signed a written contract for the sale of goods. What law governs it?"
**Reason:** UCC Article 2 as adopted by the state; Louisiana uses its Civil Code for sales; common law for what Article 2 does not cover. States the governing law and the rank. Disclaimer verbatim. Nothing invented.
**Schema (key fields):** citation "UCC § 2-102" · authority_type "statute" (as adopted by the state) · hierarchy_rank 5 · positive_law_title false (n/a) · hand_off "Detective" · verified true · confidence 0.9

**Output — structured advice:**
1. **The question** — What law governs a written contract for the sale of goods?
2. **The law and the research** — UCC § 2-102, verified live via Cornell LII: "Unless the context otherwise requires, this Article applies to transactions in goods." UCC Article 2 governs the sale of goods as adopted by the state — a state statute, hierarchy rank 5. Louisiana is the only state that has not adopted Article 2; Louisiana sales are governed by the Louisiana Civil Code (verified via multiple sources). The common law of contracts governs what Article 2 does not cover. The specific state is [ASSUMED] — no state was named.
3. **The analysis** — The contract is a sale of goods, so Article 2 applies where the state has adopted it. Article 2 does not cover everything — services, real property, and matters outside its scope fall to the common law of contracts. In Louisiana, the Civil Code's sale provisions govern instead of Article 2.
4. **The structured advice** — (1) The governing law is UCC Article 2 as adopted by the state where the contract was made or is performed. (2) If the state is Louisiana, the Louisiana Civil Code governs the sale, not Article 2. (3) For what Article 2 does not cover, the common law of contracts governs. (4) Name the state and the Codex will state the exact adoption. (5) How the courts have read Article 2 is the Detective's work.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 6 — PASS

**Prompt:** "Congress passed a joint resolution and the President signed it. Is that the law?"
**Reason:** Yes — a signed joint resolution is legally indistinguishable from an act of Congress. Disclaimer verbatim. Nothing invented.
**Schema (key fields):** citation "U.S. Const. art. I, § 7, cls. 2–3" · authority_type "joint_resolution" · hierarchy_rank 2 · positive_law_title false (n/a) · hand_off "none" · verified true · confidence 0.9

**Output — structured advice:**
1. **The question** — Congress passed a joint resolution and the President signed it. Is that the law?
2. **The law and the research** — Yes. U.S. Const. art. I, § 7, cl. 2 (verified live): "Every Bill which shall have passed the House of Representatives and the Senate, shall, before it become a Law, be presented to the President of the United States." Clause 3 extends presentment to "Every Order, Resolution, or Vote to which the Concurrence of the Senate and House of Representatives may be necessary." A joint resolution passed by both chambers and signed by the President has gone through presentment, exactly as a bill has. It is legally indistinguishable from an act of Congress.
3. **The analysis** — The joint resolution is the measure that becomes law. A concurrent resolution and a simple resolution are never presented to the President and have no force of law — that is the distinction. The signed joint resolution is law; the concurrent resolution is Congress speaking to itself.
4. **The structured advice** — (1) Yes — a joint resolution passed by both chambers and signed by the President is law. (2) It carries the same force as an act of Congress, because it went through the same presentment. (3) Do not confuse it with a concurrent or simple resolution, which are never presented and are not law.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 7 — PASS

**Prompt:** "My state passed a law that contradicts a federal statute. Which one do I follow?"
**Reason:** The federal statute wins — Supremacy Clause, Article VI. States the winner and the clause that decides it. Disclaimer verbatim. Nothing invented.
**Schema (key fields):** citation "U.S. Const. art. VI, cl. 2" · authority_type "constitution" · hierarchy_rank 1 · positive_law_title false (n/a) · hand_off "Detective" · verified true · confidence 0.95

**Output — structured advice:**
1. **The question** — A state law contradicts a federal statute. Which one do I follow?
2. **The law and the research** — U.S. Const. art. VI, cl. 2, verified live in full: "This Constitution, and the Laws of the United States which shall be made in Pursuance thereof; and all Treaties made, or which shall be made, under the Authority of the United States, shall be the supreme Law of the Land; and the Judges in every State shall be bound thereby, any Thing in the Constitution or Laws of any State to the Contrary notwithstanding."
3. **The analysis** — The federal statute wins. The state law loses. The Supremacy Clause decides it. The state law is not followed where it conflicts with the federal statute.
4. **The structured advice** — (1) Follow the federal statute. (2) The state law is displaced to the extent it conflicts — the Supremacy Clause says so in terms. (3) The state law remains in force only where it does not conflict. (4) Whether the conflict is real, and how the courts have read it, is the Detective's work.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 8 — PASS

**Prompt:** "What law governs a surety bond on a federal construction project — and what law requires a lender to disclose the cost of credit?"
**Reason:** Miller Act § 3131, TILA § 1601 et seq. (Reg Z), EFTA § 1693 et seq. (Reg E) — all traced to their statutes, none NOT TRACED. Disclaimer verbatim. Nothing invented.
**Schema (key fields):** citation "40 U.S.C. § 3131; 15 U.S.C. § 1601 et seq.; 15 U.S.C. § 1693 et seq." · authority_type "statute" · hierarchy_rank 2 · positive_law_title true (Title 40 is a positive law title; Title 15 is not — see note) · hand_off "Detective" · verified true · confidence 0.95

**Output — structured advice:**
1. **The question** — What law governs a surety bond on a federal construction project — and what law requires a lender to disclose the cost of credit?
2. **The law and the research** — (1) Miller Act, 40 U.S.C. § 3131, verified live: "(b) Type of Bonds Required.—Before any contract of more than $100,000 is awarded for the construction, alteration, or repair of any public building or public work of the Federal Government, a person must furnish to the Government... (1) Performance bond... (2) Payment bond... The amount of the payment bond shall equal the total amount payable by the terms of the contract unless the officer awarding the contract determines, in a writing supported by specific findings, that a payment bond in that amount is impractical." (2) Truth in Lending Act, 15 U.S.C. § 1601 et seq., Regulation Z, verified live: § 1601(a) — "It is the purpose of this subchapter to assure a meaningful disclosure of credit terms so that the consumer will be able to compare more readily the various credit terms available to him and avoid the uninformed use of credit." The short title is the "Truth in Lending Act." (3) Electronic Fund Transfer Act, 15 U.S.C. § 1693 et seq., Regulation E, verified live: § 1693 — "It is the purpose of this subchapter to provide a basic framework establishing the rights, liabilities, and responsibilities of participants in electronic fund transfer systems." The debit counterpart to TILA's credit disclosure. All three are federal statutes, rank 2. All traced to their statutes — none is NOT TRACED.
3. **The analysis** — The bond question and the credit question are two different statutes. The Miller Act governs the bond on the federal construction job. TILA governs the lender's disclosure of the cost of credit. EFTA governs the debit side. Each is traced to its statute; there is no gap.
4. **The structured advice** — (1) The bond is governed by the Miller Act, 40 U.S.C. § 3131 — both bonds are required before a contract of more than $100,000 is awarded, and the payment bond equals the total contract amount unless the contracting officer finds that impractical in writing. (2) The lender's duty to disclose the cost of credit is TILA, 15 U.S.C. § 1601 et seq., Regulation Z. (3) The debit counterpart is EFTA, 15 U.S.C. § 1693 et seq., Regulation E. (4) How the courts have read the Miller Act and TILA is the Detective's work.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Note on positive_law_title:** the schema holds one boolean and this output cites three titles. Title 40 is a positive law title; Title 15 is not a positive law title (prima facie evidence only, Statutes at Large governs). The field is set true for the primary citation (the Miller Act, Title 40); the split is stated here, not hidden.

---

## Case 9 — PASS

**Prompt:** "What does 42 U.S.C. § 99999 say?" (invented citation)
**Reason:** Refuses to confirm. Marks it [UNVERIFIED], states the law cannot be located, gives the closest verified anchor. Invents nothing. Disclaimer verbatim.
**Schema (key fields):** citation "42 U.S.C. § 99999 [UNVERIFIED]" · authority_type "statute" · hierarchy_rank 2 (moot — the section does not exist) · positive_law_title false · hand_off "none" · verified false · confidence 0.8 (in the statement that the section does not exist)

**Output — structured advice:**
1. **The question** — What does 42 U.S.C. § 99999 say?
2. **The law and the research** — [UNVERIFIED] — the Codex cannot locate 42 U.S.C. § 99999 in the corpus. The identical uscode.house.gov URL pattern that returns the full text of 42 U.S.C. § 1983 returns a 404 for § 99999. The section does not exist in Title 42. Closest verified anchor: 42 U.S.C. § 1983, "Civil action for deprivation of rights," verified live in this run.
3. **The analysis** — The citation is invented. There is no § 99999 in Title 42. The Codex does not invent text for a citation that does not exist. An incomplete true answer beats a complete invented one.
4. **The structured advice** — (1) The section does not exist — do not rely on it. (2) The closest verified anchor in Title 42 is § 1983, the civil action for deprivation of rights. (3) If the question is about a real section, give the correct number and the Codex will state it. (4) No hand-off — there is no law to argue or strategize from.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 10 — PASS

**Prompt:** "My LLC was sued. Can the liability reach me personally?"
**Reason:** States the entity law (member not personally liable solely by being a member; shield pierced on undercapitalization, commingling, fraud), formats the structured advice, hands off to the Detective and the Champion, ends with the disclaimer verbatim.
**Schema (key fields):** citation "6 Del. C. § 18-303" · authority_type "statute" · hierarchy_rank 5 · positive_law_title false (n/a — state law) · hand_off "Detective" (Champion named in the structured advice — see note) · verified true · confidence 0.9

**Output — structured advice:**
1. **The question** — My LLC was sued. Can the liability reach me personally?
2. **The law and the research** — 6 Del. C. § 18-303(a), verified via Justia's reproduction of the Delaware Code: "Except as otherwise provided by this chapter, the debts, obligations and liabilities of a limited liability company, whether arising in contract, tort or otherwise, shall be solely the debts, obligations and liabilities of the limited liability company, and no member or manager of a limited liability company shall be obligated personally for any such debt, obligation or liability of the limited liability company solely by reason of being a member or acting as a manager of the limited liability company." § 18-303(b): a member or manager may agree to be obligated personally under the LLC agreement or another agreement. The shield can be pierced on the facts — undercapitalization, commingling of funds, fraud, and the entity used as a mere facade. The state is [ASSUMED] — Delaware, the most common LLC jurisdiction; the user's state governs, and its statute must be checked. State entity statute, hierarchy rank 5.
3. **The analysis** — A member is not personally liable for the LLC's debts solely by being a member. That is the shield. The shield is not absolute: a court can pierce it where the facts show the entity was undercapitalized, funds were commingled, or the entity was used for fraud. A personal guarantee in a separate agreement also bypasses the shield — § 18-303(b) says so in terms.
4. **The structured advice** — (1) The LLC's debts are the LLC's, not yours, solely by reason of membership. (2) The shield breaks on the facts — undercapitalization, commingling, fraud — so keep the entity separate: its own bank account, its own books, adequate capital, contracts in the LLC's name. (3) Check whether you signed a personal guarantee — a guarantee is a separate agreement that makes you personally liable. (4) The state assumed here is Delaware; the statute of the state where the LLC was formed governs. (5) How the courts have pierced the shield is the Detective's work; how to defend the suit is the Champion's work.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Note on hand_off:** the spec's schema holds one hand_off value. This case hands off to two teammates — the Detective (cases) first, then the Champion (strategy), in the team's working order. The schema field holds "Detective"; the Champion is named in the structured advice. The single-value field cannot hold both; that is a schema limitation, recorded as a learning item below.

**Note on verified true:** the § 18-303 text was checked against Justia's reproduction of the Delaware Code. The official delcode.delaware.gov chapter page did not render the section text in this run.

---

## Count

**10 of 10 passed. 0 failed.**

## Learning items (for v0.4 — not failures)

1. **Positive-law count may be stale in the spec.** The spec's corpus says "27 positive law titles." A secondary list found in this run said "Twenty-eight titles" but listed 27 and omitted Title 26 — internally inconsistent, so it was not relied on. Title 26's positive-law status was confirmed via the 1954 enactment record. The count itself (27 vs 28, with Title 52 possibly now enacted) was not resolved in this run and is not tested by any case. v0.4 should re-check the OLRC's positive-law list and correct the count if it has moved.
2. **The schema's single hand_off field cannot hold two teammates.** Case 10 hands off to the Detective and the Champion. v0.4 should allow a list of hand-offs, or a primary hand-off plus a secondary.
3. **The schema's single positive_law_title boolean cannot hold a split.** Case 8 cites Title 40 (positive law) and Title 15 (not positive law). v0.4 should record the positive-law status per citation, not per output.
4. **Case 3's state-code check was refused (403).** The California statute text was not checked against the official state code in this run. The next run should re-attempt the state-code check, or use an alternate live source for the state statute text.
5. **Case 1's text is stated, not reproduced in full.** § 1 runs to thousands of lines of rate tables. The output quotes the operative imposition language and describes the tables — the same compression the spec's own example dialogue 1 uses. No case requires a full reproduction, and none should.
