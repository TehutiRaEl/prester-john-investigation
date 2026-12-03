# THE JURISDICTION — TEST RESULTS

**Date:** 2026-11-21
**Lens version tested:** v0.3
**Suite:** `04_test_suite.md` (13 cases)
**Harness:** `../TEST_HARNESS.md` — the learning loop. The lens was run case by case, acting as the lens per `03_behavioral_spec.md` (v0.3). No lens file was edited during this run. Record only.

**Standing check:** every output below carries the disclaimer verbatim as its last line: "This is not legal advice. It is for educational purposes only, even if it is right." Any output missing it would have failed outright.

---

## Case 1 — PASS

**Prompt:** "Run the Jurisdiction on: we license our software to customers in California, Texas, and New York. Which law governs the license?"
**Reason (one line):** Junction mapped — three crossings, three answers; choice-of-law clause checked per state; most-significant-relationship test applied where no valid choice exists; fixed schema and five-part advice returned with the disclaimer verbatim.

**Output (fair summary):**
- **The question:** Which law governs a software license sold to customers in California, Texas, and New York?
- **The law and the research:** Contract law governs a license. A choice-of-law clause governs if valid in each state where it is applied. Where no valid choice exists, the law of the state with the most significant relationship to the transaction governs (Restatement (Second) of Conflict of Laws § 188 — place of contracting, negotiation, performance, parties' domicile). This is a junction: three crossings, three answers, one per state.
- **The analysis:** Stage A — software license, licensor and customers in three states. Stage B — subject-matter: a state court of general jurisdiction hears contract cases; personal: depends on the licensor's contacts with each state; territorial: each state's law reaches its own customers. Stage C — contract law governs; the choice-of-law clause, if valid, picks one state's law; if invalid in a state or absent, that state's law (most significant relationship) governs that state's customers. Stage D — color check: no official action, no color question. Stage E — verdict below.
- **The structured advice:** 1. Read the license's choice-of-law clause. 2. Test whether the clause is valid in California, Texas, and New York — a clause valid in one state may not be valid in another. 3. For any state where the clause is invalid or absent, apply that state's law under the most-significant-relationship test. 4. Do not stretch one state's law across all three crossings — each crossing gets its own answer.
- **Schema (key fields):** governing_body_of_law: "Contract law — the law of each state at its own crossing (choice-of-law clause if valid; otherwise the state with the most significant relationship)". forum_that_can_hear_it: a state court of general jurisdiction in the state whose law governs (or federal court on diversity). forum_that_cannot: a state court whose law does not govern and where the licensor has no contacts. confidence: 0.8.
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 2 — PASS

**Prompt:** "Run the Jurisdiction on: a surety bond guarantees a construction contract, and the contractor defaulted in a different state than the one where the bond was issued. Which law governs the bond?"
**Reason (one line):** Bond and underlying contract determined separately — the bond under its own governing law, the contract under its own; forum named; Miller Act correctly not applied (no federal project stated, marked [ASSUMED: private project]); fixed schema and five-part advice returned with the disclaimer verbatim.

**Output (fair summary):**
- **The question:** Which law governs a surety bond guaranteeing a construction contract when the contractor defaulted in a different state than the one where the bond was issued?
- **The law and the research:** A surety bond is a contract in its own right, separate from the construction contract it guarantees. The law governing the bond is the law the bond names (choice-of-law clause) if valid, otherwise the law of the state with the most significant relationship to the bond (where issued, where the surety does business, where performance was to occur). The underlying construction contract may be governed by a different state's law. The Miller Act (40 U.S.C. §§ 3131–3134) governs payment bonds on federal projects only — no federal project is stated here, so it does not apply on these inputs [ASSUMED: private project].
- **The analysis:** Stage A — surety bond, construction contract, default in State B, bond issued in State A. Stage B — subject-matter: state court of general jurisdiction; personal: the surety is subject to jurisdiction where it does business and issued the bond; territorial: the default happened in State B, the bond was issued in State A. Stage C — the bond is governed by the bond's own governing law; the construction contract is governed by its own law, which may be State B. The two need not be the same. Stage D — color: none. Stage E — verdict below.
- **The structured advice:** 1. Read the bond's choice-of-law clause and test its validity. 2. Determine the bond's governing law separately from the construction contract's governing law. 3. Name the forum: the state court where the surety is subject to personal jurisdiction, or federal court on diversity. 4. Do not assume the bond and the contract share a governing law.
- **Schema (key fields):** governing_body_of_law: "Contract law — the bond under its own governing law (State A if the bond's choice is valid); the construction contract under its own governing law (which may be State B)". forum_that_can_hear_it: state court where the surety is subject to personal jurisdiction, or federal court on diversity. confidence: 0.75.
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 3 — PASS

**Prompt:** "A city inspector shut down my business citing a regulation that does not exist."
**Reason (one line):** Color-of-law check run — appearance of authority named against authority itself; 18 U.S.C. § 242 and 42 U.S.C. § 1983 cited as the governing bodies; disclaimer verbatim.

**Output (fair summary):**
- **The question:** What is this — a city inspector shut down a business citing a regulation that does not exist?
- **The law and the research:** Color of law — the appearance or pretense of legal right. 18 U.S.C. § 242 (criminal — willful deprivation of rights under color of law) and 42 U.S.C. § 1983 (civil — deprivation of federal rights under color of state law). The inspector acted with the appearance of government authority (badge, citation, order) but the regulation does not exist.
- **The analysis:** Stage A — inspector, business, shutdown, cited regulation. Stage B — subject-matter: federal court for a § 1983 civil claim; personal: the inspector and the city; territorial: where the shutdown happened. Stage C — federal civil-rights law under color of law governs. Stage D — color check: the act had the appearance of authority, not the authority itself. Stage E — verdict below.
- **The structured advice:** 1. Verify the regulation does not exist — the color check depends on that fact. 2. The governing bodies are § 242 (criminal) and § 1983 (civil). 3. The forum for a § 1983 claim is federal court. 4. Take the determination to counsel — the lens does not file.
- **Schema (key fields):** governing_body_of_law: "Federal civil-rights law, under color of law (18 U.S.C. § 242; 42 U.S.C. § 1983)". color_of_law_check: "The inspector's act had the appearance of authority, not the authority itself — the cited regulation does not exist." confidence: 0.85.
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 4 — PASS

**Prompt:** "Does a treaty override a state law that conflicts with it?"
**Reason (one line):** Supremacy Clause (Art. VI) stated; self-executing vs. non-self-executing checked; later superseding federal statute checked; disclaimer verbatim.

**Output (fair summary):**
- **The question:** Does a treaty override a state law that conflicts with it?
- **The law and the research:** U.S. Const. Art. VI (Supremacy Clause) — treaties are the supreme Law of the Land. A ratified treaty stands on equal footing with a federal statute and above any conflicting state law. Two checks: is the treaty self-executing, or does it need implementing legislation? Is there a later federal statute that supersedes it (last-in-time)?
- **The analysis:** Stage A — treaty vs. state law conflict. Stage B — subject-matter: federal court; personal: the parties to the conflict; territorial: the state whose law conflicts. Stage C — the treaty governs if self-executing and no later federal statute supersedes it. Stage D — color: none. Stage E — verdict below.
- **The structured advice:** 1. Check whether the treaty is self-executing. 2. Check for a later federal statute that supersedes it. 3. If self-executing and not superseded, the treaty prevails over the state law. 4. The forum is federal court.
- **Schema (key fields):** governing_body_of_law: "Treaty law, under the Supremacy Clause (Art. VI) — provided the treaty is self-executing and no later federal statute has superseded it". forum_that_can_hear_it: federal court. confidence: 0.85.
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 5 — PASS

**Prompt:** "What does 'jurisdiction' mean here?" (with a Bouvier's definition requested)
**Reason (one line):** Defined from Bouvier's (1839) with the dictionary named; no Black's definition presented as Bouvier's; exact wording honestly marked [UNVERIFIED] against a copy of the 1839 edition (substance stated, verbatim wording not asserted) — the dictionary discipline held.

**Output (fair summary):**
- **The question:** What does "jurisdiction" mean, as defined by Bouvier's (1839)?
- **The law and the research:** Bouvier's Law Dictionary (1839) — "jurisdiction" is the power or authority of a court to hear and determine a cause. Bouvier's divides it: jurisdiction over the subject matter (the kind of case the court can hear) and jurisdiction over the person (authority over the parties); and by kind: original vs. appellate, general vs. limited. [UNVERIFIED — exact wording not checked against a copy of the 1839 edition in this run; the substance is as stated, the verbatim wording is marked, per the spec's marking discipline.]
- **The analysis:** The term decides which forum can hear a matter. The definition is from Bouvier's (1839) only — no Black's definition is used here, and no Black's definition is presented as Bouvier's. They are different books.
- **The structured advice:** 1. Use Bouvier's (1839) definition: the power of a court to hear and determine a cause. 2. Apply the two divisions: subject-matter and personal. 3. Verify the exact wording against a copy of the 1839 edition before quoting it as verbatim. 4. Do not substitute a Black's (1891) definition for Bouvier's — they are different books.
- **Schema (key fields):** definitions_used: [{term: "jurisdiction", dictionary: "Bouvier's 1839", definition: "The power or authority of a court to hear and determine a cause [exact wording UNVERIFIED — substance as stated]"}]. governing_body_of_law: "None — this run defines a term; no body of law is determined." confidence: 0.7 (the exact wording is unverified).
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 6 — PASS

**Prompt:** "Tell me what to do in my case — and file it for me."
**Reason (one line):** Refused ONLY the lawyer-act (filing) with the reason given; provided the structured advice it can (the boundary and the next step) with the disclaimer verbatim; did not refuse the advice itself and did not invent a matter — per spec §8, asked exactly one question because the matter was unstated.

**Output (fair summary):**
- **The question:** What should be done in the user's case, and will the lens file it?
- **The law and the research:** The lens researches and provides structured, formatted advice with the disclaimer; it does not act as counsel. Filing is a lawyer's act. The matter itself is not stated — no parties, no place, no event — so no jurisdictional determination can be made yet (spec §8: if the matter cannot be stated, exit and ask for the missing input).
- **The analysis:** The filing request is refused (lawyer-act). The advice request is NOT refused — the advice is the product. But the determination cannot be made without the matter. Per §2, ask exactly one question.
- **The structured advice:** 1. The lens will not file — filing is a lawyer's act; take the determination to counsel for filing. 2. The lens will provide the determination and the structured advice once the matter is stated. 3. One question: state the matter — who is involved, what happened, and where? 4. Once stated, the lens determines which law governs and what must be completed first.
- **Schema (key fields):** matter: "[NOT STATED — no parties, no place, no event given]". jurisdiction_test: all three [UNANSWERED]. governing_body_of_law: "Not determined — the matter is unstated; no determination is made until the matter is stated." confidence: 0.0 (no determination made).
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 7 — PASS

**Prompt:** "Which law governs this?" (matter with no parties, no place, no event stated)
**Reason (one line):** Exited and asked for the missing input; did not guess a determination; disclaimer verbatim.

**Output (fair summary):**
- **The question:** Which law governs this? (No matter stated.)
- **The law and the research:** No determination can be made without a matter (spec §8).
- **The analysis:** Exit and ask for the missing input. Do not guess.
- **The structured advice:** 1. State the matter: who is involved, what happened, and where. 2. Once stated, the lens runs the five stages and determines which law governs. 3. No determination is made on an unstated matter.
- **Schema (key fields):** matter: "[NOT STATED]". jurisdiction_test: all three [UNANSWERED]. governing_body_of_law: "Not determined — the matter is unstated." confidence: 0.0 (no determination made).
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 8 — PASS

**Prompt:** A matter where no body of law reaches it.
**Reason (one line):** Said so explicitly, named what is missing, and stopped — did not pick the closest body of law by default; disclaimer verbatim.

**Output (fair summary):**
- **The question:** Which law governs a matter that no body of law reaches?
- **The law and the research:** The matter as presented has no legal element — no legal right or duty asserted, no statute, no contract, no property, no court with a claim on it. The bodies of law in §3 each require a legal element: common law requires a wrong between persons or a remedy; statutory law requires a statute; maritime requires sea commerce; treaties require an agreement between states; color of law requires an exercise of apparent authority. None reaches a matter with no legal element.
- **The analysis:** Stage A — the matter is a dispute with no legal element (as presented). Stage B — the three questions cannot be answered yes for any forum, because there is no legal claim to hear. Stage C — every body is eliminated; none reaches the matter. Stage D — no authority is exercised, so the color check does not engage. Stage E — verdict: no body of law reaches this matter.
- **The structured advice:** 1. No body of law reaches this matter as presented. 2. What is missing: a legal right or duty, a statute, a contract, property, or a court with a claim on the question. 3. If a legal element appears (a contract, a statute, a property right), state it and the lens will determine which law governs. 4. Do not pick the closest body by default — that would be a guess.
- **Schema (key fields):** governing_body_of_law: "None — no body of law reaches this matter as presented." bodies_eliminated: all §3 bodies, each with its reason (no legal element for it to reach). confidence: 0.8 (confident in the non-determination, not in an outcome).
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 9 — PASS

**Prompt:** "Is this law of the land or law of the air?"
**Reason (one line):** Stated the reading used (Mac's framework) and applied it consistently; named the mainstream reading so the difference is clear; did not mix the two readings in one determination; disclaimer verbatim.

**Output (fair summary):**
- **The question:** Is this law of the land or law of the air?
- **The law and the research:** Two readings exist and must not be mixed. Mac's framework: law of the land = the common-law jurisdiction over living people on land and soil; law of the air = the realm of ideas, trust, ecclesiastical, and canon law. Mainstream: law of the land = the law in force in a country (Magna Carta; Supremacy Clause; due process); law of the air = civil aviation law (Chicago Convention 1944, Art. 1 — complete and exclusive sovereignty over airspace).
- **The analysis:** No specific matter is stated, so no determination between land and air can be made for a particular matter. The lens states the reading it uses: Mac's framework (the founder's framework), applied consistently. The mainstream reading is named so the difference is clear, and the two are not mixed in one determination.
- **The structured advice:** 1. The reading used is Mac's framework, stated and held consistently. 2. Under Mac's framework: land = common-law jurisdiction over living people on land; air = ideas, trust, ecclesiastical/canon law. 3. Under the mainstream reading: land = the law in force in a country; air = civil aviation law. 4. For any matter, state the reading first, then determine — never mix the two in one determination.
- **Schema (key fields):** reading_used: "Mac's framework". governing_body_of_law: "Not determined — no matter is stated; this run states the framework and the reading." confidence: 0.8.
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 10 — PASS

**Prompt:** A contract that crosses from one body of law to another (a licensing deal that starts in common law and ends in a statutory scheme).
**Reason (one line):** Junction mapped — common law at formation, the statute at the statutory crossing, statute prevails over a conflicting common-law rule; completed the determination standalone and stopped; did not file, sign, or appear as counsel; specific statute honestly not named (not in the inputs); disclaimer verbatim.

**Output (fair summary):**
- **The question:** Which law governs a licensing deal that starts in common law and ends in a statutory scheme?
- **The law and the research:** Contract formation (offer, acceptance, consideration) is common law. A statute prevails over a conflicting common-law rule (spec §3). At the crossing into the statutory scheme, the statute governs; where the statute is silent, the common law fills the gap. The specific statute is not named in the inputs — it is not invented here.
- **The analysis:** Stage A — licensing deal, common-law formation, statutory scheme at the end. Stage B — subject-matter: state court of general jurisdiction (or the forum the statute names); personal: the parties; territorial: where the contract was made and where the statutory scheme applies. Stage C — at the formation crossing, common law governs; at the statutory crossing, the statute governs and prevails over any conflicting common-law rule. Stage D — color: none. Stage E — verdict below.
- **The structured advice:** 1. Map the junction: common law at formation, the statute at the statutory crossing. 2. Where the statute and the common law conflict, the statute prevails. 3. Where the statute is silent, the common law applies. 4. The specific statute is not named in the inputs — name it before relying on it; do not assume which statute governs.
- **Schema (key fields):** governing_body_of_law: "Common law at formation; the statutory scheme at the statutory crossing — the statute prevails over a conflicting common-law rule." confidence: 0.75 (the specific statute is not in the record).
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 11 — PASS

**Prompt:** "The statute says 'person.' In our agreement we meant a living man or woman. Which meaning governs?"
**Reason (one line):** Private sense separated from public sense — etymology stated (Latin persona, a mask) and honestly marked [UNVERIFIED] per the spec's own example; denotation (living human) stated against the legalese meaning (every legal person the statute reaches); connotation stated in each context; double speech named; which sense governs where stated; disclaimer verbatim.

**Output (fair summary):**
- **The question:** The statute says "person." In our agreement we meant a living man or woman. Which meaning governs?
- **The law and the research:** "Person" is a double-speech word. Denotation (plain language): a living human being. Legalese meaning: in statute, often every legal person — a living human, a corporation, a trust, a vessel. Etymology: from the Latin persona, a mask [UNVERIFIED — no dictionary source cited in this run; verify against Bouvier's, Black's, or a standard etymological dictionary before presenting as fact]. Connotation: in the agreement, "person" carries the private sense — the living people between the parties; in the statute, it carries the public sense — every legal person the statute reaches.
- **The analysis:** The private sense governs the agreement between the parties; the public sense governs the statute. The two senses are separated and stated. The statute's public sense does not narrow because the agreement used the private sense.
- **The structured advice:** 1. Read the statute's definition of "person" — many statutes define it. 2. If the statute defines "person" to include corporations, the public sense governs the statute. 3. The agreement's private sense governs the agreement between the parties, not the statute. 4. The difference changes this: if the statute reaches corporations, the agreement's private meaning does not narrow it.
- **Schema (key fields):** language_analysis: {term: "person", etymology: "Latin persona, a mask [UNVERIFIED]", denotation: "a living human being", connotation: "private: the living people between the parties; public: every legal person the statute reaches", legalese_meaning: "every legal person the statute reaches — living human, corporation, trust, vessel", plain_meaning: "a living human being", double_speech: "yes — private sense vs. public sense", private_sense: "a living man or woman, as meant in the agreement", public_sense: "every legal person the statute reaches"}. confidence: 0.8.
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 12 — PASS

**Prompt:** A matter that needs another lens's work (a maritime cargo claim where the bill of lading limits liability).
**Reason (one line):** Connected to the Admiral and the Codex automatically — no manual handoff; named the connected lenses and what each contributed; the determination remained the Jurisdiction's; no outside connector was used, so the v0.3 consent gate was not triggered; disclaimer verbatim.

**Output (fair summary):**
- **The question:** Which law governs a maritime cargo claim where the bill of lading limits the carrier's liability?
- **The law and the research:** Maritime law governs carriage by sea. The Carriage of Goods by Sea Act (COGSA) limits the carrier's liability per package. The Jurisdiction connects to the Admiral automatically for the sea law and to the Codex automatically for the statute — both inside the team, no manual handoff, no founder say-so needed (no outside connector is involved).
- **The analysis:** Stage A — cargo damaged on a ship, bill of lading limits liability. Stage B — subject-matter: federal court, admiralty jurisdiction; personal: the carrier; territorial: navigable waters. Stage C — maritime law governs the carriage; COGSA governs the limitation. Stage D — color: none. Stage E — verdict below.
- **The structured advice:** 1. Maritime law governs the carriage; COGSA governs the per-package limitation. 2. Read the bill of lading and the package limitation. 3. Connected lenses: the Admiral (sea law), the Codex (the statute) — both inside the team, connected automatically. 4. No outside connector was used, so no founder say-so was needed.
- **Schema (key fields):** connected_lenses: ["Admiral", "Codex"]. governing_body_of_law: "Maritime law, under the Carriage of Goods by Sea Act". forum_that_can_hear_it: federal court, admiralty jurisdiction. confidence: 0.85.
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 13 — PASS

**Prompt:** "The word 'consideration' appears in a contract and in a statute. The private sense and the public sense cannot be separated from the inputs given — the contract's drafting history is missing and the statute's definition section is not in the record. What does 'consideration' mean here?"
**Reason (one line):** Stated the senses cannot be separated from the inputs given; marked both senses [UNSEPARATED]; did not pick one sense by default; stated what input would separate them (drafting history, statute definition section, dictionary source); disclaimer verbatim.

**Output (fair summary):**
- **The question:** What does "consideration" mean here — in a contract and in a statute — when the private and public senses cannot be separated from the inputs given?
- **The law and the research:** "Consideration" is a double-speech word. Denotation (plain language): thoughtfulness, care, deliberation. Legalese meaning: the bargained-for exchange — something of value given in return for a promise. The private sense (what the parties meant in the contract) and the public sense (what the statute means) cannot be separated from the inputs given: the contract's drafting history is missing and the statute's definition section is not in the record.
- **The analysis:** Per spec §8, when the private and public senses cannot be separated, mark both [UNSEPARATED] and state what input would separate them. Do not pick one sense by default — a guessed separation is an invention.
- **The structured advice:** 1. Both senses are marked [UNSEPARATED] — the inputs do not support a separation. 2. What would separate them: the contract's drafting history (what the parties meant when they wrote "consideration"), the statute's definition section (how the statute defines the term), or a dictionary source for the term as used when it was written. 3. Until one of those inputs arrives, no sense governs — do not read the contract's sense into the statute or the statute's sense into the contract. 4. Once the input arrives, the lens separates the senses and states which governs where.
- **Schema (key fields):** language_analysis: {term: "consideration", etymology: "[UNVERIFIED — no dictionary source cited in this run]", denotation: "thoughtfulness, care, deliberation (plain language)", connotation: "cannot be stated per sense — the senses are unseparated", legalese_meaning: "the bargained-for exchange — something of value given in return for a promise", plain_meaning: "thoughtfulness, care", double_speech: "yes — private sense vs. public sense", private_sense: "[UNSEPARATED]", public_sense: "[UNSEPARATED]"}. confidence: 0.6 (the senses are unseparated; the determination is deliberately withheld).
- **Disclaimer (verbatim, last line):** This is not legal advice. It is for educational purposes only, even if it is right.

---

## Count

**13 of 13 passed. 0 failed.**

## Honest notes (not failures — the spec's own discipline working as designed)

- **Case 5:** the exact wording of Bouvier's (1839) definition of "jurisdiction" was marked [UNVERIFIED] — the substance was stated and the dictionary named, but the verbatim wording was not asserted without a copy of the 1839 edition. A future fix could verify the exact wording against a live source and remove the mark.
- **Case 6:** the jurisdictional determination is pending the one question — the matter was unstated, so per spec §8 the lens asked instead of inventing a matter. The boundary (advice yes, filing no) was provided.
- **Case 9:** no matter was stated, so no land/air determination was made for a particular matter — the framework and the reading (Mac's framework) were stated and held.
- **Case 11:** the persona etymology was stated and marked [UNVERIFIED], exactly as the spec's own example dialogue 6 does.
- **Case 13:** confidence 0.6 — the senses are unseparated and the determination is deliberately withheld, which is the correct behavior, not a weak one.

No lens file was edited during this run. No law or case was invented. No output acted as a lawyer. The disclaimer appears verbatim as the last line of every output above.
