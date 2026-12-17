---
name: tdd
description: "Test-first red-green-refactor workflow for bug regression fixes or vertical feature slices when asked for TDD, a failing test, or test-first development."
---

# TDD

Make desired behavior executable before editing production code, one behavior at a time. Tests must assert observable behavior through public operations—never internal wiring (`../handoff/principles/test-behavior-not-implementation.md`).

## Mode A: Feature development (vertical red-green-refactor)

1. Pick **one** concrete user- or caller-visible behavior from the spec or worked example.
2. Write one minimal failing test exercising a public operation with explicit expected output.
3. Run the test and confirm it fails **for the intended reason** (not a syntax error or unrelated setup failure).
4. Write the smallest production change that makes the test pass.
5. Re-run the test (and nearby suite) to confirm green, then refactor only while green before choosing the next behavior.

## Mode B: Bug regression fix

1. Identify intended behavior, current broken behavior, and the narrowest existing test target for that codepath.
2. Write the smallest focused regression test that reproduces the bug.
3. Run it before fixing and confirm it fails with the exact bug symptom.
4. Apply the smallest root-cause production fix without breaking nearby contracts.
5. Re-run the regression test and nearby checks to confirm green.

## Guardrails (when NOT to force a unit test)

Prefer **no new unit test** over a bad test. Skip adding a unit test when it would require heavy synthetic harnesses, brittle mocks mirroring implementation details, flaky timing/global state, or throwaway scaffolding you would delete immediately. Instead, use the closest real executable check (integration test, CLI repro script, browser check, or snapshot) and state why.

- When a test requires a fake external service, verify the fake's responses against a recorded example or the real service contract/docs.
- Never weaken assertions or change tests merely to match broken production code.

## Reply

Report concrete evidence: the failing-before test/check and exact failure output, the passing-after test output, and (if a unit test was skipped) the real executable check used instead.
