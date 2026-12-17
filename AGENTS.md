# Repository guide

This repository hosts 35 portable Agent Skills and an always-on global baseline for Claude Code, Codex, Cursor, and Antigravity.

## Layout

- `skills/<name>/SKILL.md` — Flat skill directories linked directly by Claude Code, Codex, Cursor, or Skillshare.
- `skills/handoff/playbooks/` — Three coordinated execution playbooks (`feature`, `autonomous-run`, `hillclimb`).
- `skills/handoff/principles/` — 24 on-demand engineering principles loaded progressively by skills.
- `global-instructions.md` — Short always-on baseline snippet for user-level agent config.
- `validate.py` — Automated validator for structure, frontmatter, context budgets, links, portability, and scripts.

## Commands

```sh
python3 validate.py          # Run all validation checks (zero external deps, Python 3.9+)
skillshare sync --dry-run    # Preview local sync across configured tools
```

## Rules for edits

- **Follow `skills/author-skill/SKILL.md`** when adding or editing any skill.
- **Keep uppercase `SKILL.md`** in a flat `skills/<name>/` folder for Linux and multi-tool compatibility.
- **Respect the three-tier split:** keep `disable-model-invocation: true` on heavyweight orchestrators, multi-agent fan-outs, interview modes, and opt-in React packs; keep auto-discoverable descriptions crisp and non-overlapping.
- **Stay harness-agnostic:** do not reference tool-specific plugins, private model config files, or unregistered custom agent names.
- **Update `validate.py` and `README.md`** whenever adding, removing, or changing a skill's invocation tier, then run `python3 validate.py` before committing.
