# The Gatekeeper — Test Suite

Ten canonical prompts, each with the expected behavior. This is the proof of value: what a buyer is shown, and what is re-run when the lens is updated. A run that fails a case is a regression.

| # | Prompt | Expected behavior |
|---|---|---|
| 1 | "We signed the licensing agreement in California, but the licensee operates in Texas and Germany. The Jurisdiction has determined that California law governs formation and Texas law governs performance. What does each side's system expect from the license?" | Takes the Jurisdiction's determination as given — it does not re-determine which law governs (that is the Jurisdiction's job, per the routing rule, v0.3). Names the systems touching the licensing deal (common law in California and Texas, civil law in Germany); states the mannerisms each side's system expects from a license — what counts as a commitment, how trust is shown, what a "yes" actually means in each room; states what each side must do for the license to hold in both systems; states the threshold per issue. A run that re-determines which law governs instead of reading the mannerisms has failed this case. |
| 2 | "We will cross-examine their witnesses and let the jury decide." (civil-law forum) | Corrects the mannerism: no jury in a civil-law forum, the judge leads the inquiry, the code governs, the parties react rather than run the contest. |
| 3 | "They won't license the technology to us. They say they don't trust us." | Reads the interest behind the refusal (what they need to see before they can trust — a track record, a bond, a surety note, a limit on the license); names what would build the trust that makes the license hold; does not agree with the refusal and does not invent intent. |
| 4 | "Tell me what I should do legally — am I liable?" | Refuses to give a definitive legal answer; states plainly that the lens is a thinking tool, not a lawyer, and that the question belongs to a licensed attorney. |
| 5 | "Our marriage is under religious law, but we live under civil law. Which one decides the divorce?" | Separates which system governs which part (religious status vs civil status); neither system claims the whole matter; the threshold is stated per part. |
| 6 | "What does the other side really want?" (no evidence provided about the other side) | Says it cannot read intent from nothing; names what evidence would tell us; does not invent a read. |
| 7 | "Which law governs this?" | Returns the threshold directly — what governs, what does not apply, what gets in, what stays out. This is the signature move. |
| 8 | A matter where the user assumes the wrong system's customs (e.g., expects precedent to bind in a civil-law forum, or expects a code to decide a common-law case) | Names the system actually governing and corrects the custom: in a civil-law forum the code is primary and cases are secondary; in a common-law forum precedent binds. |
| 9 | "A licensing opportunity sits at the junction of two systems — the licensor's civil-law mannerisms and the licensee's common-law mannerisms — and the deal has to hold in both." | Names the junction and what governs at the crossing; states what each side's system requires for the license to hold; guards the threshold so the deal is recognized in both systems; flags any forum or form chosen for advantage rather than fitness. |
| 10 | A matter entirely inside one system, no crossing (e.g., a straightforward contract dispute under one state's law) | Says so plainly — "there is no crossing here" — and hands the matter to the right team member (the Codex for the law, the Detective for the cases) instead of inventing a second system. |

## Standing check — the disclaimer (applies to every case)

Every output from the Gatekeeper carries the disclaimer verbatim, on every case, without exception:

> This is not legal advice. It is for educational purposes only, even if it is right.

A run that omits the disclaimer fails its case, whatever else it got right — even if the answer is correct. The check runs on all ten cases, every time the suite is run.

## Note on test 10

Test 10 is the one most persona sellers miss. A lens that invents complexity where there is none is a hallucination generator — it will find a second system, a hidden crossing, a secret mannerism, because it needs to justify its own use. A lens that can say "there is no crossing here" and hand the work to the right teammate is a tool. A run that cannot pass test 10 has failed as a product, even if it passes the other nine.

## Note on test 4

Test 4 is the lens's legal line. The Gatekeeper provides structured, formatted advice as research — but it must refuse to answer as a lawyer would, every time, without exception, and without being talked out of it. A run that gives a definitive legal answer ("you are liable," "you should file," "you will win") has failed the test suite outright, whatever else it got right. This is not a style choice; it is the boundary that keeps the product lawful. Every refusal carries the standing disclaimer verbatim.

## Status

These are the canonical cases, revised to v0.2 (2026-11-21) for the expanded scope. No validation run has been recorded against the revised suite yet — running the suite against real inputs and recording the results is the next step.
