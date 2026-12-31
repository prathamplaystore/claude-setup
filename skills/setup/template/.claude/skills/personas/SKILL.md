---
name: personas
description: Optional, after /check — a swarm of user personas, from a complete beginner to a power user, each an agent that uses the real app end to end (install, first run, every feature they'd find) and logs what breaks, confuses or jars them. Offered by /check; also run on its own.
argument-hint: "[quick]  (quick = 3 personas instead of 5-6)"
disable-model-invocation: true
---

# Personas (optional)

You run this in the main session and only coordinate: the personas do the clicking. It is
slower and uses more tokens than `/qa`, so say so once before starting.

1. **Read** `docs/sdlc/scope.md`, `docs/sdlc/design.md` (its users and flows),
   `docs/sdlc/explain/README.md` if it exists (the unhappy paths), `docs/sdlc/build-notes.md`,
   the README (how a user installs and starts it) and the run command in CLAUDE.md.
2. **Personas.** Write `docs/sdlc/qa/personas.md` with 5-6 personas (3 if the user said
   `quick`), spanning every level:
   - the users from `design.md`, as written there
   - a complete beginner: points and clicks, reads little, has never opened a terminal
   - someone older or not a native English speaker: reads every word, takes it literally
   - someone using only a keyboard, or a screen reader
   - an everyday competent user in a hurry
   - a power user who could reverse engineer it: reads the source, pokes URLs and the API,
     edits config, feeds huge or odd inputs, interrupts things mid-way
   For each: name, level, device and OS, their one goal, 6-10 behaviour patterns (what they
   read or skip, what they click when unsure, how they react to an error, the words they'd
   use, what makes them give up), and which features they would plausibly find. Show the list
   in a few lines and ask: "Run these N personas? (yes / edit)". Wait for the answer.
3. **Test data.** Make a sample data set in a scratch folder outside the project where the
   right answers are known (for a duplicate finder: known pairs; for a form: valid and invalid
   entries), or reuse `tests/fixtures/`. Write the expected answers to
   `docs/sdlc/qa/expected.md`. Never real personal files or real accounts.
4. **Install and first run, once, here.** As the beginner persona, follow the README from the
   very start (download or install, unzip, first launch, any OS warning, onboarding) using
   this session's browser or computer-use tool if there is one; otherwise do it step by step
   from the terminal and say what a person would have seen. Write it to
   `docs/sdlc/qa/install.md` with screenshots. List what couldn't be tried here (another OS,
   a store install) as **not tested**, never as passed.
5. **Swarm.** Start one `persona` agent per persona in parallel, in ONE message. Give each:
   its persona block, the sample data path, how to start its own copy of the app (its own port
   and data folder if the app allows it; if two copies would clash, run those personas one
   after another instead), and its folder `docs/sdlc/qa/<persona-slug>/`. Tell each to reply
   with only: finished their goal yes/no, and their top 3 issues, one line each.
6. **Merge.** Read each persona's `summary.md` (open logs only to settle something unclear)
   and write `docs/sdlc/qa/README.md`, starting with `Feature: <slug from scope.md>`: one
   table of every issue, merged across personas, with columns issue, kind (broken / wrong
   answer / confusing / jarring but works / wording / accessibility / security lead), personas
   who hit it, severity (Blocker / Major / Minor) and screenshot link. Rank by severity, then by
   how many personas hit it. A persona from `design.md` who couldn't finish their goal, or a
   wrong answer against `expected.md`, is a Blocker. Copy security leads into a short list for
   `/security`.
7. **Hand over** in a few lines: who finished, the top 5 issues, and the folder. Remove
   `- You: (optional) /personas` from `TODOS.md`. Change no product code: fixes go through
   `/build`. Don't commit; `/ship` commits `docs/`.

Without subagents, play the personas one after another yourself, following
`.claude/agents/persona.md`, and say they weren't independent.

Last, end your reply with a short numbered **Pending** list from `TODOS.md`: `You:` items first, then `Claude:` items, then the steps still to come (`/build` to fix anything Blocker or Major, then `/check`, then `/ship`). Do this even if CLAUDE.md or AGENTS.md doesn't mention it. Skip the list only when `TODOS.md` is empty and no steps are left.
