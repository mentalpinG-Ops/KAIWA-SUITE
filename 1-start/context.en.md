# Context map

Working supplement to the KAIWA package (Kit for Academic Inquiry With AI), 22 November 2026. Not released. Publisher: Denis Pokropski, BA in philosophy (University of Wrocław, 2019), master's student, College of Interdisciplinary Individual Studies (Kolegium Międzydziedzinowych Studiów Indywidualnych, KMSI), University of Wrocław, leading programme image communication (komunikacja wizerunkowa), second discipline cultural studies, contact: see the [package page](https://mentalping-ops.github.io/KAIWA-SUITE/).

## What for

Someone who dictates their thoughts every day has hundreds of entries after a few weeks. The context map gathers topics from them, records where each topic comes from and shows how the topics connect with each other and with goals. It gives three things:

1. It is meant to keep your own thoughts apart from what the AI assistant added (the agent is untested). This matters for every piece of coursework.
2. It shows gaps: topics without connections and groups of topics that do not touch each other. A gap is a question to you, not a task for the assistant.
3. It helps to set the order of work: what connects with your goals and what is a minor matter without effect on the whole.

## Context, not rules

The map says what you are thinking about and how the topics connect. It does not say what you should do. An assistant that uses it links its answers to your topics and says plainly when a suggestion has no connection with them. It does not judge your topics and does not add any on its own.

## What is in the map

An Excel file in the format `kontekst-1` (a fixed layout of sheets and columns, checked by `tools/context.py`) with four sheets. The names of the sheets and the values in the cells are in Polish, because the check reads them exactly:

1. “tematy” (topics): identifier (for example A1), topic in your words, group, source (for example the dictation file and the number of the entry), provenance.
2. “połączenia” (connections): from, to, kind, reason, date of confirmation.
3. “cele” (goals): identifier (for example CEL1), horizon, goal, deadline, source.
4. “rejestr” (register): the SHA-256 hash of every row. It shows later whether a row has changed since it was saved.

Provenance of a topic:

1. `własne` (own): a thought from your words, the assistant only wrote it down
2. `własne+asystent` (own plus assistant): the content is yours, the arrangement or an addition comes from the assistant
3. `asystent` (assistant): a suggestion of the assistant that was not in your words
4. `sesja` (session): the topic arose in a conversation with AI and the shares cannot be separated
5. `niejasne` (unclear): no information about the provenance

These categories correspond to the marks of the provenance protocol (`method/protocols/provenance-protocol.md`): `własne` is [H], `własne+asystent` is [AI+], `asystent` is [AI], `sesja` is [H+AI]. Treat `niejasne` with caution like [AI], because the protocol says that in case of doubt you attribute to AI rather than to yourself.

Kind of connection:

1. `jawne` (explicit): the note itself names the link
2. `treściowe` (by content): the assistant sees the link, the notes do not name it
3. `rozmowa` (conversation): a link that you confirmed in conversation, with the date of confirmation

Horizon of a goal: `krótki` (short), `średni` (medium) or `długi` (long), as you judge it. A connection can lead from a topic to a goal. In this way the map shows which topics work towards which goal.

## How it works with the agents

1. The agent “KAIWA: stream of consciousness” saves dictations in Excel files.
2. The agent “KAIWA: context map” reads these files, proposes topics and connections and enters only what you approve by number.
3. To the question “what next” the agent orders the tasks you name, first by the goals they connect with, then by the number of connections of their topic. A task without a connection to the map stands at the end, described as such. Without the sheet of goals the agent sets no order.
4. You can also attach the map file as context to other conversations with an AI assistant.

Setup of the second agent: for Copilot `1-start/setup.en.md`, part “Second agent: context map”. Other vendors: the module “context map” in the setup of the vendor (Copilot `1-start/setup.en.md`, Gemini `2-agents/gemini/setup.en.md`, ChatGPT `2-agents/chatgpt/setup.en.md`, Claude `2-agents/claude/setup.en.md`).

## Checking

In Copilot attach the map file and write `sprawdź mapę` (check the map). On your own computer: `python tools/context.py sprawdz <map file>` (needs the package openpyxl). In Copilot the agent may write its own code or not run it, and then it does not detect a change in the map (see `1-start/setup.en.md`). Only the check on your own computer is reliable. Both ways use the same rules, a test of the package makes sure that they do not drift apart.

## Limits

1. The map contains your thoughts and goals. It stays where you save your files. Do not share it without thinking it over.
2. Do not add the map as knowledge of the agent. Without a Copilot licence an agent uses only instructions and public websites, other sources of knowledge need a licence or paid metered usage (Microsoft Learn, Copilot overview, checked 22 November 2026). Attach the file to the conversation.
3. A hash shows only that a row has not changed since it was saved. It does not show that the topic is well named or that the provenance is true. You determine the provenance.

## Where the idea comes from

The author keeps such a map for his own research notes and uses it as context in work with an AI assistant. This supplement passes on the way of doing it, not the content.

## Status

Draft. Your feedback is welcome: which assistant you used, what worked and what did not. Write to **mentalpingoperator@gmail.com** with the subject “KAIWA feedback”.
