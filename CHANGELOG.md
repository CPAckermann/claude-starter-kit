# Changelog

## 2026-12-04

- Instructions changed: yes. Section 7, end of every turn: after a changed decision or fact, search the project's files for the old wording and correct every hit.
- Skills: new-project.
- new-project: the same search after any change; a decisions log (`Decisions log YYYY.md`) for older entries once `Decisions.md` passes about 150 lines, each rule still in force first stated in its knowledge file; sessions open the log only to answer why.

## 2026-12-03

- Instructions changed: yes. Line 1 no longer says "Draft" (the pasted text outlived that word). Section 6: load git-backup before saying anything about whether you can push, search for `add_repo`, never hand over a push command unless the skill's checks found no way. Section 7: the session ID comes from the cloud shell in every session, not only in Cowork.
- Skills: git-backup.
- git-backup: opens with the rule never to give up on pushing before the checks ran; the tool search is spelled out.
- git-backup: Step 0 now says where the GitHub access comes from (`list_repos` and `add_repo`, attached to the session by Claude itself, not one of the user's connectors or a plugin), how to check for it, and what to tell the user when it is missing (which sessions get it is not documented). Private repositories need `add_repo` even to compare with GitHub. New section on testing the route with an empty commit. First real push through the route passed.

## 2026-12-02

First release.

- Instructions changed: yes (first version).
- Skills: new-project, handoff, integrate, council, archive-this, grilling, tdd, code-review, git-backup, wait-what, kit-setup, kit-update.
- new-project and integrate: rules for changing a decision (rewrite a changed detail in place with a "was" note, supersede a reversal with a new entry, never delete).
- code-review: commits uncommitted work before reviewing, fixes go in a commit on top.
- Code skills always installed: tdd and code-review are part of every setup.
- The code folder is always asked (recommended: `Code` in your home folder, outside any synced folder).
- git-backup (new, installed for everyone): backs up repositories in the code folder to the user's own GitHub. It commits, checks and repairs each repository's link to GitHub (object format, fetch line, upstream, remote-tracking ref, so GitHub Desktop stops showing "Publish branch"), and pushes from the cloud session through a Git bundle. Without GitHub access in the session, Claude commits and gives the user one push command. The instructions' backup rule now points to this skill.
- archive-this: a second save route through the Google Drive connector into a Drive folder given by its ID (`vault_drive_folder_id` in My setup.md), which works even when no folder is connected. kit-setup asks whether the vault is in Google Drive.
- The setup guide is in English.
- Skill packages use the `.skill` extension, which shows an install card in the chat.
