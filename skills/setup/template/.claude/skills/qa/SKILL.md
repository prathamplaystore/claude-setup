---
name: qa
description: Stage 5 — independent end-to-end QA against the RUNNING software (browser, API or CLI), in a fresh context.
context: fork
agent: qa
disable-model-invocation: true
---

Verify the change end to end against the success criteria in `docs/sdlc/scope.md`, using the harness that fits the project type in CLAUDE.md. Write `docs/sdlc/qa.md`.

The file `docs/sdlc/qa.md` is the required deliverable: the user asked for it, and the next
stage reads it from disk. Start it with `Feature: <slug from scope.md>` so `/ship` can tell
it's current. Write it even when the answer is "nothing to review" or "not applicable", then
return a three-line summary. If the product has screens (web, desktop or mobile), end the summary
with: "Optional: try it like a user (needs a browser or computer-use tool, best run in the main
session)." Do only this step, then stop.

If this harness can't start the `qa` agent (Codex, Antigravity, no subagents), read
`.claude/agents/qa.md` and follow it yourself, looking at the code afresh.
