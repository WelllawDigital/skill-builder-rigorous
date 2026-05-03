# skill-builder-rigorous

A Claude Code skill that helps you build other Claude Code skills — rigorously. It refuses to write skill content without real evidence of agent failures, walks you through 6 mandatory phases, and enforces hard pass thresholds before shipping.

## Quickstart

This skill auto-loads when its description matches your prompt. To trigger it, say something like:

- "Help me een skill schrijven voor [X]"
- "Mijn agent doet [X] verkeerd, ik wil een skill maken"
- "Review mijn SKILL.md"

To scaffold a fresh skill folder manually:

```powershell
python "$env:USERPROFILE\.claude\skills\skill-builder-rigorous\scripts\scaffold_skill.py" my-new-skill
```

## Folder layout

```
skill-builder-rigorous/
├── SKILL.md                     # Orchestrator — auto-loaded by Claude
├── references/                  # Sub-files loaded on demand
│   ├── trigger-design.md        # How to write killer description fields
│   ├── eval-first-workflow.md   # The 6-phase mandatory workflow
│   ├── anti-patterns.md         # 12 failure modes to block
│   ├── anthropic-conventions.md # Verified Anthropic frontmatter rules
│   └── progressive-disclosure.md # When and how to split sub-files
├── templates/                   # Copy these when building a new skill
│   ├── skill-skeleton.md
│   ├── eval-task-template.jsonl
│   ├── trigger-test-template.md
│   └── reference-subfile-template.md
├── examples/                    # End-to-end example skills
│   ├── 01-fireflies-meeting-summarizer.md
│   ├── 02-vercel-deploy-checker.md
│   └── 03-google-workspace-oauth-setup.md
└── scripts/
    ├── scaffold_skill.py        # Create new skill folder from templates
    └── run_trigger_eval.py      # Validate trigger description + evals

# Note: this meta-skill has no evals/ folder of its own.
# scaffold_skill.py creates evals/ inside each NEW skill it scaffolds.
```

## Meta-skill paradox (honest disclosure)

This skill enforces a Phase 0 Evidence Gate on every skill it builds — but cannot pass that gate itself. Meta-skills are recursive: building "the skill that builds skills" from real failure transcripts would require a corpus of failed skill-building attempts, which Rob doesn't have. We've been transparent about this: it's the one credibility hole. The defense is that the workflow it teaches IS evidence-based (drawn from SkillsBench / SWSkillsBench research), even if the meta-skill itself is not.

When you use this skill on a real domain (Vercel deploys, Dutch contracts, etc.), the evidence gate WILL apply.

## Why this is stricter than Anthropic's `skill-creator`

| Aspect | Anthropic skill-creator | skill-builder-rigorous |
|---|---|---|
| Evidence required | optional | mandatory (3+ transcripts) |
| Eval threshold | none stated | ≥90% AND ≥30pp over baseline |
| Trigger threshold | none stated | ≥18/20, zero off-topic FP |
| Refuses to proceed | no | yes (Phase 0 gate) |

Use Anthropic's for quick prototyping. Use this one for skills that ship.

## Install

```powershell
cd "$env:USERPROFILE\.claude\skills"
git clone https://github.com/WelllawDigital/skill-builder-rigorous.git
```

Claude Code auto-discovers skills in `~/.claude/skills/`. Restart Claude Code after cloning.

## Research basis

- SkillsBench / SWSkillsBench: 4 of 5 skills give zero improvement; some make agents worse
- LLM-generated skills (model writing its own onboarding) are generally not helpful
- Skills with executable code triple pass rates over text-only
- Sharp, version-specific triggers + descriptions are the #1 lever

## License

MIT — see [LICENSE](LICENSE).
