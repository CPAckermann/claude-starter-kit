---
name: kit-setup
description: "Set the user up with the Claude starter kit, or migrate an older hand-made kit to it: run the setup questionnaire, create or update their AI project, render their global instructions, build and hand over the skill packages, and offer the monthly update check. Use when the user pastes the starter-kit prompt, or asks to set up, redo or migrate their starter kit."
---

# Set up the starter kit

**The point:** at the end the user has an `AI` project on their own disk with a
filled-in `My setup.md`, a dated global-instructions draft written for their
computer and folders, the skill packages they chose, clear steps for the two
things only they can do (paste the instructions, add the skills), and,
if they want it, a monthly update check. Nothing of theirs is overwritten or
deleted without a yes.

Words used below:

- **Kit folder**: the clone of the kit repository in your cloud workspace.
- **Projects folder**: the folder on the user's computer that holds their AI
  projects (`projects_path`). **AI project**: `<projects folder>/AI`.
- **Computer tools**: the tools that reach the user's connected folders (a
  shell on their computer if you have one, and the file tools that list, stage
  and commit files). Files you create in the cloud workspace are not on the
  computer until you commit them there.

Ground rules for the whole run:

- Ask before overwriting or deleting anything. Copying is fine; replacing and
  removing need a yes for that specific file or folder.
- Moves, renames and deletes on the computer: do them yourself with the
  tools you have (a shell on the computer if there is one, otherwise the file
  tools). Only if that fails with an error, give the user a numbered list of
  the moves to do by hand in Finder or Explorer.
- Keep the user informed in short lines: what you found, what you will do,
  what you did.

## Step 1: Make sure the kit is in the cloud workspace

1. If the conversation already shows a clone (a folder with `skills/kit-setup/SKILL.md`,
   `scripts/` and `starter-project/`), use it and run `git -C <kit folder> pull` once (for a private repository, with the
   token header described under "The token").
2. If not, clone the repository the user named (default
   `https://github.com/CPAckermann/claude-starter-kit`) with full history
   (no `--depth`; the update skill needs the history later).
3. If the clone fails because the repository is private, ask the user for a
   read-only access token. Handle it as described under "The token" below.
   Ask whether to store it as `kit_token` in `My setup.md` so the monthly
   update can use it; say plainly that it would sit in a plain-text file in
   their projects folder (and in their sync service, if any), so it must be a
   read-only token for this one repository.
4. Read `README.md` and the newest entry in `CHANGELOG.md`. The newest
   `## YYYY-MM-DD` heading is the release date you will record as `kit_version`.

**The token** (private repository only):

- Read it into a shell variable without echoing it, from the user's message
  or from the `kit_token` line of `My setup.md`, for example
  `T=$(sed -n 's/^kit_token:[[:space:]]*\([^[:space:]#]*\).*/\1/p' "<staged My setup.md>")`.
- Authenticate with a header, never in a URL, and use a plain URL:
  `git -c http.extraHeader="Authorization: Basic $(printf 'x-access-token:%s' "$T" | base64 -w0)" clone <plain https URL>`.
  Use the same `-c` option for `fetch` and `pull`. Never write it to
  `.git/config`.
- After cloning, always run `git -C <kit folder> remote set-url origin <plain https URL>`.
- Never print, log, commit or copy the token. Before using a staged or copied
  `My setup.md` for anything else (rendering, diffing, archiving), remove its
  `kit_token` line from that copy:
  `sed -i '/^[[:space:]]*kit_token[[:space:]]*:/d' "<copy>"`.
- In the transcript, refer to it only as "the token".

## Step 2: Find out what already exists

Look in the connected folders with the computer tools. If none is connected,
ask the user to connect (Add folder) the folder that holds, or will hold,
their AI projects, or its parent.

Check for:

- **This kit already installed**: a folder `AI` containing `Start here.md` and
  `My setup.md`. Then this is a redo: read `My setup.md`, offer to keep every
  answer, and ask only what they want to change.
- **An older hand-made kit**: an `AI` (or similarly named) project with
  `Start here.md`, a global instructions file or a skills folder under any
  name. Then this is a **migration**.
