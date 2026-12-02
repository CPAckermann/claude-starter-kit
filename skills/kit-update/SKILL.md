---
name: kit-update
description: "Check for and apply Claude starter kit updates: compare the kit's CHANGELOG with the release in My setup.md, rebuild changed skills the user has, merge instruction changes with the user's own edits, and hand everything over. Used monthly by a scheduled task (unattended) or when the user asks to update my kit, check for kit updates, or apply the prepared kit update."
---

# Update the starter kit

**The point:** new kit releases reach the user without losing anything they
changed themselves. Skills they have are refreshed; their instructions get the
kit's changes merged with their own edits; nothing is replaced without a yes;
and an unattended run only prepares, it never applies.

Words used below: **kit folder** (the clone in your cloud workspace), **AI
project** (`<projects_path>/AI` on the user's computer), **computer tools**
(the tools that reach the user's connected folders; files in the cloud
workspace are not on the computer until committed there).

## Modes

- **Attended**: the user asked in this conversation ("update my kit", "apply
  the kit update"). Ask questions, resolve conflicts with them, apply.
- **Unattended**: started by the scheduled task. Ask nothing. Prepare
  everything into `<AI project>/In progress/<today> Kit update/`, change
  nothing else except the record in `Decisions.md`, leave conflicts for the
  user, and notify once.

Ground rules: never overwrite or delete a user file without a yes (in
unattended mode, never); never print, log, commit or copy the token (see
"The token"); do moves, renames and deletes yourself with the tools you
have, and only if one fails with an error, list it for the user as a numbered
move to do by hand.

**The token** (private repository only):

- Read it into a shell variable without echoing it, from the `kit_token`
  line of the staged `My setup.md` or from the user's message, for example
  `T=$(sed -n 's/^kit_token:[[:space:]]*\([^[:space:]#]*\).*/\1/p' "<staged My setup.md>")`.
- Authenticate with a header, never in a URL, and use the plain `kit_repo` URL:
  `git -c http.extraHeader="Authorization: Basic $(printf 'x-access-token:%s' "$T" | base64 -w0)" clone <plain https URL>`.
  Use the same `-c` option for `fetch` and `pull`. Never write it to
  `.git/config`.
- After cloning, always run `git -C <kit folder> remote set-url origin <plain https URL>`.
- Right after reading it, remove the `kit_token` line from the staged copy
  of `My setup.md` (`sed -i '/^[[:space:]]*kit_token[[:space:]]*:/d' "<staged My setup.md>"`),
  and from any other copy, before using it for anything else (rendering,
  diffing, archiving).
- In the transcript, refer to it only as "the token".

## Step 1: Read the setup

1. Find `<AI project>/Global Instructions/My setup.md` with the computer tools and stage it into
   the cloud workspace. If it is missing, stop: attended, offer `kit-setup`;
   unattended, notify "Kit update check: My setup.md not found in <path>".
2. Note `kit_version`, `skills`, `kit_repo`, `update_check`, and whether
   `kit_token` is set; if it is, read it into a variable and strip it from the
   staged copy (see "The token"). Unattended and `update_check: off`: stop
   silently.
   An older setup with `german_correspondence: yes` still renders as
   `correspondence_language: German`. Attended, offer to replace that line
   with `correspondence_language: German`; unattended, leave it.
   An older setup may have a `writes_code` line: it is ignored now
   (code is always included). Attended, offer to remove it. If `code_path`
   is empty, rendering fails: attended, ask for the code folder (recommended:
   `Code` in their home folder, outside any synced folder) and add it;
   unattended, note it in the summary and skip the instructions step.
   `vault_drive_folder_id` is optional: without it the vault is a connected
   folder, as before. Attended, with `vault: yes` and no such line, ask once
   whether the vault is in Google Drive and offer the connector route (the
   ID is the last part of the folder's address in the browser); unattended,
   leave it.
3. Unattended: if `<AI project>/In progress/` already holds a `Kit update`
   folder for the newest release (its `Summary.md` names the release), the
   update is prepared and waiting. Do not prepare it again and do not notify
   again; stop.

## Step 2: Clone and compare

1. Clone `kit_repo` into the cloud workspace with full history (no
   `--depth`). With a token: the header method in "The token", never the
   token in a URL; afterwards `git remote set-url origin <plain kit_repo URL>`.
2. Read `CHANGELOG.md`. Releases are its `## YYYY-MM-DD` entries. The
   **newer releases** are those dated after `kit_version`. Collect from them:
   the changed skills, any new skills, and whether any says
   "Instructions changed: yes".
3. Decide:
   - **No newer release**: attended, say the kit is current. Unattended: stop
     with no notification and no file changes.
   - **Newer releases, nothing for this user** (no changed skill is in
     `skills`, no new skill is relevant, instructions unchanged): set
     `kit_version` to the newest release date in `My setup.md`, add one line
     to `Decisions.md` ("<today> Kit update to <release>: nothing changed for
     this setup"), and stop. Unattended: no notification. Attended: one
     sentence.
   - Otherwise continue.

## Step 3: Skills

1. **Changed skills to rebuild**: those listed as changed in a newer release
   AND present in `skills`. Never install a skill the user does not have.
2. **New skills**: list them with one line each from the CHANGELOG.
   Attended: ask which they want (skills tied to a setup answer follow it:
   `archive-this` needs `vault: yes`). Unattended: only list them in the
   summary. `tdd`, `code-review` and `git-backup` are for everyone: if an
   older setup lacks them, offer them like a new skill.
3. **Check for the user's own edits** in each skill to rebuild: compare
   `<AI project>/Claude Skills/<name>/SKILL.md` with the kit's version of that
   file at their old release (`git show <base commit>:skills/<name>/SKILL.md`,
   base commit from Step 4.1). If they differ, the user edited it: attended,
   show the edit and ask whether to keep it (merge it into the new version
   with `git merge-file`) or take the kit version; unattended, leave that
   skill's new version beside theirs and list it as a conflict.
4. Build:

   ```
   python3 scripts/build_skills.py --skills-dir skills --out /mnt/user-data/outputs/skills --only <comma list>
   ```

## Step 4: Instructions (three-way compare)

Only if a newer release says "Instructions changed: yes", or the user asks.

1. **Base commit**: the kit as it was at their `kit_version`. Find the last
   commit on or before that date:

   ```
   git -C <kit folder> rev-list -1 --before="<kit_version> 23:59:59" HEAD
   ```

   If there is none (their version predates the history), say so and use a
   two-way compare instead (their current text against the new render,
   every difference put to the user).
2. **Three texts**, all rendered from the same `My setup.md` so only kit
   changes differ:
   - **Current**: the user's released instructions: the newest dated
     `YYYY-MM-DD Global instructions.md` in `<AI project>/Global Instructions`
     that `Decisions.md` records as pasted, or failing that the newest dated
     file there. Attended: ask whether their Settings text still matches it,
     and if they changed it in Settings, have them paste it and use that.
     Unattended: use the file and say which one in the summary.
   - **Base**: the old template rendered by the old renderer, so the result
     matches what they were given:

     ```
     mkdir -p base
     git -C <kit folder> show <base commit>:"instructions/Global instructions template.md" > base/template.md
     git -C <kit folder> show <base commit>:scripts/render_instructions.py > base/render_instructions.py
     python3 base/render_instructions.py --template base/template.md --setup "<staged My setup.md>" --out base/rendered.md --date <date in the Current file's name>
     ```

   - **New**: the current template, rendered with a copy of `My setup.md`
     whose `kit_version` is the newest release date:

     ```
     python3 <kit folder>/scripts/render_instructions.py --template "<kit folder>/instructions/Global instructions template.md" --setup "<setup copy>" --out new.md --date <today>
     ```

3. **Merge**: `git merge-file -p current.md base/rendered.md new.md > merged.md`.
   The exit code is the number of conflicts. Kit changes the user did not
   touch arrive automatically; the user's own edits that the kit did not touch
   survive.
4. **Conflicts** (the user and the kit changed the same passage):
   attended, show each one in plain words (theirs, the kit's, a suggested
   combination) and ask; write the agreed text. Unattended, keep the conflict
   markers in the prepared file and list each conflict in the summary.
5. Write the result as a new dated **draft**: attended, to
   `<AI project>/Global Instructions/<today> Global instructions.md` (ask if
   a file of that name exists); unattended, to the prepared folder. Released
   files are never edited.

## Step 5: Hand over (attended)

1. Copy each rebuilt skill folder to `<AI project>/Claude Skills/<name>/` with
   its `.skill` package beside `SKILL.md`, after the edit check in Step 3.
2. Send the `.skill` packages (only that extension shows an install card) with SendUserFile, **at most three files per call**, each
   call followed by a one-line message naming the skills in that group,
   until all are delivered; then one closing message listing all of them.
   Tell them: on each card choose the option to save or update it as a skill
   (or Customize > Skills > Upload a skill; menu names may differ).
3. If the instructions changed: link the new draft, summarize what changed
   in a few bullets, and give the paste steps (open Settings, find the
   personal preferences or instructions field, replace its whole content
   with the draft, save, then tell Claude "pasted"). On "pasted", the draft
   is released and the previous release moves to `Global Instructions/Archive`
   (ask first; if the move fails with an error, list it for the user).
4. If a prepared folder from an unattended run exists, use its contents
   instead of rebuilding when the release is the same, and move the folder to
   `<AI project>/Archive/` when done (ask first).

## Step 6: Prepare (unattended)

Write into `<AI project>/In progress/<today> Kit update/`:

- `Summary.md`: release(s) covered, one line per change that affects this
  user, skills rebuilt, new skills available, instructions changed yes/no,
  every conflict with where it sits, and the line to start the update:
  *Say "apply the prepared kit update" in a Cowork session with this folder connected.*
- `Skills/<name>.skill` and `Skills/<name>/` for each rebuilt skill.
- `<today> Global instructions.md` (the merged draft, with conflict markers
  if any).

Add under "Waiting for you" in `<AI project>/Decisions.md`: "Kit update to
<release> prepared in `In progress/<today> Kit update/`: <n> skills, instructions
changed yes/no, <n> conflicts." Do not change `kit_version`, `Claude Skills` or
`Global Instructions` in unattended mode.

Then notify once with PushNotification, the message wrapped in
`<routine_summary>` tags, first sentence the banner, for example:

```
<routine_summary>Starter kit update ready: 3 skills and new instructions prepared, 1 conflict for you. Details in AI/In progress/<today> Kit update/Summary.md; say "apply the prepared kit update" to install.</routine_summary>
```

## Step 7: Record (attended, after applying)

1. Set `kit_version` in `My setup.md` to the newest release date applied, and
   update `skills` if skills were added.
2. Add a `Decisions.md` entry: **Decided:** kit updated from <old> to <new>;
   skills updated; instructions changed and how their own edits were kept;
   conflicts and how they were settled. **Why:** one line. **Revisit if:**
   one line. Remove the matching "Waiting for you" item.
3. Update `Last updated` lines in the files you changed.
4. End with the launch line from the AI project's `Start here.md`.

## The scheduled-task prompt

`kit-setup` creates the monthly scheduled task with this prompt, after
replacing `<AI project path>` with the real path. Each run starts a fresh
session, so the prompt stands on its own.

```
Monthly starter kit update check. This run is unattended: ask me nothing and change nothing I have to approve. My AI project is at <AI project path>; read Global Instructions/My setup.md there. Clone the repository named in kit_repo into your cloud workspace. If kit_token is set, read it into a shell variable without echoing it, authenticate only with git -c http.extraHeader="Authorization: Basic $(printf 'x-access-token:%s' "$T" | base64 -w0)" on a plain https URL (never the token in a URL, never in .git/config), run git remote set-url origin <plain URL> after cloning, remove the kit_token line from the staged My setup.md before using it for anything else, never print, log, commit or copy it, and call it only "the token". Then read skills/kit-update/SKILL.md from the clone, and follow its unattended mode: if a newer release affects my setup, prepare everything in <AI project path>/In progress/<today> Kit update/, add one line under "Waiting for you" in Decisions.md, and notify me once. If nothing is new, or nothing changes for my setup, do not notify me.
```
