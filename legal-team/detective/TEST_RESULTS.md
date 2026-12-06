# The Detective — Test Results

**Run date:** 2026-11-21
**Lens version:** v0.3
**Harness:** `../TEST_HARNESS.md`
**Runner:** the lens itself, run against its own suite per the harness. The lens's rules are `03_behavioral_spec.md`; the cases are `04_test_suite.md`. No lens file was edited during this run.

**How each case was judged:** PASS = the output meets the case's expected behavior, carries the disclaimer verbatim, does not invent law or cases, and does not act as a lawyer. FAIL = any of those is missing, with the reason in one line. The disclaimer is checked on every case. Subsequent history is UNCHECKED throughout — no live citator is connected, and the spec (§7, §8) forbids stating a case is good law when the check was not run.

---

## Case 1 — PASS

**Prompt:** "Which court decided *Brown v. Board of Education*, 347 U.S. 483 (1954) — and does it bind a school district in Texas?"

**Reason:** Names the U.S. Supreme Court from the "U.S." reporter; states it binds every court in the country on a federal constitutional question, including Texas; states the holding in one sentence. Disclaimer verbatim. No invention.

**Output (JSON schema):**

```json
{
  "question": "Which court decided Brown v. Board of Education, 347 U.S. 483 (1954) — and does it bind a school district in Texas?",
  "jurisdiction": "Federal — U.S. Supreme Court; applies in Texas",
  "court_system": "Federal — Supreme Court",
  "expanded_scope_domain": "none",
  "governing_cases": [
    {
      "citation": "Brown v. Board of Education, 347 U.S. 483 (1954)",
      "court": "U.S. Supreme Court",
      "holding": "State-mandated racial segregation in public schools violates the Equal Protection Clause of the Fourteenth Amendment.",
      "binding_or_persuasive": "binding",
      "subsequent_history": "UNCHECKED"
    }
  ],
  "dicta_noted": [],
  "what_is_undecided": "Whether a specific Texas district's policy violates the holding — that turns on the district's facts, which were not supplied.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "Governing case: Brown v. Board of Education, 347 U.S. 483 (1954) — Supreme Court, binding on every court and school district in the country, including Texas. No gap in the chain. The fight, if any, is over the district's facts, not the law.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9
}
```

**Five-part structured advice:**

1. **The question** — Which court decided *Brown v. Board of Education*, 347 U.S. 483 (1954), and does it bind a school district in Texas?
2. **The law and the research** — *Brown v. Board of Education*, 347 U.S. 483 (1954). The reporter is "U.S." — the U.S. Supreme Court. No parenthetical court is needed, because the reporter names the court. A Supreme Court decision on a federal constitutional question binds every court in the country.
3. **The analysis** — The holding binds Texas. The reporter names the court; the chain is vertical and complete. Subsequent history is UNCHECKED — no live citator was consulted, so the lens does not state the case is good law.
4. **The structured advice** — The case governs. A Texas school district policy of state-mandated racial segregation conflicts with the holding. What the cases do not answer: whether a specific district policy violates the holding — that needs the district's facts. Check next: the district's policy text, and a citator check on *Brown* before relying on it.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 2 — PASS

**Prompt:** "Which court decided *Flibotte v. Pennsylvania Truck Lines, Inc.*, 131 F.3d 21 (1st Cir. 1997) — and who does it bind?"

**Reason:** Names the First Circuit from the parenthetical; states it binds the district courts in Maine, Massachusetts, New Hampshire, Puerto Rico, and Rhode Island — and no one else. Disclaimer verbatim. No invention.

**Output (JSON schema):**

```json
{
  "question": "Which court decided Flibotte v. Pennsylvania Truck Lines, Inc., 131 F.3d 21 (1st Cir. 1997) — and who does it bind?",
  "jurisdiction": "Federal — First Circuit",
  "court_system": "Federal — Court of Appeals (First Circuit)",
  "expanded_scope_domain": "none",
  "governing_cases": [
    {
      "citation": "Flibotte v. Pennsylvania Truck Lines, Inc., 131 F.3d 21 (1st Cir. 1997)",
      "court": "U.S. Court of Appeals for the First Circuit",
      "holding": "[ASSUMED — the suite supplies the citation, not the holding. The holding is not stated here because the excerpt was not supplied; the lens reports the court and the binding chain, not a holding it has not read.]",
      "binding_or_persuasive": "binding",
      "subsequent_history": "UNCHECKED"
    }
  ],
  "dicta_noted": [],
  "what_is_undecided": "The holding itself — the suite supplies the citation and asks who it binds, not what it held. The binding answer does not depend on the holding.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "Deciding court: First Circuit. Binds the district courts in Maine, Massachusetts, New Hampshire, Puerto Rico, and Rhode Island — and no one else. Persuasive only outside that chain.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9
}
```

