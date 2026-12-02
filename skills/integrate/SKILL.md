---
name: integrate
description: "Merge the results of one or more other sessions or subagents (parallel tickets, a spin-out brief, a continuation plus a deep dive) into a project's permanent files: review each against what it was asked, resolve conflicts between them, get the user's decision, then update knowledge, decisions and tickets. Use when the user says integrate, merge these, consolidate, or the other sessions are done."
---

# Integrate other sessions' work

Outputs from other sessions are not project truth until integrated. The job:
check each one, reconcile them with each other and with what is already
decided, put the consequential choices to the user, then make the permanent
files tell the truth.

## 1. Lock and gather

1. Re-read `Tickets.md`. If another session holds an integration line under
   `In progress`, stop and tell the user; if it is older than two hours with no
   file changes in the last hour, ask whether to take over, never assume.
   Otherwise add one: "integrating <what>, session <id>, <time>", and re-read
   to confirm no earlier one appeared.
2. Collect the outputs: those the user named, else every file in
   `In progress` ending with `Status: ready to integrate` and unchanged for an
   hour. For each, find what it was asked to do (its brief, its ticket
   row, or the handoff it continued).
3. Read the decision entries and knowledge files the outputs touch.

## 2. Review each output against its ask

Write the findings down; do not skip to a verdict.

- **Did it answer the question asked?** Check the completion criteria one by
  one. A more interesting adjacent answer has not done the job.
- **Is the evidence as strong as the summary?** Confidence inflates between the
  evidence and the verdict. Spot-check the sources and the arithmetic of
  anything load-bearing.
- **Was the yardstick kept?** If a threshold was set, was it applied or
  replaced by a friendlier one?
- **Did it stay in scope?** Strip anything it decided that it was told not to,
  and open a ticket for it.
- **Does it contradict a recorded decision?** Not fatal, but it is resolved by
  a new decision that supersedes the old one, never silently.

## 3. Reconcile across outputs

When there is more than one, make a short table: point, what each output says,
resolution. Look for contradictions, double counting, the same fact with
different sources or dates, and one output's assumption that another
disproved. Where they conflict and the evidence does not settle it, that is a
question for the user.

For a consequential conclusion, run `/council` on the merged result before
presenting it.

## 4. Decide with the user

Lead with the recommendation for each output: accept, accept with changes,
reject, defer. Then reasons, tradeoffs, what would change it. Consequential
choices are the user's: put them to the user; do not integrate and report
afterwards. If the user is not there, write the recommendation into
`Decisions.md` under `Waiting for you`, release the lock, and stop.

## 5. Write it in (after the user decides)

1. **Knowledge files**: update in place with the accepted content, keeping
   sources and verification marks. One subject, one file; no side files.
2. **Decisions**: a new entry per decision, linking the detail. A change to a
   recorded decision follows "Changing a decision" in `new-project`: a changed
   detail is rewritten in the Decided line as `(was X until <date>; why)`; a
   reversal gets a new entry with `Replaces <date> <title>: we did X; dropped
   because Y`, every Why, Rejected and Revisit-if item of the old entry listed
   as carried or retired, and the old entry's heading prefixed
   `SUPERSEDED by <date> <title>:` with its text unchanged. Never supersede an
   entry with an `Applies to` line; add a new entry for the new period. Never
   delete or move out an entry. Holding the lock, you may do this to entries
   other sessions wrote.
3. **Tickets**: resolved tickets to `Done` with a link; new tickets the outputs
   opened; promote anything from `Not yet specified` that is now precise; move
   anything ruled out to `Ruled out` with the reason; remove the "spun out"
   claim lines of integrated briefs; in `Next sessions` add or remove only the
   lines this integration concerns.
4. **The outputs**: add a status line at the top (accepted, rejected, deferred,
   with a link to the decision) and move them to `Archive`. Never delete a
   rejected output; the rejected reasoning is part of the record.
5. Remove the lock line.

## 6. Report

What was decided, what changed in which files, what this unblocks, and the
launch line for the next session. Name tickets by subject, never by bare
identifier.
