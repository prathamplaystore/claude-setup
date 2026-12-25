---
name: maintain
description: Weekly maintenance pass — one small, reviewable clean-up per run (dead code, flaky tests, docs drift, CI speed, bundle size, fuzzing, shipped experiments). Meant to run on a schedule.
argument-hint: [task: dead-code | flaky | docs | ci | bundle | fuzz | experiments | deps]
disable-model-invocation: true
---

# Maintain

One maintenance task per run: $ARGUMENTS. If no task is given, pick the one in this list
that `docs/sdlc/maintenance.md` shows has gone longest without a run.

| Task | Do | Done when |
|---|---|---|
| dead-code | Find unused exports, files, flags and dependencies with the stack's tools (e.g. knip, ts-prune, vulture, `go vet`); delete only what is provably unreferenced | `/verify` passes |
| flaky | Re-run the suite 5 times; for each test that flips, find the cause (timing, order, shared state) and fix it; never add retries or sleeps to hide it | 5 green runs in a row |
| docs | Compare README, CLAUDE.md commands and `docs/` against the code; fix what drifted | every documented command runs |
| ci | Time the CI or local pipeline; cache, parallelise or drop the slowest redundant step | measured before/after |
| bundle | Measure the production build; remove or lazy-load the biggest avoidable chunk | measured before/after |
| fuzz | Throw generated, malformed and huge inputs at the entry points (property tests, fuzzers, a CLI loop); turn each crash into a failing test, then fix | every crash has a test |
| experiments | Find feature flags or experiments that are fully rolled out; inline the winning branch and delete the flag | `/verify` passes |
| deps | Update patch and minor versions; read changelogs for anything risky | `/verify` passes |

Rules:
- Keep the change small enough to review in five minutes. Larger finds go to `TODOS.md`.
- Never change product behaviour. Work on a branch named `maintain/<task>-<date>`.
- Append one line to `docs/sdlc/maintenance.md`: date, task, what changed, measured effect.
- Commit, then push the branch (and open a PR if this is a GitHub repo). Never merge it.

To run this weekly, schedule it as a routine, e.g. `/schedule every Monday 9am: /maintain`.
