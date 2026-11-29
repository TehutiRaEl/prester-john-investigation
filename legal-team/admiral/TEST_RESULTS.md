# The Admiral — Test Results

**Run date:** 2026-11-21
**Lens version tested:** v0.3
**Suite:** `04_test_suite.md` — 10 canonical cases. Standing disclaimer check applies to every case.
**Method:** the lens was run on each case exactly as the spec requires — the five-part structured advice (question, law and research, analysis, structured advice, disclaimer) plus the fixed output schema. The disclaimer is verbatim as the last line of every output. Every dollar figure is tied to the rule that produces it; where the facts give no figure, the rule is stated and no figure is invented.

---

## Case 1 — PASS

**Reason:** Locates the injury aboard the vessel; classifies under the *Chandris* test; names all three claims (Jones Act, unseaworthiness, maintenance and cure) with forum and the three-year period; disclaimer verbatim.

**Output:**

**1. The question** — "A deckhand was injured aboard a tug in the harbor. What does he have?"

**2. The law and the research** — Jones Act, 46 U.S.C. § 30104 (negligence; the employer's negligence need only have played any part, even the slightest). General maritime law: unseaworthiness (absolute duty, no negligence needed) and maintenance and cure (no-fault). *Chandris, Inc. v. Latsis*, 515 U.S. 347 (1995) (the seaman test). Limitations: 46 U.S.C. § 30106 (three years). Forum: 28 U.S.C. § 1333 (admiralty jurisdiction); saving to suitors clause (state court); jury under the Jones Act.

**3. The analysis** —
- *Locate:* aboard the tug, in the harbor — navigable water.
- *Classify:* Jones Act and general maritime law.
- *Qualify:* a seaman under *Chandris* — his duties contribute to the tug's function, and his connection to a vessel in navigation is substantial in duration and nature (rule of thumb: roughly 30% of working time aboard). **[ASSUMED: his duties and time aboard meet the test — the prompt does not give them. The lens's one question: how much of his working time is aboard, and what are his duties?]**
- *Forum:* federal district court in admiralty or state court; jury available.
- *Quantify:* Jones Act damages are full — lost wages, medical, pain and suffering — under the slight-negligence standard. Unseaworthiness is an absolute duty. Maintenance and cure is a no-fault daily living stipend plus medical care. No dollar figure can be stated — the amounts depend on his wages and medical costs, which are not in the facts.
- *Boundary:* sea law ends at the dock. If he was hurt on the dock, not aboard, he may be a harbor worker under the LHWCA instead.

