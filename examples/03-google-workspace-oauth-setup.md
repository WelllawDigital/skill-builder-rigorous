# Example 3 — google-workspace-oauth-setup (domain-knowledge)

Demonstrates: encoded procedural knowledge models often get wrong, exact constants, executable verification script.

```markdown
---
name: google-workspace-oauth-setup
description: Use when Rob says "google" (codewoord), of bij vragen over Google Workspace MCP OAuth, consent screen, redirect URIs, of foutmeldingen `redirect_uri_mismatch` / `access_blocked` / `invalid_client`. Project-id `project-5bb69f55-896b-4247-9d1`, nummer 970528151072.
license: MIT
version: 1.0.0
---

# Google Workspace OAuth Setup (WELLLAW)

Procedurele kennis die LLMs vaak fout doen: OAuth consent screen MOET in `External` + `Testing` staan met Rob's e-mail (`welllawdigital@gmail.com`) als test user, anders `access_blocked: app not verified`.

## Vaste waarden

- Project-id: `project-5bb69f55-896b-4247-9d1`
- Project-nummer: `970528151072`
- Owner email: `welllawdigital@gmail.com`
- Redirect URI voor lokale MCP: `http://localhost:8080/oauth2callback` (poort 8080, NIET 3000)

## Stappen (in volgorde — sla niets over)

1. Console → APIs & Services → OAuth consent screen → User Type `External` → Save.
2. Test users → Add → `welllawdigital@gmail.com`.
3. Scopes → minimaal: `gmail.readonly`, `calendar.events`, `drive.file`.
4. Credentials → Create OAuth client → `Desktop app` (NIET Web — Web vereist verified domain).
5. Download JSON → opslaan als `C:\Users\welll\.config\google-workspace-mcp\client_secret.json`.
6. Eerste run triggert browser-flow; Rob moet bij "Google heeft deze app niet geverifieerd" → Geavanceerd → Doorgaan klikken.

## Verify-script

```powershell
# Controleer of credentials geladen zijn en token geldig is
Test-Path "$env:USERPROFILE\.config\google-workspace-mcp\client_secret.json"
Get-Content "$env:USERPROFILE\.config\google-workspace-mcp\token.json" `
  | ConvertFrom-Json | Select-Object expiry, scopes
```

Bij `redirect_uri_mismatch`: check dat URI in console exact `http://localhost:8080/oauth2callback` is (geen trailing slash).
```

## Why this example demonstrates good practice

- Encodes specifieke procedurele kennis (Desktop app vs Web, poort 8080, exacte URI-string)
- Executable verify-script (PowerShell on Windows) — fits Rob's environment exactly
- Trigger description includes the codeword "google" (a real shorthand Rob and Rudolf use)
- Embodies the **domain knowledge + executable verification** findings — exactly the kind of skill where Haiku-with-skill beats Opus-without
