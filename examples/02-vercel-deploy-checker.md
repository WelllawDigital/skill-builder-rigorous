# Example 2 — vercel-deploy-checker (medium with sub-files)

Demonstrates: structured failure taxonomy, version-specific stack, executable command, sub-file reference.

```markdown
---
name: vercel-deploy-checker
description: Use after a Vercel deploy or when Rob says "check laatste deploy", "waarom faalt deploy", "vercel build logs". Triggers when a deployment URL (*.vercel.app) is mentioned or after `mcp__vercel__deploy_to_vercel` returns. Targets Next.js 15 / Vite 5 projects on Vercel.
license: MIT
version: 1.0.0
---

# Vercel Deploy Checker

Stack: Vercel MCP, Node 20 runtime, Next.js 15 / Vite 5 projects.

## Procedure

1. Resolve deployment: if user gave URL → `mcp__vercel__get_deployment`. Else → `mcp__vercel__list_deployments` (limit 1, current project).
2. If `state == "ERROR"` or `"CANCELED"`: `mcp__vercel__get_deployment_build_logs`.
3. If `state == "READY"` but Rob mentioned a runtime issue: `mcp__vercel__get_runtime_logs` (laatste 15 min).
4. Classify failure into one bucket:

| Bucket | Signaal in logs |
|---|---|
| `BUILD_TIMEOUT` | "Build exceeded maximum duration" |
| `MISSING_ENV` | "process.env.X is undefined" / "Environment Variable ... not set" |
| `TYPE_ERROR` | "Type error:" / "TS2" / "TS7" |
| `DEP_RESOLUTION` | "ERR_PNPM" / "Cannot find module" |
| `RUNTIME_500` | 500 in runtime logs, no build error |
| `UNKNOWN` | geen match |

5. Report in NL met: bucket, top-3 logregels (verbatim), voorgestelde fix, link naar deployment.
6. Voor diepe analyse van `TYPE_ERROR` bucket: zie `references/typescript-deploy-failures.md`.

## Voorbeeldcommando

```powershell
# Rob kan handmatig triggeren:
claude "check laatste deploy van welllaw-portal"
```
```

## Why this example demonstrates good practice

- Version-specific stack tuple (Next.js 15, Node 20, Vite 5) in body and trigger context
- Structured failure taxonomy table — concrete signals, not "look for errors"
- Embodies the **executable-code + procedural specificity** findings
- Sub-file pointer (`references/typescript-deploy-failures.md`) = correct progressive disclosure
