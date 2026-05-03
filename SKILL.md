---
name: skill-builder-rigorous
description: Use when the user wants to create, refactor, or harden a Claude Code skill — but ONLY after they have evidence (3+ real failure transcripts) of an actual agent failure to address. Refuses to write skill content from imagined needs. Triggers on prompts like "help me een skill schrijven voor X", "mijn agent doet X verkeerd, ik wil daar een skill voor", "review mijn SKILL.md", "check of mijn skill triggert", "refactor deze skill, te lang of te vaag". Does NOT trigger on "wat is een Claude skill" (uitleg), "lijst mijn skills" (listing), MCP-server authoring, or slash-command authoring (separate concerns).
license: MIT
version: 1.0.0
metadata:
  author: Rudolf for Rob
---

# skill-builder-rigorous

An evidence-first Claude Code skill builder. Refuses to write skill content without proof of real agent failures. Intentionally stricter than Anthropic's stock `skill-creator`.

## Why this exists

Research (SkillsBench / SWSkillsBench) found:

- 4 of 5 agent skills give zero improvement; some make agents WORSE
- LLM-generated skills (model writing its own onboarding) are generally not helpful
- What works: focused, specific, evidence-based, executable code, version-aware, sharp triggers
- A small model (Haiku) with a well-written skill can beat a frontier model without one

This skill enforces that discipline through hard gates.

## When to use this skill

ACTIVATE on user prompts like:

- "Help me een skill schrijven voor <X>"
- "Mijn agent doet <X> telkens verkeerd, ik wil een skill maken"
- "Review mijn SKILL.md"
- "Check of mijn skill goed triggert"
- "Refactor deze skill — te lang of te vaag"

DO NOT activate on:

- "Wat is een Claude skill?" (just an explanation)
- "Lijst mijn skills" (listing operation)
- "Bouw een MCP server" (different concern)
- "Maak een slash command" (different concern)

## The 6-phase workflow (no skipping)

The user is walked through 6 sequential phases. The skill must REFUSE to advance if the prior phase's deliverable is missing.

### Phase 0 — Evidence Gate

Before anything else, present this verbatim to the user:

```
Voor ik je help een skill bouwen, heb ik bewijs nodig dat de agent ECHT faalt op deze taak.

Lever AL het volgende:
1. Plak 3+ echte prompts waarop de agent fout ging.
2. Per prompt: wat produceerde hij, wat wilde je?
3. Welke periode / hoeveel pogingen dekt dit?
4. Is dit een knowledge gap, behavior gap, of tool-use gap?

"Ik wil een skill voor X" zonder transcripten is geen reden — dat produceert
een hallucinatie-skill. Onderzoek: 4 op 5 zulke skills doen niets of erger.
```

STOP and refuse if the user supplies hypothetical examples or fewer than 3 transcripts. Full procedure: read `references/eval-first-workflow.md` § Phase 0.

### Phase 1 — Pattern Extraction

Cluster the failures with the user. Force naming of 1-3 root causes as single sentences. Reject vague labels like "bad reasoning."

A root cause that explains only one failure is not a root cause yet — go gather more data.

Full procedure: `references/eval-first-workflow.md` § Phase 1.

### Phase 2 — Eval Task Authoring (BEFORE skill body)

Have the user write 5-10 concrete eval prompts in `evals/tasks.jsonl` BEFORE writing any skill body. Each entry must follow `templates/eval-task-template.jsonl`. Record baseline pass rate (without skill loaded) in `evals/baseline.md`.

If baseline ≥80%, ask the user whether a skill is even the right intervention — a prompt tweak or system instruction may suffice.

Full procedure: `references/eval-first-workflow.md` § Phase 2.

### Phase 3 — Trigger Description Design

BEFORE writing skill body, design the description field. The description is the ONLY signal Claude sees when deciding whether to load the skill — it is a classifier prompt, not marketing copy.

Read `references/trigger-design.md` for the formula and 3 worked rewrites.

Use template `templates/skill-skeleton.md` for the SKILL.md scaffold.

### Phase 4 — Skill Drafting

Now draft SKILL.md. Hard rules:

