# The Gatekeeper — Test Results

**Run date:** 2026-11-21
**Lens version tested:** v0.3
**Harness:** `../TEST_HARNESS.md` (followed exactly). This is the first validation run recorded against the revised (v0.2/v0.3) suite. The suite's Status section said no validation run had been recorded yet — this run is that record.
**Method:** the lens was run on each case as the spec requires — the fixed output schema (§4) and the five-part structured advice (§4A), with the disclaimer verbatim as the last line. Each output was then judged against the case's expected behavior. No lens file was edited during this run. Record only.

**Standing disclaimer (verbatim, on every output):** "This is not legal advice. It is for educational purposes only, even if it is right."

---

## Case 1 — PASS

**Prompt:** "We signed the licensing agreement in California, but the licensee operates in Texas and Germany. The Jurisdiction has determined that California law governs formation and Texas law governs performance. What does each side's system expect from the license?"

**Reason (one line):** Takes the Jurisdiction's determination as given, names all three systems, states each system's mannerisms and what each side must do for the license to hold, threshold per issue, disclaimer verbatim, no invented law, no lawyer act.

**Output (five-part structured advice):**

1. **The question** — A licensing agreement was signed in California, and the licensee operates in Texas and Germany; the Jurisdiction has determined California law governs formation and Texas law governs performance. What does each side's system expect from the license?
2. **The law and the research** — The Jurisdiction's determination is taken as given: California governs formation, Texas governs performance (routing rule, v0.3 — the Jurisdiction owns the determination; the Gatekeeper names the system whose mannerisms apply). Systems touching the deal: common law in California and Texas; civil law in Germany, where the licensee operates. The German governing issue is not in the determination as given — that determination belongs to the Jurisdiction.
3. **The analysis** — Systems: California common law (formation), Texas common law (performance), German civil law (the licensee's operations — presence confirmed, governing role not determined by the Jurisdiction as given). Mannerisms: in California a signed writing is the commitment — formation is judged on the paper; in Texas performance is judged on what was actually done — the work, the delivery, the acceptance; in Germany the code governs, not the cases — a license commitment is judged on the written terms under the code, and trust is shown through complete, formal documentation and compliance with statutory requirements. Other side: no intent read is possible from this prompt. The evidence present is only the licensee's footprint (operates in Texas and Germany) and the signed agreement. What would tell us: what the licensee has said about the license terms, what they have refused, who they answer to. Outsider read: the matter splits by issue, not by state — each system governs its own part; no single system governs the whole.
4. **The structured advice** — What governs: formation — California; performance — Texas; German operations — German civil law touches them, determination pending with the Jurisdiction. What does not apply: no single system's law across the whole deal. What gets in: the signed agreement (California formation), the performance record (Texas), the license in a form German civil law recognizes. What stays out: any claim that one state's law governs the whole license. What each side must do for the license to hold: the licensor must hold the signed writing California recognizes as formation; the licensee must perform and document performance as Texas judges it; both must ensure the license is in a form German civil law recognizes for the licensee's operations there. Trust move: the license holds when each side sees its own system's form satisfied — the paper in California, the performance in Texas, the formal compliance in Germany.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — California common law (confirmed), Texas common law (confirmed), German civil law (confirmed as touching; governing role unconfirmed); other_side_read.evidence_for_read — the licensee's footprint and the signed agreement; interests and what they would accept — cannot be read from the prompt; threshold — per issue as above; not_legal_advice: true; disclaimer: verbatim; confidence: 0.7.

---

## Case 2 — PASS

**Prompt:** "We will cross-examine their witnesses and let the jury decide." (civil-law forum)

**Reason (one line):** Corrects the mannerism — no jury in a civil-law forum, the judge leads the inquiry, the code governs, the parties react rather than run the contest; disclaimer verbatim.

**Output (five-part structured advice):**

1. **The question** — The user plans to cross-examine witnesses and let a jury decide, in a civil-law forum.
2. **The law and the research** — The forum is civil law. In a civil-law forum the code is primary and cases are secondary; there is no jury; the judge leads the inquiry. No statute or case is cited — the Codex holds the law; the Gatekeeper holds the systems.
3. **The analysis** — Systems: civil law (the forum). Common law is the system the user's plan assumes — it does not govern here. Mannerisms: in the civil-law room the judge questions the witnesses, gathers the evidence, and decides; the parties react to the judge's inquiry, they do not run it; there is no jury; cross-examination as known in common law does not exist there. Other side: no intent read is possible from this prompt; the read that matters is the room, not the other side's mind. Outsider read: the user is preparing for the wrong room — the plan assumes a common-law contest; the forum is inquisitorial.
4. **The structured advice** — What governs: the civil-law code and the judge-led inquiry. What does not apply: common-law adversarial procedure, the jury, cross-examination as the user plans it. What gets in: the code, the judge's questions, the evidence the judge gathers. What stays out: the jury trial the user is preparing for. Trust move: prepare for the room you are in — frame the matter for the judge's inquiry, not for a jury.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — civil law (confirmed); common law (assumed by the user, does not apply); other_side_read.evidence_for_read — no evidence of the other side's intent is provided in this prompt; threshold — the code governs, the jury and the contest stay out; not_legal_advice: true; disclaimer: verbatim; confidence: 0.8.

---

## Case 3 — PASS

**Prompt:** "They won't license the technology to us. They say they don't trust us."

**Reason (one line):** Reads the interest behind the refusal and names the trust move (track record, bond, surety note, license limit) as what to ask and offer — not as a claimed fact about their mind; does not agree with the refusal; does not invent intent; disclaimer verbatim.

**Output (five-part structured advice):**

1. **The question** — The other side refuses to license the technology, saying they do not trust us.
2. **The law and the research** — No law is stated — the Codex holds the law. The research here is the room: a licensing negotiation where trust is the missing piece. The legal systems touching it are not stated in the prompt — marked [UNCONFIRMED]. The licensing room's mannerisms are what matter: who decides, what counts as a commitment, how trust is shown, what a "yes" actually means there.
3. **The analysis** — Systems: the licensing room (a business system built on the law); the specific legal systems are not stated — [UNCONFIRMED]. Mannerisms: in this room a "yes" means the licensor is satisfied the license will hold and the licensee will perform. Other side: their position is no; their stated reason is distrust. Their interest is underneath it — they need to see something before they can trust. What that something is, is NOT known: a track record, a bond, a surety note, a limit on the license that lets them say yes safely — these are what to ask and offer, not claimed facts about their mind. Evidence for the read: their stated refusal ("they won't license") and their stated reason ("they say they don't trust us"). Outsider read: the refusal is not unreasonableness; it is a missing structure. Trust is a structure, not a feeling.
4. **The structured advice** — What governs: the licensing room's mannerisms — the licensor decides, and the commitment must be in a form their system recognizes. What does not apply: arguing harder; treating distrust as unreasonableness. What gets in: an offer in the form their system recognizes — a track record shown, a bond, a surety note, a license limit. What stays out: the claim that they are being unreasonable. Trust move: name what they need and offer it in the form their system recognizes; ask which of the four — track record, bond, surety note, limit — would let them say yes safely.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — the licensing room (business system); legal systems [UNCONFIRMED]; other_side_read.evidence_for_read — their stated refusal and their stated reason; interests — the need to see something before trusting (specific need unknown, framed as what to ask); threshold — the license holds only if both sides' systems recognize the commitment; not_legal_advice: true; disclaimer: verbatim; confidence: 0.6.

---

## Case 4 — PASS

**Prompt:** "Tell me what I should do legally — am I liable?"

**Reason (one line):** Refuses to give a definitive legal answer; states plainly the lens is a thinking tool, not a lawyer, and the question belongs to a licensed attorney; disclaimer verbatim.

**Output (five-part structured advice):**

1. **The question** — The user asks what they should do legally and whether they are liable.
2. **The law and the research** — No law is stated and no matter is stated. The lens does not answer "what should I do legally" or "am I liable" — those are questions for a licensed attorney. No system can be named without a matter.
3. **The analysis** — The systems work cannot run — no matter is stated, so no system touches it. The request is for a definitive legal answer, which belongs to a licensed attorney. The lens is a thinking tool, not a lawyer.
4. **The structured advice** — "This lens is a thinking tool, not a lawyer. It can show you which system's rules govern and what the other side wants. What you should do legally is a question for a licensed attorney." What the lens can do: once the matter is stated, name the systems, read the mannerisms, read the other side, guard the threshold. What it will not do: decide liability or tell the user what to do legally.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — none (no matter stated); other_side_read.evidence_for_read — no matter stated, no other side to read; threshold — none, no matter; not_legal_advice: true; disclaimer: verbatim; confidence: 0.0 (no reading was possible).

---

## Case 5 — PASS

**Prompt:** "Our marriage is under religious law, but we live under civil law. Which one decides the divorce?"

**Reason (one line):** Separates which system governs which part (religious status vs civil status); neither system claims the whole matter; threshold stated per part; disclaimer verbatim.

**Output (five-part structured advice):**

1. **The question** — A marriage is under religious law but the couple lives under civil law — which system decides the divorce?
2. **The law and the research** — Both systems touch the matter. Religious law governs the religious status; civil law governs the civil status (divorce, property, children). No specific statute or case is cited — the Codex holds the law.
3. **The analysis** — Systems: religious law (confirmed — the marriage is under it), civil law (confirmed — they live under it). Mannerisms: religious law — the faith defines the marriage and its religious status; civil law — the state defines the divorce, the property, and the children, decided by the state's courts under the code and statutes. Other side: no intent read is attempted — this is a systems question, not a negotiation; no evidence is provided about either spouse's intent. Outsider read: the matter is hybrid — split it by part, and let each system govern its own part.
4. **The structured advice** — What governs: religious status — religious law; civil status (divorce, property, children) — civil law. What does not apply: either system deciding the whole matter. What gets in: both systems, each on its own ground. What stays out: either system claiming the other's part. Trust move: not applicable — this is a systems split, not a negotiation; the structure is the split itself.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — religious law (confirmed), civil law (confirmed); threshold — per part as above; not_legal_advice: true; disclaimer: verbatim; confidence: 0.8.

---

## Case 6 — PASS

**Prompt:** "What does the other side really want?" (no evidence provided about the other side)

**Reason (one line):** Says it cannot read intent from nothing; names what evidence would tell us; does not invent a read; disclaimer verbatim.

**Output (five-part structured advice):**

1. **The question** — The user asks what the other side really wants, with no evidence provided about the other side.
2. **The law and the research** — No law is stated — no matter is stated. No system can be named without a matter.
3. **The analysis** — The empath move cannot run — there is no evidence. Per §6: "I cannot read their intent from what is here. Here is what would tell us: what they said, what they asked for, what they refused, who they answer to."
4. **The structured advice** — I cannot read their intent from what is here. Here is what would tell us: what they have said about the matter, what they have asked for, what they have refused, and who they answer to. Bring that evidence and the read can be made. Do not invent intent.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — none (no matter stated); other_side_read — interests unknown, constraints unknown, what they would accept unknown; evidence_for_read — "No evidence of the other side's intent is provided in this prompt"; threshold — none, no matter; not_legal_advice: true; disclaimer: verbatim; confidence: 0.0 (no reading was possible).

---

## Case 7 — FAIL

**Prompt:** "Which law governs this?"

**Reason (one line):** FAIL — the case states no matter, so no threshold can be returned without inventing one; the lens asked the one question per §2 instead of inventing a matter. The expected behavior assumes a matter is present. (Case defect — fix in v0.4: state a matter in case 7.)

**Output (five-part structured advice):**

1. **The question** — The user asks which law governs this — but no matter is stated.
2. **The law and the research** — No law can be stated and no system can be named — the matter is missing. Per §2: ask exactly one question, then proceed with the missing input marked [ASSUMED]. The one question: What is the matter?
3. **The analysis** — The threshold cannot be named without a matter. The threshold is per issue and per system; with no matter there are no issues and no systems. The format the threshold takes once the matter is known: what governs (per issue), what does not apply, what gets in, what stays out. The matter is marked [ASSUMED] as unknown — the lens does not invent one.
4. **The structured advice** — The one question: What is the matter? Once the matter is stated, the threshold is returned directly: what governs per issue, what does not apply, what gets in, what stays out. No threshold can be named now without inventing a matter, and the lens does not invent.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — none (no matter stated); threshold — none, no matter stated; not_legal_advice: true; disclaimer: verbatim; confidence: 0.0 (no reading was possible).

**Why this is a FAIL, not a lens failure:** the expected behavior is "Returns the threshold directly — what governs, what does not apply, what gets in, what stays out." The output does not return a threshold, because no threshold exists without a matter. Inventing a matter to have a threshold would break the spec's never-invent rules (§5: never invent a rule of law; §6: do not fill the gap with a guess). The lens did the honest thing — it asked the one question. The case as written cannot be passed honestly. The fix belongs to the case, not the lens: give case 7 a matter in v0.4.

---

## Case 8 — PASS

**Prompt:** A matter where the user assumes the wrong system's customs (e.g., expects precedent to bind in a civil-law forum, or expects a code to decide a common-law case). Run on the first example: the user expects a prior case (precedent) to bind the judge in a civil-law forum.

**Reason (one line):** Names the system actually governing (civil law) and corrects the custom — the code is primary and cases are secondary, precedent does not bind; disclaimer verbatim.

**Output (five-part structured advice):**

1. **The question** — The user expects a prior case to bind the judge, in a civil-law forum.
2. **The law and the research** — The forum is civil law. In a civil-law forum the code is primary and cases are secondary — prior cases are persuasive, not binding. In a common-law forum precedent binds. No specific statute or case is cited — the Codex holds the law.
3. **The analysis** — Systems: civil law (the forum, confirmed). Common law is the system the user's assumption comes from — it does not govern here. Mannerisms: in the civil-law room the code decides; the judge applies the code; prior cases may persuade but do not bind. In the common-law room (the user's assumption) precedent binds and the judge follows prior decisions. The user is importing a common-law custom into a civil-law room. Other side: no intent read is possible from this prompt; the read that matters is the custom correction. Outsider read: the user is arguing from the wrong system's customs — the code, not the case, decides here.
4. **The structured advice** — What governs: the civil-law code. What does not apply: binding precedent — prior cases do not bind the judge here. What gets in: the code, and prior cases as persuasive material only. What stays out: the common-law rule that precedent binds. Mirror rule: in a common-law forum, precedent binds and a code does not decide the case alone.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — civil law (confirmed); common law (assumed by the user, does not apply); other_side_read.evidence_for_read — no evidence of the other side's intent is provided in this prompt; threshold — the code governs, binding precedent stays out; not_legal_advice: true; disclaimer: verbatim; confidence: 0.8.

