# Example 1 — fireflies-meeting-summarizer (small/simple)

Demonstrates: sharp trigger, version-specific MCP tool name, structured output template.

```markdown
---
name: fireflies-meeting-summarizer
description: Use when Rob asks to summarize one or more Fireflies meetings in Dutch ("vat vergadering samen", "maak NL-samenvatting van meeting <id>", "Fireflies transcript <id> samenvatten"). Triggers on Fireflies transcript IDs (24-char hex) or URLs like fireflies.ai/view/...
license: MIT
version: 1.0.0
---

# Fireflies Meeting Summarizer (NL)

Stack: Fireflies MCP (`mcp__fireflies__fireflies_get_transcript`) + Claude Code CLI on Windows 11.

## Procedure

1. Extract transcript IDs from user input (regex `[a-f0-9]{24}` or URL path).
2. For each ID, call `mcp__fireflies__fireflies_get_transcript` with that ID.
3. Render output in this exact Dutch template:

```markdown
## <Titel> — <YYYY-MM-DD>
**Deelnemers:** <namen>
**Duur:** <mm:ss>

### Kernpunten
- <max 5 bullets, Nederlands>

### Actiepunten
- [ ] <wie> — <wat> — <deadline of "n.t.b.">

### Open vragen
- <vragen of "geen">
```

4. If multiple IDs: één blok per meeting, gescheiden door `---`.
5. Nooit verzinnen — als veld ontbreekt in transcript, schrijf `onbekend`.

## Voorbeeld

Zie `examples/sample-output.md` voor een ingevulde sample met 2 meetings.
```

## Why this example demonstrates good practice

- Sharp trigger: concrete regex (`[a-f0-9]{24}`) + Dutch phrase examples
- Version-specific MCP tool name (`mcp__fireflies__fireflies_get_transcript`)
- Embodies the **specificity beats generality** finding from SkillsBench
- Embodies the **executable-code rule** (regex patterns + structured template are copy-pasteable)
