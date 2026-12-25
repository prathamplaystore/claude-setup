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
- Open work lives in `TODOS.md`, each line starting **You:** or **Claude:**. Out-of-scope finds
  go there too; don't start them unasked. When a turn ends with work open, finish with a short
  numbered **Pending** list from it, "You:" items first.

## Workflow
Stages run one at a time, only when the user invokes them, and each writes
`docs/sdlc/<stage>.md` and stops: `/scope` → `/plan` → `/build` → `/review` → `/qa` →
`/security` → `/ship`. Gates: `/looks` (UI changed), `/test-audit` (monthly),
`/maintain` (weekly). Run `/verify` before saying any work is done.
Each step's instructions are in `.claude/skills/<step>/SKILL.md`. Without slash commands, the
user asks by name ("run review") and you follow that file. Without subagents, do review, qa
and security as a separate fresh pass that re-reads the code, and say it wasn't independent.

## Hard rules
- Never commit secrets, credentials, tokens or `.env` files.
- Never call a stage done while `/verify` fails.
- If scope grows mid-stage, STOP and flag it.

## Mistakes to avoid
Rules get here only with the user's OK. When the user corrects you or you spot your own
mistake, add `You: confirm CLAUDE.md rule: <one-line rule>` to `TODOS.md` and ask. On yes,
write it here and remove the to-do; on no, just remove it. One-off denials aren't rules.
- (none yet)
