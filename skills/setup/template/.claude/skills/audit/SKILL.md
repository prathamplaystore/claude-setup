---
name: audit
description: Clean-up audit, one target per run, on its own branch, never merged. Targets slop, tests, agent-docs, perf, deps, fuzz. Add "report only" to change nothing.
argument-hint: <slop | tests | agent-docs | perf | deps | fuzz> [report only | pr | local]
disable-model-invocation: true
---

# Audit

Target and options: $ARGUMENTS. With no target, pick the one `docs/sdlc/audits.md` shows has
gone longest without a run (slop weekly, tests monthly is a good rhythm).

Unless it's "report only" or the request already says `pr` or `local`, ask first, in one line:
"Push the audit branch and open a PR when done? (yes/no)". With no one to answer (a scheduled
run), keep it local unless `pr` was given.

| Target | Hunt for | Done when |
|---|---|---|
| slop | Dead code, unused exports/flags/deps (knip, vulture, `go vet`...), duplicated or reinvented helpers, single-use wrappers, names with ticket/PR numbers, comments narrating the diff, dead compat shims, fully rolled-out flags, errors swallowed by silent fallbacks. Delete or simplify; behaviour stays the same | `/verify` passes |
| tests | Tests that pass without proving anything (use the `test-audit` agent, or follow `.claude/agents/test-audit.md` yourself; pass on "report only"), flaky tests (run the suite 5 times; fix the cause, never add retries or sleeps), slow or redundant tests and CI steps | suite green 5 times in a row, timings measured |
| agent-docs | CLAUDE.md, AGENTS.md, skills and agents: wrong, outdated, contradictory or bloated rules; commands that don't run. Fix or delete | every documented command runs |
| perf | The slowest CI/build step or the biggest avoidable bundle chunk: cache, parallelise, lazy-load or drop it | measured before/after |
| deps | Patch and minor updates; read changelogs for anything risky | `/verify` passes |
| fuzz | Generated, malformed and huge inputs at the entry points; each crash becomes a failing test, then a fix | every crash has a test |

**Run the work in an agent** (if you can start agents), in its own git worktree, so the hunt and
its long outputs stay out of this session. Several targets ("slop and tests", or "all") → one
agent per target, all in one message, each on its own branch. Give each the target's row,
these rules and the answer about pushing; each replies with the summary line for
`docs/sdlc/audits.md` and its branch. Without agents, do it yourself. If the user named another model or CLAUDE.md `## Models` lists
one for audit, run it as a parallel report-only pass (`.claude/models.md`), and treat its
findings as leads to check, never as changes to apply blindly.

Rules:
- Every finding needs evidence: `path:line`, a timing, or a command's output. No guesses.
- **Report only:** write the findings, ranked, to `docs/sdlc/audits.md` and stop. Change nothing.
- Otherwise work on a new branch `audit/<target>-<date>` (a separate worktree if you can make
  one). One logical change per commit, `/verify` after each. Never change product behaviour
  and never weaken a real test to go faster. Bigger finds go to `TODOS.md`.
- Numbers in the summary come from commands you ran (lines removed, seconds saved), never
  estimates. Append one line to `docs/sdlc/audits.md`: date, target, what changed, effect.
- Push the branch and open a PR only if the answer (or `pr`) said so. Never merge it.

To run it on a schedule: `/schedule every Monday 9am: /audit slop pr`.

Last, end your reply with a short numbered **Pending** list from `TODOS.md`: `You:` items first, then `Claude:` items, then the steps still to come (none, unless a PR is waiting for the user to review). Do this even if CLAUDE.md or AGENTS.md doesn't mention it. Skip the list only when `TODOS.md` is empty and no steps are left.
