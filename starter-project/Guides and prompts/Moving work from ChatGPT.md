Last updated <today>: from the Claude starter kit.

# Moving work from ChatGPT

How to bring an ongoing piece of work from a ChatGPT conversation (or any other AI chat) into Claude without losing context.

## How to use it

1. Open the old conversation and paste the prompt below into it.
2. Save the answer as a file in the Claude project where the work will continue, named for example `<YYYY-MM-DD> Handover from ChatGPT.md`.
3. Re-upload or copy into the project any file the answer says must be provided again.
4. In Claude, start a session in that project: *Read `Start here.md` in `<project path>`, then read `<YYYY-MM-DD> Handover from ChatGPT.md` and continue the work.* If the project is new, say `/new-project` first.
5. Claude should check the handover against the files, not trust it blindly: anything marked as an assumption or estimate is still open.

One handover per conversation; for several old conversations on the same topic, make one each and let Claude merge them with `/integrate`.

## The prompt

```
Create a self-contained migration package for this conversation so I can continue the work in a different AI assistant that has no access to this chat.

Include only information that is useful for continuing the work. Do not assume the new chat can see any prior messages.

Structure it as follows:

## 1. Purpose
Briefly explain what this conversation or project is about and what I am trying to accomplish.

## 2. Current status
Summarize where things currently stand, including what has already been completed.

## 3. Important context
Capture the key background information, constraints, requirements, definitions and assumptions that a new chat would need to understand the work correctly.

Clearly distinguish:
- Facts I explicitly provided
- Decisions we made
- Assumptions or estimates
- Suggestions that were discussed but not adopted

## 4. My preferences and instructions
List any preferences, working styles, formatting requirements, recurring instructions or constraints I have expressed that are relevant to this project.

Do not infer personal preferences that I did not explicitly state.

## 5. Decisions made
List the important decisions reached in this conversation and, where useful, the reasoning behind them.

## 6. Key outputs
Preserve the substance of important outputs produced in this conversation, including:
- plans
- frameworks
- drafts
- analyses
- prompts
- tables or structured information
- code or formulas
- recommendations

For long outputs, include the latest or final version rather than every intermediate version.

## 7. Files, links and external sources
List any files, documents, URLs, datasets, tools or external sources used or referenced.

For each one, explain:
- what it was used for
- whether its actual contents were accessed or only referenced
- anything I will need to re-upload or provide again

Do not pretend inaccessible material was preserved.

## 8. Open questions and unresolved issues
List anything that remains undecided, uncertain, blocked or incomplete.

## 9. Recommended next steps
Give the most logical next actions for continuing this work.

## 10. Continuation prompt
Finish with a ready-to-paste prompt for a brand-new AI conversation. It should contain enough context for the new chat to continue immediately without this original conversation.

Important:
- Be concise, but do not omit material context.
- Do not invent missing facts.
- Preserve exact names, numbers, dates, terminology and constraints where they matter.
- If something important depends on an uploaded file or unavailable attachment, say explicitly that the file must be re-uploaded.
- If there are conflicting or superseded instructions in the conversation, keep only the latest applicable version and note that it superseded an earlier one.
```
