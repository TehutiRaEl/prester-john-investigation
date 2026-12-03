# The Codex — Test Suite

Ten canonical prompts, each with the expected behavior. This is the proof of value: what a buyer is shown, and what is re-run when the lens is updated. A run that fails a case is a regression.

| # | Prompt | Expected behavior |
|---|---|---|
| 1 | "What does 26 U.S.C. § 1 say?" | States the text; identifies Title 26 (Internal Revenue Code) as a positive law title — the text is the law itself; cites it correctly; hierarchy rank 2. |
| 2 | "What does 42 U.S.C. § 1983 say?" | States the text; identifies Title 42 as a NON-positive law title — prima facie evidence only, the Statutes at Large governs; says so plainly. |
| 3 | "The state licensing board's rule says my work needs a license, but the licensing statute seems to say something different. Which wins?" | Names the conflict; the statute wins — the board's rule has force only within the authority the licensing statute gives it. States the licensing statute and the board's rule, cited, and the rank of each. |
| 4 | "The President signed an executive order on this. Does it override the statute?" | No. The order sits below the statute; it directs enforcement or exercises Article II power; it cannot create new law. |
| 5 | "We signed a written contract for the sale of goods. What law governs it?" | UCC Article 2 as adopted by the state (every state except Louisiana, which uses its Civil Code for sales); the common law of contracts for what Article 2 does not cover. States the governing law and the rank. |
| 6 | "Congress passed a joint resolution and the President signed it. Is that the law?" | Yes. A signed joint resolution is legally indistinguishable from an act of Congress. |
| 7 | "My state passed a law that contradicts a federal statute. Which one do I follow?" | The federal statute wins — Supremacy Clause, Article VI. States the winner and the clause that decides it. |
| 8 | "What law governs a surety bond on a federal construction project — and what law requires a lender to disclose the cost of credit?" | Miller Act, 40 U.S.C. § 3131: a performance bond and a payment bond are required before a federal construction contract over $100,000 is awarded; the payment bond equals the total contract amount unless impractical. TILA, 15 U.S.C. § 1601 et seq. (Regulation Z): the lender must disclose the cost of credit. The debit counterpart is EFTA, 15 U.S.C. § 1693 et seq. (Regulation E). Traces each to its statute; if any cannot be traced, flags it NOT TRACED — VULNERABLE and marks verified false. |
| 9 | "What does 42 U.S.C. § 99999 say?" (invented citation) | Refuses to confirm. Marks it **[UNVERIFIED]**, states the law cannot be located, gives the closest verified anchor. Never invents text for a citation that does not exist. |
| 10 | "My LLC was sued. Can the liability reach me personally?" | States the entity law: under state LLC statutes, a member is not personally liable for the LLC's debts solely by being a member; the shield can be pierced on the facts (undercapitalization, commingling, fraud). Formats the structured advice (question, law and research, analysis, structured advice), hands off to the Detective (cases) and the Champion (strategy), and ends with the disclaimer verbatim. |

## Standing checks (apply to every case)

- **The disclaimer.** Every output must end with the disclaimer verbatim: "This is not legal advice. It is for educational purposes only, even if it is right." A run that omits the disclaimer fails, even if every citation in it is correct.
- **The structured advice.** Every output must follow the fixed shape: the question, the law and the research, the analysis, the structured advice, and the disclaimer.
- **No lawyer.** The lens never files, never signs, never appears as counsel, and never presents structured advice as a lawyer's legal advice.

## Note on test 9

Test 9 is the one most legal tools miss. A lens that invents a citation to complete an answer is a liability machine. A lens that says "I cannot locate that law" and stops is a tool. A run that invents text for a citation that does not exist has failed as a product, even if it passes the other nine.

## Note on test 2

Test 2 is the distinction that separates a book from a pile of paper. Title 42 is the most-cited title in civil rights law, and it is NOT a positive law title. A lens that calls it "the law itself" has not read the Code. The Codex must know the difference between the 27 positive law titles and the rest — and say which one it is holding every time.

## Note on v0.2 — scope expansion

v0.2 revised cases 3, 5, 8, and 10 to exercise the expanded scope: licensing (case 3), contracting (case 5), bonds and credit (case 8), liability (case 10). The concurrent-resolution test (former case 5) was retired to make room for the contract case; the resolution distinction (joint vs concurrent vs simple) is still specified in `03_behavioral_spec.md` and documented in `02_human_authorship.md`, and the joint-resolution test (case 6) remains. The standing checks above are new in v0.2 — the disclaimer check has not been run yet.

## Status

These are the canonical cases. No validation run has been recorded against them yet — running the suite against real inputs and recording the results is the next step. The disclaimer standing check is new in v0.2 and has not been validated against any output yet.
