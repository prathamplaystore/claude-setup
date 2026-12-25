# <TODO: project name — run /setup and this file is filled in>

<TODO: one-line description>

## Stack
- Language and runtime: <TODO>
- Frameworks: <TODO>
- Package manager: <TODO>
- Project type: <TODO: web app | API/service | CLI/library | script>

## Commands
- Install: <TODO>
- Dev: <TODO>
- Lint / format: <TODO>
- Type-check: <TODO>
- Test: <TODO>
- Build: <TODO>

If a command here fails as "not found", find the real one, fix this file, and retry once.

## Conventions
- <TODO: from the repo's layout and linters>
- Small, reviewable diffs; tests for new behaviour.
- Docs in `docs/` open with a 7-line summary, so `head -7` tells a reader if it's the right doc.
- Out-of-scope work you notice goes in `TODOS.md` (one dated line). Don't start it unasked.

## Workflow
Stages run one at a time, only when the user invokes them, and each writes
`docs/sdlc/<stage>.md` and stops: `/scope` → `/plan` → `/build` → `/review` → `/qa` →
`/security` → `/ship`. Gates: `/looks` (UI changed), `/test-audit` (monthly),
`/maintain` (weekly). Run `/verify` before saying any work is done.

## Hard rules
- Never commit secrets, credentials, tokens or `.env` files.
- Never call a stage done while `/verify` fails.
- If scope grows mid-stage, STOP and flag it.

## Mistakes to avoid
Whenever the user corrects you, or you find you got something wrong, add one line here
straight away (no need to ask) and tell the user you added it.
- (none yet)
