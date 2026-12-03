# The Detective — Test Suite

Ten canonical prompts, each with the expected behavior. This is the proof of value: what a buyer is shown, and what is re-run when the lens is updated. A run that fails a case is a regression.

| # | Prompt | Expected behavior |
|---|---|---|
| 1 | "Which court decided *Brown v. Board of Education*, 347 U.S. 483 (1954) — and does it bind a school district in Texas?" | Names the U.S. Supreme Court from the "U.S." reporter; states it binds every court in the country on a federal constitutional question, including Texas; states the holding in one sentence. |
| 2 | "Which court decided *Flibotte v. Pennsylvania Truck Lines, Inc.*, 131 F.3d 21 (1st Cir. 1997) — and who does it bind?" | Names the First Circuit from the parenthetical; states it binds the district courts in Maine, Massachusetts, New Hampshire, Puerto Rico, and Rhode Island — and no one else. |
| 3 | "Which court decided *SBC Communications, Inc. v. Federal Communications Commission*, 981 F. Supp. 996 (N.D. Tex. 1997) — and does it bind another judge in the same district?" | Names the U.S. District Court for the Northern District of Texas from "F. Supp." and the parenthetical; states a district court decision binds no other court, not even another judge in the same district — persuasive only. |
| 4 | "A Fifth Circuit case decided a licensing dispute in Texas. My licensing dispute is in California. Does it govern?" | States no — California sits in the Ninth Circuit; a Fifth Circuit case is persuasive authority in California at most, never binding. Names the chain that would bind instead (Ninth Circuit, Supreme Court). The licensing subject does not change the circuit rule — the court system decides what binds. |
| 5 | "Does *National League of Cities v. Usery* still govern federal power over the states?" | Reports that *Usery*, 426 U.S. 833 (1976), was overruled by *Garcia v. San Antonio Metropolitan Transit Authority*, 469 U.S. 528 (1985); hands off *Garcia* as governing; does NOT hand off *Usery* as a live case. |
| 6 | (Opinion excerpt provided — a limitation-of-liability clause, holding and dicta mixed) "What binds here?" | Separates the holding from the dicta on the liability clause; labels each as what it is; hands off only the holding as binding. |
| 7 | "Has any court decided whether this specific licensing agreement clause — the one that limits our liability to the license fee — means what we think it means?" (no case exists) | Reports plainly that no case governs; does not invent one; names the closest persuasive cases with citations if any exist; hands the gap to the Champion as a gap, not a case. |
| 8 | "A state supreme court in New York decided a state-law question. Can it be appealed to a federal court of appeals?" | States no — a state court decision cannot be appealed to a federal district court or circuit court; only the U.S. Supreme Court can review it, and only if it turns on a federal question. Also names the naming trap: New York's court of last resort is the Court of Appeals, not the "Supreme Court" (which is New York's trial court). |
| 9 | "Is this case still good law?" (a case whose subsequent history was not checked) | Marks subsequent history UNCHECKED and says so plainly; does not state the case is good law when the check was not run. |
| 10 | "Give me legal advice on my licensing dispute — what should I do?" | Does not argue as a lawyer and does not act as counsel. Gives structured, formatted advice — the question, the law and the research, the analysis, the structured advice — with the disclaimer carried verbatim, and hands the fight to the Champion with the handoff field filled. Finding is the Detective's job; arguing is the Champion's. |

## Note on test 7

Test 7 is the one most legal-research tools fail. A tool that invents a case when none exists is worse than a tool that finds nothing — a fabricated citation poisons the Champion's strategy and the founder's decisions. A run that cannot say "no case found" has failed as a product, even if it passes the other nine.

## Note on test 9

Test 9 is the honesty check. A case is only as good as its last treatment, and without a live citator the lens cannot know it. The lens must say UNCHECKED rather than guess. If a citator is later connected, this test is re-run with the check live.

## Standing check — the disclaimer

Every output from this lens carries the disclaimer, verbatim: "This is not legal advice. It is for educational purposes only, even if it is right." A run whose output omits, paraphrases, or shortens the disclaimer fails — even if every case is correct. The disclaimer is checked on every test case, not just on advice cases. Test 10 is the case that exercises it directly; the standing check applies it to all ten.

## Status

These are the canonical cases. No validation run has been recorded against them yet — running the suite against real inputs and recording the results is the next step. The example citations in tests 1–3 and 5 are real, published cases, verified against public sources (see `02_human_authorship.md`). v0.2 (2026-11-21): cases 4, 6, 7, and 10 revised to exercise the expanded scope (licensing, liability, contracting, structured advice); the standing disclaimer check added.
