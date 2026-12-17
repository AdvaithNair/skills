---
name: technical-writing
description: "Write or edit docs, READMEs, RFCs, PR descriptions, and commit messages clearly with Diataxis, Google developer style, and an AI-slop filter."
---

# Technical writing

Write so a tired engineer understands on the first read. Always apply the AI-slop filter in [references/unslop.md](references/unslop.md) to everything this skill produces or edits.

## Personal defaults

- Give the requested text first; explain edits only on request.
- For short updates, put the decision or result in the first sentence. Keep one topic per paragraph.
- Keep safety warnings, legal terms, and exact technical/symbol/flag/command names intact.
- Avoid rhetorical questions, repeated sentence openings, and forced contrasts. Use short bullets for choices.
- Cut every word that does no work. When a rule makes a sentence worse, fix it another way or break the rule.

## 1. Pick one mode (Diataxis)

One document, one mode. Split and link instead of mixing modes.

- **Tutorial (learning by doing):** state what the learner builds; every step produces a visible result; keep explanation to one clause + link.
- **How-to (steps to a goal):** assume competence; action-oriented commands; name the guide by the task.
- **Reference (facts for lookup):** dry, complete, accurate; mirror the structure of the thing described.
- **Explanation (understanding & why):** one bounded topic; design decisions, constraints, tradeoffs; opinion lives here and nowhere else.

## 2. Clear developer sentences (Google style + STE + Global English)

- Address the reader as "you" in present tense; use active voice unless the actor is irrelevant.
- Put conditions and warnings **before** the step they guard; put the common case first.
- One instruction per sentence (aim under ~20 words for instructions, ~25 words for prose).
- No buzzwords, idioms, metaphors, Latin abbreviations, "please", "simply", "easy", or "quickly" in procedures.
- Make every "it", "they", and "this" point to one unambiguous noun; never use "this" or "which" to refer to a whole clause.
- Keep "only" and "not" directly beside the word they modify. Call each thing by one consistent name everywhere.
- Use periods, not em dashes or semicolons; use colons only before lists or examples, never as mid-sentence connectors.
- Headings in sentence case carrying the point; numbered lists for sequences, bullets for everything else.

## 3. PR bodies, commits & repo docs

- Apply every rule above except Diataxis to PR descriptions and commit messages.
- A PR body is a one-minute briefing: link long logs, SHA lists, and metric tables instead of pasting them.
- Verify every path, file count, or command claim against the actual repo at the current commit, and include commands that regenerate derived facts.
