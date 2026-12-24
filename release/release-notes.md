KAIWA SUITE 26.01, version 0.2.3 (working draft)

[Polski](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/release/release-notes.pl.md) · [Deutsch](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/release/release-notes.de.md)

This is a draft. It has not been reviewed externally and most modules are untested in the assistants named below.

## Download

Every package exists in three languages: `en` English, `pl` Polish, `de` German. For each vendor the [package page](https://mentalping-ops.github.io/KAIWA-SUITE/) offers one package: `copilot`, `gemini-skill`, `chatgpt-plugin`, `claude`, and `any` for work without an AI. The other packages are only here in the release.

Upload the Gemini skill and the ChatGPT plugin as they are. Unpack the other vendor ZIPs into a folder and follow `1-start/setup.en.md` (Copilot) or `2-agents/<vendor>/setup.en.md`. Without an AI start with `4-without-ai/README.md`.

| File | For |
|---|---|
| `KAIWA-SUITE-copilot-<en\|pl\|de>-<version>.zip` | Microsoft 365 Copilot, Agent Builder (copy name, description and instructions from the files) |
| `KAIWA-SUITE-gemini-skill-<en\|pl\|de>-<version>.zip` | Gemini skill for upload (Skills, Create, Upload), `SKILL.md` in the main folder, `.md` and `.txt` files and one icon (`kaiwa-icon-192.png`), no scripts |
| `KAIWA-SUITE-chatgpt-plugin-<en\|pl\|de>-<version>.zip` | ChatGPT plugin with four skills for every chat of the account (Plugins, add, upload plugin archive) |
| `KAIWA-SUITE-claude-<en\|pl\|de>-<version>.zip` | Claude (claude.ai projects, Claude Code skills) |
| `KAIWA-SUITE-any-<en\|pl\|de>-<version>.zip` | Without a vendor: templates, protocols, scripts, Word and Excel |
| `KAIWA-SUITE-copilot-skill-<en\|pl\|de>-<version>.zip` | Copilot: "Plug-Ins" > "Add" > "Upload", one `SKILL.md` in the root |
| `KAIWA-SUITE-copilot-plugin-<en\|pl\|de>-<version>.zip` | Copilot plugin package (Cowork, Admin Center). Not verified. It needs a licence or an administrator. In a university Copilot Chat account the "Upload" dialog takes only skills and rejects this ZIP. |
| `KAIWA-SUITE-gemini-<en\|pl\|de>-<version>.zip` | Google Gemini, the files for all ways with the guide |
| `KAIWA-SUITE-chatgpt-<en\|pl\|de>-<version>.zip` | ChatGPT (Go account, Projects) |
| `KAIWA-SUITE-chatgpt-project-kit-<en\|pl\|de>-<version>.zip` | ChatGPT project kit for every topic project: project instructions, registers, Word template, manual |
| `SHA256SUMS.txt`, `release-manifest.json` | Checksums and file list |

The same files without the version in the name are the stable links.

## Test state

**ChatGPT (plugin).** Tried (November 2026, ChatGPT Go account): installing the plugin and finding it in the plus menu with its icon, and the analysis in an earlier version. In those runs the analysis did not keep to every rule: the menu picture was missing, a step was skipped, the context was not taken word for word, a framework was applied without its full text. The instructions were corrected afterwards and not run again. Not tried: stream of consciousness, context map, sources, the project kit, the four projects. Watch: check every file and hash that ChatGPT produces.

**Gemini (skill ZIP).** Tried (November 2026): upload, activation and the analysis with a skill of the same structure, and the start of a stream session with an earlier version. Not tried: the end of a stream session, context map, sources, the Gem route. Watch: Gemini reported that it cannot run code in the chat with the skill (a statement of the model). Then there are no hashes and no Excel file. Do not rely on a claim that something was saved.

**Copilot (bundle, Agent Builder).** Tried (October and November 2026, university account): building an agent, and a first test of the stream agent without a record. Not tried: context map, analysis and sources in this form. Watch: only the check on your own computer is reliable for a context map, and Excel files carry the account owner's name.

**Claude (bundle).** Not tried in Claude.

## Note

- Do not drag a ZIP file into the Copilot chat window, it is not accepted as an attachment ("Format wird nicht unterstützt" in a German interface). Unpack it first.
- Excel files that Copilot creates carry the account owner's name in the file properties. Check them before you share them.
- A hash in the register shows that a text did not change after it was recorded, not that it was copied correctly.

## Licence

Own content CC BY-NC-SA 4.0, copies in `method/` CC BY-SA 4.0, font under OFL. Commercial use needs a separate licence, see `LICENSE-COMMERCIAL.md`. AI involvement is listed in `DISCLOSURE.md`. Your feedback is welcome: which assistant you used, what worked and what did not. Write to **mentalpingoperator@gmail.com** with the subject “KAIWA feedback”.
