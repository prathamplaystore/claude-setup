---
name: security
description: Stage 6 — independent OWASP / STRIDE security audit of the current change, in a fresh context.
context: fork
agent: security
disable-model-invocation: true
---

Audit the current change (`git diff` against the last `sdlc/*` tag or main). Write `docs/sdlc/security.md`.

The file `docs/sdlc/security.md` is the required deliverable: the user asked for it, and the next
stage reads it from disk. Write it even when the answer is "nothing to review" or "not
applicable", then return a three-line summary. Do only this step, then stop.

Second opinion: if the user names another model or agent ("review with sonnet", "also ask
codex"), run that one too, read-only, and merge its findings, marking which found what.
