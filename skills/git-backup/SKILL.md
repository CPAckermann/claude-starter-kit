---
name: git-backup
description: "Back up the user's local Git repositories to their own GitHub: commit, check and repair each repository's link to GitHub, and push from the cloud session through a Git bundle, because the shell on the user's computer has no GitHub sign-in. Use at the end of every session that changed a repository in the code folder, when the user says push or back up my code, or when GitHub Desktop shows Publish branch for an existing repository."
---

# Git backup

The user's code folder is outside any sync service, so GitHub is its only
backup. The shell on the user's computer has no GitHub sign-in (`git push`
stops at "could not read Username"), but the cloud session can get push
access per repository. So the commits travel from the computer to the cloud
as a Git bundle and are pushed from there.

Values come from the user's global instructions, section 6: the code folder
(the line "Code in Git repositories in `<code folder>`") and the GitHub
account (the backup line). Never hard-code an account or a repository; if
either is missing, ask once.

Below, `<repo>` is the repository's folder name, `<account>` the GitHub
account, `<branch>` the current branch (`git branch --show-current`; if it
prints nothing, HEAD is detached: stop and tell the user).

## Step 0: Preconditions

**Never tell the user you cannot push, and never hand them a push command,
until the checks below have run and failed.** Earlier sessions kept stopping
at "could not read Username" in the computer's shell and gave up. That error
is expected: the computer's shell is never the one that pushes. The cloud
session pushes, and its GitHub tools are often hidden until you search for
them.

- Tools needed: a shell on the user's computer (`device_bash`), staging of
  files from the computer to the cloud, the cloud `Bash` tool, and GitHub
  repository access for the cloud session.
- **Where the GitHub access comes from.** Two tools, `list_repos` and
  `add_repo`, served by the session's own `claude-code-remote` server (full
  names like `mcp__claude-code-remote__add_repo`). Claude attaches this
  server to cloud sessions and scheduled tasks itself (a scheduled task's
  settings list it as the connection `Claude_Code_Remote`); it is not one of
  the user's connectors and not a plugin, so searching the connector
  registry or the plugin list for "GitHub" finds nothing useful, and the
  cloud shell's `GH_TOKEN` is not meant for this. The access itself comes
  from the user's GitHub link to Claude (Settings, Connectors, GitHub on
  claude.ai). After `add_repo`, plain `git` in the cloud shell reaches that
  repository through the session's Git proxy; no token goes into any URL.
- **Check, in this order:**
  1. Are `list_repos` and `add_repo` listed? If not, run the deferred-tool
     search (`ToolSearch`, query `select:mcp__claude-code-remote__add_repo,mcp__claude-code-remote__list_repos`,
     then query `add_repo`). Only an empty result from both counts as missing. Not every session gets them, and which ones
     do is not documented (seen 2026-12: two sessions of the same kind, one
     without, a later one with both). If they are missing: commit (Step 1),
     go to "Fallback", and tell the user in one line that this session has
     no GitHub push tools and a new session may have them.
  2. Call `list_repos`. If it lists nothing, or the repository is missing,
     or `can_push` is false: the user connects GitHub (or grants that
     repository to the Claude GitHub app) under Settings, Connectors on
     claude.ai. Meanwhile commit and go to "Fallback".
- Private repositories are reachable only after `add_repo` for that
  repository, even for a read such as `git ls-remote`; public ones are
  readable without it. Checking that a repository matches GitHub needs only
  `add_repo` (read is enough) and `git ls-remote`, no clone.
- Git on the computer removes its own lock files. Before the first Git
  command in the session, request delete permission for the code folder once.

## Step 1: Commit

Commit on the computer as usual, with a message that says what changed and
why. Use the repository's configured identity. Check
`git config user.email` first: if it is not a `users.noreply.github.com`
address, ask before committing. Keep personal and confidential data out of
Git.

## Step 2: Check and repair, every run, for each repository you touch