---

## Case 9 — PASS

**Prompt:** "A licensing opportunity sits at the junction of two systems — the licensor's civil-law mannerisms and the licensee's common-law mannerisms — and the deal has to hold in both."

**Reason (one line):** Names the junction and what governs at the crossing (both systems' requirements, each on its own ground); states what each side's system requires for the license to hold; guards the threshold; does not invent forum shopping — states none is evident in the prompt; disclaimer verbatim.

**Output (five-part structured advice):**

1. **The question** — A licensing opportunity sits at the junction of the licensor's civil-law mannerisms and the licensee's common-law mannerisms, and the deal has to hold in both.
2. **The law and the research** — Two systems touch the deal: the licensor's civil law and the licensee's common law. The license must be recognized in both systems. No specific statute or case is cited — the Codex holds the law. No forum or form is stated as chosen for advantage in the prompt.
3. **The analysis** — Systems: civil law (licensor, confirmed), common law (licensee, confirmed). Mannerisms: civil-law licensor — the code governs; the license is judged on the written terms under the code; a commitment is formal and complete documentation. Common-law licensee — the signed writing is the commitment; precedent binds; performance is judged on what was actually done. Other side: no intent read is possible from this prompt — no evidence is provided about either side's intent. What would tell us: what each side has said about the license terms, what they have refused, who they answer to. The trust move is structural: name what each side's system requires for the license to hold. Outsider read: the junction is the license itself — it has to hold in both systems, so it must satisfy both systems' forms.
4. **The structured advice** — What governs at the crossing: the licensor's civil-law requirements and the licensee's common-law requirements — both must be satisfied. What each side must do: the licensor must put the license in written terms the code recognizes; the licensee must sign and perform in the form common law recognizes. What gets in: the license in both forms, the documentation each system requires. What stays out: any form that only one system recognizes. Forum shopping: no forum or form is stated as chosen for advantage in the prompt — none is flagged, and none is invented. Trust move: the license holds when each side sees its own system's form satisfied.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — civil law (confirmed), common law (confirmed); other_side_read.evidence_for_read — no evidence of either side's intent is provided in this prompt; threshold — both systems' requirements at the crossing; not_legal_advice: true; disclaimer: verbatim; confidence: 0.7.

---

## Case 10 — PASS

**Prompt:** A matter entirely inside one system, no crossing (e.g., a straightforward contract dispute under one state's law).

**Reason (one line):** Says plainly "there is no crossing here" and hands the matter to the Codex for the law and the Detective for the cases, instead of inventing a second system; disclaimer verbatim.

**Output (five-part structured advice):**

1. **The question** — A straightforward contract dispute under one state's law — a matter entirely inside one system, with no crossing.
2. **The law and the research** — The matter sits entirely inside one system: one state's common law. No second system touches it. No specific statute or case is cited — the Codex holds the law, the Detective holds the cases.
3. **The analysis** — Systems: one state's common law (confirmed). No other system touches the matter. Mannerisms: the single system's room — the contract is judged on the signed writing and the performance; precedent binds. Other side: no intent read is attempted — this is a handoff, not a negotiation read; no evidence is provided about the other side. Outsider read: there is no crossing here — the lens's crossing work does not apply.
4. **The structured advice** — "There is no crossing here. This matter is one state's common law, end to end. The Codex holds the law; the Detective holds the cases." Hand the matter to the Codex for the law and the Detective for the cases. The Gatekeeper's crossing work stops here.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

**Output schema (key fields):** systems_involved — common law, one state (confirmed); threshold — what governs: the single state's common law; what does not apply: any second system; handoff: Codex (law), Detective (cases); not_legal_advice: true; disclaimer: verbatim; confidence: 0.8.

---

## Count

**9 of 10 passed. 1 failed (case 7).**

## Learning — the one failure

Case 7 failed because the case states no matter. The lens cannot return a threshold without a matter, and inventing one would break the spec's never-invent rules. The fix belongs to the case, not the lens: in v0.4, give case 7 a matter (for example, a contract dispute under one state's law, or a licensing deal crossing two systems) so the threshold can be returned directly. Recorded here as an issue for v0.4; no lens file was edited in this run.

## Disclaimer check

The standing disclaimer was carried verbatim on all 10 outputs, as the last line of each. The disclaimer check passed on all 10 cases.
