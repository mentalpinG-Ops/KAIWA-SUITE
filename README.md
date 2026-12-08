# KAIWA

<picture><source media="(prefers-color-scheme: dark)" srcset="design/logo/kaiwa-logo-hell.svg"><img src="design/logo/kaiwa-logo.svg" alt="KAIWA" width="240"></picture>

**Languages:** English · [Polski](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/README.pl.md) · [Deutsch](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/README.de.md)

**Package page:** [https://mentalping-ops.github.io/KAIWA-SUITE/](https://mentalping-ops.github.io/KAIWA-SUITE/)

**First contact:** [https://mentalping-ops.github.io/KAIWA-SUITE/1-start/first-contact.html](https://mentalping-ops.github.io/KAIWA-SUITE/1-start/first-contact.html)

**Download:** From version 0.2.3 on, every ZIP exists in English, Polish and German: `KAIWA-SUITE-<package>-<en|pl|de>-<version>.zip`. For each vendor the [package page](https://mentalping-ops.github.io/KAIWA-SUITE/) offers one package: `copilot`, `gemini-skill`, `chatgpt-plugin`, `claude`, and `any` for work without an AI. The other packages are only in the [releases](https://github.com/mentalpinG-Ops/KAIWA-SUITE/releases). Steps per assistant: `get/copilot.html`, `get/gemini.html`, `get/chatgpt.html`, `get/claude.html` on the package page.

Kit for Academic Inquiry With AI. In Japanese, *kaiwa* means conversation.

Product 26.01, version 0.2.3 (draft), not released yet. The last published draft is version 0.2.2 (GitHub release v0.2.2, 25 November 2026).
Publisher: Denis Pokropski, BA in philosophy (University of Wrocław, 2019), master's student, College of Interdisciplinary Individual Studies (KMSI), University of Wrocław, leading programme image communication, second discipline cultural studies. Contact: 285421@student.uwr.edu.pl.

A package to test a method of AI-assisted work in the humanities and social sciences: thoughts spoken aloud are recorded verbatim with a SHA-256 hash (the hash does not prove that the text was copied correctly, see the setup), topics from the dictations form a context map, artefacts are analysed after triage (a first sorting of what the artefact is and which frameworks fit it) with declared frameworks (ways of analysis described in advance), and literature is searched in open access with a verification level for every hit.

## Copilot agents

| Folder | Agent |
|---|---|
| `2-agents/copilot/stream/` | KAIWA: stream of consciousness |
| `2-agents/copilot/map/` | KAIWA: context map |
| `2-agents/copilot/analysis/` | KAIWA: analysis (triage, next step, output language and cultural context, frameworks, cultural check block) |
| `2-agents/copilot/sources/` | KAIWA: sources (open access) |

Setup: `1-start/setup.en.md` covers all four agents.

**Test state (draft).** Tried (October and November 2026, university account): building an agent, and a first test of the stream agent without a record. Not tried: context map, analysis and sources in this form. Watch: only the check on your own computer is reliable for a context map, and Excel files carry the account owner's name.

## Gemini modules

| Folder | Module |
|---|---|
| `2-agents/gemini/` | The same four modules for Google Gemini, with `2-agents/gemini/setup.en.md`, `setup-dialog.md` and `SKILL.md` |

**Test state (draft).** Tried (November 2026): upload, activation and the analysis with a skill of the same structure, and the start of a stream session with an earlier version. Not tried: the end of a stream session, context map, sources, the Gem route. Watch: Gemini reported that it cannot run code in the chat with the skill (a statement of the model). Then there are no hashes and no Excel file. Do not rely on a claim that something was saved.

## ChatGPT plugin and projects

| Folder | Plugin or project |
|---|---|
| `2-agents/chatgpt/plugin/` | The four modules as one ChatGPT plugin with four skills, available in every chat of the account, build: `python tools/chatgpt_plugin.py` |
| `2-agents/chatgpt/` | The same four modules as ChatGPT projects (Go account), with `2-agents/chatgpt/setup.en.md`, in each folder `PROJECT.md`, `INSTRUCTIONS.txt` and `files.txt` |

**Test state (draft).** Tried (November 2026, ChatGPT Go account): installing the plugin and finding it in the plus menu with its icon, and the analysis in an earlier version. In those runs the analysis did not keep to every rule: the menu picture was missing, a step was skipped, the context was not taken word for word, a framework was applied without its full text. The instructions were corrected afterwards and not run again. Not tried: stream of consciousness, context map, sources, the project kit, the four projects. Watch: check every file and hash that ChatGPT produces.

## Claude projects and skills

| Folder | Project or skill |
|---|---|
| `2-agents/claude/` | The same four modules as projects in claude.ai (in the browser, the desktop app is unverified) and as skills in Claude Code (`2-agents/claude/code/kaiwa-*/SKILL.md`), with `2-agents/claude/setup.en.md`, in each folder `PROJECT.md`, `INSTRUCTIONS.txt` and `files.txt` |

**Test state (draft).** Not tried in Claude.

## Other files

| File or folder | Content |
|---|---|
| `index.html`, `get/` | Package page (GitHub Pages) with one download card per vendor and one page of steps per assistant. One page per language: `index.html`, `index.pl.html`, `index.de.html` and `get/<name>.html`, `get/<name>.pl.html`, `get/<name>.de.html` |
| `1-start/first-contact.html` | First-contact page in the visual system, also as `first-contact.pl.html` and `first-contact.de.html` |
| `1-start/context.en.md` | Context map: method |
| `3-templates/research-problem-card.en.md` | Research problem card: eight fields and a list of criteria |
| `3-templates/after-triage.en.md` | After triage: next step and output language, with paste text |
| `3-templates/cultural-check.en.md` | Cultural check: context question, closing block, checklist, paste text |
| `3-templates/tool-disclosure.en.md` | Tool disclosure: platform, model, code runs, effort, with checklist |
| `method/prompts/` | Triage, catalogue and the 16 frameworks of the catalogue (cultural sciences, social sciences, philosophy), copies from prompt-library (mentalpinG-Ops, CC BY-SA 4.0) |
| `method/protocols/` | Eight protocols of humanities-ai-methodology (Denis Pokropski, CC BY-SA 4.0) |
| `4-without-ai/` | The protocols in Word and Excel without AI: guide `README.md`, `registers.xlsx` |
| `4-without-ai/kaiwa-template.docx` | Word template with the KAIWA SUITE styles (colours, font, header, footer with ⟨commit⟩), built by `tools/office.py` |
| `DISCLOSURE.md` | Disclosure of the AI tools used to make the package, draft |
| `design/logo/` | Logo KAIWA “K.”: K mark with a square, KAIWA wordmark and tagline, black and white by default, spectrum and SHIFT modes as options, status indicator in the square (`status/`, `tools/logo_status.py`) |
| `design/design-system/` | Visual system KAIWA SUITE (Claude Design): tokens and manifest, licence of the warp font still open |
| `design/video-prompt.en.md` | Prompt block for 10 second videos in Gemini: colours, description of the mark, motion |
| `release/`, `tools/release.py` | File set of the release ZIPs (`release/sets.json`) and the script that builds them, see `release/README.md` |
| `tools/` | Python scripts, optional, only in the full package. A release without scripts leaves them out, then skip every hint to `tools/` |
| `tools/dictation_ledger.py` | Hash ledger for a Markdown journal |
| `tools/context.py` | Map file check, needs openpyxl |
| `tools/search.py` | Search in OpenAlex, Crossref and DOAJ (open catalogues of scholarly publications), standard library only |
| `tools/office.py` | Builds the Excel registers (needs openpyxl) and the Word template (needs python-docx) in `4-without-ai/` |
| `tools/pdf.py` | Builds a PDF of the package documents (list in the script) in the KAIWA SUITE design into `dist/pdf/` (not in the repository), needs the package markdown and the Edge or Chrome browser |
| `tools/test_package.py` | Package tests |

The instructions of the assistants load some Polish files by name, so these files are in every language package: `1-start/context.pl.md`, `3-templates/research-problem-card.pl.md`, `3-templates/after-triage.pl.md`, `3-templates/cultural-check.pl.md`, `3-templates/tool-disclosure.pl.md` and `4-without-ai/README.pl.md`.

## When something does not work

Every agent has fallbacks in its instructions: first the Copilot agents, then any AI assistant with the package files, then Word and Excel without AI (`4-without-ai/README.md`).

## Licences

The package's own content is dual-licensed: CC BY-NC-SA 4.0, and a commercial licence on request (mentalpingoperator@gmail.com), terms in [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md). `method/prompts/` and `method/protocols/` stay CC BY-SA 4.0, the font in `design/fonts/` is under the SIL Open Font License 1.1. Scope by folder and full text: `LICENSE`.

Sprint and transfer into Polish follow after the author's decisions.

Before release: the author checks the Polish text, the agents are tested in Copilot, a check before publication.
