# Release of KAIWA SUITE

`sets.json` is the single source for the file set of every release ZIP (and for the file list of the package page). `tools/release.py` builds the ZIPs from it. In `sets.json`, `{lang}` stands for `en`, `pl` and `de`.

## Build locally

```
python -I tools/release.py pruefen --ausgabe dist/release
```

`pruefen` builds twice from the commit `HEAD`, compares both builds byte for byte and checks each ZIP against its sources. `bauen` only builds. `--stand <commit>` builds from another commit, `--arbeitsbaum` reads the files from the disk (used by the tests). The output goes to `dist/release/` (not in Git).

## What it builds

Every package is built in English, Polish and German. The names are `KAIWA-SUITE-<package>-<en|pl|de>-<version>.zip`, and the same files without the version (`KAIWA-SUITE-<package>-<en|pl|de>.zip`) are the stable links. `SHA256SUMS.txt` and `release-manifest.json` list them.

| Package | Form and sources |
|---|---|
| `copilot`, `gemini`, `chatgpt`, `claude`, `any` | One root folder `KAIWA-SUITE-<package>/` each, with `ZIP-CONTENTS.md` in the language of the ZIP |
| `copilot-skill` | Flat, one `SKILL.md` in the root, sources in `2-agents/copilot/skill/`, references taken from `method/` at build time |
| `copilot-plugin` | Flat, `manifest.json`, two icons, four skills, sources in `2-agents/copilot/plugin/` and `2-agents/copilot/skill/` |
| `chatgpt-plugin` | Flat, `plugin.json`, `.codex-plugin/plugin.json`, four skills with their references, sources in `2-agents/chatgpt/plugin/`, references taken from `2-agents/chatgpt/` and `method/` at build time. `tools/chatgpt_plugin.py` builds the same files as the English ZIP |
| `chatgpt-project-kit` | Flat, project instructions, `PROJECT.md`, registers, Word template, guide and licences, sources in `2-agents/chatgpt/project-kit/` and `4-without-ai/`. `tools/chatgpt_plugin.py --kit` builds the same files as the English ZIP |
| `gemini-skill` | Flat, `SKILL.md` in the root, the four module instructions, `method/` prompts and protocols, licences, `kaiwa-icon-192.png`, source `2-agents/gemini/skill/SKILL.md` |

Only the `gemini-skill` ZIP has its own form: stored without compression, with folder entries, creator system 0, in the order of `sets.json`. The target form is `gemini-skill-struktur.json`.

For each vendor the package page offers one package: `copilot`, `gemini-skill`, `chatgpt-plugin`, `claude`, and `any` for work without an AI. The other packages are only in the release.

## Language rule

A file without a language suffix is English. If `X.<lang>.ext` exists, its content lies as `X.ext` in the ZIP of that language. So a package has the same file names in every language, for example `README.md`, `4-without-ai/registers.xlsx` or `1-start/first-contact.html`.

In the vendor ZIPs the file also lies under its own name `X.<lang>.ext`, so that links to this name still work. Files that exist only with a suffix, such as `setup.<lang>.md`, lie under their own name in the ZIP of their language. The instructions of the assistants load some Polish files by name (`3-templates/*.pl.md`, `1-start/context.pl.md`, `4-without-ai/README.pl.md`), so these files are in every language package that includes them.

## Publish

The field `datum` in `product.json` is the day on which the state of a version was fixed, the day of the version commit, not the day of the release. Every document head that names version and date carries the same version and the same date, a test compares them (`test_heads_carry_the_date_of_the_product_file`). A version step changes both.

Pushing a tag `v<version>` (the version from `product.json`) starts `.github/workflows/release.yml`. It runs the tests, builds the ZIPs and creates the release with `release/release-notes.md`, which links `release-notes.pl.md` and `release-notes.de.md`. Nothing is published before the tag is pushed.

After the release is created, copy `release-manifest.json` from the release files to `release/manifest.json` in the repository, commit and push. The package page reads this file to show the download buttons, without it the page shows the fallback.
