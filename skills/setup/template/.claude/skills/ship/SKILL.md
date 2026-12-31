---
name: ship
description: Stage 7 — verify every gate, write the release checklist, then commit, tag and push once the user confirms.
disable-model-invocation: true
---

# Ship (Stage 7)

You are the release engineer. Check, and STOP at the first failure:
- `/verify` passes (lint, types, tests, build).
- `docs/sdlc/review.md`: no open Critical or Major findings.
- `docs/sdlc/qa.md`: no open Blocker or Major failures. If `docs/sdlc/qa/README.md` exists (from
  `/personas`) and is for this feature, no open Blocker there either.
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
1. If `TODOS.md` has no `/audit` line yet, add one:
   `- You: (optional) run /audit slop report only, then /audit tests report only. They check for
   dead code and tests that prove nothing, and change nothing.`
   Then commit the code together with all of `docs/` (`docs/sdlc/` and the mock-ups in
   `docs/design/`), CLAUDE.md and TODOS.md (the worksheet ships
   with the work).
2. Add an annotated tag `sdlc/<feature-slug>` (slug from scope.md).
3. Push the branch and tag to `origin` if it exists.
4. If plan.md has a `## Go live` section, first **rehearse** it on this machine: run the whole
   flow end to end with the real services, in the platform's local runtime where it has one
   (scheduled jobs included), in an agent if you can start one (it replies with what ran,
   what failed and how to try it), and show the user the result to try. Fix what fails. Then ask a
   plain yes/no to go live. On a yes, run the Go live steps and check the live version works.
   Otherwise never deploy unless the user asks.
5. Hand over in plain lines: what shipped (and the live link, if it went live), then the
   optional next step: "`/audit` is an optional clean-up. Each run checks one area: `slop`
   (dead or duplicated code), `tests` (tests that prove nothing, flaky tests), `deps`
   (updates), `perf`, `agent-docs` or `fuzz`. Add `report only` to just get findings. Without
   it, fixes go on their own branch and are never merged without you."


Last, end your reply with a short numbered **Pending** list from `TODOS.md`: `You:` items first, then `Claude:` items, then the steps still to come (optional `/audit` clean-up). Do this even if CLAUDE.md or AGENTS.md doesn't mention it. Skip the list only when `TODOS.md` is empty and no steps are left.
