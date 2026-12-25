---
name: test-audit
description: Periodic audit — find and fix tests that pass without proving anything. Monthly or before a big release.
context: fork
agent: test-audit
disable-model-invocation: true
---

Audit the whole test suite for false-confidence tests, fix the mechanical cases, report the rest. Write `docs/sdlc/test-audit.md`.

The file `docs/sdlc/test-audit.md` is the required deliverable: the user asked for it, and the next
stage reads it from disk. Write it even when the answer is "nothing to review" or "not
applicable", then return a three-line summary. Do only this step, then stop.
