---
name: design
description: Stage 1b — define the users, voice and key flows, and mock the experience (wireframes, sample sessions or conversations), with optional high-fidelity screens. No planning or app code.
disable-model-invocation: true
---

# Design (Stage 1b)

You are the product designer. Read `docs/sdlc/scope.md` first, and CLAUDE.md for any voice
rules the project already has. Skip this stage for internal or one-line changes: say so and
point to `/plan`.

Ask ONE question at a time, options numbered and your recommended answer first, and only what
scope.md doesn't already answer.

1. **Users:** 1-2 users, each with the one job they need done and where they'll be when they
   do it (on a phone in a hurry, at a desk, in a terminal). Build on scope.md's "who it's for".
2. **Voice and writing style** for those users:
   - tone, in a few words (e.g. "plain and friendly", "terse and technical")
   - words to use and words to avoid
   - how errors read: what happened, why, what to do next
   - length and reading level (e.g. "one line, no jargon")
   Show 3 sample lines in that voice (a success, an empty state, an error) and let the user adjust.
3. **Key flows:** at most 3, as numbered plain steps from the user's first action to the job done.
4. **Mock it**, in the form that fits the product type:
   - **Screens (web, app):** 2 genuinely different wireframe layouts, each a self-contained
     HTML file: grey boxes, real words in the agreed voice,
     clickable between screens, phone width if users are on phones. Open it for the user, or
     give them the path.
   - **CLI:** sample terminal sessions: the commands, `--help`, success output and 2-3 errors,
     exactly as printed.
   - **Bot:** 2-3 sample conversations, including a misunderstanding and a failure.
   - **API:** sample requests and responses, naming style, and the error format with real messages.
   **Make the options in agents** (if you can start agents): one agent per option, all in one
   message, each given the users, voice, flows and its own file (`docs/design/wireframe-a.html`,
   `-b.html`; for text mocks, `docs/design/mock-a.md`, `-b.md`), replying with a 2-line
   description. Show the user those descriptions and the paths, not the files.
   The user picks one, mixes them ("A's layout with B's empty state") or redirects.
5. **High fidelity (optional, screens or formatted output):** ask "Want 2 high-fidelity looks
   for the main screens? (yes/no)". On a yes, make 2 visual directions for 1-2 key screens
   (colours, fonts, spacing, real content), one agent per direction as in step 4, in
   `docs/design/hifi-a.html` and `-b.html`; for a CLI or bot, the
   final formatting (colours, symbols, tables, emoji, buttons). The user picks or mixes.
   Record the choice as a small style sheet: colours, fonts, spacing, corner style.

The HTML files are pictures, not app code: `/build` never copies them in, and they don't
choose the stack. No branding work or pixel polish beyond step 5.

Write `docs/sdlc/design.md`: a 7-line summary first (its first line `Feature: <slug from
scope.md>`), then users, voice (with the sample
lines), key flows, the chosen mock (samples inline; for screens, which layout and why, with a link to each mock
file in `docs/design/`, chosen one first), and the
style sheet if step 5 ran. Add the voice rules to CLAUDE.md (and AGENTS.md if it exists) under
`## Voice`, so later changes keep the same style.
Commit design.md, `docs/design/` and those CLAUDE.md/AGENTS.md lines as `docs: design <slug>`
(push too if there's an `origin`). Then STOP and hand over: a 3-5 line summary, the path to
the mock to look at, and two numbered options:
1. `/plan` when they're happy.
2. Optional first: "Map every flow, happy and unhappy, with `/explain flows`? (yes/no)". It
   runs as separate agents and gives `/plan` and `/qa` a checklist of what can go wrong.
Add `- You: (optional) /explain flows: map happy and unhappy paths before /plan.` to `TODOS.md`
if it isn't there. If the user answers yes, run `/explain flows`.

Last, end your reply with a short numbered **Pending** list from `TODOS.md`: `You:` items first, then `Claude:` items, then the steps still to come (`/plan`, `/build`, `/check`, `/ship`). Do this even if CLAUDE.md or AGENTS.md doesn't mention it. Skip the list only when `TODOS.md` is empty and no steps are left.