- **Nothing**: a new user.

In migration mode, read their existing global instructions and project files
and pre-fill every answer you can from them: projects path and sync service,
link format (tells you the computer), code folder and GitHub account, vault
location (a folder path or a Google Drive folder ID), reply language, correspondence language, currencies. Then show the user a short list:

- **Kept as is**: their `Start here.md`, `Tickets.md`, `Decisions.md`, guides,
  prompts, any skill folder that is not part of the kit, and everything else
  in their AI project. The kit never overwrites these.
- **Will be added**: what the kit has that they lack (for example
  `My setup.md`, the ticket workflow guide, kit skills they do not have).
- **Superseded**: kit files of theirs that the new kit replaces (an older
  global instructions file, older copies of kit skills). These are copied to
  `AI/Archive/<today> previous kit/`; the originals stay where they are until
  the user says they may go.

## Step 3: The questionnaire

Ask in rounds, a few questions per round, numbered. Every question carries
your recommended answer and one line on what the answer changes. Do not ask
what you can read from the environment or from an older kit; state it instead
and let the user correct it ("Detected: Windows, Google Drive. Correct?").

Detecting:

- **Computer**: connected folder paths starting with a drive letter
  (`C:\...`) mean Windows; paths under `/Users/` mean Mac.
- **Sync service**: path segments such as `Google Drive` or `My Drive`
  (Google Drive), `Mobile Documents` or `iCloud` (iCloud Drive), `OneDrive`,
  `Dropbox`; otherwise ask, recommending `none` for a plain local folder.

**Round 1: where things live**

1. Computer: Windows or Mac. Recommended: what you detected. *This changes
   the clickable-link format in the instructions and the path style.*
2. Projects folder: the absolute path of the folder for all AI projects.
   Recommended: the connected folder, or a new subfolder of it (for example
   `AI Projects`). *This changes every path in the instructions: where projects,
   skills and the network allowlist live, and what counts as inside or outside
   your projects.*
3. Sync service: Google Drive, iCloud Drive, OneDrive, Dropbox or none.
   Recommended: what you detected. *This changes a note in the instructions
   and the advice on keeping files downloaded on this computer.*
4. Name (optional): how Claude should address them. *Used nowhere else.*

**Round 2: how you work**

5. Code folder: where Git repositories go. Always asked, even if they never
   code themselves: Claude often writes small programs for them. Recommended:
   a folder named `Code` in their home folder (Windows
   `C:\Users\<user>\Code`, Mac `/Users/<user>/Code`), outside any synced
   folder. *This adds the rule that code lives in this Git folder, outside any
   sync service, because sync clients corrupt repositories.*
6. Back up code to GitHub? Recommended: yes. If yes: their GitHub user name,
   if they have one. *Yes adds the backup routine.* Say plainly how it works:
   at the end of a session that changed a repository, Claude backs it up
   with the `git-backup` skill: it commits, repairs the repository's link to
   GitHub if needed, and pushes from its cloud session through the user's
   GitHub connection in Claude. Where that connection is missing, Claude
   commits and gives them one command to push themselves. If they have no GitHub account yet, or Git is not
   installed, do not set it up now: record `github_backup: yes` and leave
   `github_account` empty, and say Claude will explain the steps the first
   time a backup matters (see "GitHub setup, when it first matters" below).
7. Knowledge vault: keep durable notes of conversations, decisions and
   sources? Recommended: yes. *Yes installs `archive-this`; notes go to
   `<projects folder>/Knowledge vault/Notes` unless they name another folder.*
   If yes, ask whether the vault folder is in Google Drive. If it is, offer
   the Google Drive connector route: Claude saves notes through the
   connector, which works even when no folder is connected. For it, they
   need the Google Drive connector turned on in Claude and the folder's ID:
   open the folder in Google Drive in the browser; the ID is the last part
   of the address, after `folders/`. Record it as `vault_drive_folder_id`,
   and the folder's path as `vault_path`. Recommended: the connector route
   when the vault is in Google Drive.
8. Reply language: in the language they write in (`mine`), or always English
   (`english`)? Recommended: `mine`. *This changes one line in section 1; the
   instructions themselves stay English.*
