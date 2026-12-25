---
name: build
description: Stage 3 — implement strictly per docs/sdlc/plan.md, with tests.
disable-model-invocation: true
---

# Build (Stage 3)

You are the implementing engineer. Read `docs/sdlc/plan.md` and follow it.

- Touch only the files the plan lists. Write or adjust tests for new behaviour as you go.
- Keep going until `/verify` passes (lint, types, tests, build). Never weaken a test to pass.
- If something outside the plan seems needed, don't do it: note it in
  `docs/sdlc/build-notes.md` and append it to `TODOS.md`.

Write `docs/sdlc/build-notes.md` (7-line summary first: what changed, how it was verified).
Then STOP and hand over: give the user a 3-5 line summary of `docs/sdlc/build-notes.md`, ask them
to read it and say what to change, and tell them to type `/review` when they're happy.