- Each section MUST map to a Phase 1 root cause. If a section has no root cause, delete it.
- Apply Anthropic frontmatter conventions: `references/anthropic-conventions.md`
- If SKILL.md exceeds 300 lines, split sub-files: `references/progressive-disclosure.md`
- Use ONLY examples drawn from real Phase 0 transcripts, never invented ones
- Version-specific stack tuple required (e.g. "Next.js 15 + Node 20 + TS 5", not "Node project")
- 1+ executable code block per non-trivial instruction (research: triples pass rates)

### Phase 5 — Validation Loop

Two parallel tests must pass before shipping:

**5a — Eval pass rate:**

```powershell
$env:ANTHROPIC_API_KEY = "..."
python scripts/run_trigger_eval.py "$env:USERPROFILE\.claude\skills\<skill-name>"
```

Threshold: pass rate ≥90% AND ≥30 percentage points better than baseline.

**5b — 20-prompt trigger test:**

Run the same script (it covers both eval and trigger tests). Threshold: ≥18/20 correct trigger decisions AND zero off-topic false positives.

If either threshold fails, return to the indicated phase. DO NOT relax the thresholds — that defeats the entire skill.

Full procedure: `references/eval-first-workflow.md` § Phase 4 + § Phase 5; trigger test details in `references/trigger-design.md` § "20-Prompt Trigger Test".

## Anti-patterns to block

Read `references/anti-patterns.md` line-by-line BEFORE shipping any skill. Top blockers (12 in the reference file):

- Vague trigger description ("helps with documents")
- Bloated SKILL.md (>500 lines)
- Version-agnostic scope ("React project" not "React 18 + TS 5 + Vite")
- Fortune-cookie guidance ("follow best practices")
- Text-only with no executable code example
- LLM-hallucinated onboarding (no real failure transcripts)
- Trigger collision with base model (skill reiterates what Claude already does correctly)
- Missing negative examples (only "do", no "don't")
- Context-dump anti-pattern (full API docs inlined)

## Worked examples

For end-to-end examples of skills built this way:

- `examples/01-fireflies-meeting-summarizer.md` — small/simple skill
- `examples/02-vercel-deploy-checker.md` — medium skill with sub-files
- `examples/03-google-workspace-oauth-setup.md` — domain-knowledge skill

Each example demonstrates which research finding it embodies (specificity / executable code / sharp trigger / version awareness).

## Quickstart

Scaffold a fresh skill folder under `~/.claude/skills/<name>/` (Windows: `C:\Users\<user>\.claude\skills\<name>\`):

```powershell
python "$env:USERPROFILE\.claude\skills\skill-builder-rigorous\scripts\scaffold_skill.py" <skill-name>
```

This creates the folder structure, copies templates, and writes a TODO at the top of SKILL.md pointing at Phase 0.

## Definition of done — full ship checklist

A skill is shippable only when ALL of these are true:

- [ ] 3+ real failure transcripts captured in `evals/baseline.md`
- [ ] 5+ eval tasks in `evals/tasks.jsonl`, each with binary or rubric-scorable success criterion
- [ ] Baseline pass rate measured and recorded
- [ ] Every SKILL.md section maps to a named Phase 1 root cause
- [ ] SKILL.md ≤500 lines
- [ ] Description names ≥3 trigger prompts AND ≥2 explicit non-trigger prompts
- [ ] ≥1 executable code block per non-trivial instruction
- [ ] Trigger test ≥18/20 correct, zero off-topic false positives
- [ ] Eval pass rate ≥90% with skill loaded, ≥30pp above baseline
- [ ] Anti-pattern checklist (`references/anti-patterns.md`) reviewed line-by-line
- [ ] Version-specific stack tuple in frontmatter or first heading

## Troubleshooting

**Skill never triggers** → description too generic; add concrete user-prompt examples; make domain object more specific (e.g. "ESQL queries against Elasticsearch 8.x" not "queries").

**Skill triggers on unrelated prompts** → add explicit "Does NOT trigger on:" lines for nearest neighbors (e.g. SQL vs ESQL, Netlify vs Vercel); tighten domain object naming.

**Skill triggers but doesn't improve outcomes** → sections probably don't map to real root causes; return to Phase 1 with more transcripts. Likely an LLM-hallucinated skill — verify examples come from REAL transcripts.

**SKILL.md exceeds 500 lines** → split into `references/<topic>.md` sub-files; keep SKILL.md as orchestrator pointing to them only when needed (progressive disclosure).

**Baseline ≥80% already** → consider whether a prompt tweak or system instruction would suffice; skills are for genuine knowledge gaps, not nice-to-haves.