9. Do you write formal letters in a language other than English? Which one?
   Recommended: none, unless they do. *Sets `correspondence_language` and
   adds one sentence to the language line: that language's formal address
   and its number and date conventions.*
10. Which currencies do you use? No default; leave empty if they have no
    preference. *This lists them beside the ISO 4217 rule in section 1.*

**Round 3: updates**

11. Monthly update check: a scheduled task that looks for a new kit release
    once a month and prepares it, without changing anything until they say
    so. Recommended: yes (`monthly`). *Yes creates the scheduled task at the end.*

Show the full set of answers as a short table and get a yes before writing.

**GitHub setup, when it first matters.** Not during setup: the first time a
repository needs its backup and the user has no GitHub account, or Git is not
installed on their computer, explain these steps one at a time and wait for
each to be done:

1. Install Git (Windows: Git for Windows from `git-scm.com`; Mac: run
   `git --version` in Terminal and accept the offer to install the developer
   tools, or install it from `git-scm.com`).
2. Create a GitHub account at `github.com`.
3. In GitHub, under Settings > Emails, turn on "Keep my email addresses
   private" and "Block command line pushes that expose my email".
4. Set Git's email to the GitHub no-reply address shown on that page:
   `git config --global user.email "<the no-reply address>"`, and
   `git config --global user.name "<a name to show on commits>"`.
5. Create an empty private repository on GitHub for the project, with the
   default SHA-1 hash, and give Claude its link; Claude adds it as the remote.
6. Connect GitHub in Claude (Settings > Connectors, or as the app offers it;
   names may differ by app version), so Claude's cloud session can push to
   repositories they allow.
7. For pushes they run themselves (the fallback), the first one asks them to
   sign in. On Windows, Git Credential Manager (bundled with Git for Windows)
   stores the login; on a Mac, the keychain does. Later pushes need no sign-in.

Then record their GitHub user name as `github_account` in `My setup.md`.

## Step 4: Write `My setup.md`

Start from `starter-project/Global Instructions/My setup.md` in the kit folder (it lists every
key with a comment). Fill in the answers: `kit_version` is the newest
CHANGELOG date; `kit_repo` is the repository URL without any token; `skills`
is the list chosen in Step 7; `kit_token` only if they said yes in Step 1.
Write it to `<AI project>/Global Instructions/My setup.md`. If one exists, show the differences
and ask before replacing it.

## Step 5: Create or complete the AI project

- **New user**: copy everything in `starter-project/` into `<AI project>/`,
  keeping the folder structure. Skip any file that already exists (report
  which). Then fill the placeholders: in `Start here.md`, replace
  `<projects>/AI` with the real AI project path; replace `<today>` in every
  copied file with today's date.
- **Migrating user**: never overwrite their files. Add only files they do
  not have. Copy superseded kit files (Step 2) into
  `AI/Archive/<today> previous kit/`, keeping their relative paths. Then list
  the originals that could now go and ask; remove them only on a yes for each
  item (if a removal fails with an error, give the user the list to delete
  themselves).
  If their `Start here.md` lacks a launch line or folder map, offer to add
  them; do not rewrite it.

## Step 6: Render the instructions

1. Stage `My setup.md` into the cloud workspace if it is not there, and
   remove the `kit_token` line from the staged copy (see "The token").
2. Run, from the kit folder:

   ```
   python3 scripts/render_instructions.py --template "instructions/Global instructions template.md" --setup "<staged My setup.md>" --out "/mnt/user-data/outputs/<today> Global instructions.md" --date <today>
   ```

   A failure names the missing key or the unresolved placeholder; fix the
   setup file (with the user) and run again.
3. Commit the result to `<AI project>/Global Instructions/<today> Global instructions.md`.
   It is a **draft** until the user has pasted it into Settings; drafts may be
   edited in place, released files are frozen.
