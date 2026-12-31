---
name: check
description: Run /review, /qa and /security at the same time as independent agents, then give one READY or NOT READY verdict.
disable-model-invocation: true
---

# Check (stages 4-6 at once)

Start the `reviewer`, `qa` and `security` agents in parallel, in ONE message, each given the
task in its skill (`.claude/skills/review/SKILL.md`, `qa/`, `security/`). Add `looks` if the UI
changed in a web app. If the user named another model ("check with agy too") or CLAUDE.md `## Models` lists one
for check, start that outside pass in the same message, in the background, as
`.claude/models.md` says, and merge its findings with the agents' (which tool found what).

Tell each agent to reply with only its verdict and blocking findings (one line each), not
the whole report. When all have finished, use those replies (open a file in `docs/sdlc/` only
to settle something unclear) and report one verdict: **READY**, or
**NOT READY** with each blocking finding (from which check) and what to fix. Change no code.

Without subagents, run the checks one after another yourself, following each agent's file in
`.claude/agents/`, and say they weren't independent. Then stop: `/build` to fix, or `/ship`.

If the product has screens (web, desktop or mobile) and the functional checks passed, also ask:
"Try it like a user? One short session per user from the design, clicking through the real app
with a browser or computer use and noting where they get stuck. Slower and uses more tokens.
(yes/no)". Add `- You: (optional) try it like a user before /ship` to `TODOS.md` if it isn't
there. On a yes, do it here in the main session (helper agents usually can't drive a browser),
following "Try it like a user" in `.claude/agents/qa.md`, then remove that TODOS line and give
the friction list in a few lines; a user who couldn't finish their job makes it NOT READY.

Last, end your reply with a short numbered **Pending** list from `TODOS.md`: `You:` items first, then `Claude:` items, then the steps still to come (`/build` to fix if NOT READY, then `/ship`). Do this even if CLAUDE.md or AGENTS.md doesn't mention it. Skip the list only when `TODOS.md` is empty and no steps are left.