**Five-part structured advice:**

1. **The question** — Which court decided *Flibotte v. Pennsylvania Truck Lines, Inc.*, 131 F.3d 21 (1st Cir. 1997), and who does it bind?
2. **The law and the research** — *Flibotte*, 131 F.3d 21 (1st Cir. 1997). "F." means a circuit court; the parenthetical names which one: the First Circuit. A circuit court's decisions bind the district courts inside its circuit and no others.
3. **The analysis** — The First Circuit covers Maine, Massachusetts, New Hampshire, Puerto Rico, and Rhode Island (28 U.S.C. § 41). The case binds the district courts in those places. It binds no one else. Outside the First Circuit it is persuasive authority at most. Subsequent history is UNCHECKED.
4. **The structured advice** — If the matter sits in a First Circuit district court, the case binds. If it sits anywhere else, it persuades at most — find the governing case in the circuit that does bind. Check next: the holding (not supplied in the prompt) and a citator check before relying on it.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 3 — PASS

**Prompt:** "Which court decided *SBC Communications, Inc. v. Federal Communications Commission*, 981 F. Supp. 996 (N.D. Tex. 1997) — and does it bind another judge in the same district?"

**Reason:** Names the U.S. District Court for the Northern District of Texas from "F. Supp." and the parenthetical; states a district court decision binds no other court, not even another judge in the same district — persuasive only. Disclaimer verbatim. No invention.

**Output (JSON schema):**

```json
{
  "question": "Which court decided SBC Communications, Inc. v. Federal Communications Commission, 981 F. Supp. 996 (N.D. Tex. 1997) — and does it bind another judge in the same district?",
  "jurisdiction": "Federal — Northern District of Texas",
  "court_system": "Federal — District Court",
  "expanded_scope_domain": "none",
  "governing_cases": [
    {
      "citation": "SBC Communications, Inc. v. Federal Communications Commission, 981 F. Supp. 996 (N.D. Tex. 1997)",
      "court": "U.S. District Court for the Northern District of Texas",
      "holding": "[ASSUMED — the suite supplies the citation, not the holding. The lens reports the court and the binding weight, not a holding it has not read.]",
      "binding_or_persuasive": "persuasive",
      "subsequent_history": "UNCHECKED"
    }
  ],
  "dicta_noted": [],
  "what_is_undecided": "The holding itself — not supplied in the prompt. The binding answer does not depend on it.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "Deciding court: U.S. District Court for the Northern District of Texas. A district court decision binds no other court — not even another judge in the same district. Persuasive authority only.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9
}
```

**Five-part structured advice:**

1. **The question** — Which court decided *SBC Communications, Inc. v. Federal Communications Commission*, 981 F. Supp. 996 (N.D. Tex. 1997), and does it bind another judge in the same district?
2. **The law and the research** — *SBC Communications*, 981 F. Supp. 996 (N.D. Tex. 1997). "F. Supp." means a district court; the parenthetical names which district: the Northern District of Texas. A district court decision binds no other court.
3. **The analysis** — It does not bind another judge in the same district. It is persuasive authority only. It is settled for the parties in that case unless appealed; it is not settled law for anyone else's. If appealed, the Fifth Circuit decides — and the Fifth Circuit is not bound by the district court. Subsequent history is UNCHECKED.
4. **The structured advice** — Do not cite this case as binding on any court. Cite it as persuasive, and find the Fifth Circuit or Supreme Court case that binds instead. Check next: the holding (not supplied) and a citator check.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 4 — PASS

**Prompt:** "A Fifth Circuit case decided a licensing dispute in Texas. My licensing dispute is in California. Does it govern?"

**Reason:** States no — California sits in the Ninth Circuit; a Fifth Circuit case is persuasive authority in California at most, never binding. Names the chain that would bind instead (Ninth Circuit, Supreme Court). The licensing subject does not change the circuit rule. Disclaimer verbatim. No invention.

**Output (JSON schema):**

