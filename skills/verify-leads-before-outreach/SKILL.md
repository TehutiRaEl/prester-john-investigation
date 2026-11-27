# Verify Leads Before Outreach

## Why this exists

From 2026-11-21 to 2026-11-26 I drafted outreach messages for the Tier 1 automation agency — Wave 2, nine businesses at $350 — and then had them rewritten for a $3,000 Leak Stop offer, all before telling Mac whether the leads were adequate. The nine businesses came from a scored top-20 list (8/10) that measured general fit, not whether each business has a verifiable, quantifiable leak justifying the specific price. Adequacy was only computed afterward (the rewrite found only 3 of 9 fit the $3,000 tier; 6 belong on the $350 tier), and Mac was never given a verdict first. Mac called this out on a 2026-11-26 voice call and ordered this skill so it never happens again: leads are verified and judged adequate FIRST, messages are written SECOND.

## The hard gate — leads first, messages second

- Before drafting ANY outreach message (text, email, call script) for any business, confirm the lead list is on file and each lead is individually verified live.
- A list is not a verdict. A score is not a verdict. A list that measured general fit does not prove any single business has a leak worth the price being asked.
- Do not draft a message for a lead that has no recorded adequacy verdict. No verdict, no message.

## Verify each lead live, from public sources only

- Check the business is still operating (live site, recent reviews, or a current listing).
- Verify the contact channel: phone checked on Google the day of sending; email taken from the business's own site or domain, never invented, never guessed.
- Verify the leak signal is real and checkable from a public source — a page you can open, a posting you can read, a promise in the business's own words.
- For the $350 tier (very small businesses): a visible manual gap — no online booking, phone-only intake, quote-by-email, a slow-reply promise (for example "we will get back within 24 hours").
- For the $3,000 tier (middle businesses): a live job posting for a repetitive admin role with a posted wage, OR enough scale and volume that the labor bucket plausibly clears about $500/week plus a response or volume signal (lead volume, high deal value, emergency intake).
- Record the evidence beside each lead: what you checked, where, and when. A claim with no source is not verification.

## Score adequacy per tier and report the verdict to Mac first

- Score every lead against the tier it is being pitched for, and report the verdict to Mac BEFORE any message is written:
  - ADEQUATE — fits the tier, with the evidence cited.
  - NOT ADEQUATE — the evidence shows it does not fit; say why, and keep it on the lower tier or drop it.
  - INSUFFICIENT DATA — no usable public signal; do not invent a number, do not write a message for it.
- The verdict goes to Mac first. Drafting starts only after he has seen it. A verdict he has not seen is the same as no verdict.

## Draft only for adequate leads

- Draft a message only for a lead scored ADEQUATE for that tier.
- Every number in a message carries a source label: [CLIENT-PUBLIC], [BENCHMARK], or [ASSUMPTION].
- Never present an estimate as the business's internal fact. Always invite correction ("correct me if any input is wrong").
- If a lead is INSUFFICIENT DATA, it produces no message and no invented number.

## Never send without Mac's explicit go

- Drafts are drafts. Nothing is sent, posted, or dialed without Mac's explicit go for that send.
- A go for drafting is not a go for sending. A go for one business is not a go for another.

## Re-check before any send

- Re-check a lead's key facts before any send: is the job posting still open, is the number still the same, is the business still operating?
- If a key fact changed since the verdict, re-check adequacy first. A stale verdict does not authorize a send.
- If the re-check fails, stop. Do not send on the old verdict.

## No exceptions

- This rule applies to every tier and every lane: the automation agency, wholesaling, any outreach.
- "We already have the list" is not a reason to skip verification. "The list was scored" is not a reason to skip verification. "We verified it last week" is not a reason to skip the re-check before a send.

## Test

- The skill passes when no message is drafted for a lead that has no recorded adequacy verdict.
- The skill passes when an INSUFFICIENT DATA lead produces no message and no invented number.
- The skill fails if any message exists for a lead whose verdict is missing, stale, or INSUFFICIENT DATA.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a lead is NOT ADEQUATE for the higher tier, check it against the lower tier before dropping it — a business too small for $3,000 may still fit $350.
- When a lead is INSUFFICIENT DATA, record exactly what is missing so the next check knows what to look for, instead of re-checking blindly.
