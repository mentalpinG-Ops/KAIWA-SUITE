# Protocols in Word and Excel, without AI

Part of the KAIWA package, product 26.01, version 0.2.3 (draft), 7 December 2026.

The protocols in the folder `method/protocols/` (in English, CC BY-SA 4.0) describe how to work responsibly with AI: where a thought comes from, how well a source has been checked, what to check before publication. This folder lets you apply them also when the Copilot agents do not work or when you work without AI.

## Order of the ways

1. **The agents of the package.** The full way, described in the setup of your vendor: Copilot `1-start/setup.en.md`, Gemini `2-agents/gemini/setup.en.md`, ChatGPT `2-agents/chatgpt/setup.en.md`, Claude `2-agents/claude/setup.en.md`.
2. **Any AI assistant.** The prompts and protocols do not depend on the model. Paste or attach the file and the text from `3-templates/after-triage.en.md`.
3. **Word and Excel without AI.** The registers below and the protocols for reading in `method/protocols/`.

## The file `registers.xlsx`

Five sheets turn one protocol each into a table, the sixth records the tool. Fields with a drop-down list accept only the words of the protocol. The names of the sheets are the same in every language, because the instructions of the assistants name them.

1. **zrodla** (source-protocol): source, link or DOI, kind (primary, secondary, tertiary), verification level (deep-read: read by you in full, abstract: only the abstract, agent-reported: summarised by an assistant, aggregator-only: only an entry in a catalogue), verified attribute (existence, wording, date, status, count), date, verbatim quote, whether the source is load-bearing. Before a synthesis you raise the entries agent-reported and aggregator-only to deep-read or remove them from the load-bearing arguments.
2. **pochodzenie** (provenance-protocol): concept or claim, mark [H] (yours), [AI] (introduced by AI), [AI+] (yours, developed by AI), [H+AI] (joint), place of introduction, whether the concept is already learned or is scaffolding.
3. **decyzje** (interpretive-frame-protocol): log of coding decisions, that is the term, the alternatives considered, the reason, the name of the analytical operation and what this operation does not give.
4. **przed_publikacja** (writing-protocol, actant-self-check): six steps of checking before you hand in a text, each with a date.
5. **falsyfikacja** (falsification-protocol): ten test questions OT-1 to OT-10. In case of doubt the original in the protocol decides.
6. **narzedzie** (no protocol, `3-templates/tool-disclosure.en.md`): one row per session with AI, that is date, tool, model and the source of its name (stated by chat, entered by user, unknown), code runs, session time, computational effort.

The workbook is created by the script `tools/office.py`, so it can be built again after a change of a protocol.

## In Word

1. Insert the provenance mark as a comment next to the paragraph: [H], [AI], [AI+] or [H+AI].
2. Paste changes proposed by an assistant with track changes switched on. Then you can see what you accepted.
3. Before you hand in, go through the sheet przed_publikacja, and do the step “composition self-read” on a PDF, not in the editor.

## Context map without AI

The map file from the agent is an ordinary Excel file. You can open it and fill it in by hand. After a change by hand the register of hashes shows the changed rows until the agent saves the map again. The provenance of the topics in the map corresponds to the marks of the protocol: `własne` (own) is [H], `własne+asystent` (own plus assistant) is [AI+], `asystent` (assistant) is [AI], `sesja` (session) is [H+AI], treat `niejasne` (unclear) with caution like [AI].
