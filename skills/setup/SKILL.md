---
name: setup
description: Set up a project for AI coding agents (Claude Code, Codex, Antigravity and others) in one go — detect the stack (or leave a new idea's stack to /plan), fill CLAUDE.md and AGENTS.md, add the staged workflow (/scope → /ship) with parallel review agents, a format hook, /verify, and an optional private GitHub backup. Use only when the user runs /setup or asks to set up this project or folder for AI coding.
argument-hint: [what you're building, for an empty folder]
---

# /setup

Make the current folder ready, with as few questions as possible. Hint (may be empty; if it
reads literally as a dollar-sign placeholder, there is no hint): $ARGUMENTS

If the hint is just `help`: show `HELP.md` (next to this file) as it is, change nothing, and
stop.

Everything to copy lives in `template/`, in the same folder as this SKILL.md. Where that is
depends on how it was installed (personal skills folder, plugin, claude.ai, or a path someone
pasted): use the folder you read this file from, and find it before step 2.

**Works in any harness.** Claude Code (terminal, desktop, IDE, cloud), claude.ai projects, the
Agent SDK and other agents all differ. Use what this session has and say what it lacks:
- No shell: write each template file with your file tools instead of one copy command.
- No `git` or `gh`: skip those steps and tell the user what to run later.
- Working in a cloud copy of a repo: commit to the session's branch; never create another repo.
- Can't write files at all (plain chat): give the files as text with their paths, and stop.
- **Codex and Antigravity (agy):** both read `AGENTS.md` (not CLAUDE.md) and load skills from
  `.agents/skills/` (Codex runs them as `$name`, agy as `/name`). Claude Code hooks and
  `context: fork` don't apply there. If the user works in either, also copy `.claude/skills/*`
  to `.agents/skills/` (never overwrite a skill already there) so the steps work, and say the
  formatter runs during `/verify`.

## 0. Read the user's rules, then ask once

Read the user's own global rules if they exist, whatever harness this is: `~/.claude/CLAUDE.md`,
`~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`. They may set a git identity, a backup policy or
other defaults; follow them over this file's defaults.

Then ask what you still need in ONE message, and don't ask again. Number the questions and
letter their options (1a, 1b...) so one short reply answers all of them:
- **New folder?** If this folder holds several separate projects (subfolders with their own
  `.git` or manifest) and the hint describes something new: "Create a new folder `<slug>` for
  it here?" On yes, work in that folder from now on.
- **Backup** (only if `gh` is logged in and there's no `origin`): "Back this up to a PRIVATE
  GitHub repo, `<gh user>/<folder-name>`? (yes/no)". Skip it if the user's rules or this request
  already say.
- **Empty folder with no hint:** "What are you building? One sentence is enough."
- **Other models:** first check quietly what's installed (`agy`, `codex`, `claude`, `lms`,
  `ollama`, `opencode`, `pi` on PATH; an `ANTHROPIC_API_KEY`/`OPENAI_API_KEY`/`GEMINI_API_KEY`
  set, without reading its value). Skip the question if the user's rules already say. Ask:
  "Which other AI tools can some steps use for second opinions or parallel checks? Pick all
  that you want: a) Antigravity (agy) b) Codex c) Claude with another model (Sonnet, Haiku)
  d) a local model (LM Studio, Ollama, opencode, pi) e) an API key f) none". Mark the ones
  found installed, and never list the one running this session as "other".
With no one to answer (a headless or scheduled run), don't back up and don't create folders.

## 1. Detect, never pick

Look at the folder, ignoring `.claude/`, `.agents/`, `CLAUDE.md`, `AGENTS.md`, `TODOS.md`,
`docs/` and `.git/`.

- **Existing project** (a manifest or source code): detect the language, package manager
  (from the lockfile), frameworks, and the REAL commands for install, dev, lint, format,
  type-check, test and build. Don't invent scripts. If there's no test or lint setup, say
  so in CLAUDE.md ("none yet — /plan should propose one"). Classify it: web app, mobile app,
  API/service, CLI/library, or script.
- **Empty folder**: don't choose a stack or write code. The idea goes to `/scope`, which looks
  at genuinely different directions first; `/plan` picks the stack and `/build`'s first slice
  scaffolds it. In CLAUDE.md, write the idea as the description, "Stack: not decided yet
  (/plan chooses it)" and "Commands: set by /build's first slice".

## 2. Install the workflow

1. **Git**: `git init` if needed. If the user's rules name a git identity, set it for this repo
   (`git config user.name` / `user.email`); otherwise use what's configured, and say which email
   the commit will carry. `.gitignore` must cover dependencies, build output, `.env*`
   (but keep `!.env.example`), keys (`*.pem`, `*.p12`, `*.pfx`, `*.key`, `id_rsa*`),
   `*credentials*.json`, `.claude/settings.local.json` and `docs/sdlc/screens/`. Anchor build-output rules to
   the root (`/build/`, `/dist/`) so they don't hide `.claude/skills/build/`. If a PARENT folder is a git
   repo, still make one here and never commit to the parent.
