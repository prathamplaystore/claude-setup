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

Write `docs/sdlc/ship.md`: summary of the change, test status (only checks you actually ran),
migration and rollback notes if any, and a conventional commit title and body. If the repo
keeps a CHANGELOG.md and users will notice the change, add an entry. Present it and WAIT.

After the user confirms:
1. Commit the code together with `docs/sdlc/` (the worksheet ships with the work).
2. Add an annotated tag `sdlc/<feature-slug>` (slug from scope.md).
3. Push the branch and tag to `origin` if it exists. Never deploy unless the user asks.
4. List any open `You: confirm CLAUDE.md rule` items in `TODOS.md` and ask about each. Write
   the confirmed ones to CLAUDE.md, remove all answered ones, and include both in the commit.
