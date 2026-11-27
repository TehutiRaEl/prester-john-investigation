# Retry Device Sends After an Offline Pause

## Check the device before you send

- Check whether the paired device is online before you draft or attempt any send through it.

- Treat a device that was offline at the last check as offline until a fresh check says it is online.

- Do not start a send you cannot finish when the device is offline.

## Save the send-ready text first

- Write the exact text, the recipient, and the reason for the send into a workspace send log before you attempt the send.

- Keep one entry per send with the recipient number or handle, the full message text, and the date it was prepared.

- Use the saved entry as the single source for the retry and do not rewrite the text from memory.

## Report a pause as a pause

- Report an offline device as paused, not as failed and not as sent.

- Name the saved log file and the entries that are waiting in your report.

- Tell the user what will unblock the send, such as bringing the device back online.

## Retry from the saved file

- Never retry a send automatically and never retry in the background.

- Before any retry, check the message or draft status and read the conversation or sent box to confirm the message was not sent.

- Retry only when that check shows the send never started, such as the device being offline before any attempt was made.

- If the result is uncertain, do not send again. Report the entry as uncertain, name the saved log file, and ask the user what to do next.

- Get the user's approval for the exact saved text and recipient before the retry, unless the connector's approval card already shows them.

- Read the entry again before you send it and check that the recipient and the text still match the plan.

- Record the outcome for each entry after the retry, with sent or still waiting and the reason.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Send by email instead when the message does not need the paired device and email reaches the same person.

- Ask the user to bring the device online before a time sensitive send instead of queuing it blind.
