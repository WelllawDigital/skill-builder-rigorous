# Eval-First Workflow

This skill refuses to write skill content until the user has produced real error data and a working evaluation harness. Friction is intentional. Skills built from imagined failures encode the model's hallucinations, not the user's actual gaps.

The phase numbering matches `SKILL.md` exactly. Six phases, no skipping.

## Phase 0 — Evidence Gate (Refuse to proceed without proof)

Ask the user, verbatim:

```
Voor ik een skill help bouwen, heb ik bewijs nodig dat de agent ECHT faalt op deze taak.

Lever AL het volgende:
1. Plak 3+ echte prompts waarop de agent fout ging.
2. Per prompt: wat produceerde hij, wat wilde je?
3. Welke periode / hoeveel pogingen dekt dit?
4. Is dit een knowledge gap, behavior gap, of tool-use gap?

Ik proceed niet op "ik wil een skill voor X" alleen.
```

STOP if the user supplies hypothetical examples, fewer than 3 transcripts, or only describes the desired behavior. Respond:

```
Kan nog niet helpen. Ga de agent 3-5 keer extra runnen op deze taak, leg de
failures verbatim vast, en kom terug. Geanticipeerde fouten produceren
nutteloze skills.
```

## Phase 1 — Pattern Extraction

Cluster the failures with the user. Ask:

```
Kijkend naar deze N failures samen, wat is de GEDEELDE root cause?
Stel 1-3 onderliggende gaps voor. Voor elk: cite welke transcripten hem
ondersteunen.
Een root cause die maar één failure verklaart is nog geen root cause —
ga meer data verzamelen.
```

Force the user to name each root cause as a single sentence. Reject vague labels like "bad reasoning."

## Phase 2 — Eval Task Authoring (BEFORE any skill body)

Have the user write 5-10 concrete eval prompts in `evals/tasks.jsonl`, one per line:

```json
{"id":"e01","prompt":"<exact user prompt>","expect":"<observable success criterion>","root_cause":"<which Phase 1 cause this exercises>","notes":"<optional source transcript ID>"}
```

Prompts must:

- Be runnable verbatim against the agent
- Have a binary or rubric-scorable success criterion (no "good output")
- Cover every root cause from Phase 1 at least twice

Also create `evals/baseline.md` recording the current pass rate WITHOUT the skill loaded. If baseline is already ≥80%, ask:

```
Baseline is hoog. Weet je zeker dat een skill de juiste interventie is?
Overweeg een prompt tweak of system instruction in plaats daarvan.
```

## Phase 3 — Trigger Description Design

BEFORE writing any skill body, design the `description:` field. The description is the ONLY signal Claude sees when deciding whether to load the skill — it's a classifier prompt, not marketing copy.

Read `references/trigger-design.md` for the formula and 3 worked rewrites. Then:

1. Fill in the description using the formula (verbs + domain object + specific tech/version + 3-5 trigger examples + 2-3 non-trigger examples)
2. Validate with the 20-prompt trigger test (Phase 5b)
3. Iterate the description until it passes ≥18/20 with zero off-topic false positives

A skill with a perfect body but a vague description is dead code — it never loads.

## Phase 4 — Skill Drafting

Now draft `SKILL.md`. Each section must map to a named root cause from Phase 1. If a section has no root cause, delete it. Keep examples drawn from the real transcripts in Phase 0, not invented ones.

- Apply `references/anthropic-conventions.md` for frontmatter
- If SKILL.md exceeds 300 lines, apply `references/progressive-disclosure.md`
- Apply `references/anti-patterns.md` line-by-line before considering the draft done
- Use ONLY examples from real Phase 0 transcripts — never invented ones

## Phase 5 — Validation Loop (eval + trigger, both must pass)

Two parallel tests. Both must pass before shipping.

### 5a — Eval pass rate

Run `evals/tasks.jsonl` against the agent with the new skill loaded. Record pass rate in `evals/runs/<date>.md`.

Threshold: pass rate ≥90% AND improvement over baseline ≥30 percentage points. Otherwise:

```
Pass rate <X>%. Below threshold. Options:
  (a) Revise the skill targeting the failed eval IDs: <list>.
  (b) The failures reveal a NEW root cause — return to Phase 1.
  (c) Add more eval coverage and re-run.
Pick one. I will not ship below 90%.
```

### 5b — 20-prompt trigger test

Run:

```powershell
$env:ANTHROPIC_API_KEY = "..."
python "$env:USERPROFILE\.claude\skills\skill-builder-rigorous\scripts\run_trigger_eval.py" "$env:USERPROFILE\.claude\skills\<skill-name>"
```

Threshold: ≥18/20 correct AND zero off-topic false positives. On failure: revise the description per `references/trigger-design.md` § "20-Prompt Trigger Test".

Iterate. Do not relax the thresholds.
