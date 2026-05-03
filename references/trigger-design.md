# Trigger Design — schrijf descriptions die exact op het juiste moment vuren

The `description:` field is the ONLY thing the model sees before deciding to load your skill. Treat it as a classifier prompt, not marketing copy.

## 1. The Trigger Description Formula

Fill this exact template (1-3 sentences, max ~50 words for the lead):

```
Use this skill when the user <VERBS: creates|edits|debugs|reviews|deploys|drafts>
<DOMAIN OBJECT: ESQL query|Vercel deployment|Dutch NDA>
involving <SPECIFIC TECH/VERSION/CONTEXT: Elasticsearch 8.x|Next.js on Vercel|Nederlands recht, art. 7:610 BW>.

Triggers on prompts like:
  - "<concreet voorbeeldprompt 1>"
  - "<concreet voorbeeldprompt 2>"
  - "<concreet voorbeeldprompt 3>"
  - "<concreet voorbeeldprompt 4>"

Does NOT trigger on:
  - "<naburig-maar-fout voorbeeld 1>"
  - "<naburig-maar-fout voorbeeld 2>"
```

Rules:

- Name the domain object literally (e.g. "ESQL", not "queries")
- Verbs must match what the skill actually does
- Example prompts are REAL user sentences, not abstractions
- False-positive examples are the nearest neighbors (SQL vs ESQL, Netlify vs Vercel)

## 2. The 20-Prompt Trigger Test

Before shipping:

```
1. Write 20 test prompts:
     - 12 true-positives  (vary phrasing, language, length, explicit/implicit)
     - 6  near-miss true-negatives (same domain, different tool/version)
     - 2  totally off-topic true-negatives
2. Start a clean Claude session with only this skill installed.
3. Paste prompts one by one. Record: did the skill trigger? (yes/no)
4. Score = correct decisions / 20.

Pass:   ≥18/20  AND  zero off-topic false positives
Soft:   16-17/20 → patch description, re-test
Fail:   ≤15/20  → rewrite description from scratch

Failure analysis:
  - False negatives → add missing verbs/synonyms or example prompts
  - False positives → add explicit "Does NOT trigger on" line
                      or make domain object more specific
```

Automate this with `scripts/run_trigger_eval.py` and `templates/trigger-test-template.md`.

## 3. Before / After examples

**ESQL**

- Before: `Helps with database queries.`
- After: `Use this skill when the user writes, debugs or optimizes ESQL queries against Elasticsearch 8.x. Triggers on: "schrijf een ESQL query voor logs van vandaag", "waarom faalt mijn FROM logs | STATS". Does NOT trigger on: plain SQL, KQL, or Lucene queries.`
- Rationale: ESQL is not SQL — explicit exclusion prevents wrong load on MySQL questions.

**Vercel deploys**

- Before: `For deploying apps.`
- After: `Use this skill when the user deploys, rolls back, or debugs a Next.js 15 project on Vercel (incl. preview URLs, env vars, build logs). Triggers on: "deploy naar productie", "mijn Vercel build faalt op build step". Does NOT trigger on: Netlify, Cloudflare Pages, or local "next dev".`
- Rationale: Names platform + framework + concrete artifacts (preview URLs, build logs) so the model recognizes.

**Nederlandse contracten**

- Before: `Legal document helper.`
- After: `Use this skill when the user drafts or reviews Nederlandstalige juridische contracten naar Nederlands recht (NDA, arbeidsovereenkomst, SaaS-overeenkomst). Triggers on: "stel een NDA op tussen twee BV's", "check deze arbeidsovereenkomst op art. 7:610 BW". Does NOT trigger on: Belgisch/Engels recht, or general legal explanations without a document.`
- Rationale: Language + jurisdiction + document type prevents skill from loading on US contract law.

## 4. Anti-patterns (avoid)

- Vague verbs: "helps with", "assists", "supports"
- Domain without specification: "documents", "code", "queries"
- Marketing language: "powerful", "comprehensive", "advanced"
- No example prompts — model has to guess how users talk
- No negative bound — leads to false positives on nearest neighbors
- Description >80 words — model loses focus, classifier accuracy drops