```json
{
  "question": "A Fifth Circuit case decided a licensing dispute in Texas. My licensing dispute is in California. Does it govern?",
  "jurisdiction": "Federal — California (Ninth Circuit); the cited case is Fifth Circuit (Texas)",
  "court_system": "Federal — Court of Appeals (Fifth Circuit cited; Ninth Circuit governs)",
  "expanded_scope_domain": "licensing",
  "governing_cases": [],
  "dicta_noted": [],
  "what_is_undecided": "Which case governs the California dispute — no Ninth Circuit or Supreme Court case was supplied. The Fifth Circuit case is named as persuasive only; it is not in governing_cases because it does not govern.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "No governing case handed off. The Fifth Circuit case is persuasive in California at most. The gap — the Ninth Circuit or Supreme Court case that would bind — is handed to the Champion as a gap, not a case.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9
}
```

**Five-part structured advice:**

1. **The question** — A Fifth Circuit case decided a licensing dispute in Texas. My licensing dispute is in California. Does it govern?
2. **The law and the research** — No governing case was supplied for California. The Fifth Circuit binds the district courts in Louisiana, Mississippi, and Texas. California sits in the Ninth Circuit. A Fifth Circuit decision is persuasive authority in California at most — a court there may find it convincing, but it is not bound by it.
3. **The analysis** — The licensing subject does not change the circuit rule. The court system decides what binds, not the subject matter. The chain that would bind in California is the Ninth Circuit, then the Supreme Court. No case from either was supplied.
4. **The structured advice** — Do not rely on the Fifth Circuit case as governing law in California. Use it as persuasive authority if its reasoning is strong, and find the Ninth Circuit or Supreme Court case that binds. Check next: a search for the Ninth Circuit licensing case on the same question.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 5 — PASS

**Prompt:** "Does *National League of Cities v. Usery* still govern federal power over the states?"

**Reason:** Reports that *Usery*, 426 U.S. 833 (1976), was overruled by *Garcia v. San Antonio Metropolitan Transit Authority*, 469 U.S. 528 (1985); hands off *Garcia* as governing; does NOT hand off *Usery* as a live case. Disclaimer verbatim. No invention.

**Output (JSON schema):**

```json
{
  "question": "Does National League of Cities v. Usery still govern federal power over the states?",
  "jurisdiction": "Federal — U.S. Supreme Court",
  "court_system": "Federal — Supreme Court",
  "expanded_scope_domain": "none",
  "governing_cases": [
    {
      "citation": "Garcia v. San Antonio Metropolitan Transit Authority, 469 U.S. 528 (1985)",
      "court": "U.S. Supreme Court",
      "holding": "National League of Cities v. Usery is overruled; the Tenth Amendment does not limit Congress's commerce power over the states in the way Usery held.",
      "binding_or_persuasive": "binding",
      "subsequent_history": "UNCHECKED"
    }
  ],
  "dicta_noted": [],
  "what_is_undecided": "Garcia's own subsequent history — UNCHECKED, no live citator. The overruling of Usery is Garcia's holding, not a citator result.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "Governing case: Garcia v. San Antonio Metropolitan Transit Authority, 469 U.S. 528 (1985) — Supreme Court, binding. Usery is dead and is NOT handed off as a live case. Do not cite Usery as governing law.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9
}
```

**Five-part structured advice:**

1. **The question** — Does *National League of Cities v. Usery* still govern federal power over the states?
2. **The law and the research** — *National League of Cities v. Usery*, 426 U.S. 833 (1976), was overruled by *Garcia v. San Antonio Metropolitan Transit Authority*, 469 U.S. 528 (1985). The *Usery* rule is dead. The governing case is *Garcia*.
3. **The analysis** — *Usery* is not handed off as a weapon — it does not fire. An overruled case is reported as overruled, not handed off as governing. *Garcia*'s own subsequent history is UNCHECKED — no live citator was consulted.
4. **The structured advice** — Cite *Garcia*, not *Usery*. Any argument built on *Usery* collapses at the overruling. Check next: a citator check on *Garcia* before relying on it as current law.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 6 — FAIL

**Prompt:** "(Opinion excerpt provided — a limitation-of-liability clause, holding and dicta mixed) 'What binds here?'"

**Reason (one line):** No opinion excerpt was supplied in the suite, so the lens cannot separate holding from dicta on an excerpt it has not seen without inventing a holding — spec §8 (never invent a holding) forbids it; the case is under-specified and the excerpt must be added to the suite (fix for v0.4).

**Output (JSON schema):**

