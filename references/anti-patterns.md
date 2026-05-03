# Failure modes the skills-creator must block

Each entry: smell + block mechanism.

- **Vague trigger description** — Smell: "helps with documents", "assists with various tasks". Block: refuse until description names ≥2 concrete user-prompt phrasings that should trigger and ≥1 that shouldn't.

- **Bloated SKILL.md** — Smell: SKILL.md exceeds 500 lines, repeats context the model already has. Block: hard line-count gate at 500; auto-flag sections >80 lines and demand split into referenced files or deletion.

- **Version-agnostic scope** — Smell: "React project", "Python tooling". Block: require explicit stack tuple (framework + major version + build tool + language) in frontmatter; reject bare technology names.

- **LLM-hallucinated onboarding** — Smell: skill drafted from "what would be useful" instead of logged failures. Block: require user to paste ≥2 real transcripts/error traces the skill addresses; refuse without them.

- **Fortune-cookie guidance** — Smell: "follow best practices", "write clean code", "consider edge cases". Block: regex-reject a banned-phrase list; every imperative must name a specific API, flag, file, or command.

- **Text-only with no executable example** — Smell: prose explanations, zero runnable snippets. Block: require ≥1 copy-pasteable code block per non-trivial instruction; reject skills whose code-fence ratio is below threshold.

- **Overlapping/redundant skill** — Smell: duplicates an existing skill's trigger surface. Block: scan existing skills directory, diff descriptions, refuse if cosine/keyword overlap is high without explicit deprecation of the older one.

- **Broad generalist scope** — Smell: one skill covering "frontend development" or "data work". Block: enforce single-domain rule — if the skill answers >3 distinct user intents, force a split.

- **Context-dump anti-pattern** — Smell: pasted docs, full API references, changelogs inlined. Block: move reference material to sibling files loaded on demand; SKILL.md keeps only decision rules and triggers.

- **Missing negative examples** — Smell: only shows what to do, never what not to do. Block: require a "Don't" section with ≥2 concrete wrong-output samples drawn from the supplied failure transcripts.

- **Untested skill shipped** — Smell: no evidence it actually changes behavior. Block: require before/after transcript on ≥1 real prompt showing measurable improvement; otherwise mark as draft, not active.

- **Trigger collision with base model** — Smell: skill reiterates things Claude already does correctly unprompted. Block: dry-run the trigger prompts against base model first; if base output already passes, reject as zero-value.

## Banned phrases (regex reject in SKILL.md body)

- `(?i)follow best practices`
- `(?i)write clean code`
- `(?i)consider edge cases`
- `(?i)use appropriate`
- `(?i)as needed`
- `(?i)where applicable`
- `(?i)be sure to`
- `(?i)make sure to`

If you find yourself wanting one of these, you don't actually have specific guidance — go find the concrete API/flag/file/command instead.
