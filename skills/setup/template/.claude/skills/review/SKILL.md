---
name: review
description: Stage 4 — independent adversarial review of the current diff against the plan, in a fresh context.
context: fork
agent: reviewer
disable-model-invocation: true
---

Review the current diff (`git diff`, plus untracked files) against `docs/sdlc/plan.md`. Write `docs/sdlc/review.md`.

The file `docs/sdlc/review.md` is the required deliverable: the user asked for it, and the next
stage reads it from disk. Write it even when the answer is "nothing to review" or "not
applicable", then return a three-line summary. Do only this step, then stop.

Second opinion: if the user names another model or agent ("review with sonnet", "also ask
codex"), run that one too, read-only, and merge its findings, marking which found what.
