---
name: archive-this
description: "Synthesize the current conversation (or specific material within it) into a durable, richly detailed Markdown \"archive note\" and save it into the user's knowledge vault folder (the one named in their global instructions, by default `Knowledge vault/Notes` in their projects folder). Use whenever the user says \"archive this\", \"save this to my vault\", \"save this to my notes\", \"make an archive note of this\", \"archive that video/article/document\", or invokes /archive-this, even without the word \"archive\" when they clearly want a conversation, decision, analysis, meeting, correspondence or idea durably preserved. Do not substitute a chat summary, a plain export or a memory write: only this skill produces the vault's note format and saves it."
---

# Archive This

Synthesizes conversation or supplied material into a durable, self-contained
Markdown note and saves it into the user's knowledge vault: the folder named
in their global instructions (section 6, the `/archive-this` line), by default
`Knowledge vault/Notes` inside their projects folder. If the instructions name
no vault folder, ask once where notes should go.
The vault is a sandbox folder of AI-made notes, but a saved note is permanent:
never overwrite or delete one.

## When this triggers

"Archive this," with no further qualification, means: archive the entire
substantive conversation so far. Narrow the scope only when the user
explicitly says so (a specific document, a linked video, a decision from
earlier in the chat). See Step 1 for handling real ambiguity.

## Step 1: Work out what is being archived

Read `references/protocol.md` now if you have not already this session; it is
the full synthesis standard and matters more than anything in this file.
Distinguish the **archive material** (what gets preserved) from the user's
**archive request** (their instructions about scope, emphasis or exclusions).

If a linked source needs reading first (a URL, an attached file, an email),
retrieve it with the appropriate tool before synthesizing; never infer
contents from a title, preview or your memory of a similar page. If something
cannot be resolved, ask one concise question rather than guessing.

## Step 2: Decide the title, then compute the deterministic save fields

Work out the note's title per `references/protocol.md`. Never invent the
timestamp or the filename yourself; they come from the real clock. Run, with
the user's IANA time zone (from the session's context; ask once if unknown,
and use `UTC` until answered):

```bash
python3 scripts/prepare_note.py --title "<the note's title>" --tz "<IANA zone, e.g. Asia/Tokyo>"
```

It prints one JSON object: `{"filename": "...", "frontmatter": "..."}`.
`frontmatter` holds `schema`, `timestamp` and `date` from the real local
time; `filename` is slugified and timestamped so notes sort chronologically.

## Step 3: Write the note once

Follow `references/protocol.md` for fidelity, per-content-type defaults,
sensitive-information handling, the YAML fields you author, and body
structure. Compose the complete note in one pass: the opening `---`, the
`frontmatter` string from step 2 verbatim, then your own `title:`,
`location:`, `types:`, `source:`, `source_urls:`, `people:` and `tags:`
fields, the closing `---`, then the H1 and body.

## Step 4: Check for a collision, then save

1. Find the vault folder named in the global instructions (by default
   `Knowledge vault/Notes` in the projects folder); create those folders if
   missing. If no connected folder holds it, ask the user to connect the
   folder that contains it; meanwhile save the note to the session outputs folder and say it is not
   yet in the vault.
2. If a file with the exact filename from step 2 already exists there, do not
   overwrite it: tell the user and re-run step 2 (a fresh timestamp resolves
   it).
3. Save the note as a `.md` file (plain Markdown, never a converted document):
   write it into the folder directly when you have a shell on the user's
   computer, otherwise write it to the session outputs folder and copy it into
   the vault folder with the file-commit tool.

## Step 5: Confirm

Give the note's title and a clickable link to the saved file, in one or two
sentences; no recap of its contents.

## Do not wrap the output

Do not put the note in a fenced code block or prefix it with a handoff
marker. The note's only home is the saved file.
