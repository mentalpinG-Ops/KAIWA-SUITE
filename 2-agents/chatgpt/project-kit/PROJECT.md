# Project kit for ChatGPT: KAIWA in every topic project

Part of the KAIWA package, product 26.01, version 0.2.3 (draft), 7 December 2026. Draft, untested in ChatGPT.

The KAIWA Suite plugin works in every chat of the account, also in projects. The project kit adds what the plugin does not carry: the lasting state of a topic. Each topic project gets the same files and the same instructions, but has its own state, its own maps and its own chats.

## Before first use

1. Install the plugin `KAIWA-SUITE-chatgpt-plugin-en-<version>.zip` once for the account (Plugins, add, upload the plugin archive).
2. Unpack `KAIWA-SUITE-chatgpt-project-kit-en-<version>.zip`. The files appear next to each other, without subfolders.

## For every new topic project

1. In ChatGPT: new project, with the name of your topic.
2. In the project settings (Project settings, Instructions) paste the whole content of the file `INSTRUCTIONS.txt`.
3. Upload three files in one upload: `registers.xlsx`, `kaiwa-template.docx`, `README.pl.md`.
4. New chat in the project. Choose KAIWA Suite in the chat field (plus sign or @) and write the start word.

## First message in a chat

```text
start. Module: <analysis, context map, sources or stream of consciousness>. Active map file: <file name or “new map”>.
```

## Keeping the state

ChatGPT does not change project files. After a chat with a map, a dictation or a register, download the new file and replace the one in the project by hand: delete the old file, upload the new one. The state of a topic is its project files. Two projects do not share a state.

## Second topic

Create a second project and repeat the four steps with the same files. Nothing from the first project passes into the second one, except the plugin, which is in the account.

## What the project kit does not contain

The scripts of the folder `tools/`: the search `search.py` needs the network, which Python in ChatGPT does not have, and `dictation_ledger.py` keeps a dictation archive on your computer. You use them locally with the full package. The map check and the SHA-256 hash of a dictation are in the skills of the plugin.

## List of project files

The same list is in `files.txt` (paths in the full package). In the ZIP the files lie next to each other:

1. `registers.xlsx`
2. `kaiwa-template.docx`
3. `README.pl.md`

The ZIP also holds `README.md`, the guide to the way without AI for you to read. You do not need to upload it.
