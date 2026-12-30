# claude-setup

**One command that gets any project ready for AI coding agents:**
[Claude Code](https://claude.com/claude-code), Codex, Antigravity, claude.ai projects, the Agent SDK
or another agent.
Type `/setup` in a new or existing folder, approve once, and the project gets a filled-in
`CLAUDE.md` (plus an `AGENTS.md` for other tools), a step-by-step build workflow with
independent reviewers, a format hook, pre-approved safe commands, a first commit, and (if you say
yes at the start) a private GitHub backup.

```
/setup  →  /scope  →  /design  →  /plan  →  /build  →  /check  →  /ship
```

## Install

Paste a prompt into the agent you use. It installs (or updates) the skill from this public
repo. Run it again any time to get the latest version.

**Every agent on this machine (one prompt):**
> Install the `setup` skill from https://github.com/prathamplaystore/claude-setup for every AI
> coding agent on this machine. Download the repo to a temporary folder and copy its
> `skills/setup` folder, replacing any older copy, to `~/.claude/skills/setup` if Claude Code is
> installed and to `~/.agents/skills/setup` if Codex or Antigravity is (on Windows `~` is
> `%USERPROFILE%`). Delete the temporary folder, then tell me which agents got it and how to
> start it in each.

**One agent only:**

| Agent | Prompt to paste |
|---|---|
| Claude Code | "Install the setup skill: copy `skills/setup` from https://github.com/prathamplaystore/claude-setup to `~/.claude/skills/setup`." Or use the plugin commands below, which update by themselves. |
| Codex | "Install the setup skill: copy `skills/setup` from https://github.com/prathamplaystore/claude-setup to `~/.agents/skills/setup`." Start it with `$setup`. |
| Antigravity (agy) | The same prompt as Codex. Start it with `/setup`. |
| T3 Code | Run the prompt for the agent T3 drives (Claude Code or Codex). T3's `/` menu lists only its own commands, so say "use the setup skill in `~/.agents/skills/setup` for: <idea>" (or `~/.claude/skills/setup` for Claude). |
| Others (Cursor, Gemini CLI...) | "Download https://github.com/prathamplaystore/claude-setup and follow `skills/setup/SKILL.md` in this folder." |

**Commands, if you prefer.** Claude Code plugin (updates by itself):
```
/plugin marketplace add prathamplaystore/claude-setup
/plugin install project-setup@prathamplaystore
```
Copying by hand (macOS/Linux; on Windows use `%USERPROFILE%` in place of `~`):
```
git clone --depth 1 https://github.com/prathamplaystore/claude-setup /tmp/claude-setup
cp -r /tmp/claude-setup/skills/setup ~/.claude/skills/    # Claude Code
cp -r /tmp/claude-setup/skills/setup ~/.agents/skills/    # Codex, Antigravity
```
claude.ai and cloud sessions: add the plugin at claude.ai/customize/plugins.

Python 3 must be on your PATH for the format hook.

## Works in

| Where | How to start | What's different |
|---|---|---|
| Claude Code: terminal, desktop app, IDE | `/setup` | Everything works. |
| Claude Code cloud sessions and claude.ai projects | `/setup` (plugin on your account) | Works on the session's repo and branch; no new repo is made. |
| Claude Agent SDK | ask "run setup" | Load skills with `settingSources: ["user", "project"]` and allow the `Skill` tool. |
| Codex (CLI, IDE, app) | `$setup` | Reads `AGENTS.md`; can copy the steps to `.agents/skills/` so `$scope`, `$plan`... work; no format hook, so `/verify` formats. |
| Antigravity (`agy`) | `/setup` | Same as Codex: `AGENTS.md` and `.agents/skills/`, so `/scope`, `/plan`... work. |
| T3 Code | say "use the setup skill" | Runs Claude Code or Codex underneath; its `/` menu shows only T3's own commands. |
| Other agents (Cursor, Gemini CLI, Copilot...) | "follow `skills/setup/SKILL.md`" | They read `AGENTS.md`; steps run by name ("run review"); no format hook, so `/verify` formats. |
| Plain chat, no file access | paste `SKILL.md` | Claude gives you the files to create. |

Without slash commands, ask for a step by name. Without subagents, review, QA and security run
as a fresh pass in the same session, and Claude says they weren't independent.

## Use

Open Claude Code in any project folder and type:

```
/setup
```

For an empty folder, add what you're building: `/setup a habit tracker web app`.
Type `/setup help` any time for a one-screen guide to every step.
If another `/setup` exists, use the plugin's full name: `/project-setup:setup`.
Claude asks to write into the project's `.claude/` folder once; approve it.

## What `/setup` does

It first reads your own global rules if you have any (`~/.claude/CLAUDE.md`, Codex's
`AGENTS.md`, Antigravity's `GEMINI.md`), for your git identity and backup choice. Then it asks
whatever is still open, in one message: whether to back up to a private GitHub repo, whether to
make a new folder (if you ran it in a folder full of projects), and what you're building (if
the folder is empty and you didn't say). Then, without stopping:

1. **Detects the stack** of an existing project: language, package manager, frameworks and the
   real commands for install, dev, lint, format, type-check, test and build. In an empty folder
   it **doesn't pick a stack or write code**: whether your idea should be a web app, an iPhone
   app or a bot is for `/scope` to explore and `/plan` to decide.
2. **Sets up git** with your identity (from your rules, or what's configured; it tells you which
   email the commit carries): `git init` if needed and a `.gitignore` that keeps out dependencies, build
   output, `.env` files (but not `.env.example`), keys, credential files and QA screenshots.
3. **Copies the workflow** into the project without overwriting anything you already have:
   `CLAUDE.md`, `AGENTS.md` (for other tools), `TODOS.md`, and the steps and agents in `.claude/`.
4. **Fills `CLAUDE.md`** with your stack, real commands, conventions and hard rules, plus an
   empty "Mistakes to avoid" list that grows only with rules you approve.
5. **Pre-approves safe commands** in `.claude/settings.json`: your lint, test and build commands
   and read-only git. Deploys, migrations and anything destructive are never pre-approved.
6. **Adds a format hook** (below), keeps your formatter off the workflow files, and checks
   Python runs on your machine.
7. **Runs install and every check** in an existing project. A broken check goes to `TODOS.md`;
   it doesn't "fix" your code.
8. **Commits** only its own files as `chore: project setup via /setup`, and backs up if you said yes.
9. **Tells you** what it found and the exact next command with your idea filled in, e.g.
   `/scope a habit tracker for two people <add more>`, with a
   nudge to add who it's for, must-haves, examples and limits. If it made a new folder, the session moves there
   (Claude desktop app) or carries on working in it by path, so you don't start over. `/setup help` explains every step any time.

Everything lives inside the project, so the setup travels with the repo.

## The steps

One feature goes through them in order. Each step does one job, writes `docs/sdlc/<step>.md`,
and stops so you can read it: that's where changing your mind is cheap. Steps run only when you
type them, so they cost no context until then.

```
/scope → /design → /plan → /build → /check (= /review + /qa + /security at once) → /ship
optional diagrams: /explain flows · plan · built
any time: /verify · when the UI changed: /looks · clean-ups: /audit <target>
```

### `/scope <idea>`: decide what to build
For a new idea it first lays out 2-3 genuinely different directions (say a native iPhone app,
a web app on the home screen, or a chat bot), each with who it suits, effort, running cost and
biggest risk, recommends one, and adds what you didn't ask: existing tools or APIs that help (or
already do it), a sharper angle, hard limits like app-store review or API prices. Then it works
out who it's for, the **appetite** (how much time this is worth: an afternoon, a few days, a
week or two; a budget, not an estimate), the problem in one sentence, the smallest version worth shipping, what's
explicitly out, and how you'll know it worked. It skips what the code already answers and asks
the rest one question at a time, with its recommended answer first. For a new idea or a feature users will notice it then **works backwards**: it shows you a
5-line launch-day press release (an internal announcement for a team change, or a friendly
explainer if the tool is just for you) and the three questions a sceptic would ask, and asks you the
ones only you can answer (why you'd pick this over what exists, what you'd give up). If the
story can't be made convincing, that's a reason to hold. Ends with BUILD or HOLD.
*Example:* `/scope let users export their habits` → a CSV export of the current month, no
date picker yet, done when the file opens in Excel with the right rows.