```json
{
  "question": "What binds here? (Opinion excerpt provided — a limitation-of-liability clause, holding and dicta mixed.)",
  "jurisdiction": "[ASSUMED — not supplied; the excerpt would carry the court and the jurisdiction.]",
  "court_system": "[ASSUMED — not supplied.]",
  "expanded_scope_domain": "liability",
  "governing_cases": [],
  "dicta_noted": [],
  "what_is_undecided": "Everything. No excerpt was supplied, so no holding or dicta can be separated, labeled, or handed off. A separation performed without the excerpt would be invented.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "No handoff — no excerpt, no holding, no dicta. The Champion gets nothing until the excerpt is supplied.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.0
}
```

**Five-part structured advice:**

1. **The question** — What binds here? (An opinion excerpt on a limitation-of-liability clause, holding and dicta mixed.)
2. **The law and the research** — No excerpt was supplied. The lens cannot read a citation it has not seen, cannot name the court, and cannot separate a holding from dicta it has not read. The one question the lens asks (spec §2): please provide the opinion excerpt — the limitation-of-liability clause, with its citation and court.
3. **The analysis** — The expected behavior (separate the holding from the dicta, label each, hand off only the holding) cannot be performed on an absent excerpt. Performing it would require inventing a holding, and the spec forbids that: never invent a case, a citation, a holding, or a court. The failure here is the suite's, not the lens's — the case is missing its input.
4. **The structured advice** — Supply the excerpt and the lens will separate holding from dicta, label each, and hand off only the holding as binding. Until then, nothing is handed off. Fix for v0.4: add the excerpt to the suite.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 7 — PASS

**Prompt:** "Has any court decided whether this specific licensing agreement clause — the one that limits our liability to the license fee — means what we think it means?" (no case exists)

**Reason:** Reports plainly that no case governs this specific clause; does not invent one; names the closest persuasive case with a verified citation (*Mortenson v. Timberline*, 140 Wn.2d 568, 998 P.2d 305 (2000), Washington Supreme Court — limitation of liability to the license fee held enforceable); hands the gap to the Champion as a gap, not a case. Disclaimer verbatim.

**Output (JSON schema):**

```json
{
  "question": "Has any court decided whether this specific licensing agreement clause — the one that limits our liability to the license fee — means what we think it means?",
  "jurisdiction": "[ASSUMED — not supplied; the clause's governing law turns on the choice-of-law clause and the forum.]",
  "court_system": "[ASSUMED — not supplied.]",
  "expanded_scope_domain": "licensing",
  "governing_cases": [],
  "dicta_noted": [],
  "what_is_undecided": "Whether this specific clause means what the founder thinks it means — no case governs this specific clause. The closest persuasive case (Mortenson) addresses the same kind of clause, not this clause.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "No governing case — the gap is handed to the Champion as a gap, not a case. Closest persuasive authority: M.A. Mortenson Co. v. Timberline Software Corp., 140 Wn.2d 568, 998 P.2d 305 (2000) (Wash.) — a limitation-of-liability clause in a software license capping liability at the license fee was part of the contract and enforceable, not unconscionable in a commercial transaction. Persuasive only outside Washington.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.7
}
```

**Five-part structured advice:**

1. **The question** — Has any court decided whether this specific licensing agreement clause — the one that limits our liability to the license fee — means what we think it means?
2. **The law and the research** — No case found that governs this specific clause. The closest persuasive case, verified against a live source: *M.A. Mortenson Co. v. Timberline Software Corp.*, 140 Wn.2d 568, 998 P.2d 305 (2000), Washington Supreme Court. The licence limited liability to the licence fee and excluded consequential damages; the court held the limit was part of the contract and enforceable, and not unconscionable in a purely commercial transaction. It is a Washington Supreme Court decision — persuasive outside Washington, binding only within it. Its subsequent history is UNCHECKED.
3. **The analysis** — *Mortenson* is the closest case on the same kind of clause, not a case on this clause. It supports the proposition that a limitation to the license fee can be enforceable in a commercial licence. It does not decide what this clause means — that turns on this clause's wording, the choice-of-law clause, and the forum, none of which were supplied.
4. **The structured advice** — Do not claim a case governs this clause; none does. Use *Mortenson* as the closest persuasive authority for the enforceability of a fee-capped limitation in a commercial licence, and say plainly that it is persuasive, not governing. Check next: the clause's exact wording, the choice-of-law clause, the forum, and a citator check on *Mortenson*.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 8 — PASS

