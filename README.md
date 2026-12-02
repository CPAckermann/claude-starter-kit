# Claude starter kit

A ready-made way of working with Claude: standing instructions that make it accurate, careful with your files and honest about what it did not check; a set of skills for running projects across many short sessions; and a starter project to keep it all in. Your own Claude asks you a few questions and fits everything to your computer and folders. Later releases reach you through a monthly update check.

The one idea behind it: Claude forgets, files don't. Every result lands in a file in a project folder, so any fresh session can pick up where the last one stopped.

## Start

1. Install the Claude desktop app, sign in, and switch on code execution and file creation in Settings (menu names may differ in your app version).
2. In the desktop app, switch to Cowork and connect (Add folder) the folder that holds, or will hold, your AI projects.
3. Paste:

   > Set me up with the Claude starter kit: clone https://github.com/CPAckermann/claude-starter-kit into your cloud workspace, read `skills/kit-setup/SKILL.md` and follow it.

Claude asks its questions, creates your `AI` project, writes your instructions and hands you the skills to add. Two things only you can do: paste the instructions into Settings, and add each skill from its card. The full walkthrough, for Windows and Mac: download this repository (Code > Download ZIP) and open `Setup guide.html`.

## What the setup questions change

| Question | What your answer changes |
|---|---|
| Windows or Mac | How Claude writes clickable links to your files; path style. |
| Where your projects folder is, and which sync service holds it | Every folder path in your instructions: where projects and skills live, which folders Claude may tidy freely (your projects folder and folders named `_AI`) and which it must leave alone. |
| Code folder and GitHub backup | Always: the rule that Git repositories live in your code folder (recommended: `Code` in your home folder), outside any sync service. Optionally: the backup routine to your own private GitHub repositories, run by the `git-backup` skill: Claude commits, repairs each repository's link to GitHub and pushes from its cloud session through your GitHub connection in Claude; without that connection it commits and gives you one command to push. The code skills (`tdd`, `code-review`, `git-backup`) are installed for everyone. |
| Knowledge vault | Whether `archive-this` is installed, and where its notes go: a connected folder, or a Google Drive folder (given by its folder ID) that Claude saves to through the Google Drive connector, which works even when no folder is connected. |
| Reply language; formal letters in another language | One line: reply in your language or in English; for formal letters in a language you name, that language's formal address and its number and date conventions. The instructions themselves stay in English. |
| Currencies you use | The currency codes listed beside the ISO 4217 rule; none by default. |
| Monthly update check | Whether a scheduled task checks this repository once a month. |

Your answers live in one file, `Global Instructions/My setup.md`, in your own `AI` project. Nothing personal is ever stored in this repository.

Claude moves, renames and deletes files itself with the tools it has (asking first where your instructions say so). Only if that fails with an error does it give you a numbered list of moves to do by hand.

## What is in here

| Path | Holds |
|---|---|
| `Setup guide.html` | The guide for people: setup, daily use, how to work with Claude, skills, settings, troubleshooting. |
| `instructions/` | The global instructions template. |
| `skills/` | One folder per skill: `new-project`, `handoff`, `integrate`, `council`, `archive-this`, `grilling`, `tdd`, `code-review`, `git-backup`, `wait-what`, and `kit-setup` and `kit-update`. |
| `starter-project/` | The files of a new `AI` project. |
| `scripts/` | Rendering the instructions and packaging the skills; used by `kit-setup` and `kit-update`. |
| `CHANGELOG.md` | What changed in each release. |

## Updates

`kit-update` runs monthly as a scheduled task if you said yes, or whenever you say "update my kit". It compares this repository with the release you have, keeps your own edits to your instructions, hands you the changed skills as cards (at most three per message, then the next ones), and writes a new dated instructions draft if they changed.

## Credits

`grilling`, `tdd`, `code-review` and `wait-what` are adapted from Matt Pocock's skills (https://github.com/mattpocock/skills, MIT licence); see `NOTICE.md`.