### `/design`: users, voice and a mock
Defines 1-2 users and the job each needs done, then the **voice and writing style** for them:
tone, words to use and avoid, how errors read, with sample lines you can adjust. It maps up to
three key flows, then mocks the experience in the form that fits: two clickable wireframe
layouts in one HTML file for screens, sample terminal sessions for a CLI, sample conversations
for a bot, sample requests and errors for an API. You pick or mix. Optionally it makes two
**high-fidelity** looks for the main screens (or the final output formatting for a CLI or bot)
and records the chosen colours, fonts and spacing. The voice rules go into CLAUDE.md, and
`/build`, `/review` and `/qa` hold the work to the design. The mocks are pictures, never app
code. Skipped for internal or one-line changes.

### `/explain`: optional diagrams
Offered as a yes/no after `/design`, `/plan` and `/build`, and added to `TODOS.md`. Separate
agents work in parallel, each drawing one small Mermaid diagram (it renders on GitHub), so the
session stays light. `flows` maps every key flow with its unhappy paths (no network, bad input,
expired sign-in...) and what the user sees in each, a checklist `/plan` and `/qa` then use.
`plan` shows the components, the main sequence and an ERD if data is stored. `built` maps what
was actually built and lists where it differs from the plan, flagging anything that deploys.

### `/plan`: the engineering plan, no code
For a new project it first picks the stack for the chosen direction (options, a boring default
unless there's a reason, and why), and makes slice 1 "scaffold it and get every check passing".
The plan must fit `/scope`'s appetite: if it doesn't, scope gets cut, not the time stretched.
It reads the code (citing `path:line` for every fact), gives 2-3 real options for any big choice,
lists every file to touch and why, edge cases and how each is handled, and splits the work into
slices. Each slice ends in something you can see, has 3-6 pass/fail checks, and names its files
and what it depends on. It lists the **one-way doors** (decisions that are costly to undo: data schema, public API,
platform, paid services) for you to confirm, and decides the rest itself. A **pre-mortem**
("three months on, this failed: the three likeliest reasons") shapes the plan. Ends with one
end-to-end demo. Say "challenge it with <model>" for a second model's pre-mortem too.

### `/build`: implement it
A new project's first slice scaffolds the chosen stack and fills in what `/setup` left open:
the real commands in CLAUDE.md, the pre-approved commands and the formatter settings. After that
it follows the plan, touching only the files it lists, writing tests that check real outcomes, and
keeps going until `/verify` passes. Slices that touch different files and don't depend on each
other run **as parallel agents, each in its own git worktree**, then get merged and verified
together. Anything outside the plan goes to `TODOS.md` instead of being done. At the end it
starts the app on your machine and gives you the link or command to try it yourself.

### `/check`: all three checks at once
Starts `/review`, `/qa` and `/security` as three independent agents at the same time (plus
`/looks` if the UI changed), waits for all, and gives one **READY** or **NOT READY** with every
blocking finding. Run any of them alone when that's all you need.

### `/review`: code review
A fresh agent that never saw the chat reads the plan and the whole change (committed, staged
and new files) and hunts for bugs that pass CI but break in use: edge cases, null and boundary
handling, concurrency, error paths, leaks, regressions and scope creep. Ranks findings Critical
/ Major / Minor and proposes fixes without editing code. *Example finding:* "Major:
`export.ts:42` builds the CSV with string joins, so a habit named `a,b` splits into two columns.
Quote fields."

### `/qa`: test the running app
A fresh agent runs the real thing against scope's success criteria: Playwright in a headless
browser for web apps (installed if missing), real HTTP requests for APIs, the real binary with
good and bad input for CLIs. Writes the end-to-end tests to `tests/e2e/`, screenshots every
changed screen at desktop and phone width and actually looks at them. Never changes app code to
make a test pass. *Example finding:* "Blocker: on a 375px screen the Export button is hidden
under the footer."

### `/security`: security audit
A fresh agent audits the change for the OWASP Top 10 (injection, broken access control, XSS,
SSRF, unsafe deserialisation, data exposure), walks STRIDE (spoofing, tampering, repudiation,
information disclosure, denial of service, elevation of privilege), and looks for secrets in code
or logs, unchecked user input and missing authorisation. Reports only concrete, exploitable
issues with file, line and fix, ranked Critical / High / Medium / Low, and says what it checked
when it finds nothing. *Example finding:* "High: `/api/export?user=12` returns any user's data;
check the id belongs to the signed-in user."

### `/ship`: release it
Checks every gate for **this** feature (each report must name the current feature, so an old
pass can't slip through): `/verify` passes, no open Critical/Major review findings, no
Blocker/Major QA failures, no Critical/High security findings, no unintended visual changes.
Asks about pending CLAUDE.md rules, writes release notes listing only checks that actually ran,
updates the CHANGELOG if there is one, and after your OK commits, tags `sdlc/<feature>` and
pushes. If the plan has a Go live step, it first rehearses the whole flow on your machine with
the real services and shows you the result, then asks once more, deploys and checks the live
version. `/plan` and `/build` never deploy. Otherwise it never deploys unless you ask.
At the end it adds an optional `/audit` clean-up to `TODOS.md` and explains what it does.

### `/verify`: the safety net
Runs lint, format check, type-check, tests and build, all of them even if one fails, and shows
a pass/fail table with the exact errors. Every step uses it; run it any time.

### `/looks`: visual regressions
For web apps when the UI changed. Compares screens against committed baseline screenshots, looks
at every difference, and decides whether the plan called for it (updates that baseline, with a
reason) or not (reports a regression). Never bulk-updates baselines to go green.

### `/audit <target>`: clean-ups
One target per run, on its own branch, never merged by Claude. Every finding needs evidence
(`path:line`, a timing or command output), and no product behaviour changes.

| Target | What it fixes |
|---|---|
| `slop` | dead code, unused exports and deps, duplicate helpers, single-use wrappers, ticket-number names, comments narrating the change, rolled-out flags, silently swallowed errors |
| `tests` | tests that pass without proving anything, flaky tests (run 5 times), slow CI |
| `agent-docs` | wrong, stale or bloated rules in `CLAUDE.md`, `AGENTS.md` and the steps |
| `perf` | the slowest build/CI step or biggest avoidable bundle chunk, measured before and after |
| `deps` | patch and minor updates, reading changelogs for risky ones |
| `fuzz` | malformed and huge inputs; every crash becomes a test, then a fix |

Add `report only` to change nothing. It asks at the start whether to push a PR; say `pr` or
`local` to skip the question (scheduled runs stay local unless they say `pr`).

**Second opinions:** in `/plan`, `/review`, `/security` or `/check`, name another model or agent
("review with sonnet", "also ask codex") and it checks too, read-only.

## The format hook

After every file Claude edits, your formatter runs on just that file, so the code stays
tidy without asking. It picks the tool by file type: ruff or black for Python, prettier for
web files, gofmt, rustfmt and dart format. It prefers the project's own copy (`.venv`,
`node_modules`) and never blocks an edit: a missing formatter or an error is ignored.
To turn it off, delete the `hooks` block in `.claude/settings.json`.

## Habits that make it work

- One feature per cycle. For a one-line tweak, `/build` and `/review` are enough; anything
  touching auth, payments or data gets every step.
- Open work lives in `TODOS.md`, tagged **You:** or **Claude:**, and Claude ends a turn that
  leaves work open with a numbered **Pending** list.
- When you correct Claude, it proposes a one-line rule for "Mistakes to avoid" as a to-do and
  asks you. Only rules you confirm go into `CLAUDE.md`, so one-off denials don't bloat it.
  `/ship` asks about any still waiting.
- Run features in parallel sessions, each in its own git worktree (`claude -w`).
- Schedule clean-ups if you like, e.g. `/schedule every Monday 9am: /audit slop pr`.

## What's in this repo

```
.claude-plugin/          plugin and marketplace manifests (plugin name: project-setup)
skills/setup/SKILL.md    the /setup instructions
skills/setup/HELP.md     what /setup help shows
skills/setup/template/   what /setup copies into a project
  CLAUDE.md  AGENTS.md  TODOS.md
  .claude/settings.json  .claude/hooks/format.py
  .claude/skills/        scope design explain plan build check review qa security ship verify audit looks
  .claude/agents/        reviewer qa security test-audit looks explainer
```

To customise, edit the files in `skills/setup/template/`. Agents use your session's model
(`model: inherit`); set `model: sonnet` in `skills/setup/template/.claude/agents/*.md` to make the checks
cheaper.

## Troubleshooting

- **`/setup` isn't in the `/` menu:** check the plugin is installed and enabled (`/plugin`), or
  for a manual install that `SKILL.md` sits directly in `~/.claude/skills/setup`. Then start a
  new session.
- **The new commands don't show after setup:** ask by name instead ("run scope: <idea>"); they
  appear in the `/` menu in your next session.
- **A step says a command doesn't exist:** run `/setup` again; it re-detects and fixes
  `CLAUDE.md`.

## Contributing

Ideas and pull requests are welcome, especially stack detection for more languages and
better templates. Keep the template short: everything in `CLAUDE.md` loads into every
session.

## Thanks

Product ideas borrowed with thanks: Amazon's Working Backwards (press release and FAQ) and
one-way vs two-way doors, Basecamp's Shape Up (appetite), and the pre-mortem as Shreyas Doshi
champions it. Several workflow ideas (the `/audit` targets, one-question-at-a-time scoping, plan slices with pass/fail
checks, second-model reviews, Codex `agents/openai.yaml`) come from Shantanu Goel's
[skills](https://github.com/shantanugoel/skills).

## License

MIT