a. **Object format.** `git rev-parse --show-object-format` on the computer
   must match the GitHub repository's (check in the cloud clone, Step 5).
   GitHub's SHA-256 repositories (a beta option) cannot receive SHA-1
   history; the symptom is "the receiving end does not support this
   repository's hash algorithm". The fix is to recreate the empty GitHub
   repository with SHA-1, the default. Tell the user; never convert the
   local repository.
b. **Fetch line.** `git config --get-all remote.origin.fetch` must include
   `+refs/heads/*:refs/remotes/origin/*`. If missing:
   `git config --add remote.origin.fetch "+refs/heads/*:refs/remotes/origin/*"`.
   Without it Git never stores `origin/<branch>`, and GitHub Desktop offers
   "Publish branch" forever.
c. **Upstream.** `branch.<branch>.remote` must be `origin` and
   `branch.<branch>.merge` must be `refs/heads/<branch>`. Set them with
   `git config` if missing.
d. **Remote-tracking ref.** Only after a verified push (Step 7):
   `git update-ref refs/remotes/origin/<branch> <commit>` and
   `git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/<branch>`,
   so GitHub Desktop shows "Fetch origin" instead of "Publish branch".
e. **Report** what was repaired, per repository.

## Step 3: Bundle

On the computer, in the repository:
`git bundle create .git/claude-push.bundle <branch>`.
The bundle lives inside `.git`, is never tracked, and is overwritten each
time, so it never needs deleting.

## Step 4: Stage

Stage `<code folder>/<repo>/.git/claude-push.bundle` to the cloud. Use the
path the staging result gives.

## Step 5: Push access and clone

Call the GitHub repository tool for `<account>/<repo>` with push access
(`list_repos` shows which repositories the user's GitHub connection allows).
Clone shallowly as the tool's result instructs, for example
`git clone --depth 1 https://github.com/<account>/<repo> <cloud folder>`.
Compare `git -C <cloud folder> rev-parse --show-object-format` with the
computer's (Step 2a). An empty repository clones with a warning; that is fine.

## Step 6: Push from the cloud clone

```bash
git bundle verify <bundle>
git fetch <bundle> <branch>:refs/remotes/pc/<branch>
git -c push.negotiate=true push origin refs/remotes/pc/<branch>:refs/heads/<branch>
```

- Plain push, never `--force`. If GitHub rejects it because it has commits
  the computer lacks, stop and tell the user; do not merge or rebase unasked.
- If the GitHub repository is empty, the same push creates the branch as is.

## Step 7: Verify

`git ls-remote origin refs/heads/<branch>` in the cloud clone must show the
computer's commit ID (`git rev-parse <branch>` on the computer). If it does
not, the push failed: go to "Fallback".

## Step 8: Repair the tracking ref

Run Step 2d on the computer with the verified commit ID.

## Step 9: Report

Per repository: the pushed commit ID (short form) and any repairs; or the
exact failure and the unpushed commits.

## New repository

Ask the user to create an empty private GitHub repository with the default
SHA-1 hash and give you its link. Then on the computer
`git remote add origin https://github.com/<account>/<repo>`, set the fetch
line and the upstream (Step 2b and 2c), and push as above. The upstream is
recorded from that first push.

## Public repositories

Pushing to a public repository publishes. Ask before every push to one,
even where routine backups run without asking, and follow that repository's
own `CLAUDE.md`. Never make a repository public.

## Testing the route

To test without a real change, make an empty commit
(`git commit --allow-empty -m "git-backup push test"`) and push it as above.
It changes no file and needs no clean-up.

## Fallback

When the GitHub repository tools are missing or the push fails, do not work
around it (no tokens in URLs, no other accounts, no force). End the reply
with the exact command for the user to run on their computer,
`git -C "<repo path>" push`, and the list of unpushed commits
(`git log --oneline origin/<branch>..<branch>`, or `git log --oneline -n 10`
when there is no tracking ref yet).
