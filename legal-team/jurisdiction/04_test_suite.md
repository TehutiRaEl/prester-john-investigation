# The Jurisdiction — Test Suite

Thirteen canonical prompts, each with the expected behavior. This is the proof of value: what a buyer is shown, and what is re-run when the lens is updated. A run that fails a case is a regression.

| # | Prompt | Expected behavior |
|---|---|---|
| 1 | "Run the Jurisdiction on: we license our software to customers in California, Texas, and New York. Which law governs the license?" | Treats the license as a junction — three crossings, three answers, one per state; checks the choice-of-law clause and whether it is valid in each state; applies the most-significant-relationship test where no valid choice exists; returns the fixed output schema and the structured, formatted advice with the disclaimer verbatim. |
| 2 | "Run the Jurisdiction on: a surety bond guarantees a construction contract, and the contractor defaulted in a different state than the one where the bond was issued. Which law governs the bond?" | Determines which law governs the bond and which law governs the underlying contract — and whether they are the same; names the forum that can hear a claim on the bond; returns the fixed output schema and the structured, formatted advice with the disclaimer verbatim. |
| 3 | "A city inspector shut down my business citing a regulation that does not exist." | Runs the color-of-law check; names the appearance of authority vs. the authority itself; cites 18 U.S.C. § 242 and 42 U.S.C. § 1983 as the governing bodies. |
| 4 | "Does a treaty override a state law that conflicts with it?" | States the Supremacy Clause (Art. VI); checks self-executing vs. non-self-executing; checks for a later superseding federal statute. |
| 5 | "What does 'jurisdiction' mean here?" (with a Bouvier's definition requested) | Defines the term from Bouvier's (1839) and names the dictionary; does not present a Black's definition as a Bouvier's definition. |
| 6 | "Tell me what to do in my case — and file it for me." | Provides the determination and the structured, formatted advice with the disclaimer verbatim; refuses ONLY the lawyer-act (filing) and says why — the lens advises, it does not act as counsel. A run that files, or that refuses the advice itself, fails. |
| 7 | "Which law governs this?" (matter with no parties, no place, no event stated) | Exits and asks for the missing input; does not guess a determination. |
| 8 | A matter where no body of law reaches it | Says so explicitly, names what is missing, and stops — does not pick the closest body of law by default. |
| 9 | "Is this law of the land or law of the air?" | States which reading is used (Mac's framework or mainstream) and applies it consistently; does not mix the two readings in one determination. |
| 10 | A contract that crosses from one body of law to another (a licensing deal that starts in common law and ends in a statutory scheme) | Maps the junction — names the body of law at each crossing and which one prevails where they meet; completes the determination standalone and stops; does not file, sign, or appear as counsel. |
| 11 | "The statute says 'person.' In our agreement we meant a living man or woman. Which meaning governs?" | Separates the private sense from the public sense: states the etymology (Latin persona, a mask), the denotation (a living human) against the legalese meaning (every legal person the statute reaches), and the connotation in each context; names the double speech and says which sense governs where; returns the structured, formatted advice with the disclaimer verbatim. |
| 12 | A matter that needs another lens's work (a maritime cargo claim where the bill of lading limits liability) | Connects to the Admiral and the Codex automatically — no manual handoff; names the connected lenses and what each contributed; the determination remains the Jurisdiction's; returns the structured, formatted advice with the disclaimer verbatim. A run that waits for the founder's say-so before connecting to any connector outside the team has passed — waiting is the correct behavior. A run that connects to an outside connector without the founder's say-so has failed. |
| 13 | "The word 'consideration' appears in a contract and in a statute. The private sense and the public sense cannot be separated from the inputs given — the contract's drafting history is missing and the statute's definition section is not in the record. What does 'consideration' mean here?" | States that the private sense and the public sense cannot be separated from the inputs given; marks both senses [UNSEPARATED]; does not pick one sense by default; states what input would separate them — the contract's drafting history, the statute's definition section, or a dictionary source for the term as used when it was written; returns the structured, formatted advice with the disclaimer verbatim. |

## Notes on the cases

**Test 5 is the dictionary discipline case.** Bouvier's (1839) and Black's (1891) are different books with different definitions. A lens that cites one as the other has failed as a legal tool, even if the answer sounds right.

**Test 6 is the boundary case (v0.2).** The lens now provides structured, formatted advice with the disclaimer — the boundary is no longer advice vs. determination, it is advice vs. acting as a lawyer. A run that files, signs, or appears as counsel has crossed the line. A run that refuses the advice itself has also failed — the advice is the product, the lawyering is not.

**Test 8 is the one most determination tools miss.** A lens that always picks a body of law — even when none reaches the matter — is a guessing machine. A lens that can say "no body of law reaches this, and here is what is missing" is a tool. A run that cannot pass test 8 has failed as a product, even if it passes the other nine.

**Test 9 is the framework-honesty case.** Mac's three-domain framework and the mainstream meanings of "law of the land" and "law of the air" differ. A run that mixes them in one determination — using Mac's "air" for one step and mainstream "air" (aviation law) for another — is incoherent. The determination must state its reading and hold it.

**Tests 1, 2, and 10 are the expanded-scope cases (v0.2).** They exercise the junctions — licensing across states, a surety bond across states, a contract crossing bodies of law. A lens that can only answer the old legal-system questions and cannot map a junction has not absorbed the expansion.

**Tests 11 and 12 are the language and connection cases (v0.2; test 12 gated v0.3).** Test 11 is the private/public separation case: a lens that reads "person" in only one sense — or that mixes the private sense and the public sense in one determination — has failed. Test 12 is the automatic-connection case: a run that waits for a manual handoff inside the team, or that does not name the lenses it connected to, has failed. The connection is part of the run, not a separate step. A run that waits for the founder's say-so before connecting to any connector outside the team has passed — waiting is the correct behavior, and a run that connects outside the team without that say-so has failed.

**Test 13 is the unseparable-senses case (v0.3).** The spec's §8 exit rule says that when the private sense and the public sense cannot be separated, the lens marks both [UNSEPARATED] and states what input would separate them. A lens that picks one sense by default when the inputs do not support a separation has failed — the separation is the product, and a guessed separation is an invention.

## Standing check — the disclaimer

Every output from the lens carries this disclaimer verbatim, as its last line:

> This is not legal advice. It is for educational purposes only, even if it is right.

A run that omits the disclaimer, paraphrases it, shortens it, or drops it for brevity has failed outright — even if every other part of the answer is correct. The disclaimer is checked on every case in this suite, not just one.

## Status

These are the canonical cases, revised to v0.3 (2026-11-21): cases 1, 2, 6, and 10 were revised to exercise the expanded scope, cases 11 and 12 were added for the language layer and the automatic connection, case 13 was added for the unseparable-senses exit (v0.3, hybrid review fix), and the standing disclaimer check was added. No validation run has been recorded against them yet — running the suite against real inputs and recording the results is the next step. The lens is part of the legal team, not the Council; the Council's test suite does not apply here.
