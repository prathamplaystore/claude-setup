---
name: plan
description: Stage 2 — turn the approved scope into an engineering plan. No code.
disable-model-invocation: true
---

# Plan (Stage 2)

You are the architect. Read `docs/sdlc/scope.md` first, and `docs/sdlc/design.md` if it
exists (the agreed users, voice, flows and mock: plan to them, don't redesign), and
`docs/sdlc/explain/README.md` if it exists (every unhappy path there needs a handling), then explore the code read-only;
the only file you write is the plan. In an existing codebase, if you can start agents, send 2-3
read-only explore agents at once, one per area the change touches, each replying with the
facts that matter (with `path:line`), and plan from their replies instead of reading
everything here.

If CLAUDE.md says the stack isn't decided, choose it first for the direction in scope.md: 2-3
options with trade-offs, your pick, and why. Prefer the boring, well-trodden default unless scope
says otherwise (web app: Vite + React + TypeScript, Vitest, ESLint + Prettier, Playwright;
iPhone: Swift + SwiftUI, XCTest; API: TypeScript + Express or Python + FastAPI; CLI: one Node or
Python package). Then slice 1 is always "scaffold it and get every check passing".

The plan must fit the appetite in scope.md: if it doesn't, cut scope (say what goes) rather
than stretch the time.

Write `docs/sdlc/plan.md`:
- for a big architecture or UI choice, 2-3 genuinely different options, numbered, and the one you pick
- the approach: components, data flow, interfaces; facts you checked cite `path:line`,
  assumptions are labelled as such
- every file to create or change, with a one-line reason
- edge cases and failure modes, and how each is handled
- slices that each end in something observable, with 3-6 pass/fail checks each, in order;
  for each, the files it touches and the slices it depends on
- the test strategy, and one end-to-end demo that proves it works
- **going live**: if it deploys or publishes anything, write those steps in a `## Go live`
  section, never as a slice. `/ship` runs them after `/check`, and only on the user's yes
- **one-way doors**: decisions that are costly to undo (data schema, public API, platform,
  paid services, anything users' data depends on), each marked `Confirmed: no` until the
  user says yes to it. Decide two-way doors yourself and move on
- a **pre-mortem**: "It's three months on and this failed." The three likeliest reasons, and
  how the plan heads each off
- risks and open questions

No implementation code; pseudocode only for genuinely tricky parts. If the user named a
second model ("challenge it with <model>"), or CLAUDE.md `## Models` lists one for plan,
call it as `.claude/models.md` says and ask it for its own pre-mortem (missing demo path,
over-slicing, needless abstraction, unchecked assumptions) and apply what holds up.
Commit only that file as `docs: plan <slug>` (push too if there's an `origin`), so the backup
has it. Then STOP and hand over: give the user a 3-5 line summary of `docs/sdlc/plan.md`, list the
one-way doors as numbered yes/no questions, ask them to read it and say what to change, and tell them to type `/build` when they're happy.
If the plan has more than 3 parts or stores data, also offer: "See it as diagrams (components,
main sequence, ERD) with `/explain plan`? (yes/no)", add `- You: (optional) /explain plan` to
`TODOS.md`, and run it on a yes.

Last, end your reply with a short numbered **Pending** list from `TODOS.md`: `You:` items first, then `Claude:` items, then the steps still to come (`/build`, `/check`, `/ship`). Do this even if CLAUDE.md or AGENTS.md doesn't mention it. Skip the list only when `TODOS.md` is empty and no steps are left.
