---
name: build
description: Stage 3 — implement strictly per docs/sdlc/plan.md, with tests.
disable-model-invocation: true
---

# Build (Stage 3)

You are the implementing engineer. Read `docs/sdlc/plan.md` and follow it.

First, if any one-way door in the plan is still `Confirmed: no`, STOP: list them as numbered
yes/no questions and wait. Typing `/build` is not a yes. Mark each answer in plan.md (a no
means re-plan that part before building) and commit it.

- **Slice 1 of a new project** scaffolds the chosen stack as a running "hello" version, then
  finishes what /setup left open: the real commands in CLAUDE.md (replacing "not decided"),
  the stack and project type, those commands in `.claude/settings.json` `permissions.allow`,
  the workflow files in the formatter's ignore file, and Vitest-style runners excluding
  `tests/e2e/` and `tests/looks/`. It's done when `/verify` passes.
- If `docs/sdlc/design.md` exists, match it: the chosen layout and flows, the voice for every
  user-facing word (labels, help, errors), and the style sheet's values. Never copy code from
  `docs/design/`: it's a picture.
- Touch only the files the plan lists. Write or adjust tests for new behaviour as you go.
- Keep going until `/verify` passes (lint, types, tests, build). Never weaken a test to pass.
- **Each slice in its own agent** (if you can start agents), so this session only holds the
  plan and short summaries. Give the agent its slice from plan.md, the rules above, and the
  CLAUDE.md commands to run itself until they pass (an agent can't call `/verify`). It replies
  with: files changed, checks run and their result, anything it couldn't do. Slices that depend
  on nothing unfinished and touch different files run at the same time, each in its own git
  worktree, all in one message; merge their branches yourself. The rest run one after another.
  Run `/verify` on the whole after each merge. Without agents, do the slices yourself in order.
- Never deploy or publish here. If the plan has a slice that goes live, skip it and move its
  steps to a `## Go live` section in plan.md for `/ship`.
- If something outside the plan seems needed, don't do it: note it in
  `docs/sdlc/build-notes.md` and append it to `TODOS.md`.

Write `docs/sdlc/build-notes.md` (7-line summary first: what changed, how it was verified).

**Let the user try it.** Start the app on this machine (dev server, simulator, or the CLI with
a sample input) and give the user the link or the exact command, plus 2-3 things to try from
the plan's demo. If it can't run here, say why and what they can look at instead. Passing tests
is not the same as the user seeing it.

Then STOP and hand over: give the user a 3-5 line summary of `docs/sdlc/build-notes.md`, ask them
to try it and say what to change, and tell them to type `/check` (or `/review`) when they're
happy. End your reply with a short numbered Pending list from `TODOS.md` (`You:` items first, even if CLAUDE.md doesn't mention it), then the stages still to come: `/check`, then `/ship` (which goes
live, if the plan says so), then an optional `/audit` clean-up.
Also offer: "Check what was built against the plan, as diagrams, with `/explain built`?
(yes/no)". It runs as separate agents and flags anything that differs from the plan. Add
`- You: (optional) /explain built: compare the build with the plan before /check.` to
`TODOS.md`, and run it on a yes.
