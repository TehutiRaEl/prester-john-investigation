# Bulk Programmatic Work

## Recognize a bulk task

- Count the items before you start any repeated action and name the total in your plan.

- Treat the work as bulk work when the same action repeats across three or more items.

- Stop manual work after the first item shows the pattern and switch to a bulk plan instead of finishing the list by hand.

- Stop at once when the user tells you to stop and do not finish the current item first.

## Build one bulk pass

- Prefer an API call, a CLI command, or a small script over repeated browser actions for the whole list.

- Gather the full item list and the exact action for each item before you run anything.

- Ask for any sign in or approval once for the whole pass and reuse it across the list.

- Run a dry run or a small verified batch first when the action changes data and report what it would change.

- Get explicit approval before any bulk action that changes, deletes, publishes, or spends anything and keep that approval to the list you showed.

## Verify and report

- Read the results back after the pass and count how many items finished, how many are still pending, and how many failed.

- Name the failed items and the reason for each failure instead of reporting only a total.

- Leave pending items pending in your report and do not claim them as done.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a large list into small verified batches when one pass is too large to check.

- Ask the user to confirm the item list before a bulk pass when the list came from your own search.
