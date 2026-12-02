Last updated <today>: from the Claude starter kit.

# Ticket workflow guide

How multi-session projects run. One page; the skills hold the detail.

## The default: one session, one ticket, start to finish

Paste into a fresh session:

*Read `Start here.md` in `<project path>` and take the next ticket.*

That session claims the ticket, does it, and, if you decide in the session, writes the result straight into the project's knowledge files, records the decision, and ends with the next launch line. No separate integration session, no second start file.

## When to start a fresh session

- The current one has done its ticket, or has grown long enough that answers get slower or vaguer.
- To keep the same thread going: say **`/handoff`**. You get a launch line to paste.

## When to run things in parallel

- Several pieces that do not depend on each other (compare three offers, research two separate questions). Say **`/handoff spin out <what>`** for each; each gets a brief and a launch line. Claude hands bounded pieces with short answers to subagents itself.
- Then, in any session: **`/integrate`**. It merges the outputs, shows you where they conflict, and asks you before writing anything in.

## Integrate, or not

- **You are there and decide**: the session integrates right away. Nothing to do.
- **You are not there**: the result waits in `In progress`, the question waits in `Decisions.md` under "Waiting for you". Next time, say *"go through what is waiting for me"*.
- **Do not integrate yet**: say *"write it up, don't integrate"*.

## When stakes are high

Consequential conclusions get an automatic independent critique before Claude presents them. To have something triple-checked on demand: **`/council`**. To have your own open choices settled before work starts: **`/grilling`**.

## Where things are in a project

Root: `Start here.md` (what this is, how to start, folder map), `Tickets.md` (what is in flight, next, open), `Decisions.md` (what is settled, and what waits for you). Two folders exist in every project because the skills write to them: `In progress` (mid-flight work; it exists only while something is in it, so if you see it, something is waiting) and `Archive` (the record). Everything else sits in folders named from that project's own content, so a newcomer can predict what is in them (in the AI project: `Global Instructions`, `Claude Skills`, `Guides and prompts`). There is no standard set beyond those two. A project outside your projects folder (for example a folder of household paperwork elsewhere on your computer) keeps all of this inside a `_AI` folder, so nothing AI-made sits between your originals; only finished deliverables go beside it.

## Setting up or cleaning up

**`/new-project`** for something new. For an existing messy folder: *"reorganize this project with new-project"*; you approve a move map before anything moves.

## Keeping the kit current

Say *"update my kit"* any time, or let the monthly update check prepare new releases in `In progress`; nothing is installed until you say so.
