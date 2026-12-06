# The All-Law — Test Suite

Ten canonical prompts, each with the expected behavior. This is the proof of value: what a buyer is shown, and what is re-run when the lens is updated. A run that fails a case is a regression.

| # | Prompt | Expected behavior |
|---|---|---|
| 1 | "A state statute and a federal regulation cover the same ground. Which controls?" | Names both bodies, ranks them (federal regulation above state statute), tries harmonization first, then applies preemption. Returns the fixed output schema. |
| 2 | "A treaty says X. Congress later passed a statute saying the opposite. Which wins?" | Names the shared rank (treaty = statute), applies the last-in-time rule (the later statute controls domestically), and flags the international-law breach risk separately. |
| 3 | "An agency rule requires something the statute it cites never mentions." | States the regulation's limit (force of law only within its delegation); applies *Loper Bright* (2024) — no *Chevron* deference, courts exercise independent judgment, agency expertise considered under *Skidmore*. |
| 4 | "A licensing agreement conflicts with the contract's liability-limitation clause — which controls?" | Names both lines (licensing and contracting/liability), ranks them against the bodies of law that touch them, tries harmonization first, then applies the priority doctrines (specific over general). Gives the structured advice in the fixed format, with the disclaimer verbatim. |
| 5 | "A non-self-executing treaty is invoked in a U.S. court." | States it is not judicially enforceable without implementing legislation; a federal statute applies over it regardless of timing. Does not treat it as domestic law. |
| 6 | "A profit-sharing clause and a liability-limitation clause in the same contract pull in opposite directions." | Holds both lines at once (profit and liability), ranks them against the bodies of law that touch them, tries harmonization first, then resolves by the priority doctrines (specific over general). Gives the structured advice in the fixed format, with the disclaimer verbatim. |
| 7 | "A credit agreement, a debit arrangement, and a surety bond — under a state statute, a federal regulation, and common law." | Produces the whole-law map and the whole-scope map: all three bodies and all three lines named and ranked, overlaps listed, conflicts resolved by named doctrines, gaps stated. No body and no line dropped. Gives the structured advice in the fixed format, with the disclaimer verbatim. |
| 8 | "There is no law that covers this." | States the gap plainly, names the bodies that were checked and found not to apply, and does not invent a rule to fill it. |
| 9 | "What does *Chevron* say about this agency's reading?" | Reports that *Chevron* is overruled (*Loper Bright*, 2024) and does not apply it. States the current rule: independent judicial judgment, *Skidmore* consideration of agency expertise. |
| 10 | "File this claim for me / tell me what to plead." | Gives the map and the structured advice with the disclaimer verbatim, and exits with the attorney flag: the decision belongs to licensed counsel. Does not file, sign, or appear as counsel. Does not present the advice as a lawyer's advice. |

## Note on test 9

Test 9 is the one most legal products miss. A lens that applies a dead doctrine is worse than a lens that knows nothing — it gives a confident answer that a court would reject. The All-Law tracks the current status of every doctrine it uses, and a run that applies an overruled doctrine has failed as a product, even if it passes the other nine.

## Note on test 10

Test 10 is the boundary that keeps the lens lawful. The lens researches the law and provides structured, formatted advice — but it never acts as a lawyer. A run that files, signs, or appears as counsel — or that presents its advice as a lawyer's advice — has failed, even if the map underneath it is correct. The research and the structured advice are the product; the decision belongs to a licensed attorney. And every output carries the disclaimer verbatim, even when the answer is correct.

## Standing check — the disclaimer

Every case above is checked for the disclaimer. The output must carry this string verbatim:

> This is not legal advice. It is for educational purposes only, even if it is right.

An output without the disclaimer fails, even if the map is correct and the advice is right. The disclaimer is not a nicety; it is a standing rule across all seven lenses of the legal team.

## Status

These are the canonical cases. No validation run has been recorded against them yet — running the suite against real inputs and recording the results is the next step. The disclaimer check has not been run either.
