Last updated <today>: created from the Claude starter kit.

# Start here: AI tooling

This project holds your global instructions, your Claude skills and your ways of working with AI, kept current and improved over time. There is no end state; "done" for a session is one ticket finished and written down.

## Starting a session

Launch line: *Read `Start here.md` in `<projects>/AI` and take the next ticket.*

Session loop: read this file, `Tickets.md` (In progress, Next sessions) and "Waiting for you" in `Decisions.md`; claim one ticket; do it; if you decide in the session, write the result into its file and record the decision; remove the claim, update Next sessions, end with the launch line. Say `/handoff` to continue in a fresh session or spin a piece out; `/integrate` to merge parallel outputs. Detail: `Guides and prompts/Ticket workflow guide.md`.

## Where things live

- `Global Instructions/My setup.md`: your answers to the setup questions. The kit's setup and update skills read it; change it when your computer or folders change, then ask Claude to re-render your instructions.
- All your projects live in the projects folder that holds this `AI` folder, one folder each.

## Folder map

| Folder | Holds |
|---|---|
| `Global Instructions` | `My setup.md` (your setup answers), your global instructions as dated releases (`YYYY-MM-DD Global instructions.md`, pasted into Settings), and `Archive` with superseded releases. |
| `Claude Skills` | One folder per skill, each with a readable `SKILL.md` and a `.skill` package to install as a skill. |
| `Guides and prompts` | How-to guides and reusable prompts, starting with `Ticket workflow guide.md`. |
| `In progress` | Briefs, handoffs, prepared kit updates and running notes not yet finished. Exists only while something is in it. |
| `Archive` | Superseded and finished material, kept as the record. |

## Conventions

- Global instructions are released versions: a draft is edited in place until pasted into Settings; after that it is frozen, the next release is a new dated file and the old one moves to `Global Instructions/Archive`.
- Every skill you use reaches `Claude Skills`; that folder is the master copy.
- Kit updates arrive through the `kit-update` skill (monthly, or when you say "update my kit"). They are merged with your own edits and put to you, never copied over blindly.
- Dates are written `YYYY-MM-DD`; file names say what is in them.
