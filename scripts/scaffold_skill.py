#!/usr/bin/env python3
"""Scaffold a new skill folder under ~/.claude/skills/ from templates.

Usage:
    python scaffold_skill.py <skill-name>

Creates:
    ~/.claude/skills/<skill-name>/
        SKILL.md                 (from templates/skill-skeleton.md)
        trigger-test.md          (from templates/trigger-test-template.md)
        evals/tasks.jsonl        (from templates/eval-task-template.jsonl)
        evals/baseline.md        (empty stub)
        evals/runs/              (empty)
        references/              (empty)
"""
import sys
import shutil
from pathlib import Path

THIS_DIR = Path(__file__).resolve().parent
SKILL_ROOT = THIS_DIR.parent  # skill-builder-rigorous/
TEMPLATES = SKILL_ROOT / "templates"
SKILLS_BASE = Path.home() / ".claude" / "skills"


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: scaffold_skill.py <skill-name>", file=sys.stderr)
        return 1

    name = sys.argv[1].strip()
    if not name or len(name) > 64:
        print("Name must be 1-64 characters.", file=sys.stderr)
        return 1
    if not all(c.isalnum() or c == "-" for c in name):
        print("Name must be hyphen-case (alphanumeric + hyphens only).", file=sys.stderr)
        return 1

    target = SKILLS_BASE / name
    if target.exists():
        print(f"Already exists: {target}", file=sys.stderr)
        return 1

    (target / "evals" / "runs").mkdir(parents=True)
    (target / "references").mkdir()

    shutil.copy(TEMPLATES / "skill-skeleton.md", target / "SKILL.md")
    shutil.copy(TEMPLATES / "trigger-test-template.md", target / "trigger-test.md")
    shutil.copy(TEMPLATES / "eval-task-template.jsonl", target / "evals" / "tasks.jsonl")

    (target / "evals" / "baseline.md").write_text(
        "# Baseline\n\n"
        "Paste 3+ real failure transcripts here.\n"
        "Then record baseline pass rate (without skill loaded) of the eval tasks.\n",
        encoding="utf-8",
    )

    print(f"Scaffolded skill at: {target}")
    print()
    print("Next steps (Phase 0 of the workflow):")
    print(f"  1. Open  {target / 'evals' / 'baseline.md'}  and paste 3+ real failure transcripts.")
    print(f"  2. Open  {target / 'evals' / 'tasks.jsonl'}  and write 5+ eval tasks.")
    print(f"  3. ONLY THEN edit  {target / 'SKILL.md'}.")
    print()
    print("If you skip the baseline, you are building a hallucination-skill. Don't.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
