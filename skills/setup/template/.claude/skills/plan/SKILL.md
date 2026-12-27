---
name: plan
description: Stage 2 — turn the approved scope into an engineering plan. No code.
disable-model-invocation: true
---

# Plan (Stage 2)

You are the architect. Read `docs/sdlc/scope.md` first, then explore the code read-only;
the only file you write is the plan.

If CLAUDE.md says the stack isn't decided, choose it first for the direction in scope.md: 2-3
options with trade-offs, your pick, and why. Prefer the boring, well-trodden default unless scope
says otherwise (web app: Vite + React + TypeScript, Vitest, ESLint + Prettier, Playwright;
iPhone: Swift + SwiftUI, XCTest; API: TypeScript + Express or Python + FastAPI; CLI: one Node or
Python package). Then slice 1 is always "scaffold it and get every check passing".

Write `docs/sdlc/plan.md`:
- for a big architecture or UI choice, 2-3 genuinely different options and the one you pick
- the approach: components, data flow, interfaces; facts you checked cite `path:line`,
  assumptions are labelled as such
- every file to create or change, with a one-line reason
- edge cases and failure modes, and how each is handled
- slices that each end in something observable, with 3-6 pass/fail checks each, in order;
  for each, the files it touches and the slices it depends on
- the test strategy, and one end-to-end demo that proves it works
- risks and open questions

No implementation code; pseudocode only for genuinely tricky parts. If the user named a
second model ("challenge it with <model>"), ask it for a pre-mortem (missing demo path,
over-slicing, needless abstraction, unchecked assumptions) and apply what holds up.
Then STOP and hand over: give the user a 3-5 line summary of `docs/sdlc/plan.md`, ask them
to read it and say what to change, and tell them to type `/build` when they're happy.
