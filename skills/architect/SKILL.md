---
name: architect
description: "Sketch two competing designs (types, state ownership, caller cost, module boundaries) before writing non-trivial code crossing module boundaries."
---

# Architect

Before writing code, trace every system the change touches, then sketch **two distinct shapes** for it (types, signatures, state ownership, module boundaries) and pick the one where each piece of state has one owner, each task has one supported way, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large, high-stakes, or contested design, run [arena](../arena/SKILL.md) instead of sketching alone.

## Compare caller cost

1. Trace a recent change through affected callers and look for rules every caller must repeat.
2. For each proposed shape, list the call order, setup, and error handling callers must know.
3. Test one likely future change against both shapes and count which files need edits.
4. Prefer the interface that keeps the rule in one place and lets you test it through a public operation. Leave stable code alone when a reshape only moves complexity between files.

## Dependency direction (for services and multi-layer apps)

Skip formal layering for small scripts or single-module UIs. When an app spans domain logic, I/O adapters, and entry points, check import direction:

| Role | Owns | Can import |
| --- | --- | --- |
| Core | Domain rules, types, expected errors | Core |
| Entry point | Input parsing, request/CLI handling, output formatting | Core |
| Adapter | External systems, retries, transport/service errors | Core |
| Startup | Configuration parsing and dependency wiring | Core and adapters |

- Pass time, config, and external dependencies into core logic rather than reaching out globally.
- Protect current behavior with tests before moving code; move rules out of handlers before changing I/O.
- For every boundary violation found, cite the exact `file:line` import site and name the smallest move that fixes it.

## Output

Present the two candidate shapes, a brief caller-cost and file-touch comparison, your chosen shape (with types/signatures), and any boundary moves required.
