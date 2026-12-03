---
name: new-project
description: "Set up a new project, or reorganize a messy one, so that its folder is obvious to a newcomer and every later session can start in one line, do one piece of work, and end. Creates Start here, Tickets and Decisions files and a small set of plainly named folders. Use when starting something new, when asked to set this up properly or get this organised, or when a project folder has grown without structure."
---

# Set up a project

**The point:** a stranger opening the folder knows within a minute what the
project is, where the current truth lives, and what happens next; and every
later session can do one thing, write it down, and end. Anything a future
session needs is on disk, never only in a chat.

Build the smallest structure that achieves this. A five-file decision does not
need what a year-long software project needs. Add folders as the project grows,
not in advance; but file every new thing in its right place from the first day,
because sorting a pile afterwards costs far more than never letting one form.

## 1. Ask first

One round of questions (question tool if available). Skip what is already
known:

- **What is this, and what does done look like?** The first usable output.
- **What kind of project?** A decision, research, a knowledge base, a recurring
  workflow, software, a negotiation or correspondence matter.
- **What comes in?** Documents received, downloads, data the user supplies.
- **What goes out?** filed forms, letters, reports, code, nothing.
- **Will anyone else see this, and is anything confidential, licensed or
  someone else's?** Keep that out of anything that syncs, publishes or is
  version-controlled; it is far harder to retract than to keep out.
- **How expert is the user here, and where are they not?** Expertise is
  usually uneven (expert in the subject, novice in the surrounding law or
  tooling). Write down both halves: the depth that respects one misleads in
  the other.
- **What can be spent to resolve a question, and what must come free?** A
  budget for outside help, paid data or a specialist review decides whether a whole
  class of question is answerable. Where the answer is "as little as
  possible", every session's fallback is "say what it would cost, and stop"
  rather than guess.
- **Working language** for file names and content.

## 2. The root holds navigation only

The root contains **three coordination files and the folders**, nothing else.
No research results, drafts or downloads in the root, ever.

| File | What it holds | What it never holds |
|---|---|---|
| `Start here.md` | What the project is (two sentences) and what done looks like; how to start a session (the launch line); the session loop; the folder map, one line per folder; standards of evidence; conventions the user set. This is the project's index and its instruction file. | Findings, decisions, history |
| `Tickets.md` | The work: `In progress` (claims), `Next sessions` (launch lines), `Open`, `Not yet specified`, `Done` (one line each, linked), `Ruled out`. | Results of the work |
| `Decisions.md` | `Waiting for you` (open items needing the user) at the top, then one short entry per decision, newest first: what, why, what lost and why, date, link to where the detail lives. Each entry states what is true now (see "Changing a decision"). Older entries move to `Decisions log YYYY.md` (see "Keeping it readable"). | Session narratives, long reasoning |

`CLAUDE.md` only inside a Git repository or code folder where tools load it
automatically; there it covers code conventions and points to `Start here.md`.

**Why the decisions file stays short:** a decision entry is 3 to 8 lines. The
reasoning and evidence live in the subject's knowledge file, once. A decisions
file that accumulates session write-ups becomes the place where what matters is
lost in a long list. If an entry needs more than 8 lines, the detail belongs in
a knowledge file and the entry links to it.

**Changing a decision.** The entry a session reads states what is true now;
the history is never deleted. AI sessions often read only part of an entry,
so a correction appended at its end gets missed. After any change, search
`Start here.md`, `Tickets.md`, `Decisions.md` and the knowledge files for the
old wording and correct every hit: stale statements elsewhere are how
projects get messy.

- *A detail changed, the decision stands:* rewrite the Decided line so it is
  true now and keep the old value inline: `(was X until <date>; why)`. If you
  are about to add an "Amended" line, rewrite the line instead. Typos and
  broken links: fix in place, no note.
- *The decision itself changed:* write a new entry with `Replaces <date>
  <title>: we did X; dropped because Y.` List each Why, Rejected and
  Revisit-if item of the old entry as carried or retired, with a reason.
  Leave the old entry's text unchanged and prefix its heading
  `SUPERSEDED by <date> <title>:`. A decision split in two: both new entries
  name the old one. A decision dropped with nothing in its place: prefix its
  heading `RETIRED <date>:` and add one line with the reason.