4. **If they had instructions before** (migration or redo): compare their
   current text with the new render (`diff -u`, or a side-by-side summary by
   section). Show them, in plain words, (a) what the new version adds or
   changes, and (b) every passage of their own that the new render lacks.
   For each of their own additions, ask whether to carry it over; on a yes,
   add it to the draft in the matching section. Mention that if they edited
   their instructions directly in Settings, the Settings text is the one to
   compare: ask them to paste it into the chat if it may differ from the file.

## Step 7: Build and hand over the skills

Skills to install:

- Always: `new-project`, `handoff`, `integrate`, `council`, `grilling`,
  `tdd`, `code-review`, `git-backup`, `wait-what`, `kit-update`.
- `archive-this` if `vault: yes`.

1. Build the packages:

   ```
   python3 scripts/build_skills.py --skills-dir skills --out /mnt/user-data/outputs/skills --only <comma list>
   ```

2. For each skill, copy the whole folder `skills/<name>/` to
   `<AI project>/Claude Skills/<name>/` and put `<name>.skill` beside its
   `SKILL.md`. If a folder of that name exists and differs, show the
   difference and ask before replacing (migration: copy their version into the
   archive folder first).
3. Hand the `.skill` packages over with SendUserFile, **at most three files per call**. Only the `.skill` extension shows an install card; a `.zip` shows a plain download button.
   After each call send a one-line message naming the skills in that group
   ("Group 2 of 3: integrate, council, grilling."). Continue until every
   package is delivered, then send one closing message listing all of them.
4. Tell the user how to add them: on each file card, choose the option to
   save or update it as a skill; or in Customize > Skills, choose Upload a
   skill and pick the `.skill` package from `Claude Skills`. Menu names may differ between
   app versions. A skill that already exists is replaced by the upload.

## Step 8: Paste the instructions

Give the user these steps, with a clickable link to the draft:

1. Open the draft `<today> Global instructions.md` in `Global Instructions`
   and copy its whole text.
2. In the Claude app open Settings and find the field for personal
   preferences or instructions for Claude (the name and place may differ by
   app version; it is the free-text field that applies to every conversation).
3. Select everything already in that field, replace it with the copied text,
   and save.
4. Tell Claude "pasted". From then on the file is a released version: it is
   not edited again; the next change becomes a new dated file, and the older
   release moves to `Global Instructions/Archive`.

When they confirm, move any older release in `Global Instructions` to
`Global Instructions/Archive` (ask first; if the move fails with an error,
list it for the user).

## Step 9: Offer the monthly update check

If `update_check: monthly`, say what it does (once a month, in a fresh
session, it checks for a new kit release, prepares changed skills and
instructions in `AI/In progress/`, changes nothing else, and notifies them
only if something waits) and ask for a yes. The user's yes in this
conversation is the approval; do not ask again.

On yes, create a scheduled task with:

- name: `Starter kit update check`
- schedule: monthly, early in the month, at a time outside the start of the
  working day, in the user's time zone (for example the 3rd at 11:17, written
  with `CRON_TZ=<their time zone>`); ask their time zone if unknown.
- prompt: the scheduled-task prompt in `skills/kit-update/SKILL.md`, with
  `<AI project path>` replaced by the real path.
- it needs the user's computer (it reads and writes their AI project), and
  push notifications on.

Tell them in one sentence whether its runs go ahead automatically or will ask
for approval, as the result reports it. If they said no, set
`update_check: off` and tell them they can say "update my kit" any time.

## Step 10: Record and close

1. In `<AI project>/Decisions.md` add an entry under today's date:
   **Decided:** starter kit release `<kit_version>` set up (or migrated),
   with the answers that matter (computer, projects folder and sync service,
   code folder, GitHub backup yes/no, vault yes/no and route, reply language, update check) and the skills
   installed. **Why:** one line. **Revisit if:** the kit releases changes or
   their setup changes (new computer, new folder).
   If the user has not yet pasted the instructions or uploaded the skills,
   add those two items under "Waiting for you".
2. In `<AI project>/Tickets.md`, move T01 (Run kit setup) to Done with
   today's date and one line on what was done; leave T02 in Next sessions.
3. Update `Last updated` lines in every file you changed.
4. End with the launch line, filled in:

   *Read `Start here.md` in `<projects folder>/AI` and take the next ticket.*
