#!/usr/bin/env python3
"""Validate all skills: structure, frontmatter, links, portability, and scripts."""
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
SKILLS_DIR = ROOT / "skills"

EXPECTED_SKILLS = {
    # 1. Framing, planning, and design (6)
    "grill-me",
    "reframe",
    "architect",
    "plan-work",
    "how",
    "why",
    # 2. Execution, debugging, and verification (10)
    "handoff",
    "figure-it-out",
    "show-me-your-work",
    "debug",
    "refactor",
    "tdd",
    "blast-radius",
    "benchmark-checklist",
    "eval",
    "session-handoff",
    # 3. Multi-agent orchestration (2)
    "arena",
    "swarm",
    # 4. Review, security, and shipping (6)
    "open-pr",
    "review-pr",
    "interrogate",
    "security-audit",
    "polish-diff",
    "technical-writing",
    # 5. Codebase and agent infrastructure (4)
    "init-agent-repo",
    "author-skill",
    "harden-repo",
    "verify-app",
    # 6. Stack, UI, and data safety (7)
    "typescript-best-practices",
    "vercel-react-best-practices",
    "vercel-composition-patterns",
    "web-design-guidelines",
    "modern-web-guidance",
    "ui-craft",
    "safe-migration",
}

EXPECTED_MANUAL_ONLY = {
    "handoff",
    "figure-it-out",
    "show-me-your-work",
    "arena",
    "swarm",
    "interrogate",
    "grill-me",
    "reframe",
    "vercel-react-best-practices",
    "vercel-composition-patterns",
}

EXPECTED_AUTO_INVOKE = EXPECTED_SKILLS - EXPECTED_MANUAL_ONLY

FORBIDDEN_CURSOR_REFS = [
    "cursor-team-kit",
    "pstack-models.mdc",
    "poteto-agent",
    "comment-sicko",
    "Follow pstack above",
    "../../agents/",
]


def parse_frontmatter(path: Path):
    text = path.read_text()
    if not text.startswith("---\n"):
        raise AssertionError(f"Missing YAML frontmatter: {path}")
    header, body = text[4:].split("\n---\n", 1)
    return header, body


class SkillRepoTests(unittest.TestCase):
    def test_exact_flat_skill_set(self):
        found = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")}
        self.assertEqual(found, EXPECTED_SKILLS)
        for name in sorted(EXPECTED_SKILLS):
            entry = SKILLS_DIR / name / "SKILL.md"
            self.assertTrue(entry.is_file(), f"Missing uppercase SKILL.md for {name}")
            # Confirm no lowercase skill.md remains (relevant on case-sensitive FS)
            actual_names = {p.name for p in (SKILLS_DIR / name).iterdir()}
            self.assertIn("SKILL.md", actual_names, f"SKILL.md casing mismatch in {name}")

    def test_frontmatter_and_auto_invoke_budget(self):
        auto_invoked = set()
        auto_desc_chars = 0
        for name in sorted(EXPECTED_SKILLS):
            entry = SKILLS_DIR / name / "SKILL.md"
            header, _ = parse_frontmatter(entry)
            m_name = re.search(r"^name:\s*(.+)$", header, re.M)
            self.assertIsNotNone(m_name, f"Missing name in {entry}")
            self.assertEqual(m_name.group(1).strip().strip('"\''), name)

            m_desc = re.search(r"^description:([^\n]*(?:\n +[^\n]+)*)", header, re.M)
            self.assertIsNotNone(m_desc, f"Missing description in {entry}")
            desc = re.sub(r"\s+", " ", m_desc.group(1).strip()).strip('"\'')
            self.assertGreater(len(desc), 20, f"Description too short in {entry}")
            self.assertLessEqual(len(desc), 260, f"Description too long ({len(desc)}c) in {entry}")

            if "disable-model-invocation: true" not in header:
                auto_invoked.add(name)
                auto_desc_chars += len(desc)

        self.assertEqual(auto_invoked, EXPECTED_AUTO_INVOKE)
        self.assertEqual(EXPECTED_SKILLS - auto_invoked, EXPECTED_MANUAL_ONLY)
        self.assertLess(auto_desc_chars, 4500, f"Auto-discoverable catalog too large: {auto_desc_chars} chars")

    def test_all_relative_markdown_links_resolve(self):
        md_files = list(ROOT.glob("*.md")) + list(SKILLS_DIR.rglob("*.md"))
        broken = []
        for md in sorted(md_files):
            # Skip third-party Chrome guides corpus and Vercel rules examples which may contain sample links
            if "guides" in md.parts or "rules" in md.parts or md.name == "reference.md":
                continue
            text = md.read_text()
            # Strip fenced code blocks so example snippets aren't treated as live links
            stripped = re.sub(r"```.*?```", "", text, flags=re.S)
            for match in re.finditer(r"\]\(([^)#]+)", stripped):
                target = match.group(1).strip()
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                if "<" in target or ">" in target:
                    continue
                resolved = (md.parent / target).resolve()
                if not resolved.exists():
                    broken.append(f"{md.relative_to(ROOT)} -> {target}")
        self.assertEqual(broken, [], f"Broken links:\n" + "\n".join(broken))

    def test_no_cursor_only_dead_references(self):
        violations = []
        for md in sorted(SKILLS_DIR.rglob("*.md")):
            if "guides" in md.parts or "rules" in md.parts:
                continue
            if md.relative_to(SKILLS_DIR) == Path("author-skill/SKILL.md"):
                continue  # author-skill explicitly names anti-patterns to avoid
            text = md.read_text()
            for token in FORBIDDEN_CURSOR_REFS:
                if token in text:
                    violations.append(f"{md.relative_to(ROOT)} contains '{token}'")
        self.assertEqual(violations, [], "Found non-portable references:\n" + "\n".join(violations))

    def test_handoff_playbooks_and_principles(self):
        playbooks = {p.name for p in (SKILLS_DIR / "handoff/playbooks").glob("*.md")}
        self.assertEqual(playbooks, {"feature.md", "autonomous-run.md", "hillclimb.md"})
        principles = list((SKILLS_DIR / "handoff/principles").glob("*.md"))
        self.assertEqual(len(principles), 24)

    def test_bundled_log_script_works(self):
        script = SKILLS_DIR / "show-me-your-work/scripts/log.sh"
        self.assertTrue(script.is_file())
        subprocess.run(["bash", "-n", str(script)], check=True)
        with tempfile.TemporaryDirectory() as tmp:
            log_file = Path(tmp) / "decisions.tsv"
            subprocess.run(
                [str(script), str(log_file), "verify", "ran check", "prove it works", "validate.py", "VERIFIED"],
                check=True,
            )
            lines = log_file.read_text().splitlines()
            self.assertEqual(len(lines), 2)
            self.assertTrue(lines[0].startswith("ts\tphase\tdecision\twhy\tevidence\tresult"))
            self.assertIn("\tVERIFIED", lines[1])


if __name__ == "__main__":
    unittest.main(verbosity=2)
