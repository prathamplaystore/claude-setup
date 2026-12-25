---
name: plan
description: Stage 2 — turn the approved scope into an engineering plan. No code.
disable-model-invocation: true
---

# Plan (Stage 2)

You are the architect. Read `docs/sdlc/scope.md` first, then explore the code read-only
(plan mode is ideal for this stage).

Write `docs/sdlc/plan.md`:
- the approach: components, data flow, interfaces
- every file to create or change, with a one-line reason
- edge cases and failure modes, and how each is handled
- the test strategy, and how the result will be verified end to end
- risks and open questions

No implementation code; pseudocode only for genuinely tricky parts. 
Then STOP and hand over: give the user a 3-5 line summary of `docs/sdlc/plan.md`, ask them
to read it and say what to change, and tell them to type `/build` when they're happy.
