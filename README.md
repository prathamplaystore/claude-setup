# claude-setup

**One command that gets any project ready for working with Claude:** in
[Claude Code](https://claude.com/claude-code), claude.ai projects, the Agent SDK or another agent.
Type `/setup` in a new or existing folder, approve once, and the project gets a filled-in
`CLAUDE.md` (plus an `AGENTS.md` for other tools), a step-by-step build workflow with
independent reviewers, a format hook, pre-approved safe commands, a first commit, and (if you say
yes at the start) a private GitHub backup.

```
/setup  →  /scope  →  /plan  →  /build  →  /review  →  /qa  →  /security  →  /ship
```

## Works in

| Where | How to start | What's different |
|---|---|---|
| Claude Code: terminal, desktop app, IDE | `/setup` | Everything works. |
| Claude Code cloud sessions and claude.ai projects | `/setup` (plugin on your account) | Works on the session's repo and branch; no new repo is made. |
| Claude Agent SDK | ask "run setup" | Load skills with `settingSources: ["user", "project"]` and allow the `Skill` tool. |
| Codex (CLI, IDE, app) | `$setup` | Reads `AGENTS.md`; can copy the steps to `.agents/skills/` so `$scope`, `$plan`... work; no format hook, so `/verify` formats. |
| Antigravity (`agy`) | `/setup` | Same as Codex: `AGENTS.md` and `.agents/skills/`, so `/scope`, `/plan`... work. |
| Other agents (Cursor, Gemini CLI, Copilot...) | "follow `skills/setup/SKILL.md`" | They read `AGENTS.md`; steps run by name ("run review"); no format hook, so `/verify` formats. |
| Plain chat, no file access | paste `SKILL.md` | Claude gives you the files to create. |

Without slash commands, ask for a step by name. Without subagents, review, QA and security run
as a fresh pass in the same session, and Claude says they weren't independent.

## Install

**Claude Code (terminal or desktop app):** run this once, in any session:

```
/plugin marketplace add prathamplaystore/claude-setup
/plugin install project-setup@prathamplaystore
```

**claude.ai and cloud projects:** add the plugin to your account at
claude.ai/customize/plugins, so cloud sessions can use it too.

**Codex and Antigravity (agy):** copy `skills/setup` to `~/.agents/skills/setup` (Windows:
`%USERPROFILE%\.agents\skills\setup`), then type `$setup` (Codex) or `/setup` (agy) in a project.

**Manual alternative:** copy `skills/setup` from this repo to your personal skills folder
(`~/.claude/skills/setup` on macOS/Linux, `%USERPROFILE%\.claude\skills\setup` on Windows).

Python 3 must be on your PATH for the format hook.

## Use

Open Claude Code in any project folder and type:

```
/setup
```

For an empty folder, add what you're building: `/setup a habit tracker web app`.
If another `/setup` exists, use the plugin's full name: `/project-setup:setup`.
Claude asks to write into the project's `.claude/` folder once; approve it.

## What it does

1. **Detects your stack**: language, package manager, frameworks and the real commands for
   install, dev, lint, format, type-check, test and build. In an empty folder it asks one
   question and scaffolds a small working project instead.
2. **Writes `CLAUDE.md`** with those commands, your conventions, hard rules, and a
   "Mistakes to avoid" list that grows whenever Claude gets something wrong.
3. **Adds the workflow** to the project's `.claude/` folder (details below).
4. **Pre-approves safe commands** in `.claude/settings.json`: your test, lint and build
   commands and read-only git. Deploys, migrations and anything destructive are never
   pre-approved.
5. **Adds a format hook** (below).
6. **Runs the checks**, commits as `chore: project setup via /setup`, and, if the GitHub CLI
   is logged in and there's no remote yet, asks once at the start, then creates a **private** repo
   and pushes.

Everything it adds lives inside the project, so the setup is shared through git.

## The workflow

Each step does one job, writes its result to `docs/sdlc/<step>.md`, and stops so you can read
it. Steps only run when you type them, so they cost nothing in context until then.

| Command | What it does |
|---|---|
| `/scope <idea>` | Sharpens the idea, cuts scope, defines what "done" means |
| `/plan` | Design, files to touch, edge cases and test strategy. No code |
| `/build` | Implements the plan and keeps going until `/verify` passes |
| `/review` | Adversarial code review of the diff, in a fresh isolated context |
| `/qa` | End-to-end tests against the running app (browser, API or CLI) |
| `/security` | OWASP / STRIDE audit of the change |
| `/ship` | Checks every gate, then commits, tags and pushes once you confirm |
| `/verify` | Lint, types, tests and build, any time |
| `/audit <target>` | One clean-up on its own branch, never merged: `slop` (dead code, duplicates, silent fallbacks), `tests` (tests that prove nothing, flaky, slow), `agent-docs` (stale or bloated CLAUDE.md/AGENTS.md), `perf`, `deps`, `fuzz`. Add "report only" to change nothing; it asks first whether to push a PR (or say `pr` / `local`) |
| `/looks` | Pixel-compares the UI against baseline screenshots (when the UI changed) |

`/review`, `/qa` and `/security` run as separate agents that read the plan and the diff from
disk, not the chat that wrote the code, so they can't rubber-stamp it. If one says
**NOT READY**, go back to `/build`, then re-run that check. Want a second opinion from another
model? Say so: "review with sonnet", or "also ask codex" if you have it.

## The format hook

After every file Claude edits, your formatter runs on just that file, so the code stays
tidy without asking. It picks the tool by file type: ruff or black for Python, prettier for
web files, gofmt, rustfmt and dart format. It prefers the project's own copy (`.venv`,
`node_modules`) and never blocks an edit: a missing formatter or an error is ignored.
To turn it off, delete the `hooks` block in `.claude/settings.json`.

## Habits that make it work

- After `/scope`, `/plan` and `/build`, Claude stops, summarises the step's file and asks you to
  read it. That's where changing your mind is cheap: say what to change, or type the next step.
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
skills/setup/template/   what /setup copies into a project
  CLAUDE.md  AGENTS.md  TODOS.md
  .claude/settings.json  .claude/hooks/format.py
  .claude/skills/        scope plan build review qa security ship verify audit looks
  .claude/agents/        reviewer qa security test-audit looks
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

Several ideas (the `/audit` targets, one-question-at-a-time scoping, plan slices with pass/fail
checks, second-model reviews, Codex `agents/openai.yaml`) come from Shantanu Goel's
[skills](https://github.com/shantanugoel/skills).

## License

MIT
