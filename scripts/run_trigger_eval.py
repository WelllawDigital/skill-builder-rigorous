#!/usr/bin/env python3
"""Run the 20-prompt trigger test against a skill via the Anthropic API.

Reads:
    <skill-folder>/SKILL.md           (extract description from frontmatter)
    <skill-folder>/trigger-test.md    (20 prompt|expect_trigger lines)

Asks Haiku: "Should this skill load on this prompt? YES/NO" and scores.

Usage:
    pip install anthropic
    $env:ANTHROPIC_API_KEY = "sk-ant-..."
    python run_trigger_eval.py "$env:USERPROFILE\.claude\skills\<skill-name>"

Pass criteria:
    - >= 18/20 correct decisions
    - ZERO off-topic false positives (lines flagged with #off-topic)
"""
import sys
import time
from pathlib import Path

try:
    from anthropic import Anthropic
except ImportError:
    print("Run: pip install anthropic", file=sys.stderr)
    sys.exit(1)


HAIKU_MODEL = "claude-haiku-4-5"  # alias resolves to latest dated snapshot


def parse_frontmatter_description(skill_md_text: str) -> str:
    if not skill_md_text.startswith("---"):
        raise ValueError("SKILL.md missing YAML frontmatter")
    end = skill_md_text.find("---", 3)
    if end == -1:
        raise ValueError("SKILL.md frontmatter not closed")
    front = skill_md_text[3:end]

    in_desc = False
    desc_lines: list[str] = []
    for line in front.splitlines():
        if line.startswith("description:"):
            in_desc = True
            desc_lines.append(line.split(":", 1)[1].strip())
        elif in_desc:
            stripped = line.strip()
            if not stripped or (line and not line.startswith(" ") and not line.startswith("\t") and ":" in line):
                break
            desc_lines.append(stripped)
    if not desc_lines:
        raise ValueError("No description: field in frontmatter")
    return " ".join(desc_lines).strip().strip('"').strip("'")


def parse_trigger_test(test_path: Path) -> list[tuple[str, bool, bool]]:
    """Returns list of (prompt, expect_trigger, is_off_topic)."""
    cases: list[tuple[str, bool, bool]] = []
    is_off_topic_section = False
    for raw in test_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#"):
            is_off_topic_section = "off-topic" in line.lower()
            continue
        if "|" not in line:
            continue
        prompt, expect = line.rsplit("|", 1)
        prompt = prompt.strip()
        if "<" in prompt and ">" in prompt:
            continue  # unfilled template placeholder
        cases.append((prompt, expect.strip().lower() == "true", is_off_topic_section))
    return cases


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: run_trigger_eval.py <skill-folder>", file=sys.stderr)
        return 1
    skill_path = Path(sys.argv[1]).resolve()
    skill_md = skill_path / "SKILL.md"
    test_md = skill_path / "trigger-test.md"
    if not skill_md.exists():
        print(f"Missing: {skill_md}", file=sys.stderr)
        return 1
    if not test_md.exists():
        print(f"Missing: {test_md}", file=sys.stderr)
        return 1

    description = parse_frontmatter_description(skill_md.read_text(encoding="utf-8"))
    cases = parse_trigger_test(test_md)
    if len(cases) < 20:
        print(
            f"FAIL: only {len(cases)} filled-in cases (want >= 20). "
            "Fill in all 20 prompts in trigger-test.md before scoring.",
            file=sys.stderr,
        )
        return 2

    client = Anthropic()
    correct = 0
    off_topic_false_positives = 0
    api_failures = 0
    for prompt, expect_trigger, is_off_topic in cases:
        triggered: bool | None = None
        for attempt in range(3):
            try:
                msg = client.messages.create(
                    model=HAIKU_MODEL,
                    max_tokens=10,
                    messages=[{
                        "role": "user",
                        "content": (
                            "You are a skill router. Given a user prompt and a skill "
                            "description, decide whether to load the skill.\n\n"
                            f"Skill description: {description}\n\n"
                            f"User prompt: {prompt}\n\n"
                            "Should this skill load? Answer YES or NO only."
                        ),
                    }],
                )
                triggered = msg.content[0].text.strip().upper().startswith("YES")
                break
            except Exception as e:
                wait = 2 ** attempt
                print(f"  API error (attempt {attempt + 1}/3): {e} — retrying in {wait}s", file=sys.stderr)
                time.sleep(wait)
        if triggered is None:
            api_failures += 1
            marker = "API_FAIL"
            print(f"[{marker}] (could not get response) | {prompt[:80]}")
            continue
        ok = (triggered == expect_trigger)
        correct += int(ok)
        if (not expect_trigger) and triggered and is_off_topic:
            off_topic_false_positives += 1
        marker = "OK" if ok else "FAIL"
        print(f"[{marker}] got={triggered:<5} want={expect_trigger:<5} | {prompt[:80]}")

    if api_failures > 0:
        print(f"\nFAIL: {api_failures} API calls did not complete after 3 retries.", file=sys.stderr)
        return 3

    total = len(cases)
    score = correct / total if total else 0
    print(f"\nScore: {correct}/{total} = {score:.0%}")
    print(f"Off-topic false positives: {off_topic_false_positives}")

    if score < 0.9 or off_topic_false_positives > 0:
        print("FAIL — revise description per references/trigger-design.md")
        return 2
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