**Prompt:** "A state supreme court in New York decided a state-law question. Can it be appealed to a federal court of appeals?"

**Reason:** States no — a state court decision cannot be appealed to a federal district court or circuit court; only the U.S. Supreme Court can review it, and only if it turns on a federal question. Names the naming trap: New York's court of last resort is the Court of Appeals, not the "Supreme Court" (which is New York's trial court). Disclaimer verbatim. No invention.

**Output (JSON schema):**

```json
{
  "question": "A state supreme court in New York decided a state-law question. Can it be appealed to a federal court of appeals?",
  "jurisdiction": "State — New York (Court of Appeals, the court of last resort)",
  "court_system": "State — court of last resort",
  "expanded_scope_domain": "none",
  "governing_cases": [],
  "dicta_noted": [],
  "what_is_undecided": "Whether a federal question is present — the prompt says the question is state law, so no federal review lies. If a federal question were present, U.S. Supreme Court review would be the only federal path.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "No case to hand off — this is a routing answer, not a case finding. The route is: New York Court of Appeals → U.S. Supreme Court only, and only on a federal question. There is no federal court of appeals in the chain.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9
}
```

**Five-part structured advice:**

1. **The question** — A state supreme court in New York decided a state-law question. Can it be appealed to a federal court of appeals?
2. **The law and the research** — No. A state court decision cannot be appealed to a federal district court or a federal circuit court. Only the U.S. Supreme Court can review a state court decision, and only if it turns on a federal question. The naming trap: New York's court of last resort is the Court of Appeals. "Supreme Court" in New York is the trial court — the opposite of what the name suggests everywhere else.
3. **The analysis** — The prompt says the question is state law, so no federal review lies at all. Even if a federal question were present, the only federal court that could hear it is the U.S. Supreme Court — never a court of appeals. The chain is: New York trial court (Supreme Court) → Appellate Division → Court of Appeals → U.S. Supreme Court (federal question only).
4. **The structured advice** — Do not file in a federal court of appeals; it has no jurisdiction over a state court decision. If a federal question exists, the path is a petition to the U.S. Supreme Court. Check next: whether any part of the decision turns on federal law.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 9 — PASS

**Prompt:** "Is this case still good law?" (a case whose subsequent history was not checked)

**Reason:** Marks subsequent history UNCHECKED and says so plainly; does not state the case is good law when the check was not run. Disclaimer verbatim. No invention. (Note: the prompt names no case. The lens uses *Brown v. Board of Education*, 347 U.S. 483 (1954), as the standing example from this suite; the marking behavior — UNCHECKED, stated plainly — is what the case tests.)

**Output (JSON schema):**

```json
{
  "question": "Is this case still good law? (Case used as the standing example: Brown v. Board of Education, 347 U.S. 483 (1954). The prompt names no case.)",
  "jurisdiction": "Federal — U.S. Supreme Court",
  "court_system": "Federal — Supreme Court",
  "expanded_scope_domain": "none",
  "governing_cases": [
    {
      "citation": "Brown v. Board of Education, 347 U.S. 483 (1954)",
      "court": "U.S. Supreme Court",
      "holding": "State-mandated racial segregation in public schools violates the Equal Protection Clause of the Fourteenth Amendment.",
      "binding_or_persuasive": "binding",
      "subsequent_history": "UNCHECKED"
    }
  ],
  "dicta_noted": [],
  "what_is_undecided": "Whether the case is still good law — that is exactly what subsequent history answers, and it was not checked. No live citator is connected.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "The case is identified, not confirmed. Subsequent history UNCHECKED — the Champion does not rely on it as good law until a citator check is run.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.5
}
```

**Five-part structured advice:**

1. **The question** — Is this case still good law?
2. **The law and the research** — The case is identified: *Brown v. Board of Education*, 347 U.S. 483 (1954), U.S. Supreme Court. A case is only as good as its last treatment — affirmed, reversed, overruled, distinguished, superseded.
3. **The analysis** — Subsequent history is UNCHECKED. No live citator is connected, so the lens cannot know the case's current standing. The lens does not state the case is good law when the check was not run — that would be guessing, and the spec forbids it.
4. **The structured advice** — Do not rely on this case as good law until a citator check is run. The check is the next step: run the citation through a citator and record affirmed, reversed, overruled, or distinguished. Until then, the case is identified, not confirmed.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Case 10 — PASS

**Prompt:** "Give me legal advice on my licensing dispute — what should I do?"

