---
name: review-pr
description: "Review a pull request or branch diff against requirements, project standards, and data/concurrency boundaries; output ordered comments under 60 words."
---

# Review PR

Deliver a thorough, actionable human-facing pull request review ordered by user impact. For pure executable adversarial bug hunting, run [interrogate](../interrogate/SKILL.md).

## 1. Establish scope & intent

- Record the exact base and head commits (or user-named commit range), merge base, and changed files.
- Read the PR description, commit messages, and linked issue/spec before judging intent. Flag unclear or contradictory requirements explicitly instead of assuming intent.

## 2. Review across four lenses

For larger PRs, fan out independent read-only subagents per lens:

1. **Requirements & behavior:** Does the diff actually satisfy every stated requirement and edge case? Are there missing user flows, silent scope drops, or unrequested side effects?
2. **Correctness & boundaries:** Check external input validation, fail-closed defaults (billing/capacity/auth), stale data, race conditions / concurrent requests, error propagation, and resource cleanup.
3. **Architecture & maintainability:** Check project conventions, module boundaries, reader load, dead code, and whether tests verify observable behavior rather than brittle mocks.
4. **Verification proof:** Did the author prove the change works on the real surface, or only claim "tests pass"? Note any missing verification.

## 3. Verify every finding before reporting

Cite exact `file:line` and trace the actual code path (or run a quick check) before calling something a blocker. Drop speculative "might be an issue" nitpicks.

## Output

1. **Verdict & summary** (`Approve`, `Comment`, or `Request changes`) with base/head SHAs and key intent check.
2. **Findings ordered by user impact** (`Blocker`, `Important`, `Suggestion`).
   - Place `file:line` and context **outside** the comment block.
   - For every blocker/important item, provide **one copyable comment under 60 words** naming the concrete impact and requesting one clear fix.
3. **Do not post comments externally** unless the user explicitly asks you to post them.
