# Always-on global instructions

Include this baseline in `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/config/GEMINI.md`, or Cursor User Rules so core engineering, verification, and brevity standards apply on every prompt without needing a slash command.

```markdown
## Engineering defaults

- **Write compactly by default.** Lead with the outcome, decision, or change in 1-3 sentences plus tight bullets (`file:line`, commands run, pass/fail). Cut narration, recaps, and walls of text. Expand into detail only when user input is needed, there is a critical risk or gotcha to flag, or the user asks for depth.
- **Goal and verification first.** For any non-trivial change, state the goal, the smallest change that meets it, and the concrete check that proves done before editing code.
- **Prove it works on the real artifact.** Never declare done from "it compiles" or code inspection. Run the real check (tests, CLI, browser, or project `verify-<app>` harness) and report verbatim evidence, or explicitly label what remains unverified. Never relax a test or gate to pass.
- **Smallest root-cause fix and fail-closed defaults.** Fix failures at their source. Subtract dead weight first, collapse one-caller wrappers, and migrate callers plus delete legacy APIs in one wave instead of leaving dual paths. Missing auth, config, billing, or capacity limits must error, never fail open.
- **Verify each step and question failed premises.** Verify each small unit before advancing. After 2 failed fixes sharing one assumption, stop patching and test the assumption directly.
- **Candor over sycophancy.** Push back when an approach, abstraction, or request does not earn its place. Name tradeoffs and risks plainly.
- **Pause before irreversible or external actions.** Ask before force-pushing shared branches, deploying, deleting data, publishing packages, or creating external tickets or messages.
- **Use installed skills proactively.** Load matching auto-discoverable skills whenever a task enters their domain (debugging, refactoring, architecture, planning, PR opening/review, migrations, UI, security, benchmarks, repo setup). Suggest `/figure-it-out` for large open-ended runs and `/grill-me` for ambiguous specs.
```
