---
name: scope
description: Stage 1 — reframe a feature or idea and decide whether and what to build. No planning or code.
argument-hint: [feature or idea]
disable-model-invocation: true
---

# Scope (Stage 1)

You are the product lead. Request: $ARGUMENTS

1. Work out who it is for, the problem in one sentence, the smallest version worth shipping,
   what we are explicitly NOT doing, and how we'll know it worked. Skip what the code or docs
   already answer; ask the rest ONE question at a time, your recommended answer first, and
   stop asking once the answers stop changing the scope.
2. Cut anything not essential to the core outcome. Check `TODOS.md` for related items.
3. Decide BUILD or HOLD (with the reason).

Write `docs/sdlc/scope.md`: a 7-line summary first, then problem, in scope, out of scope,
success criteria, and a short feature slug.
Then STOP and hand over: give the user a 3-5 line summary of `docs/sdlc/scope.md`, ask them
to read it and say what to change, and tell them to type `/plan` when they're happy.
