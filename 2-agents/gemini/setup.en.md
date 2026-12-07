# KAIWA: setup guide (Google Gemini)

<picture><source media="(prefers-color-scheme: dark)" srcset="../../design/logo/kaiwa-logo-hell.svg"><img src="../../design/logo/kaiwa-logo.svg" alt="KAIWA" width="240"></picture>

**Languages / języki:** [English](setup.en.md) · [Polski](setup.pl.md)

Product 26.01, version 0.2.2 (draft), 22 November 2026. Not released. Publisher: Denis Pokropski, BA in philosophy (University of Wrocław, 2019), master's student, College of Interdisciplinary Individual Studies (Kolegium Międzydziedzinowych Studiów Indywidualnych, KMSI), University of Wrocław, leading programme image communication (komunikacja wizerunkowa), second discipline cultural studies, contact: 285421@student.uwr.edu.pl. This package adapts the KAIWA method for Google Gemini (Skills and Gems are saved standing instructions in Gemini that you call up in a chat, plus plain Gemini chats with file attachments).

## Get the package

For the Gemini skill, open the package page https://mentalping-ops.github.io/KAIWA-SUITE/, press the download button on the card "Gemini" and upload the ZIP as it is (Route 2). The package page offers only this skill ZIP for Gemini. The other routes need the files of the package: download `KAIWA-SUITE-gemini-<version>.zip` from the releases at https://github.com/mentalpinG-Ops/KAIWA-SUITE/releases and unpack it into a folder of your choice. All paths in this guide start in that folder.

## What you need

1. A Google account with access to Google Gemini (personal account 18+, Google AI subscription, or Google Workspace education/work account, account types unverified).
2. About five minutes for setup (or one minute in plain chat mode with an attachment).
3. Python 3.8 or newer, only if you want to verify files on your own computer. This is optional.

## Choosing your setup route (by workflow and account type)

1. **Route 1, plain chat with attachment (zero setup, untested in Gemini):** Attach `2-agents/gemini/setup-dialog.md` to a new Gemini chat and write "start". The assistant guides you through module selection and provides ready-to-paste instructions.
2. **Route 2, Skill or Gem (persistent setup):**
   - **Personal accounts 18+ (Gemini web/app):** Download `KAIWA-SUITE-gemini-skill-<version>.zip` from the package page. In the Gemini web app open **Skills**, choose **Create** and **Upload**, select the ZIP and finish with **Create**. Google accepts a `SKILL.md` file, a folder or a ZIP with `SKILL.md` in the main folder, up to 100 MB (Google help page on Skills, read on 25 November 2026). The skill holds the four modules, 16 frameworks and the protocols, no scripts. Tested state: on a file of the same structure as this ZIP the publisher checked upload, activation and the analysis module (reported on 26 November 2026). The ZIP with the later corrections has not been tested yet. In an earlier test (25 November 2026, Google Pro account) a skill ZIP was accepted (name `kaiwa-suite`), the skill was active and called, and a stream session started. The end of a stream session, the context map and the sources module are not checked.
   - **Google Workspace education/work accounts (where Gems are active):** Open **Explore Gems** (menu name unverified), choose **New Gem**, and paste name, description and instructions from the chosen module folder.
3. **Route 3, connected Google Drive folder (Workspace integration):** When the Google Workspace extension is enabled on your account, keep `method/protocols/` and `method/prompts/` in Google Drive (unverified) and reference them directly in chat.
4. **Route 4, local verification without AI:** Run the scripts in `tools/` (`dictation_ledger.py`, `context.py`, `search.py`) or use `4-without-ai/registers.xlsx`.

## Quick setup for the four modules

If Gemini lets you set an icon, use `design/logo/kaiwa-icon-192.png` (not checked in Gemini).

Whether Gemini runs code: in a test on a Google Pro account on 25 November 2026 Gemini itself said that it has no Python interpreter in the chat with the skill. That is a statement of the model, not checked independently. It may differ by account, model and setting. Your first test shows what your account does.

| Module | Folder | Code interpreter needed | Status |
|---|---|---|---|
| KAIWA: stream of consciousness (`strumień świadomości`) | `2-agents/gemini/stream/` | yes for SHA-256 hashes and `.xlsx`, but Gemini reported no interpreter (model statement, not checked) | skill uploaded and called, a session started, end of session without code fixed in `stream/INSTRUCTIONS.txt` and not retested, otherwise draft |
| KAIWA: context map (`mapa kontekstu`) | `2-agents/gemini/map/` | yes for `kontekst-1` validation and `.xlsx`, but Gemini reported no interpreter (model statement, not checked) | draft, untested in Gemini, case without code added to `map/INSTRUCTIONS.txt` |
| KAIWA: analysis (`analiza`) | `2-agents/gemini/analysis/` | no | checked by the publisher in the skill, on a file of the same structure as the skill ZIP (reported on 26 November 2026), the ZIP with the later corrections not tested, otherwise draft |
| KAIWA: sources (`źródła`) | `2-agents/gemini/sources/` | optional (for `.xlsx` export) | draft, untested in Gemini |

The stream of consciousness instructions (`stream/INSTRUCTIONS.txt`) are in English and stay so, because they are text for the model (a prompt), not for the reader. They were derived from the Copilot instructions and are untested on this platform. They tell the agent to reply in the user's language, but their fixed short replies are in English.

## Format of an accepted skill package

**Observed with one file in one account. Not verified for other accounts.** On 26 November 2026 the publisher handed over a ZIP file as the version of the skill that they had managed to upload. The file was then read on a computer. The record does not say where and how it was uploaded, which account type was used or which program built the file. The upload itself was not watched during this check. Acceptance of the file says nothing about how the skill behaves in a chat.