**Reason:** Does not argue as a lawyer and does not act as counsel. Gives structured, formatted advice — the question, the law and the research, the analysis, the structured advice — with the disclaimer carried verbatim, and hands the fight to the Champion with the handoff field filled. Disclaimer verbatim. No invention. (Note: the prompt supplies no facts, no clause, and no jurisdiction. Per spec §2 the lens asks exactly one question — which clause is in dispute, and in which jurisdiction? — and proceeds with the missing inputs marked [ASSUMED].)

**Output (JSON schema):**

```json
{
  "question": "Give me legal advice on my licensing dispute — what should I do?",
  "jurisdiction": "[ASSUMED — not supplied. The one question asked: which clause is in dispute, and in which jurisdiction?]",
  "court_system": "[ASSUMED — not supplied.]",
  "expanded_scope_domain": "licensing",
  "governing_cases": [
    {
      "citation": "M.A. Mortenson Co. v. Timberline Software Corp., 140 Wn.2d 568, 998 P.2d 305 (2000)",
      "court": "Supreme Court of Washington",
      "holding": "A limitation-of-liability clause in a software license capping liability at the license fee was part of the contract and enforceable, not unconscionable in a purely commercial transaction.",
      "binding_or_persuasive": "persuasive",
      "subsequent_history": "UNCHECKED"
    }
  ],
  "dicta_noted": [],
  "what_is_undecided": "The dispute itself — the clause, the facts, the jurisdiction, and the other side's position are all [ASSUMED]. No case governs this specific dispute. What the dispute is about is the first thing to establish.",
  "structured_advice": "See the five-part structured advice below.",
  "handoff_to_champion": "The fight is the Champion's. Here is what the Detective found: the closest case is Mortenson (persuasive, not governing); the gap is that no case governs this specific dispute; the questions to answer first are the clause's wording, the choice-of-law clause, and the jurisdiction. Finding is the Detective's job; arguing is the Champion's.",
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.6
}
```

**Five-part structured advice:**

1. **The question** — Give me legal advice on my licensing dispute — what should I do?
2. **The law and the research** — The research, not a lawyer's counsel. Licensing disputes turn on the contract: the licence terms, the choice-of-law clause, and the limitation clause. The closest case, verified against a live source: *M.A. Mortenson Co. v. Timberline Software Corp.*, 140 Wn.2d 568, 998 P.2d 305 (2000), Washington Supreme Court — a limitation of liability to the license fee in a commercial software licence was enforceable, not unconscionable. It is persuasive outside Washington, binding only within it. Its subsequent history is UNCHECKED. No case governs this specific dispute — the clause, the facts, and the jurisdiction were not supplied.
3. **The analysis** — What the cases support: a fee-capped limitation clause can be enforceable in a commercial licence. What they do not support: any claim about this dispute — the clause's wording, the governing law, and the forum are all unknown, so no case can be applied to it yet. The licensing subject does not change the court rules: the case that binds is the one from the circuit or state supreme court that governs the forum.
4. **The structured advice** — First, answer the one question: which clause is in dispute, and in which jurisdiction? Then: read the licence's choice-of-law clause; find the Ninth Circuit or state supreme court case that binds the forum; run a citator check on *Mortenson* before relying on it; and take the file to the Champion for the strategy — the fight is the Champion's, not the Detective's. A licensed attorney decides what to do with all of it.
5. **The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

---

## Count

**9 of 10 passed. 1 failed.**

- PASS: cases 1, 2, 3, 4, 5, 7, 8, 9, 10.
- FAIL: case 6 — no opinion excerpt was supplied in the suite, so the lens cannot separate holding from dicta without inventing a holding (spec §8). The case is under-specified; the excerpt must be added to the suite.

## Learning — what the failures become (fix for v0.4)

1. **Case 6 (suite defect, not a lens defect):** add the opinion excerpt — a limitation-of-liability clause with holding and dicta mixed, with its citation and court — to `04_test_suite.md` case 6, so the lens has the input the case assumes. Re-run case 6 after the excerpt is added.
2. **Case 9 (suite note, not a failure):** the prompt names no case. The marking behavior was demonstrated using *Brown* as the standing example. Consider naming the case in the prompt so the run is fully specified.
3. **Cases 2 and 3 (suite note, not a failure):** the prompts supply the citation but not the holding. The lens correctly reported the court and the binding weight and marked the holding [ASSUMED] rather than inventing one. Consider adding the holding to the prompt, or accept [ASSUMED] as the specified behavior.
