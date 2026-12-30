---
name: review
description: Stage 4 — independent adversarial review of the current diff against the plan, in a fresh context.
context: fork
agent: reviewer
disable-model-invocation: true
---

Review the change: everything since this branch left the default branch (`git diff $(git merge-base HEAD <default-branch>)`, where the default is `main` or `master`), plus untracked files from `git status --short`. On the default branch itself, diff from the last `sdlc/*` tag, against `docs/sdlc/plan.md`. Write `docs/sdlc/review.md`.

The file `docs/sdlc/review.md` is the required deliverable: the user asked for it, and the next
stage reads it from disk. Start it with `Feature: <slug from scope.md>` so `/ship` can tell
it's current. Write it even when the answer is "nothing to review" or "not applicable", then
return a three-line summary. Do only this step, then stop.

If this harness can't start the `reviewer` agent (Codex, Antigravity, no subagents), read
`.claude/agents/reviewer.md` and follow it yourself, looking at the code afresh.

Second opinion: if the user names another model or agent ("review with sonnet", "also ask
codex"), or CLAUDE.md `## Models` lists one for this step, run it too as `.claude/models.md`
says (read-only, one bounded call), and merge its findings, marking which found what.