- *A decision that a filed, sent or signed record relied on* gets
  `Applies to: <period or record>` and is never superseded; a rule for a
  later period is a new entry.
- *An entry another session wrote:* rewrite, supersede or retire it only with
  the user present or while holding the `integrate` lock; otherwise add a new
  entry and put the conflict under `Waiting for you`.
- Superseded and retired entries stay in `Decisions.md` until they move to
  the log (below).

**Keeping it readable.** A session's context is limited, so `Decisions.md`
holds only `Waiting for you` and the entries a session may need to act on.
When it passes about 150 lines, move entries to `Decisions log YYYY.md` (the
year of each entry), unchanged and in the same order, never deleting
anything: first superseded and retired ones, then entries older than about
three months. Before an entry still in force moves, its rule must be stated
as it is now in the knowledge file of its subject, with a link to the entry
in the log. Sessions never read the log at start; they open it only to answer
why something was decided. Say so in `Start here.md`. Entries with
`Applies to` move like any other; the link keeps them findable.

## 3. Folders: a few fixed, the rest named from this project

**Two folders are fixed**, because other skills (`handoff`, `council`,
`integrate`) write to them by name. Their names never vary; `Archive` is
created at setup, `In progress` only when something goes into it:

| Folder | Holds |
|---|---|
| `In progress` | Briefs, handoffs, council reviews, running notes and session outputs not yet integrated. Exists only while something is in it: created when needed, removed by the turn that leaves it empty (nothing but `desktop.ini` or `.DS_Store`), so its presence alone tells the user something is waiting. |
| `Archive` | Superseded versions and integrated session outputs, kept as the record. Never a source. |

**Where the project lives decides one more fixed folder, `_AI`.** Folders under
the user's projects folder (named in their global instructions) are AI project
folders: each is a
sandbox as a whole, and the layout above applies at its root. Anywhere else the
project sits on protected ground (for example a matter inside the user's
personal records, where originals may be irreplaceable). There, create a
folder `_AI` in the folder of the work it serves and put **everything an AI
agent makes** inside it: the three coordination files, `In progress`,
`Archive`, extracts of source documents, code, intermediate data, review
protocols, living working notes. Only finished deliverables the user reads or
shares go beside `_AI`; nothing else an agent makes lands in the user's
folders. Originals are copied in, never moved: moving a file into `_AI` would
strip its protection. Inside `_AI`, name folders from the project as usual and
keep a short README (or the `Start here.md`) with its folder map. Fixed is only
the name `_AI`; the inner folders are each project's own.

Example only: a review of a year of club membership records might keep
`Extracts`, `Report builder` and `Review notes` inside `_AI`, with the
finished report beside it.

**Every other folder is named from this project**, not from a template. Use the
nouns the user and the files already use, in the user's language, and ask what
a reader of *this* project will come looking for. When reorganizing, group the
actual files first and name the groups second; never start from a list of
names and sort files into it. Create a folder only when it will hold at least
three files or the category is certain from the start. Write each one into the
folder map in `Start here.md` with a one-line purpose.

Examples of names and the kind of project they suit. They illustrate the
reasoning and are **not defaults**; do not create any of them because it
appears here:

