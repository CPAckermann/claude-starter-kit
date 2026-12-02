---
name: council
description: "Put a consequential conclusion, plan, draft or analysis in front of a council of independent critics (skeptic, pre-mortem, missed options, practitioner, outsider) running in fresh-context subagents, then resolve every objection. Use when the user says council, triple-check this, red-team this, poke holes in it, or before acting on something expensive or hard to reverse."
---

# Council review

**Why this shape:** asking the same model to debate itself tends to collapse
into agreement; in published tests, agents that saw each other's answers
abandoned correct positions and did worse than one agent revising on its own.
What holds up is **independence** (critics never see each other), **one job
each**, **evidence over opinion**, and a **synthesis that must answer every
objection** rather than vote.

## 1. Frame what is under review

Write a short packet for the critics: the conclusion or plan in a few lines;
the evidence and sources it rests on, with paths; the user's goal and
constraints; what is already settled and not up for review. Leave out the
reasoning path that produced it, so critics judge the result, not the story.
In a project, write everything to one file,
`In progress/YYYY-MM-DD Council <subject>.md`: the packet, then a section per
critic, then the synthesis. It moves to `Archive` with the conclusion.

## 2. Convene, in parallel, in fresh contexts

One subagent per lens, each given only the packet and its own instruction.
Default council:

| Critic | Instruction |
|---|---|
| **Skeptic** | Try to prove it wrong. Re-check the load-bearing sources and the arithmetic; find the strongest counter-case. Say what you checked. |
| **Pre-mortem** | It is a year later and this turned out badly. Give the most likely reasons, ranked by likelihood times damage. |
| **Missed options** | What alternative, adjacent opportunity or cheaper path was not considered, including doing nothing or waiting? |
| **Practitioner** | What breaks when someone actually does this: steps, dependencies, deadlines, costs, people who must cooperate? |
| **Outsider** | Read it as the person it affects or who must accept it (counterparty, authority, reader). What is unclear, unconvincing or provocative? |

Swap or drop lenses to fit: a financial or legal position needs the Skeptic and Pre-mortem
most; a letter needs the Outsider most. Three critics are often enough. If the
session can run a different model for one critic, use it for the Skeptic.

Each critic returns at most five objections, most serious first, each with:
the objection, the evidence for it, how serious (would it change the
conclusion?), and what would settle it. "No serious objection" is allowed only
with a list of what was checked. Tell critics not to soften: a polite critic is
useless.

## 3. Synthesize

The main session acts as chair. For every objection, one of:

- **Changed**: the conclusion or plan is amended; say how.
- **Rejected**: with the evidence or reason, not with confidence.
- **Open**: cannot be settled now; goes to the user with what would settle it.

Then state the revised conclusion with its confidence, and what would still
flip it. Do not count votes; one well-evidenced objection outweighs four
agreements.

## 4. Report

Lead with what changed and what is open for the user. The full objection table goes into the council file (in a project) or the
reply (no project); the conclusion's own file gets the revised conclusion and
a link to the council file.

(Pattern after Andrej Karpathy's llm-council, which uses different models,
anonymized peer review and a chair; adapted to independent single-pass critics
because same-model debate rounds amplify agreement.)
