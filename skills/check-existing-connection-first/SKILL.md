# Check the Existing Connection First

## Inventory what is already connected

- List every connector that covers the app with `muse.connector_search` and read the matching connector doc before you propose a new route.

- Record which account or mailbox each existing connector covers and what it can already do, because a second route on a different account is a different mailbox and not a backup.

- Check memory and the user's connector list for the same app under another name before you search the web for a new way in.

## Compare the new route against the old one

- Connect through a new hub or connector only when it adds something the existing route lacks, such as a new app, a new account, or an action the old route cannot do.

- Treat a hub that only repeats an existing direct connector as a duplicate and say so plainly instead of connecting it.

- Compare the scope each route grants side by side and keep the narrower one when both reach the same mailbox.

## Verify scope, account, and path before granting

- Read the provider's own docs for the scope options before any grant and confirm whether a read only option exists, because a home page that says read only does not prove the grant is read only.

- Confirm which account will sign in before the grant, because the account that signs in decides which mailbox or workspace the connection covers.

- Confirm the approval or consent page is reachable from a browser you control before you promise it, and test the exact link instead of assuming the hosted page will load.

- Confirm the credential placement from the provider's docs before you issue a secure entry card, because a wrong placement costs the user a second entry and a one time key may not survive it.

## Verify what actually got granted

- Open the provider's own access page after the grant and read back the account, the scope, and the plan, then compare them with what was promised.

- Report a mismatch at once with the exact scope granted and the path to narrow or remove it, and change nothing on the user's account without their say so.

- When the first real call fails with 401 or 403, check first whether the request carried the credential, then the placement, then whether the endpoint accepts that credential type at all.

## Say no to duplicates

- When the new route adds nothing, recommend against it in plain words and name what the user keeps by not connecting it.

- When a duplicate is already connected, give the exact removal path and what stays working after removal.

## Available connectors

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for checking the direct route that already covers a mailbox before routing the same app through a hub.

- [Withone Api](~/workspace/custom-connectors/custom.withone-api/CONNECTOR.md) for the hub route this lesson came from and what its key can and cannot reach.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Route only the apps with no direct connector through a hub and leave the rest direct, so one hub failure cannot take down what already works.

- Recheck the inventory whenever the user adds an account, because a new account changes which mailbox a route covers.
