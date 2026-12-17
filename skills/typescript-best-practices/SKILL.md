---
name: typescript-best-practices
description: "TypeScript best practices for strict domain modeling, boundary parsing, narrowing, and type-safe APIs. Apply when reading or editing .ts or .tsx files."
paths: ["**/*.ts", "**/*.tsx"]
---

# TypeScript best practices

Apply `../handoff/principles/type-system-discipline.md` and `../handoff/principles/boundary-discipline.md`.

| Rule | Summary |
| --- | --- |
| Discriminated unions | Model variants with a `kind` literal discriminant so impossible states cannot be represented. Avoid optional-field bags. |
| Branded types | Brand primitives (`& { readonly __brand: "X" }`) so IDs cannot be mixed up. Produce brands only from verifying type guards (`input is AgentId`), never `as`. |
| Constructive modeling | Make illegal values unconstructible (`[T, ...T[]]` for non-empty, `start` + `duration` for a range) instead of runtime guards everywhere. |
| Simplest total type | Keep `T[]` while every operation stays total. Strengthen to `NonEmpty<T>` only where loose types force `!`, a cast, or an impossible throw. |
| `unknown` over `any` | External data starts as `unknown`. |
| Schemas before guards | Prefer the repo's runtime schema library (`z.infer`, etc.) over hand-written property-by-property guards. |
| No `as` casts | Every `as` is a latent runtime crash. Cast only after explicit validation. |
| Narrowing hierarchy | Discriminant `switch` > `in` > `typeof`/`instanceof` > verifying type guard > `as`. |
| Honest type guards | A guard must actually verify its claim—a lying guard is worse than `as`. Name guards `isX` or `hasX`. |
| Exhaustiveness | Use `const _exhaustive: never = x;` in default arms so new variants fail at compile time. |
| `satisfies` over `as` | Validates shape without widening literal types. |
| Boundary validation | Parse external `Record<string, unknown>` once at boundaries into named domain types; trust types internally. |
| Schema-derived types | Reach for `Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof` before declaring duplicate interfaces. |
| Object args | Use named object parameters for multi-arg functions (skip on hot loops/parsers/per-frame renders). |
| Real tests | Do not mock what you can run locally; verify UI in a running build and mock only true external boundaries. |
| Structured telemetry | Use structured loggers with traceable IDs; no `console.log` in shipped code. |

Detailed examples: [references/patterns.md](references/patterns.md).