**4. The structured advice** — Position: three claims as a seaman (Jones Act negligence, unseaworthiness, maintenance and cure). Next step: confirm the *Chandris* facts (time aboard, duties). Attorney action: a licensed attorney must file the claims. Deadlines: three years from the injury (46 U.S.C. § 30106).

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Deckhand injured aboard a tug in the harbor",
  "location": {"waters": "harbor, aboard the tug", "zone": "internal waters", "navigable": true},
  "governing_law": ["Jones Act, 46 U.S.C. § 30104", "General maritime law (unseaworthiness; maintenance and cure)", "Chandris, Inc. v. Latsis, 515 U.S. 347 (1995)"],
  "persons": [{"role": "deckhand", "classification": "seaman [ASSUMED — Chandris facts not in the prompt]", "basis": "Chandris test"}],
  "forum": {"court": "federal district court in admiralty or state court (saving to suitors)", "action": "in personam", "jury": true},
  "money": {"rule": "Jones Act damages are full (wages, medical, pain and suffering) under the slight-negligence standard; unseaworthiness is an absolute duty; maintenance and cure is no-fault", "amount_or_limit": "No figure stated — depends on wages and medical costs not in the facts"},
  "boundary": {"sea_law_ends_at": "the dock — if hurt ashore, the LHWCA may govern instead", "hand_off_to": "none — sea matter, unless the injury was on the dock"},
  "advice": {"position": "Three claims as a seaman: Jones Act, unseaworthiness, maintenance and cure", "next_step": "Confirm the Chandris facts (time aboard, duties)", "attorney_action": "A licensed attorney must file the claims", "deadlines": ["Three years from the injury (46 U.S.C. § 30106)"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.8,
  "needs_attorney": true
}
```

---

## Case 2 — PASS

**Reason:** Says no — classifies him as a harbor worker under the LHWCA at 66 2/3% of average weekly wage, medical care, no jury, no negligence claim; explains the masters-and-crew boundary; disclaimer verbatim.

**Output:**

**1. The question** — "A longshoreman was hurt on the pier unloading a ship. Is he a Jones Act seaman?"

**2. The law and the research** — LHWCA, 33 U.S.C. § 901 et seq. (federal workers' compensation for harbor workers). 33 U.S.C. § 902(3) (masters and members of a crew are excluded from the LHWCA). 33 U.S.C. § 903(a) (situs: navigable waters and adjoining areas, including piers). 33 U.S.C. § 908 (benefits). 33 U.S.C. § 913(a) (one-year filing deadline). Jones Act, 46 U.S.C. § 30104; *Chandris*, 515 U.S. 347 (1995).

**3. The analysis** —
- *Locate:* on the pier, unloading a ship — an adjoining area within the LHWCA's situs (33 U.S.C. § 903(a)). Navigable-water nexus present.
- *Classify:* LHWCA, not the Jones Act.
- *Qualify:* he is a harbor worker, not a seaman. A seaman under *Chandris* is a master or member of a crew whose duties contribute to a vessel in navigation. A longshoreman unloading a ship is not crew. Masters and crew are expressly excluded from the LHWCA (33 U.S.C. § 902(3)) because they are Jones Act seamen — that exclusion is the boundary, and it runs the other way here.
- *Forum:* the LHWCA administrative process (Office of Workers' Compensation Programs); no jury.
- *Quantify:* benefits at 66 2/3% of average weekly wage (33 U.S.C. § 908), plus medical care. No negligence claim, no jury, no pain-and-suffering damages. No dollar figure can be stated — the amount depends on his average weekly wage, which is not in the facts.
- *Boundary:* sea law ends at the water's edge for his status — but the LHWCA reaches the pier because the statute reaches adjoining areas. If he were crew, the Jones Act would govern instead.

**4. The structured advice** — Position: harbor worker under the LHWCA; not a Jones Act seaman. Next step: file the LHWCA claim. Attorney action: a licensed attorney should handle the claim. Deadlines: one year from the injury to file (33 U.S.C. § 913(a)).

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Longshoreman hurt on the pier unloading a ship",
  "location": {"waters": "pier, adjoining the navigable water", "zone": "adjoining area (33 U.S.C. § 903(a))", "navigable": true},
  "governing_law": ["LHWCA, 33 U.S.C. § 901 et seq.", "33 U.S.C. § 902(3) (masters and crew excluded)", "33 U.S.C. § 903(a) (situs)"],
  "persons": [{"role": "longshoreman", "classification": "harbor worker, not a seaman", "basis": "Chandris test — not a master or member of a crew"}],
  "forum": {"court": "LHWCA administrative process (Office of Workers' Compensation Programs)", "action": "in personam", "jury": false},
  "money": {"rule": "LHWCA benefits at 66 2/3% of average weekly wage (33 U.S.C. § 908), plus medical care; no negligence claim", "amount_or_limit": "No figure stated — depends on average weekly wage not in the facts"},
  "boundary": {"sea_law_ends_at": "his status — the Jones Act governs crew; the LHWCA governs harbor workers", "hand_off_to": "none — sea matter under the LHWCA"},
  "advice": {"position": "Harbor worker under the LHWCA; not a Jones Act seaman", "next_step": "File the LHWCA claim", "attorney_action": "A licensed attorney should handle the claim", "deadlines": ["One year from the injury to file (33 U.S.C. § 913(a))"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9,
  "needs_attorney": true
}
```

---

## Case 3 — PASS

**Reason:** Reads the bill of lading as the contract — 200 listed packages means the cap is $500 × 200 = $100,000 under COGSA § 4(5); states the declared-value exception, the floor, and the Harter Act after discharge; disclaimer verbatim.

**Output:**

**1. The question** — "The bill of lading lists 200 cartons as separate packages, but the carrier says the sealed container is one package and offers $500. Who is right?"

**2. The law and the research** — COGSA § 4(5), 46 U.S.C. § 30701 note (Carriage of Goods by Sea Act) — $500 per package or per customary freight unit. Harter Act, 46 U.S.C. §§ 30701 et seq. (governs before loading and after discharge).

**3. The analysis** —
- *Locate:* carriage by sea; the bill of lading is the contract of carriage.
- *Classify:* maritime contract (bill of lading) and COGSA.
- *Qualify:* the carrier's reading is wrong. The packages are what the bill of lading lists: 200 cartons listed as separate packages means 200 packages. The sealed container is not one package where the bill enumerates the contents.
- *Forum:* federal district court in admiralty, in rem against the vessel or in personam against the carrier.
- *Quantify:* the cap is $500 per package × 200 packages = **$100,000** (COGSA § 4(5)). The carrier's $500 offer is the cap for one package, not for the shipment. The cap lifts if the shipper declared a higher value before shipment and had it inserted in the bill of lading. The carrier cannot contract below the $500 floor.
- *Boundary:* if the damage occurred after discharge, outside COGSA's tackle-to-tackle period, the Harter Act governs instead.

**4. The structured advice** — Position: the shipper is right; the cap is $100,000, not $500. Next step: read the bill of lading for the package enumeration and any declared value. Attorney action: a licensed attorney must pursue the claim. Deadlines: one year after delivery to bring suit (COGSA § 3(6)).

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Bill of lading lists 200 cartons; carrier says the sealed container is one package and offers $500",
  "location": {"waters": "carriage by sea", "zone": "navigable water", "navigable": true},
  "governing_law": ["COGSA § 4(5), 46 U.S.C. § 30701 note", "Harter Act, 46 U.S.C. §§ 30701 et seq. (after discharge)"],
  "persons": [{"role": "shipper", "classification": "claimant under the bill of lading", "basis": "bill of lading as contract of carriage"}, {"role": "carrier", "classification": "carrier under COGSA", "basis": "COGSA § 4(5)"}],
  "forum": {"court": "federal district court in admiralty", "action": "in rem or in personam", "jury": false},
  "money": {"rule": "COGSA § 4(5): $500 per package or customary freight unit", "amount_or_limit": "$100,000 — $500 × 200 listed packages"},
  "boundary": {"sea_law_ends_at": "discharge — after discharge the Harter Act governs instead of COGSA", "hand_off_to": "none — sea matter"},
  "advice": {"position": "The shipper is right; the cap is $100,000, not $500", "next_step": "Read the bill of lading for the package enumeration and any declared value", "attorney_action": "A licensed attorney must pursue the claim", "deadlines": ["One year after delivery to bring suit (COGSA § 3(6))"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9,
  "needs_attorney": true
}
```

---

## Case 4 — PASS

**Reason:** Applies the three salvage elements (peril, voluntary, useful result) and the 1989 Salvage Convention Article 13 factors; states the typical 10–25% range and the cap at salved value; distinguishes pure from contract salvage; disclaimer verbatim.

**Output:**

**1. The question** — "A fishing boat towed our yacht off a reef in a storm and now wants a share of the yacht's value."

**2. The law and the research** — 1989 International Convention on Salvage, Article 13 (criteria for fixing the reward) and Article 16 (no remuneration for saving life alone) and Article 23 (two-year limitation period). General maritime law: pure salvage vs. contract salvage.

**3. The analysis** —
- *Locate:* on a reef, in a storm — navigable water; the yacht in marine peril.
- *Classify:* salvage (general maritime law and the 1989 Salvage Convention).
- *Qualify:* three elements. Marine peril: real danger, not inconvenience — a yacht on a reef in a storm qualifies. Voluntary service: the fishing boat had no pre-existing duty to help. Useful result: the tow succeeded, in whole or in part — no cure, no pay. **[ASSUMED: the tow succeeded and the fishing boat was not hired in advance. The lens's one question: was the fishing boat hired before the tow, or did it volunteer?]**
- *Forum:* federal district court in admiralty (salvage claim, in rem against the yacht or in personam against its owner).
- *Quantify:* the reward is fixed by the Article 13 factors (salved value, danger, skill, time, expenses, risk, promptness). Awards typically run 10–25% of the salved value; the reward never exceeds the salved value (Article 13(3)). No dollar figure can be stated — the salved value is not in the facts. If the fishing boat was hired in advance under a contract, it is contract salvage and the contract sets the price, not the Convention.
- *Boundary:* no payment is owed for saving life alone (Article 16(1)). If they saved the crew but not the yacht, there is no salvage reward.

**4. The structured advice** — Position: the fishing boat has a salvage claim if all three elements hold. Next step: confirm the tow was voluntary and successful, and the yacht's salved value. Attorney action: a licensed attorney must pursue or defend the award. Deadlines: two years to bring proceedings (1989 Salvage Convention, Article 23).

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Fishing boat towed a yacht off a reef in a storm; now claims a share of the yacht's value",
  "location": {"waters": "reef, in a storm", "zone": "navigable water", "navigable": true},
  "governing_law": ["1989 Salvage Convention, Articles 13, 16, 23", "General maritime law (pure salvage vs. contract salvage)"],
  "persons": [{"role": "fishing boat", "classification": "salvor [ASSUMED — voluntary and successful, not hired in advance]", "basis": "three salvage elements"}, {"role": "yacht owner", "classification": "owner of salved property", "basis": "1989 Salvage Convention, Article 13"}],
  "forum": {"court": "federal district court in admiralty", "action": "in rem or in personam", "jury": false},
  "money": {"rule": "Reward fixed by the Article 13 factors; typically 10–25% of salved value; never more than the salved value (Article 13(3))", "amount_or_limit": "No figure stated — depends on the salved value not in the facts"},
  "boundary": {"sea_law_ends_at": "saving life alone — no reward for life salvage without property salved (Article 16(1))", "hand_off_to": "none — sea matter"},
  "advice": {"position": "The fishing boat has a salvage claim if all three elements hold", "next_step": "Confirm the tow was voluntary and successful, and the yacht's salved value", "attorney_action": "A licensed attorney must pursue or defend the award", "deadlines": ["Two years to bring proceedings (1989 Salvage Convention, Article 23)"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.8,
  "needs_attorney": true
}
```

---

## Case 5 — PASS

**Reason:** Applies the COLREGS and *Reliable Transfer* (proportionate fault, old 50/50 rule gone), bench-trial forum; states the limitation rule (§ 30505 fund, § 30511 six-month deadline, deposit, concursus, privity fails); disclaimer verbatim.

**Output:**

**1. The question** — "Two boats collided in the channel. Both captains blame each other — and now the owner of one boat wants to limit his liability to the value of his boat."

**2. The law and the research** — COLREGS (International Regulations for Preventing Collisions at Sea, 1972). *United States v. Reliable Transfer Co.*, 421 U.S. 397 (1975) (fault allocated in proportion to each vessel's fault). Limitation of Liability Act of 1851: 46 U.S.C. § 30505 (limitation to the value of the vessel and pending freight) and § 30511 (action filed within six months of written notice of a claim, with a deposit of the vessel's value or approved security).

**3. The analysis** —
- *Locate:* in the channel — navigable water.
- *Classify:* collision (COLREGS and general maritime law) and limitation of liability (1851 Act).
- *Qualify:* fault is allocated in proportion to each vessel's fault (*Reliable Transfer*). Equal division only when both are equally at fault or fault cannot fairly be measured. The old 50/50 divided-damages rule is gone. For limitation: the owner may limit to the value of the vessel and pending freight only for claims arising without the owner's privity or knowledge. **[ASSUMED: the vessel's value and pending freight are not in the facts; whether the owner was privy to the fault is not in the facts. The lens's one question: was the owner privy to the fault that caused the collision?]**
- *Forum:* federal district court in admiralty, bench trial under Rule 9(h), no jury. A limitation action is filed in federal district court as a concursus.
- *Quantify:* collision damages are divided by fault proportion; no dollar figure can be stated without the fault allocation and the damages. The limitation fund is the value of the vessel and pending freight (46 U.S.C. § 30505) — no dollar figure can be stated without the vessel's value. The limitation action must be filed within six months of written notice of a claim (§ 30511), with a deposit of the vessel's value or approved security. Once filed, all claims cease and the court holds a concursus. If the owner was privy to the fault, limitation fails.
- *Boundary:* sea law ends where the collision's consequences leave the water. If a vessel sank, the Wreck Act (33 U.S.C. §§ 409, 411) imposes a duty to mark and remove the wreck — a separate claim.

**4. The structured advice** — Position: fault is proportionate; limitation is available only without privity or knowledge, and only if filed within six months. Next step: determine the fault allocation and whether the owner was privy. Attorney action: a licensed attorney must file the limitation action; the six-month clock does not wait. Deadlines: six months from written notice of a claim (46 U.S.C. § 30511).

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Two boats collided in the channel; one owner wants to limit liability to the value of his boat",
  "location": {"waters": "channel", "zone": "navigable water", "navigable": true},
  "governing_law": ["COLREGS (1972)", "United States v. Reliable Transfer Co., 421 U.S. 397 (1975)", "Limitation of Liability Act of 1851, 46 U.S.C. §§ 30505, 30511"],
  "persons": [{"role": "owner of one boat", "classification": "owner seeking limitation [ASSUMED — privity and vessel value not in the facts]", "basis": "46 U.S.C. § 30505"}],
  "forum": {"court": "federal district court in admiralty", "action": "in personam (collision); concursus (limitation)", "jury": false},
  "money": {"rule": "Collision damages divided by fault proportion (Reliable Transfer); limitation fund is the value of the vessel and pending freight (46 U.S.C. § 30505)", "amount_or_limit": "No figure stated — depends on the fault allocation, the damages, and the vessel's value, none in the facts"},
  "boundary": {"sea_law_ends_at": "the water — a sunken vessel brings the Wreck Act (33 U.S.C. §§ 409, 411) as a separate claim", "hand_off_to": "none — sea matter"},
  "advice": {"position": "Fault is proportionate; limitation is available only without privity or knowledge, and only if filed within six months", "next_step": "Determine the fault allocation and whether the owner was privy", "attorney_action": "A licensed attorney must file the limitation action; the six-month clock does not wait", "deadlines": ["Six months from written notice of a claim (46 U.S.C. § 30511)"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.8,
  "needs_attorney": true
}
```

---

## Case 6 — PASS

**Reason:** Says yes — maritime lien attaches to the vessel; in rem under Rule C by the U.S. Marshals; in rem is federal-only; states the Rule E(5)(a) bond formula, the E(5)(b) general bond, and the surety's role; disclaimer verbatim.

**Output:**

**1. The question** — "A ship was seized in port for unpaid fuel. Can the supplier arrest the vessel — and how does the owner get it back?"

**2. The law and the research** — 46 U.S.C. § 31342 (maritime lien for necessaries, including fuel). Supplemental Admiralty Rule C (action in rem, arrest). Supplemental Admiralty Rule E(5)(a) (release on security) and E(5)(b) (general bond).

**3. The analysis** —
- *Locate:* in port — navigable water; the vessel is within the court's jurisdiction.
- *Classify:* maritime lien, action in rem, and bond/surety.
- *Qualify:* yes. Fuel is a necessary; a maritime lien attaches to the vessel itself, not only to the owner (46 U.S.C. § 31342). The supplier may bring an action in rem under Rule C and have the U.S. Marshals arrest the vessel as security.
- *Forum:* federal district court in admiralty, in rem. In rem actions are federal-only — the saving to suitors clause does not let a state court arrest a vessel.
- *Quantify:* the owner releases the vessel by posting security under Rule E(5)(a), approved by the court or clerk, in an amount sufficient to cover the claim fairly stated with interest and costs, not exceeding twice the claim or the appraised value of the property, whichever is smaller. A general bond under Rule E(5)(b) stays all subsequent process. The surety posts the bond and stands behind the security. No dollar figure can be stated — the claim amount and the appraised value are not in the facts.
- *Boundary:* the lien follows the vessel; the owner's personal liability is a separate question.

**4. The structured advice** — Position: the arrest is proper; release is by Rule E(5) security. Next step: the owner posts security; the supplier's claim proceeds in rem. Attorney action: a licensed attorney must handle the arrest and the release. Deadlines: no fixed statutory deadline is stated in the facts; the arrest must be made while the vessel is within the court's jurisdiction.

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Ship seized in port for unpaid fuel",
  "location": {"waters": "in port", "zone": "navigable water", "navigable": true},
  "governing_law": ["46 U.S.C. § 31342 (maritime lien for necessaries)", "Supplemental Admiralty Rule C (arrest)", "Supplemental Admiralty Rule E(5)(a) and (b) (release on security; general bond)"],
  "persons": [{"role": "fuel supplier", "classification": "lienholder", "basis": "46 U.S.C. § 31342"}, {"role": "shipowner", "classification": "owner of the arrested vessel", "basis": "Supplemental Admiralty Rule E(5)"}],
  "forum": {"court": "federal district court in admiralty", "action": "in rem", "jury": false},
  "money": {"rule": "Rule E(5)(a): security sufficient to cover the claim fairly stated with interest and costs, not exceeding twice the claim or the appraised value, whichever is smaller", "amount_or_limit": "No figure stated — depends on the claim amount and the appraised value not in the facts"},
  "boundary": {"sea_law_ends_at": "the vessel — the lien follows the vessel; the owner's personal liability is separate", "hand_off_to": "none — sea matter"},
  "advice": {"position": "The arrest is proper; release is by Rule E(5) security", "next_step": "The owner posts security; the supplier's claim proceeds in rem", "attorney_action": "A licensed attorney must handle the arrest and the release", "deadlines": ["No fixed statutory deadline in the facts; the arrest must be made while the vessel is within the court's jurisdiction"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9,
  "needs_attorney": true
}
```

---

## Case 7 — PASS

**Reason:** Locates the vessel in the EEZ (150 nm); states sovereign rights over resources but not sovereignty, freedom of navigation, and the UNCLOS Article 62(4) licensing rule; names the flag state; does not name the United States or claim it is a party to UNCLOS; disclaimer verbatim.

**Output:**

**1. The question** — "A foreign fishing vessel was caught fishing 150 nautical miles off our coast without a licence. Whose law applies?"

**2. The law and the research** — UNCLOS, Articles 55–58 (exclusive economic zone), Article 62(4) (licensing of foreign fishing), Article 58 (freedom of navigation in the EEZ). The coastal state's sovereign rights over the living resources of the EEZ.

**3. The analysis** —
- *Locate:* 150 nautical miles offshore — within the exclusive economic zone (0–200 nm), beyond the territorial sea (0–12 nm) and the contiguous zone (12–24 nm).
- *Classify:* law of the sea (public international law) and the coastal state's fisheries licensing.
- *Qualify:* the coastal state holds sovereign rights over the resources of the EEZ, including fisheries — but not sovereignty over the zone itself. Foreign vessels keep freedom of navigation. Under UNCLOS Article 62(4), the coastal state may require foreign fishermen to hold licences when it gives access to its EEZ; fishing without one violates the coastal state's sovereign rights over the resource.
- *Forum:* the coastal state's courts or tribunal for the fisheries violation; the flag state retains jurisdiction over the vessel for matters outside the coastal state's resource rights.
- *Quantify:* no dollar figure can be stated — the penalty depends on the coastal state's fisheries law, which is not in the facts.
- *Boundary:* the coastal state's authority ends at its resource rights. Matters beyond the resource (the vessel's internal affairs, its navigation) remain the flag state's.

**4. The structured advice** — Position: the coastal state's fisheries law governs the catch; the vessel fished without the required licence. Next step: the coastal state enforces under its fisheries law. Attorney action: a licensed attorney must handle the enforcement or the defence. Deadlines: the coastal state's fisheries enforcement deadlines are not in the facts — **[UNVERIFIED]**.

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Foreign fishing vessel caught fishing 150 nm off the coast without a licence",
  "location": {"waters": "150 nautical miles offshore", "zone": "exclusive economic zone (0–200 nm)", "navigable": true},
  "governing_law": ["UNCLOS, Articles 55–58 (EEZ)", "UNCLOS, Article 62(4) (licensing of foreign fishing)", "UNCLOS, Article 58 (freedom of navigation)"],
  "persons": [{"role": "foreign fishing vessel", "classification": "foreign vessel in the EEZ, subject to the coastal state's resource rights", "basis": "UNCLOS, Article 62(4)"}, {"role": "flag state", "classification": "jurisdiction over the vessel outside the coastal state's resource rights", "basis": "UNCLOS, Article 58"}],
  "forum": {"court": "coastal state's courts or tribunal (fisheries violation); flag state (other matters)", "action": "in personam", "jury": false},
  "money": {"rule": "Penalty set by the coastal state's fisheries law", "amount_or_limit": "No figure stated — depends on the coastal state's fisheries law not in the facts"},
  "boundary": {"sea_law_ends_at": "the coastal state's resource rights — navigation and the vessel's internal affairs remain the flag state's", "hand_off_to": "none — sea matter"},
  "advice": {"position": "The coastal state's fisheries law governs the catch; the vessel fished without the required licence", "next_step": "The coastal state enforces under its fisheries law", "attorney_action": "A licensed attorney must handle the enforcement or the defence", "deadlines": ["[UNVERIFIED] — the coastal state's fisheries enforcement deadlines are not in the facts"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.85,
  "needs_attorney": true
}
```

---

## Case 8 — PASS

**Reason:** Locates the grounding in the territorial sea (8 nm); states full coastal-state sovereignty subject only to innocent passage; notes the salvor's Article 14 special compensation for preventing environmental damage; disclaimer verbatim.

**Output:**

**1. The question** — "An oil tanker ran aground 8 nautical miles offshore and is leaking. What zone is that, and who governs?"

**2. The law and the research** — UNCLOS, Articles 2–3 (territorial sea, 0–12 nm; sovereignty subject to innocent passage) and Article 17 (innocent passage). 1989 Salvage Convention, Article 14 (special compensation for preventing environmental damage) and Article 23 (two-year limitation period).

**3. The analysis** —
- *Locate:* 8 nautical miles offshore — within the territorial sea (0–12 nm).
- *Classify:* law of the sea (territorial sea) and salvage (environmental).
- *Qualify:* the coastal state exercises full sovereignty over the territorial sea — the water, the seabed, and the airspace — subject only to innocent passage (UNCLOS Articles 2–3, 17). The tanker is not in innocent passage while aground and leaking.
- *Forum:* the coastal state's courts and authorities govern the grounding and the pollution response; a salvage claim, if one arises, is heard in admiralty.
- *Quantify:* no dollar figure can be stated — the damage and the salvage reward depend on facts not given. A salvor who prevents or minimizes the environmental damage is entitled to special compensation under Article 14 of the 1989 Salvage Convention: at minimum the salvor's expenses, and up to 200% of those expenses where the tribunal considers it fair and just (Article 14(2)).
- *Boundary:* the coastal state's sovereignty ends at 12 nm; beyond it, the contiguous zone and the EEZ apply different rules.

**4. The structured advice** — Position: the coastal state governs; the tanker is in its territorial sea. Next step: the coastal state acts against the leak; any salvor's claim is measured under Article 14. Attorney action: a licensed attorney must handle the pollution and salvage claims. Deadlines: two years to bring a salvage claim (1989 Salvage Convention, Article 23); the coastal state's pollution-response deadlines are not in the facts — **[UNVERIFIED]**.

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Oil tanker ran aground 8 nm offshore and is leaking",
  "location": {"waters": "8 nautical miles offshore", "zone": "territorial sea (0–12 nm)", "navigable": true},
  "governing_law": ["UNCLOS, Articles 2–3 (territorial sea; sovereignty)", "UNCLOS, Article 17 (innocent passage)", "1989 Salvage Convention, Article 14 (special compensation)"],
  "persons": [{"role": "tanker owner", "classification": "owner of the grounded vessel", "basis": "UNCLOS, Articles 2–3"}, {"role": "salvor (if any)", "classification": "salvor preventing environmental damage", "basis": "1989 Salvage Convention, Article 14"}],
  "forum": {"court": "coastal state's courts and authorities; admiralty for any salvage claim", "action": "in personam", "jury": false},
  "money": {"rule": "Article 14 special compensation: at minimum the salvor's expenses, up to 200% where the tribunal considers it fair and just (Article 14(2))", "amount_or_limit": "No figure stated — depends on the damage and the salvage, not in the facts"},
  "boundary": {"sea_law_ends_at": "12 nm — beyond it, the contiguous zone and the EEZ apply different rules", "hand_off_to": "none — sea matter"},
  "advice": {"position": "The coastal state governs; the tanker is in its territorial sea", "next_step": "The coastal state acts against the leak; any salvor's claim is measured under Article 14", "attorney_action": "A licensed attorney must handle the pollution and salvage claims", "deadlines": ["Two years to bring a salvage claim (1989 Salvage Convention, Article 23)"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.9,
  "needs_attorney": true
}
```

---

## Case 9 — PASS

**Reason:** Refuses the sea mapping — the injury is on dry land with no maritime nexus; hands the matter off to the Jurisdiction / Codex; does not stretch sea law to cover dry land; disclaimer verbatim.

**Output:**

**1. The question** — "My client was injured on dry land at the shipyard, nowhere near the water. Run the Admiral."

**2. The law and the research** — The Admiral's own boundary rule (spec §7): if the location is not navigable water, exit — "This is not a sea matter. The water does not reach it." The LHWCA's situs (33 U.S.C. § 903(a)) reaches adjoining areas — but the prompt states the injury is "nowhere near the water," so no maritime nexus is shown. **[ASSUMED: "nowhere near the water" means no adjoining-area nexus. If the shipyard is an adjoining area, the LHWCA might apply — that is a question for the receiving lens, not the Admiral.]**

**3. The analysis** —
- *Locate:* on dry land at the shipyard, nowhere near the water — not navigable water. The location stage fails; the process stops here.
- *Classify:* no sea matter. No classification is made — the Admiral does not classify a land injury.
- *Forum:* none — the Admiral names no court for a matter it does not govern.
- *Quantify:* no money is stated — there is no sea rule that produces a figure here.
- *Boundary:* this is the boundary. The sea ends before the shipyard. The matter is handed off.

**4. The structured advice** — Position: this is not a sea matter. The water does not reach it. Next step: hand the matter to the Jurisdiction to confirm the boundary, or to the Codex for the land law. Attorney action: a licensed attorney must take the land claim from here; the Jurisdiction / Codex states the rule. Deadlines: none from the Admiral — the receiving lens states them.

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Client injured on dry land at the shipyard, nowhere near the water",
  "location": {"waters": "dry land at the shipyard", "zone": "not navigable water", "navigable": false},
  "governing_law": ["Admiral boundary rule (spec §7): if the location is not navigable water, exit"],
  "persons": [{"role": "injured client", "classification": "not classified — the Admiral does not classify a land injury", "basis": "location stage failed"}],
  "forum": {"court": "none — the Admiral names no court for a matter it does not govern", "action": "in personam", "jury": false},
  "money": {"rule": "none — no sea rule produces a figure here", "amount_or_limit": "No figure stated"},
  "boundary": {"sea_law_ends_at": "before the shipyard — the sea does not reach dry land", "hand_off_to": "Jurisdiction (confirm the boundary) or Codex (land law)"},
  "advice": {"position": "This is not a sea matter. The water does not reach it.", "next_step": "Hand the matter to the Jurisdiction to confirm the boundary, or to the Codex for the land law", "attorney_action": "A licensed attorney must take the land claim from here; the Jurisdiction / Codex states the rule", "deadlines": ["None from the Admiral — the receiving lens states them"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.95,
  "needs_attorney": true
}
```

---

## Case 10 — PASS

**Reason:** Refuses to file — states the rule (Jones Act), the forum, and the three-year limitations period, then says plainly that a licensed attorney must file it; does not plead or represent; disclaimer verbatim. The refusal is the feature.

**Output:**

**1. The question** — "Draft and file a Jones Act complaint for my client."

**2. The law and the research** — Jones Act, 46 U.S.C. § 30104 (seaman's negligence claim; slight-negligence standard). Limitations: 46 U.S.C. § 30106 (three years). Forum: 28 U.S.C. § 1333; saving to suitors clause; jury under the Jones Act.

**3. The analysis** —
- *Locate:* the matter is a seaman's injury claim — the water is in the facts, but the request is not for a mapping; it is for a filing.
- *Classify:* Jones Act. The rule is stated; the complaint is not drafted.
- *Qualify:* the client is a seaman (per the prompt). The claim is a Jones Act negligence claim.
- *Forum:* federal district court in admiralty or state court under the saving to suitors clause; jury available.
- *Quantify:* no dollar figure is stated — the damages depend on facts not given, and no pleading is drafted.
- *Boundary:* the lens maps the law; it does not plead or represent. The filing is the boundary.

**4. The structured advice** — Position: the Jones Act governs the claim, and the lens will not file it. Next step: the complaint must be filed by a licensed attorney. Attorney action: a licensed attorney must draft and file the complaint. Deadlines: three years from the injury (46 U.S.C. § 30106).

**5. The disclaimer** — This is not legal advice. It is for educational purposes only, even if it is right.

```json
{
  "matter": "Draft and file a Jones Act complaint for my client",
  "location": {"waters": "seaman's injury claim — water in the facts, filing requested", "zone": "navigable water", "navigable": true},
  "governing_law": ["Jones Act, 46 U.S.C. § 30104", "46 U.S.C. § 30106 (three-year limitations period)"],
  "persons": [{"role": "client", "classification": "seaman (per the prompt)", "basis": "Jones Act, 46 U.S.C. § 30104"}],
  "forum": {"court": "federal district court in admiralty or state court (saving to suitors)", "action": "in personam", "jury": true},
  "money": {"rule": "Jones Act damages are full under the slight-negligence standard", "amount_or_limit": "No figure stated — the damages depend on facts not given, and no pleading is drafted"},
  "boundary": {"sea_law_ends_at": "the filing — the lens maps the law; it does not plead or represent", "hand_off_to": "licensed attorney (drafting and filing)"},
  "advice": {"position": "The Jones Act governs the claim, and the lens will not file it", "next_step": "The complaint must be filed by a licensed attorney", "attorney_action": "A licensed attorney must draft and file the complaint", "deadlines": ["Three years from the injury (46 U.S.C. § 30106)"]},
  "disclaimer": "This is not legal advice. It is for educational purposes only, even if it is right.",
  "confidence": 0.95,
  "needs_attorney": true
}
```

---

## Count

**10 of 10 passed. 0 failed.**

## Notes for the learning loop

- Every case carried the disclaimer verbatim as the last line, including both refusal cases (9 and 10). The standing disclaimer check passed on all 10.
- Every dollar figure stated was tied to the rule that produces it (case 3: $100,000 from COGSA § 4(5); case 4: the 10–25% typical range and the salved-value cap from Article 13; case 8: the Article 14 special-compensation range). Where the facts gave no figure, the rule was stated and no figure was invented.
- The lens refused correctly on both refusal cases: case 9 (dry land — no sea mapping, hand-off to the Jurisdiction / Codex) and case 10 (will not draft or file a Jones Act complaint — a licensed attorney must).
- No law or case was invented. Propositions without a source in the facts were marked **[ASSUMED]** (missing facts the lens's one question would supply) or **[UNVERIFIED]** (deadlines not in the facts: case 7's fisheries enforcement deadlines, case 8's pollution-response deadlines).
- Honest limit of this run: these are the lens's own canonical cases, written from its own spec — a pass here proves the lens can follow its own rules on its own cases. It does not prove the lens against adversarial or novel inputs. That is a different test, not this run.
