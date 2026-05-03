# Progressive Disclosure — when and how to split SKILL.md

The 500-line limit on SKILL.md isn't bureaucracy. Research found longer skills perform worse — extra tokens compete with the actual task and degrade the model's focus.

## When to split

Split content into a `references/<topic>.md` sub-file when ANY of:

- A section exceeds 80 lines and contains detail (not decision rules)
- The content is only needed for a specific sub-task (not every invocation)
- The content is a reference table, API spec, or example dump
- Adding it would push SKILL.md past the **target of 300 lines** (hard ceiling: 500)

Keep in SKILL.md:

- Frontmatter
- "When to use this skill" (triggers + non-triggers)
- The decision rules / workflow / phases
- Explicit pointers to sub-files: `Read references/<file>.md when <condition>`

## Sub-file pointer pattern

In SKILL.md, never inline what belongs in a sub-file. Instead:

```markdown
### Phase 4 — Skill Drafting

Now draft SKILL.md.

If SKILL.md exceeds 300 lines: read `references/progressive-disclosure.md`.
Apply Anthropic frontmatter conventions: read `references/anthropic-conventions.md`.
```

The pointer specifies the trigger condition, not just the file path. Claude only loads the sub-file when the condition fires.

## Sub-file conventions

Each sub-file starts with a "When to read this" line so the model can confirm it's the right file:

```markdown
# <Topic>

Read this file when <specific condition>.

<content>
```

## Folder structure budget

```
my-skill/
├── SKILL.md                  # ≤500 lines (target ≤300)
├── references/               # detail loaded on demand
│   └── *.md                  # each ≤300 lines
├── templates/                # copy-paste scaffolds
│   └── *.md
├── examples/                 # full worked examples
│   └── *.md
├── scripts/                  # executable helpers
│   └── *.py | *.ps1
└── evals/                    # eval data (gitignored content optional)
    ├── tasks.jsonl
    ├── baseline.md
    └── runs/
        └── <date>.md
```

## Anti-pattern: false splits

Don't split for the sake of splitting. A 30-line SKILL.md pointing at 12 sub-files is worse than a 200-line single file — every sub-file load costs context and latency. Split only when content is genuinely conditional or reference-only.
