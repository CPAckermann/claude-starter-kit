---
name: handoff
description: "Hand work to a fresh session without losing anything: either continue the whole thread in a new context window, or spin out one sub-piece (a brief) to a parallel session or subagent. Use when the user says handoff, continue in a fresh session, the context is getting long, write a brief, spin this out, or kick off a separate session for X. Also suggest it in one line when the conversation has grown long enough to slow down, or when a sub-question could run in parallel."
---

# Hand off to a fresh session

Two modes, one discipline:

- **Continue**: the whole thread moves to a new session, which picks up exactly
  where this one stopped. This session ends.
- **Spin out**: one bounded piece goes to another session or a subagent, which
  reports back. This session (or a later one) carries on and integrates.

If the user did not say which, it is **continue** when they want to keep going
on the same thing, **spin out** when they name a sub-question.

**The discipline:** the fresh session reads files, not this chat. Everything
that matters is written to its permanent home first; the handoff document holds
only what has no permanent home, and points to the rest.

## 1. Flush to permanent homes (both modes)

Go through the conversation and put each item where it belongs. In a project
set up by `new-project`, that is:

| What | Where |
|---|---|
| A finding, a researched fact, an answer | The subject's knowledge file, updated in place, with source and verification status |
| A decision the user made | `Decisions.md`: what, why, what lost and why, date, link to detail |
| An option tried or rejected, with its reason | The decision entry it belongs to, or the knowledge file's "considered and rejected" part |
| An open question for the user | `Decisions.md`, `Waiting for you` |
| New or changed work | `Tickets.md` |

Outside a project: write a single file named for the subject in the folder the
work belongs to, and ask once where that is if unclear.

**Nuance is the point.** Keep the user's own words where the wording carries
the meaning (a condition, a priority, a dislike). Keep the reason behind each
decision and each rejection, the confidence level, and what would change it.
A synthesis that keeps the conclusion but loses why it beat the alternative is
the most common way handoffs fail.

## 2. Write the handoff document

`In progress/YYYY-MM-DD Handoff <subject>.md` (continue) or
`In progress/YYYY-MM-DD Brief <subject>.md` (spin out). Outside a project, next
to the subject file. Never in a temporary folder: it must survive and be visible
to the user.

### Continue: sections

- **Where we are**, in three to six lines: the goal, what is done, what was in
  flight when this session stopped.
- **Read first**, in order, with one line on why each, and what not to read.
- **What the user said that shapes the next step** and is not yet in a
  permanent file: preferences for this piece, doubts, things they want checked.
- **Tried in this session and abandoned**, if not already recorded with a
  decision, with the reason.
- **Next step**, concrete enough to start without asking.
- **Traps**: what looked right and was not, environment quirks, commands that
  fail a certain way.
- **Skills** the next session should invoke.

### Spin out: sections (a brief)

- **The question or deliverable**, one sentence. If it needs "and", it is
  probably two briefs.
- **Already decided**: the settled constraints, in full sentences. This stops
  the other session relitigating them; it is the most valuable section.
- **The user's stated intent**, as intent to test, not a conclusion to restate.
  If the question turns on the user's preference or risk appetite, their
  position must be written here; otherwise the brief cannot go to a session
  without them.
- **What to answer**, in an order where each block constrains the next.
- **Out of scope**, naming who owns each adjacent question. Vague here means
  drift.
- **Evidence standard**: what counts as verified; legal, tax and medical points
  marked as not reviewed by a qualified adviser.
- **Deliver to**: the exact output path, and the shape: verdict first with
  confidence; what would flip it; verified, estimated and unknown kept apart;
  open questions for the user; out-of-scope observations at the end; a
  self-check against the completion criteria.
- **Completion criteria**, numbered and checkable. End with: write only to the
  output path, do not edit `Tickets.md`, `Decisions.md` or knowledge files;
  when done, end the output with `Status: ready to integrate (session <id>,
  <date>)`.
- **Traps** you can already see.

Describe contracts and questions, not file line numbers or current structure:
a brief may sit for weeks. Say what must be true, not how to get there.

Then claim the ticket in `Tickets.md` on the spun-out session's behalf
(`In progress`: ticket, "spun out", brief path, this session's id, date); the
spun-out session never edits `Tickets.md`, and `integrate` removes the line.
Then recommend the mechanism: a **subagent** when the piece is bounded and the answer short; a **separate session** when the user must add
context or decide mid-way.

## 3. Cold-read test

Before handing over, check the document can stand alone. For a long or
consequential thread, give a fresh-context subagent only the handoff document
and the files it lists, and ask: what would you do next, and what can you not
answer from these files? Fix every gap it names. For a short thread, do the same
check yourself, reading as someone who never saw this chat.

## 4. Launch line

Give the user one line to paste into a fresh session, and add it to
`Tickets.md` under `Next sessions` (add your line only; never rewrite the
section):

*Read `In progress/2026-03-14 Handoff <subject>.md` in `<project path>` and continue.*

For a spin-out: *Read `<brief path>` and work it.*

## What not to do

- Do not paste content that already lives in a permanent file; point to it.
- Do not put secrets, passwords or account numbers in the document.
- Do not let the handoff document become a second copy of the project's state.
  When the next session has absorbed it, it moves to `Archive`.

(Adapted from Matt Pocock's `handoff` and the agent-brief guide in his `triage`
skill, extended for durable project files.)