2. **Copy `template/`** into the project root with ONE shell command where you have a shell,
   so the user approves writing into `.claude/` once instead of file by file. Use no-clobber so
   nothing that exists is overwritten: `cp -rn "<skill-dir>/template/." .` (bash) or, in
   PowerShell, `robocopy "<skill-dir>\template" . /E /XC /XN /XO`. Both can return a non-zero
   code on success (robocopy 1-7; `cp -n` on macOS when it skips a file), so check the files
   arrived rather than trusting the exit code. Then merge by hand only where
   the project already had a file: keep its own CLAUDE.md / AGENTS.md content and settings,
   add what's missing. An existing AGENTS.md with real content stays; add a line to it
   pointing at CLAUDE.md instead of replacing it.
3. **Fill CLAUDE.md**: name, one-line description, stack, project type, the real commands,
   conventions from the repo's layout and linters. Keep the Workflow, Hard rules and
   Mistakes to avoid sections. Fill `## Models` from the other-models answer: list only the
   tools picked, and a suggested `Per step` line (e.g. check and audit = this session's
   helpers + agy; drafts = local), which the user can change. With none picked, write
   "Available: none (only this session's own helpers)". No `<TODO>` may remain.
4. **Fill `.claude/settings.json`**: add the detected lint, format, type-check, test and
   build commands to `permissions.allow`. Never pre-allow deploys, migrations, publishing
   or anything destructive. If the project has a formatter, add `.claude/`, `.agents/`,
   `CLAUDE.md`, `AGENTS.md`, `TODOS.md` and `docs/` to its ignore file (e.g. `.prettierignore`)
   so it never rewrites the workflow files. An existing project with no formatter: set one up
   with the stack's usual tool (ruff, prettier, gofmt...) or remove the `hooks` block. The hook
   stays in a new idea's folder (it does nothing until there's code). The hook command says
   `python`; if that doesn't run here, use the first of `python3`, `py -3` that does.
5. Create `docs/sdlc/` with a `.gitkeep`. In an existing project, run install, then the checks
   from CLAUDE.md (a new idea has nothing to check yet). If a
   command is wrong, fix CLAUDE.md, never the definition of success. If an existing project's
   check fails because its code is broken, don't fix the code: add it to `TODOS.md` and say so.
6. **Commit** as `chore: project setup via /setup`, staging only the files setup created or
   changed. If the folder already had uncommitted work, leave it out and say so.
7. **Backup**, only if the answer in step 0 was yes: create a PRIVATE repo and push
   (`gh repo create <folder-name> --private --source . --push`). Never public unless asked.

## 3. Tell the user

Keep it short: what was detected (or that the stack waits for /plan), anything odd, which email
the commit used, and the backup URL. Then:

```
/scope <idea>   sharpen the idea and define "done"     → docs/sdlc/scope.md
/design         users, voice, flows, mock (+ hi-fi)    → design.md
/plan           architecture, files, edge cases; no code → plan.md
/build          implement until /verify passes          → build-notes.md
/check          /review + /qa + /security at once, as independent agents
/ship           check every gate, commit, tag, push
/explain flows|plan|built: optional diagrams after design, plan or build
/personas: optional, after /check: beginner-to-power-user personas use the app end to end
/verify any time · /audit <target> for clean-ups (slop weekly, tests monthly) · /looks when UI changed
```

End with: "Type `/setup help` any time for what each step does." 

The first time you set up a project with a format hook, also explain it in two lines:

> **Format hook:** after every file Claude edits, your formatter (e.g. ruff or prettier) runs
> on that file, so the code stays tidy without asking. It never blocks an edit, and you can
> turn it off by deleting the `hooks` block in `.claude/settings.json`.

Don't repeat that explanation when re-running /setup on a project that already has the hook.

Then give the exact next command with their idea filled in and `<add more>` at the end, e.g.
`/scope a habit tracker for two people <add more>`, and one line saying what helps to add: who
it's for, what must be in the first version, examples or apps they like, limits (budget, time,
platform). The more they write, the fewer questions /scope asks. (For an existing project with
no idea yet: `/scope <what you want to change>`.)
- **Same folder:** they type it here, in THIS session. Never tell them to open a new session
  for a folder this session is already in.
- **A new folder was created in step 0:** keep the flow in this session. If the harness can
  move the session to another folder (the Claude desktop app can), move it to `<folder>` now.
  The new folder's `/` commands only appear after the session reloads, so tell them to type
  "run scope: <idea> <add more>" here (you'll follow the folder's scope file), or `/scope`
  once it shows in the menu. Otherwise say they can carry on here
  ("run scope: <idea>"): you'll work in `<folder>` by its full path, read its CLAUDE.md and
  follow `<folder>/.claude/skills/<name>/SKILL.md` (the format hook won't run until a session
  is opened there). Mention, as the alternative, opening a session on that folder.
- **Elsewhere** (a cloud copy, another thread): say which folder and session to continue in.
If the new commands don't show in the `/` menu yet, or this harness has no slash commands,
say the user can just ask by name ("run scope: <idea>") and
you'll follow `.claude/skills/<name>/SKILL.md`. If this harness doesn't run Claude Code hooks,
say the formatter runs during `/verify` instead of after every edit. Then stop.
