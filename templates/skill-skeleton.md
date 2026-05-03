---
name: TODO-skill-name-hyphen-case
description: "TODO — Required parts (max 1024 chars): (1) Use this skill when the user <verbs> <domain object> involving <specific tech + version>. (2) Triggers on prompts like '<example 1>', '<example 2>', '<example 3>'. (3) Does NOT trigger on '<nearest-neighbor false positive 1>', '<nearest-neighbor false positive 2>'. Formula and worked examples: ~/.claude/skills/skill-builder-rigorous/references/trigger-design.md"
license: MIT
version: 0.0.1
metadata:
  author: TODO
---

<!--
PHASE 0 BLOCKER — DO NOT REMOVE UNTIL EVIDENCE GATE PASSED:
Before filling in this skill, you must have:
  - 3+ real failure transcripts in evals/baseline.md
  - 5+ eval tasks in evals/tasks.jsonl
  - Baseline pass rate measured

If you don't have these, STOP. Read references/eval-first-workflow.md § Phase 0.
-->

# TODO Skill Title

One-paragraph statement of WHAT the skill does and WHO it's for. Name the version-specific stack tuple here if not in frontmatter.

## When to use this skill

ACTIVATE on user prompts like:

- "<concrete trigger example 1>"
- "<concrete trigger example 2>"
- "<concrete trigger example 3>"

DO NOT activate on:

- "<nearest-neighbor false positive 1>"
- "<nearest-neighbor false positive 2>"

## Procedure

<!--
Each section below MUST map to a Phase 1 root cause from your transcripts.
If a section has no root cause, DELETE IT.
-->

### Step 1 — <action verb + concrete object>

Concrete instruction with specific API/flag/file/command.

```<language>
# executable example
```

### Step 2 — ...

## Anti-patterns / Don't

- <Concrete wrong-output sample drawn from a real failure transcript>
- <Another concrete wrong-output sample>

## Verification

How to check the skill ran correctly:

```<language>
# verification command
```

## Definition of done (per invocation)

- [ ] <observable success criterion 1>
- [ ] <observable success criterion 2>
