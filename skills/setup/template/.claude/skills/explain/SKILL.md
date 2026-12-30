---
name: explain
description: Optional — draw the project as small diagrams, each by its own agent. flows (after /design) maps happy and unhappy paths; plan (after /plan) shows components, the main sequence and an ERD if data is stored; built (after /build) maps what was built and how it differs from the plan.
argument-hint: <flows | plan | built>
disable-model-invocation: true
---

# Explain (optional)

Mode: $ARGUMENTS. With no mode, pick from the latest doc in `docs/sdlc/`: design.md → flows,
plan.md → plan, build-notes.md → built.

Start one `explainer` agent per view below, all in ONE message, so they run in parallel and
their reading stays out of this session. Give each its view, what to read and its output file
under `docs/sdlc/explain/`. Without agents, draw each view yourself, one after another.

| Mode | One agent per view | Each writes |
|---|---|---|
| flows | each key flow in `design.md` (at most 3): every step, then every way it can go wrong (no network, empty or bad data, bad input, expired sign-in, double tap, slow reply). Each failure branch ends in what the user sees, word for word in design.md's voice. Under it: a table of the unhappy paths, `path → what the user sees → how it recovers` | `flow-<n>-<name>.md` |
| plan | 1. components and data flow, from plan.md. 2. a sequence diagram of the main flow. 3. an ERD, only if the plan stores data | `plan-components.md`, `plan-sequence.md`, `plan-erd.md` |
| built | 1. the components and data as actually built, from the code. 2. built vs plan: what's missing, extra or different, each with `path:line`; flag anything that deploys or publishes | `built-map.md`, `built-vs-plan.md` |

Tell each agent to start its file with `Feature: <slug from scope.md>`. When they finish, write
`docs/sdlc/explain/README.md` (starting with the same line): one line per file with its summary, and
for flows the combined unhappy-path table (this is the checklist `/plan` and `/qa` use).
Remove the matching `(optional) /explain <mode>` line from `TODOS.md`.
For flows and plan, commit `docs/sdlc/explain/` and `TODOS.md` as `docs: explain <mode>` (push too if there's
an `origin`); after a build, leave it for `/ship` to commit.

Then report in 3-5 plain lines: what the diagrams show, the 1-2 things worth acting on (an
unhappy path with no answer, a difference from the plan), and where to look. Mermaid renders
on GitHub and in VS Code's Markdown preview. If the user wants a deeper report and the
`pratexplain` skill is installed, mention it in one line. Then go back to the stage you came
from: say the next command.

Last, end your reply with a short numbered **Pending** list from `TODOS.md`: `You:` items first, then `Claude:` items, then the steps still to come (the stage the user came from and the ones after it). Do this even if CLAUDE.md or AGENTS.md doesn't mention it. Skip the list only when `TODOS.md` is empty and no steps are left.
