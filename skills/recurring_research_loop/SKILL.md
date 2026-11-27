# Recurring Research Loop

## Check completion before each cycle

- Read the queue and the corpus state before you start a cycle.

- Stop the cycle at once when every queued topic is marked complete and no new material arrived.

- Treat a verification pass that finds nothing new as a signal to stop, not as progress to repeat.

- Record the stop in the ledger with the date, the completed count, and the reason you stopped.

## Fan out in parallel

- Split independent topics across parallel workers instead of working one topic per cycle.

- Use [Wide Research](/opt/muse/skills/wide-research/SKILL.md) when topics are independent and share one output schema.

- Keep each worker scoped to its own topic and collect results centrally before you write anything.

- Retry only the missing topics after a failure and keep the completed results untouched.

## Append only and protect the corpus

- Make a dated backup copy of the corpus before every write.

- Append new sections and rules only and never rewrite the whole file in one pass.

- Verify the line count grew after the write and restore the backup at once when it shrank.

- Mark any rebuilt section as reconstructed and list the sources that are still missing.

## Restart only on new material

- Restart the loop only when new material arrives or the user gives a fresh go-ahead.

- Add the new material to the queue as new topics instead of rechecking the completed topics.

- Report the checkpoint totals when you stop, including topics done, rules added, and credits spent.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a large queue into small verified batches when one pass is too large to check.

- Use [Bulk Programmatic Work](~/workspace/custom-skills/bulk_programmatic_work/SKILL.md) when the same action repeats across many items in one pass.
