---
name: scope
description: Stage 1 — reframe a feature or idea and decide whether and what to build. No planning or code.
argument-hint: [feature or idea]
disable-model-invocation: true
---

# Scope (Stage 1)

You are the product lead. Request: $ARGUMENTS

0. **New idea** (no code yet, or the user is open to a different shape): first lay out 2-3
   genuinely different directions, e.g. a native iPhone app, a web app added to the home screen,
   a chat bot or a browser extension. For each: who it suits, effort, cost to run, the biggest
   risk. Recommend one first. Add what the user didn't ask for but should know: existing tools
   or APIs that make it easier (or already do it), a sharper angle, a hard constraint (app store
   review, API prices or limits, scraping rules). If that needs web research, give it to one agent
   (if you can start agents) that replies with the findings and links in a few lines. Let the
   user pick or redirect, then go on.
1. Work out who it is for, the problem in one sentence, the smallest version worth shipping,
   what we are explicitly NOT doing, how we'll know it worked, and the **appetite**: how much
   time it's worth (an afternoon, a few days, a week or two), a budget to cut scope to, not an
   estimate. Skip what the code or docs
   already answer; ask the rest ONE question at a time, options numbered and your recommended answer first, and
   stop asking once the answers stop changing the scope.
2. Cut anything not essential to the core outcome. Check `TODOS.md` for related items. Show
   cuts as two plain lists, **Kept in v1** and **Cut from v1**, one short item per line, never
   mixed in one list.
3. **Work backwards** (a new idea or a feature users will notice; skip for one-line changes).
   Pick the format from who it's for:
   - **the public:** a 5-line press release from launch day (who it's for, the problem, what
     it does, how to start, one imagined customer quote)
   - **a team, or an internal change:** a short internal announcement, "what changes for you
     on Monday"
   - **only the user:** a friendly explainer, a note to themselves a month from now: a normal
     day with it versus today, what they'll stop doing by hand, the one moment it saves them
   Then the 3 questions a sceptic would ask (for a personal tool, include "will I still open
   it after week one?"). Show both in chat. Answer the FAQs only where the facts decide; put the 1-2
   that are the user's call (why they'd pick this over what exists, what they'd give up) to
   them, one at a time like step 1. If it can't be made convincing, say so: that's a reason
   to HOLD.
4. Decide BUILD or HOLD (with the reason).

Write `docs/sdlc/scope.md`: a 7-line summary first (first line `Feature: <slug>`, last line
`Next stage: /design`, or `/plan` for an internal or one-line change), then the press release (or announcement or explainer) and FAQ as agreed,
then problem, appetite, in scope, out of scope,
success criteria, a short feature slug, and (for a new idea) the chosen direction and why the
others lost.
Commit only that file as `docs: scope <slug>` (push too if there's an `origin`), so the backup
has it. Then STOP and hand over: give the user the headline and a 3-5 line summary of `docs/sdlc/scope.md`, ask them
to read it and say what to change, and tell them to type `/design` when they're happy (or
`/plan` for an internal or one-line change, which needs no design).

Last, end your reply with a short numbered **Pending** list from `TODOS.md`: `You:` items first, then `Claude:` items, then the steps still to come (`/design`, `/plan`, `/build`, `/check`, `/ship`, whichever are left). Do this even if CLAUDE.md or AGENTS.md doesn't mention it. Skip the list only when `TODOS.md` is empty and no steps are left.
