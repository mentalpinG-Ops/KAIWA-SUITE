# Tool disclosure: platform, model, effort

Template from the KAIWA package, product 26.01, version 0.2.3 (draft), 7 December 2026.

The provenance mark (`method/protocols/provenance-protocol.md`) says whether a thought comes from a human or from AI. It does not say which tool and which model took part or what the computational effort was. This template adds these data. It is an analogy to the Leiden Declaration (Zenodo 20302944, 2 June 2026), the recommendation “Disclose tool use” (https://leidendeclaration.ai/, accessed 22 November 2026). The Declaration concerns mathematics, for this package it is only a model to follow.

## Fields

1. **Tool**: platform and agent, for example Microsoft 365 Copilot Chat and the agent “KAIWA: analysis”.
2. **Model**: only as the chat states it, or entered by you.
3. **Source of the model name**: “stated by chat”, “entered by user” or “unknown”.
4. **Date.**
5. **Code runs**: their number in the conversation. The stream agent runs code twice, the analysis agent usually not at all.
6. **Session time** in minutes, if you know it.
7. **Computational effort**: tokens, only when the platform shows them.

What is not known stays “unknown”. No field is made up.

## Where these fields go

1. Agent “stream of consciousness”: the sheet “tool” in the file `dictation-YYYY-MM-DD-HHMM.xlsx`, next to the sheets “entries” and “register”.
2. Agents “analysis” and “sources”: a line “Tool” (named `Narzędzie` in the instructions) at the end of the result.
3. Excel without AI: the sheet “narzedzie” in `4-without-ai/registers.xlsx`, one row per session.
4. In coursework: a sentence or a short section in the style “I used tool X, model Y (as stated by the chat), on date Z.” The rules of the university and of the teacher take precedence over this template.

## How to check (list for the student or the teacher)

1. Is the line or the sheet there and does it have all fields, with “unknown” where something is missing?
2. Does the model entry say where the name comes from?
3. Does the number of code runs match what is visible in the conversation? The chat history shows it.
4. Are there numbers in the effort field only when the platform showed them?

## Text to paste (fallback way)

```text
At the very end of your answer add one line "Tool": platform and agent, model (only as the chat itself states it, or "entered by user", otherwise "unknown"), date, number of code runs in this conversation, computational effort (tokens, only if the platform shows them, otherwise "unknown"). Never give a model name from your memory of what you are. Never invent a version or a token count.
```

## Limits

1. Copilot and free chats usually do not show tokens (unverified). The effort field then stays “unknown”.
2. A model can state its version wrongly. A name marked “stated by chat” is information about what the chat said, not a proof.
3. The sheet “tool” has no SHA-256 hash. An entry can be changed by hand and nothing will show it. The hash in the sheet “register” covers only the dictation entries.
4. The agent knows the session time only if you tell it.