| Name | Suits a project where |
|---|---|
| `Knowledge` | The main product is current answers to research questions, one living file per subject. |
| `Inputs` | Many received documents and downloads come in and must stay untouched. Received documents are protected: never edited or renamed without asking. |
| `Outputs` | Things are filed or sent, and "what did we actually file?" is a frequent question. |
| `Code`, `Data` | There is code, and data the code reads. |
| `Correspondence` | A matter is run by letters. |
| `Global Instructions`, `Claude Skills` | The content is exactly those two things (a project that holds the user's own AI setup). |

Counterexample: a folder that collects downloaded templates is better named
`Templates` than `Inputs`, and a folder holding one guide and one prompt is
better named `Guides and prompts` than `Knowledge`. If a name fits every
project, it probably describes none of them.

In a move map or setup, give each folder one line on why that name beats the
generic alternative a newcomer might expect.

**The test for every folder name:** given any new file, could someone who has
never seen the project predict which folder it goes in, and would two people
pick the same one? If not, the name is wrong.

**Banned as folder names**, because they do not separate one bucket from its
siblings: `analysis`, `recon`, `work`, `notes`, `misc`, `temp`, `stuff`,
`docs`, `files`, `data` (unless it is the only data), `research` next to a
folder of current answers (research results are answers).

**No folder inside a folder** until the parent holds more than about fifteen
files. Then split by the question the reader asks (by source, by year, by
subject), not by when the file was made.

**When a folder's purpose drifts**, rename or split it and update the folder
map; a folder whose contents no longer match its line in `Start here.md` is a
bug.

## 4. Files: one subject, one file

- A knowledge file is named for its subject (`Laptop options.md`), carries
  `Last updated YYYY-MM-DD` plus what changed as its first line, and is the
  only place that subject's current answer lives. A session that learns
  something updates it in place; it does not add a side file.
- A file grows too long when a reader has to scroll to find the part they
  need. Split by subtopic and keep a short overview file that links the parts.
- Ticket identifiers (`T07`) may appear in `Tickets.md` and as a suffix, never
  alone: `In progress/2026-03-14 Brief supplier comparison T07.md`, never
  `T07.md`. Mentions always carry the subject.
- Files in `In progress` and `Archive` are dated first, because those folders
  read as a sequence of events.
- Spaces, not underscores, except inside Git repositories and code.

## 5. Tickets: track only what you can see

- **Ticket** when the question can be stated precisely now, even if blocked.
- **Not yet specified** when you can tell an area is coming but cannot phrase it
  yet. Do not pre-slice it. Promote it when an answer makes it sharp.
- **Ruled out**: consciously excluded, with one line on why, so it is not
  rediscovered. Mark each firm or provisional: a ruling-out that rests on an
  unverified claim reopens if that claim falls.

Mark each ticket **needs you** (turns on the user's preference, risk appetite or
domain judgment; an agent never answers it on the user's behalf) or **agent
can do** (verification, research, drafting from settled constraints). Each row:
identifier, subject, needs you / agent can do, status, link to its output.

A rough breakdown at setup is enough: three to eight tickets and a Not yet
specified list. **Order them so the cheapest thing that could kill the project
comes first**; a register ordered by topic spends months on details of
something that was never going to clear its first gate. The project is expected to grow and change shape; tickets are
added, split, merged and ruled out as answers arrive.

(Fog of war and claim-before-work come from Matt Pocock's `wayfinder` skill.)

## 6. The session loop (written into `Start here.md`)

The default is **one session works one ticket end to end**:

1. Read `Start here.md`, `Tickets.md` (In progress, Next sessions) and the
   `Waiting for you` part of `Decisions.md`. Read only the knowledge files the
   ticket touches; never the decisions log, unless the question is why. Before acting on a decision entry, read it in full,
   heading included: a SUPERSEDED or RETIRED heading, or an `Applies to`
   line, changes what it means.
2. **Claim**: add a line under `In progress`: ticket, session id, start time.
   Re-read the file; if an earlier claim for the same ticket appeared, back
   off. Never take a ticket someone else has claimed. A claim older than two
   hours with no file changes in the last hour: ask the user; if the user is
   not there, skip that ticket and list it under `Waiting for you`.
   A session working a brief does not touch `Tickets.md` at all: the brief's
   "spun out" line is its claim, and it writes only to its output path.
3. Do the work. Bulk reading goes to subagents that write their findings to a
   file.
4. If the user decides in the session, write the result straight into the
   knowledge file(s), add the decision entry, mark the ticket done. An **agent
   can do** result that overturns no recorded decision goes straight in too.
   A **needs you** result, when the user is not there (the launch line says
   so, or they have not answered this turn), goes to `In progress` ending with
   `Status: ready to integrate (session <id>, <date>)`, and the open decision
   goes under `Waiting for you`.
5. Record effects on other tickets, promote anything the answer made precise.
   If a decision or fact changed, search the project's files for the old
   wording and correct every hit.
6. Remove the claim; in `Next sessions` add or remove only your own launch
   lines, never rewrite the section; end with the launch line.

Use `/handoff` to continue the same thread in a fresh session or to spin out a
sub-piece to a parallel session, and `/integrate` when several outputs need to
be merged. Put those two lines in `Start here.md`; do not copy their
procedures there.

Launch line, written into `Start here.md`:
*Read `Start here.md` in `<project path>` and take the next ticket.*

## 7. Version control only when it earns its place

Git is for code and documents that change repeatedly and whose history matters.
A knowledge project of markdown notes usually does not need it. If using Git:
`.gitignore` before the first commit, tested against real file names; nothing
confidential tracked; never a repository inside a synced cloud folder (sync
clients corrupt repositories; keep the repository elsewhere and say where in
`Start here.md`). If not using Git, say in `Start here.md` how versions are kept.

## 8. Existing material and messy projects

**A pile from earlier tools or attempts** (an earlier chatbot's output, a
consultant's deck, old notes) is usually why the user came, and the main hazard.
Do not fold it into the structure as-is, and do not delete it:

- Move it unchanged into `Archive`, and say in `Start here.md` not to read it on
  start-up, and why. Retired project names go there too.
- Extract what is load-bearing into one register,
  `Claims to verify.md` in the folder that holds the project's current answers: one entry per claim, its materiality, status
  (`unverified` until checked) and the ticket that tests it. Cite the register
  from then on, never the archived file; reading the source instead is how an
  unverified assertion becomes a project fact.
- Separate what the user said from what a tool asserted. The user's own
  objective, constraints and refusals go into `Start here.md` in their words;
  everything a previous tool concluded is a claim.
- Watch for structure that presupposes the answer: build tickets from the
  question, not from the pile's table of contents.
- Delegate a large pile to a subagent, asking for claims and their sources,
  not conclusions.

**Reorganizing a project that grew without structure:**

1. List every file and folder. Read narrowly: names, first lines, sizes.
2. Draft a move map: old path, new path, one-line reason. Content files in the
   root go into folders named from the groups the files actually form (section
   3); session files go to `In progress` or `Archive`.
   Merge files that cover the same subject only by proposing it; the merged
   file must lose nothing.
3. Split an overgrown decisions or notes file: decisions become short entries,
   reasoning moves to the subject's knowledge file, session narratives go to
   `Archive`.
4. **Show the map before moving anything.** Files the user received or wrote
   are protected: moving or renaming them needs approval, file by file. Moving
   the agent's own working files inside the project is fine once the map is
   approved.
5. After moving, fix every reference in `Start here.md`, `Tickets.md`,
   `Decisions.md` and inside knowledge files, and report the moves.

## 9. Name the first real output

Not a plan for a plan: the first thing that will exist and be usable, even if
crude. Write it into `Tickets.md` as an early ticket.

## 10. Name the stop rule

A ticket register generates tickets, and a deliberate setup reads as a
commitment to proceed. Ask what outcome would mean **not doing this**, and write
it into `Start here.md`: what abandonment would look like (which finding,
number or refusal), which ticket checks it ("if this comes back below X, stop
and write the abandonment record"), and that a well-argued negative result is a
successful outcome. Skip only where abandoning is not available; for a project
framed as a decision it is the most useful paragraph in the setup.

## Verify before finishing

- Root contains only the three coordination files and folders (outside
  the projects folder: the same holds for `_AI`, and the user's folder gains nothing
  but `_AI` and finished deliverables).
- Every folder is in the folder map with a one-line purpose, and passes the
  prediction test.
- Every link and path in the three files resolves.
- Read `Start here.md` as a newcomer: could you start the next ticket from it
  alone?

## Hand over

Say what exists, give the launch line, name the first ticket. Then stop:
starting the work in the setup session defeats the purpose.
