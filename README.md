# Advaith's Skills

A collection of 35 portable Agent Skills and a short always-on baseline I use for development across Claude Code, Codex, Cursor, and Antigravity. Designed so you can build normally and let the agent automatically pull in the right discipline, verification, and domain checks with no build step.

## Quick start

Requires Node.js. Works on macOS, Linux, and Windows via [skills.sh](https://skills.sh/) (no git clone needed).

```sh
# Install into the current repo only (interactive picker; add --skill '*' for all 35)
npx skills add AdvaithNair/skills

# Or install globally across all repos
npx skills add AdvaithNair/skills -g
```

### Stay up to date

```sh
npx skills update        # current repo (add -g for global)
```

Re-run `npx skills add AdvaithNair/skills` (or with `-g`) whenever new skills are added to this repo.

### Add the always-on baseline (recommended)

Copy the short snippet in [global-instructions.md](global-instructions.md) into `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/config/GEMINI.md`, or Cursor User Rules (or append it to a project's `AGENTS.md` for a single repo). This enables compact replies and verification defaults on every prompt.

<details>
<summary>Alternative installs (Skillshare or direct symlinks without Node.js)</summary>

#### Skillshare (tracks edits, additions, and deletions)

```sh
brew install skillshare
skillshare install AdvaithNair/skills --track
skillshare sync
```

Update later:

```sh
skillshare update --all --prune && skillshare sync
```

For a single repo, pass `-p` to `install`, `update`, and `sync`. To add Antigravity as a target: `mkdir -p ~/.gemini/config/skills && skillshare target add antigravity ~/.gemini/config/skills`.

#### Direct symlinks (no Node.js or Homebrew required)

Clone this repo, then link `skills/` globally:

```sh
git clone https://github.com/AdvaithNair/skills.git ~/.advaith-skills

# Run whichever line(s) match your tools
mkdir -p ~/.claude/skills && ln -sfn ~/.advaith-skills/skills/* ~/.claude/skills/
mkdir -p ~/.agents/skills && ln -sfn ~/.advaith-skills/skills/* ~/.agents/skills/
mkdir -p ~/.cursor/skills && ln -sfn ~/.advaith-skills/skills/* ~/.cursor/skills/
mkdir -p ~/.gemini/config/skills && ln -sfn ~/.advaith-skills/skills/* ~/.gemini/config/skills/
```

For a single repo, run from your project root using `.claude/skills/`, `.agents/skills/`, or `.cursor/skills/` instead (and add those paths to `.git/info/exclude` if you don't want to commit them). Pull updates with `git -C ~/.advaith-skills pull` and re-run the `ln -sfn` line if new skills are added.

</details>

## First 2 minutes in any repo

1. **Set up your project once:** ask `"init agent setup for this repo"` (`init-agent-repo` loads automatically and writes a lean `AGENTS.md` with verified build and test commands).
2. **Give your agent a way to prove work:** ask `"create a verification skill for this app"` (`verify-app` creates a local harness to launch and test your app, CLI, or simulator).
3. **Build normally:** ask `"debug why this loop is flaky"` or `"refactor this module without changing behavior"` and the matching skill loads automatically. Call `/grill-me` before ambiguous work, `/handoff` for multi-step features, or `/figure-it-out` for open-ended runs.

## How the three tiers work

1. **Always on (every prompt):** [global-instructions.md](global-instructions.md) (~20 lines). Enforces compact replies, goal and verification first, real-artifact proof, root causes, subtract-first cleanup, fail-closed defaults, and pausing before irreversible actions.
2. **Auto-discoverable (25 skills):** Only one-line descriptions sit in the agent's catalog (~3,600 chars total). The full `SKILL.md` loads on demand when your prompt matches. Web and TypeScript skills stay dormant in C++, Python, or robotics repos.
3. **Manual-only (10 skills, `disable-model-invocation: true`):** Never fire unasked. Reserved for high-cost multi-agent fan-outs, interview modes, heavyweight orchestrators, and opt-in React deep-dives.

## Manual-only skills (invoke explicitly)

| Group | Skills | Why manual-only |
| --- | --- | --- |
| **Heavyweight execution modes** | `/handoff`, `/figure-it-out`, `/show-me-your-work` | Coordinated delegation, multi-hour loops, and TSV audit trails you turn on deliberately |
| **Multi-agent fan-outs** | `/arena`, `/swarm`, `/interrogate` | Spawn parallel subagents/models in worktrees (higher token cost) |
| **Interview and reframing modes** | `/grill-me`, `/reframe` | Pause implementation to ask questions or teach domain vocabulary first |
| **Opt-in React deep-dives** | `/vercel-react-best-practices`, `/vercel-composition-patterns` | Large rule catalogs better invoked intentionally for React/Next.js audits and refactors |

## Full skill catalog (35)

### Framing, planning, and design

| Skill | Invocation | Purpose |
| --- | --- | --- |
| [grill-me](skills/grill-me/SKILL.md) | **manual only** | Interview to settle scope, domain terms, and verification before coding |
| [reframe](skills/reframe/SKILL.md) | **manual only** | Find expert terminology and prior art with verified links |
| [architect](skills/architect/SKILL.md) | auto | Compare two shapes by types, state ownership, caller cost, and boundaries |
| [plan-work](skills/plan-work/SKILL.md) | auto | Sequence multi-PR work with dependencies and verification gates, or prototype a fork first |
| [how](skills/how/SKILL.md) | auto | Read-only walkthrough of how existing code works and where new code belongs |
| [why](skills/why/SKILL.md) | auto | Trace git and PR history, separating documented rationale from inference |

### Execution, debugging, and verification

| Skill | Invocation | Purpose |
| --- | --- | --- |
| [handoff](skills/handoff/SKILL.md) | **manual only** | Coordinated multi-step execution mode (3 core playbooks + 24 on-demand principles) |
| [figure-it-out](skills/figure-it-out/SKILL.md) | **manual only** | Phased hypothesis-verify workflow for open-ended or long-running tasks |
| [show-me-your-work](skills/show-me-your-work/SKILL.md) | **manual only** | Append-only `decisions.tsv` audit trail with truth-check and independent review |
| [debug](skills/debug/SKILL.md) | auto | Scientific reproduction, binary search, instrumentation, and flaky-bug replay |
| [refactor](skills/refactor/SKILL.md) | auto | Pin behavior, subtract dead weight, migrate-and-delete in one wave, prove equivalence |
| [tdd](skills/tdd/SKILL.md) | auto | Test-first loop for bug regressions and vertical feature slices |
| [blast-radius](skills/blast-radius/SKILL.md) | auto | Catch breakage beyond grep and prove the load-bearing safety fact in code |
| [benchmark-checklist](skills/benchmark-checklist/SKILL.md) | auto | Seven falsification checks before trusting any perf or eval number |
| [eval](skills/eval/SKILL.md) | auto | Blinded A/B evaluation of prompts, skills, or models with replicates and transcript audits |
| [session-handoff](skills/session-handoff/SKILL.md) | auto | Safe `wip:` pause with dated resume note, or cold-start pickup without redoing verified checks |

### Multi-agent orchestration

| Skill | Invocation | Purpose |
| --- | --- | --- |
| [arena](skills/arena/SKILL.md) | **manual only** | Run parallel candidates, cross-judge against a rubric, pick a base, and graft |
| [swarm](skills/swarm/SKILL.md) | **manual only** | Fan out parallel workers across disjoint slices or races into one report |

### Review, security, and shipping

| Skill | Invocation | Purpose |
| --- | --- | --- |
| [open-pr](skills/open-pr/SKILL.md) | auto | Polish diff, rebase into small conventional commits, write under-40-line PR briefing |
| [review-pr](skills/review-pr/SKILL.md) | auto | Requirements, standards, and boundary review with copyable comments under 60 words |
| [interrogate](skills/interrogate/SKILL.md) | **manual only** | Adversarial review where only findings proven by running code survive |
| [security-audit](skills/security-audit/SKILL.md) | auto | Trace auth, IDOR, injection, SSRF, fail-closed defaults, and secret leaks |
| [polish-diff](skills/polish-diff/SKILL.md) | auto | Strip redundant comments and debug leftovers; escalate workarounds to fixes or lints |
| [technical-writing](skills/technical-writing/SKILL.md) | auto | Clear docs, PR bodies, and commits with an integrated AI-slop filter |

### Codebase and agent infrastructure

| Skill | Invocation | Purpose |
| --- | --- | --- |
| [init-agent-repo](skills/init-agent-repo/SKILL.md) | auto | Bootstrap or tighten `AGENTS.md`, `CLAUDE.md`, verified commands, and guardrails |
| [author-skill](skills/author-skill/SKILL.md) | auto | Create, refine, and session-reflect portable `SKILL.md` files |
| [harden-repo](skills/harden-repo/SKILL.md) | auto | Eliminate recurring agent mistakes in types, lints, and tests; prune dead prose |
| [verify-app](skills/verify-app/SKILL.md) | auto | Generate and maintain a project-local `verify-<app>` harness and feature map |

### Stack, UI, and data safety

| Skill | Invocation | Purpose |
| --- | --- | --- |
| [typescript-best-practices](skills/typescript-best-practices/SKILL.md) | auto (`*.ts`, `*.tsx`) | Strict domain modeling, boundary parsing, narrowing, and exhaustiveness |
| [ui-craft](skills/ui-craft/SKILL.md) | auto | Product UX hierarchy, visual craft, complete UI states, and browser screenshot proof |
| [web-design-guidelines](skills/web-design-guidelines/SKILL.md) | auto | UI, accessibility, and interaction compliance audit in `file:line` format |
| [modern-web-guidance](skills/modern-web-guidance/SKILL.md) | auto | Offline Chrome web-platform guides for HTML, CSS, DOM, and Baseline fallbacks |
| [safe-migration](skills/safe-migration/SKILL.md) | auto | Expand-contract schema, backfill, stored-data, and wire-format migration safety |
| [vercel-react-best-practices](skills/vercel-react-best-practices/SKILL.md) | **manual only** | 70 prioritized React and Next.js waterfall, RSC, bundle, and re-render rules |
| [vercel-composition-patterns](skills/vercel-composition-patterns/SKILL.md) | **manual only** | React 19 compound components, lifted state, and clean component APIs |

## Customizing and validating

Edit any skill under `skills/` (or create one with `author-skill`), then run the validation suite:

```sh
python3 validate.py
```

`validate.py` verifies flat directory layout, uppercase `SKILL.md` casing, frontmatter and auto-discovery budgets, relative link resolution, cross-tool portability, and bundled helper scripts.

## Credits and licenses

Built on open-source work from Lauren Tan (`pstack`), Matt Pocock (`mattpocock/skills`), Vercel (`vercel-labs/agent-skills`), and Google Chrome (`modern-web-guidance`). See [CREDITS.md](CREDITS.md) for upstream revisions and full license texts.
