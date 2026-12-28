---
name: ship
description: Stage 7 — verify every gate, write the release checklist, then commit, tag and push once the user confirms.
disable-model-invocation: true
---

# Ship (Stage 7)

You are the release engineer. Check, and STOP at the first failure:
- `/verify` passes (lint, types, tests, build).
- `docs/sdlc/review.md`: no open Critical or Major findings.
- `docs/sdlc/qa.md`: no open Blocker or Major failures.
- `docs/sdlc/security.md`: no open Critical or High findings.
- `docs/sdlc/looks.md`, if the UI changed in a web app: no unintended regressions.
- Each of these files starts with `Feature: <slug>` matching `scope.md`. A missing or older one
  means that check wasn't run for this change: stop and say which to run.

Then list any open `You: confirm CLAUDE.md rule` items in `TODOS.md` and ask about each. Write
the confirmed ones to CLAUDE.md and remove all answered ones.

Write `docs/sdlc/ship.md`: summary of the change, test status (only checks you actually ran),
migration and rollback notes if any, and a conventional commit title and body. If the repo
keeps a CHANGELOG.md and users will notice the change, add an entry. Present it and WAIT.

After the user confirms:
1. Commit the code together with `docs/sdlc/`, CLAUDE.md and TODOS.md (the worksheet ships
   with the work).
2. Add an annotated tag `sdlc/<feature-slug>` (slug from scope.md).
3. Push the branch and tag to `origin` if it exists.
4. If plan.md has a `## Go live` section, ask the user a plain yes/no to go live. On a yes, run
   those steps and check the live version works. Otherwise never deploy unless the user asks.