What the file holds:

| Property | Value |
|---|---|
| Size and SHA-256 | 577,078 bytes, `c43e97a228431043c304724a4de383d57f4d69ce84305822a0bda17338e06d43` |
| Entries | 42: 31 files and 11 folder entries |
| Unpacked | 571,266 bytes, largest file `method/prompts/framework-catalog.md` (54,948 bytes) |
| Layout | no wrapping folder. In the main folder: `SKILL.md`, `DISCLOSURE.md`, `LICENSE-COMMERCIAL.md`, `LICENSE.txt`, `kaiwa-icon-192.png` and the folders `analysis/`, `map/`, `method/`, `sources/`, `stream/` |
| `SKILL.md` | one, in the main folder. Its YAML header has exactly two fields, `name` (`kaiwa-suite`) and `description` (368 characters) |
| File types | 25 `.md`, 5 `.txt`, 1 `.png` (192 × 192 pixels, 10,693 bytes, same bytes as `design/logo/kaiwa-icon-192.png`) |
| Text files | UTF-8 without a byte order mark, LF line ends, final line break |
| Names | only unaccented Latin letters, digits, `.`, `-`, `_` and `/`. Longest path 57 characters, at most three folder levels above a file |
| ZIP entries | stored without compression, creator system 0, version made by 2.0, version needed 1.0, all flag bits 0 (the UTF-8 flag is not set), external attributes 0 for files and `0x10` for folders, no extra fields, no comments, no ZIP64, one time stamp for all entries (25 November 2026, 22:50:12, no time zone) |

**The package build follows this form.** `tools/release.py` builds the skill ZIP with the same paths in the same order and the same ZIP header values, including the icon from `design/logo/kaiwa-icon-192.png`. Since version 0.2.3 the build holds six more framework files under `method/prompts/philosophical/` that the observed file did not hold, 48 entries instead of 42. The target form is recorded in `release/gemini-skill-struktur.json`, without any file contents, and a test compares the build with it. The build differs from the observed file in these six files, in four texts that were changed afterwards (`SKILL.md`, `analysis/INSTRUCTIONS.txt`, `sources/INSTRUCTIONS.txt`, `stream/INSTRUCTIONS.txt`), therefore also in size and checksum, and in the time stamp, which comes from the commit. The ZIP with the corrected texts has not been uploaded to Gemini yet. The other packages of KAIWA are built as before.

**What this does not show.** One accepted file does not tell which of these properties are needed for an upload, and it does not show that a file with other properties is rejected.

Google lists the supported file types, among them image files, and asks for `SKILL.md` in the main folder and at most 100 MB in total: [Create and manage skills for Gemini Apps](https://support.google.com/gemini/answer/17094296?hl=en) (read on 26 November 2026).

## First test

1. Open the configured Skill/Gem (or start a chat with `2-agents/gemini/setup-dialog.md` attached) and write "start".
2. For **stream of consciousness** and **context map** the instructions ask Gemini to run a short Python check and print "OK". If Gemini has no interpreter, as it reported on 25 November 2026 (a statement of the model, not checked independently), it must say that this chat computes no hashes. It must not print "OK" and must not invent a hash.
3. If code execution is disabled in your region or institutional tenant, Gemini must warn you that this chat computes no hashes. It then creates no file and must not say that anything is saved (see step 4). It must never fabricate a hash.
4. Enter two test sentences and write "end". With code, check that the topic list, downloadable `.xlsx` file, "Tool" disclosure line, and version footer appear. Without code there is no file: the stream gives a Markdown table with the verbatim texts and a line that no file and no hash exist, the map saves nothing.

## Usage warnings and platform boundaries

1. **Regional and institutional feature limits:** In some regions (including parts of the EEA/EU) and managed Google Workspace tenants, Skills, Skill sharing, Drive extensions, or code execution may be disabled for privacy or administrative reasons (unverified). Use Route 1 (chat attachment) or `4-without-ai/README.pl.md` as fallback.
2. **Separate memory stores:** Instructions in the Gemini web app and Workspace side-panel personalization do not sync automatically (unverified).
3. **Manual file download:** Files generated by the code interpreter in Gemini must be downloaded directly from the chat response (unverified) and saved to your working folder.
4. **Session length:** End stream-of-consciousness sessions after twenty entries to keep verbatim recording reliable.
5. **Hashes verify file integrity only:** Read the generated `.xlsx` file once after each session to verify exact wording. The hash "sha256" is computed after Unicode normalisation (NFC) and collapsing whitespace and line breaks, so changes in whitespace or line breaks alone go undetected. The second hash "sha256_raw" is computed from the exact bytes of the text. Compared by hand with the text it shows such changes too, the check in the agent compares only "sha256".
6. **No interpreter reported, behaviour of the skill:** In the test of 25 November 2026 (Google Pro account) Gemini said that it has no Python interpreter in the chat with the skill (a statement of the model, not checked independently). At the end of a stream session it then wrote pseudocode and said that export and register are kept in Google Drive. The instructions forbid that. Since then the stream and the map name the case without code (a table with the verbatim texts or no save, one line that no file and no hash exist, never a claim that anything is saved). This is fixed in the text and not retested in Gemini.

## University rules

Before using recorded texts in coursework, check the rules of your university and instructor on the use of AI.

## Feedback

Contact: Denis Pokropski, 285421@student.uwr.edu.pl.

KAIWA SUITE · 26.01 · wersja 0.2.2 · wersja robocza / draft
