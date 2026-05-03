# Anthropic Skill Conventions (verified)

Sources:

- https://github.com/anthropics/skills (public skills library)
- https://docs.anthropic.com/en/docs/claude-code/skills
- Anthropic engineering blog: "Equipping agents for the real world with Agent Skills"

## Frontmatter schema

Required fields:

- **`name`** — must match the skill directory name exactly; max 64 characters; hyphen-case (lowercase letters, digits, hyphens)
- **`description`** — single string, max 1024 characters; this is the trigger signal Claude uses to decide whether to load the skill

Optional fields:

- **`license`** — license identifier (e.g. `MIT`, `Apache-2.0`)
- **`allowed-tools`** — list or space-separated string of tool names the skill is permitted to use (e.g. `Read Grep Bash`)
- **`disable-model-invocation`** — boolean; if `true`, Claude will not auto-trigger this skill (use for skills with side effects)
- **`metadata`** — arbitrary key-value map (author, version, tags)

## Verbatim description examples (from anthropics/skills)

```
docx: "Use this skill whenever the user wants to create, read, edit, or
manipulate Word documents (.docx files). Triggers include: any mention of
'Word doc', 'word document', '.docx', or requests to produce professional
documents with formatting like tables of contents, headings, page numbers,
or letterheads."

skill-creator: "Create new skills, modify and improve existing skills, and
measure skill performance. Use when users want to create a skill from
scratch, edit, or optimize an existing skill, run evals to test a skill,
benchmark skill performance with variance analysis, or optimize a skill's
description for better triggering accuracy."

doc-coauthoring: "Guide users through a structured workflow for co-authoring
documentation."

claude-api: "Build, debug, and optimize Claude API / Anthropic SDK apps.
Apps built with this skill should include prompt caching. Also handles
migrating existing Claude API code between Claude model versions
(4.5 → 4.6, 4.6 → 4.7, retired-model replacements)."
```

Pattern: direct, task-oriented, action verbs first, explicit trigger conditions, scope boundaries.

## Structural patterns to follow

1. **SKILL.md target length**: <500 lines. If approaching, treat SKILL.md as a table of contents pointing to `references/<topic>.md` sub-files
2. **Progressive disclosure**: frontmatter (name + description) loaded first, body on demand, sub-files last — Claude loads context incrementally
3. **Multi-stage workflows** (when applicable): explicit named stages so the skill can checkpoint progress
4. **Evaluation scaffolding**: skills that ship include `evals/` data demonstrating measurable improvement

## Path conventions

- *nix: `~/.claude/skills/<name>/`
- Windows: `C:\Users\<user>\.claude\skills\<name>\` (PowerShell `$env:USERPROFILE\.claude\skills\<name>\`)
- The directory name MUST equal the `name` frontmatter value

## Open questions (not officially documented)

- Exact `version` field placement — sources show both top-level `version: 1.0.0` and nested under `metadata.version`. Either works; pick one and stay consistent within your skills
- `metadata` field constraints — schema allows arbitrary keys; no documented reserved keys beyond convention
