# claude-setup

**Turn an idea into a working, checked app with an AI coding agent, one clear step at a time.**

You type `/setup` in a folder. From then on, a small set of commands walks you from "I have an
idea" to "it's built, tested and live". Each step does one job, shows you the result, and waits
for you before moving on.

It's made for people who have done some vibe coding and want better results: fewer surprises,
fewer "that's not what I meant", and no app going live before anyone checked it.

Works with [Claude Code](https://claude.com/claude-code), Codex, Antigravity (agy), T3 Code and
most other coding agents.

```
/setup → /scope → /design → /plan → /build → /check → /ship
```

## The journey in one table

| Step | In plain words | What you do | What you get |
|---|---|---|---|
| `/setup` | Gets the folder ready | Answer 1-2 questions | Project files, git, a private GitHub backup |
| `/scope` | Decides what to build, and what not to | Pick a direction, answer a few questions | `scope.md`: the idea, sharpened |
| `/design` | Decides who it's for and how it should feel | Pick a mock you like | `design.md` and clickable mock-ups |
| `/plan` | Works out how to build it | Say yes or no to the big decisions | `plan.md`: the step-by-step plan |
| `/build` | Builds it | Try it on your computer | Working app you can click around |
| `/check` | Three independent checkers test it | Read the verdict | READY or NOT READY, with what to fix |
| `/ship` | Saves, backs up and (if planned) puts it live | Say yes twice | A tagged release, and the live link |

Optional extras: `/explain` (diagrams), `/personas` (pretend users try the app), `/audit` (clean-ups), `/verify` (quick health check),
`/looks` (did the screens change by accident?). Type `/setup help` any time for a one-screen guide.

## Install

Paste one prompt into the agent you use. Run it again any time to update.

**For every agent on this computer:**
> Install the `setup` skill from https://github.com/prathamplaystore/claude-setup for every AI
> coding agent on this machine. Download the repo to a temporary folder and copy its
> `skills/setup` folder, replacing any older copy, to `~/.claude/skills/setup` if Claude Code is
> installed and to `~/.agents/skills/setup` if Codex or Antigravity is (on Windows `~` is
> `%USERPROFILE%`). Delete the temporary folder, then tell me which agents got it and how to
> start it in each.

**For one agent:**

| Agent | Prompt to paste |
|---|---|
| Claude Code | "Install the setup skill: copy `skills/setup` from https://github.com/prathamplaystore/claude-setup to `~/.claude/skills/setup`." Or use the plugin commands below, which update by themselves. |
| Codex | "Install the setup skill: copy `skills/setup` from https://github.com/prathamplaystore/claude-setup to `~/.agents/skills/setup`." Start it with `$setup`. |
| Antigravity (agy) | The same prompt as Codex. Start it with `/setup`. |
| T3 Code | Run the prompt for the agent T3 drives (Claude Code or Codex). T3's `/` menu only lists its own commands, so type "use the setup skill in `~/.agents/skills/setup` for: <idea>". |
| Others (Cursor, Gemini CLI...) | "Download https://github.com/prathamplaystore/claude-setup and follow `skills/setup/SKILL.md` in this folder." |

**Or with commands.** Claude Code plugin (updates by itself):
```
/plugin marketplace add prathamplaystore/claude-setup
/plugin install project-setup@prathamplaystore
```
By hand (macOS/Linux; on Windows use `%USERPROFILE%` for `~`):
```
git clone --depth 1 https://github.com/prathamplaystore/claude-setup /tmp/claude-setup
cp -r /tmp/claude-setup/skills/setup ~/.claude/skills/    # Claude Code
cp -r /tmp/claude-setup/skills/setup ~/.agents/skills/    # Codex, Antigravity
```
claude.ai and cloud sessions: add the plugin at claude.ai/customize/plugins.
You need Python 3 installed for the auto-formatter.

**Already set up a project with an older version?** Each project keeps its own copy of the
steps. Paste this in that project's session:
> Update this project's workflow skills from my /setup template (`~/.claude/skills/setup/template`
> or `~/.agents/skills/setup/template`). Show me any step I changed myself before replacing it,
> add new rules to CLAUDE.md without overwriting the project's own details, then commit.

## Start

Open your agent in a folder and type:
```
/setup a habit tracker for me and my partner
```
In a folder that already has code, just `/setup`. If you run it in a folder full of projects,
it offers to make a new folder for the idea. Approve the one request to write files.

When it's done, it gives you the exact next command with your idea filled in, ending in
`<add more>`. Replace that with anything useful: who it's for, must-haves, apps you like,
limits like "free only" or "iPhone only". The more you write, the fewer questions follow.

## Each step in plain words

### `/setup`: get the folder ready
- Reads your personal rules, if you have any (for example which email to put on commits).
- Asks only what it can't work out, in one message, with numbered answers.
- For an existing project, it finds the language and the real commands (run, test, build) and
  runs every check once. Broken checks go on the to-do list; it doesn't touch your code.
- For a new idea, it **writes no code yet**. Whether it should be a website, an iPhone app or a
  bot is decided later, in `/scope` and `/plan`.
- Sets up git, keeps secrets out of it, adds the project's instruction file (`CLAUDE.md`, plus
  `AGENTS.md` for other agents) and a to-do list (`TODOS.md`).
- Makes a **private** GitHub backup if you want one.

### `/scope`: decide what to build
- For a new idea, it first shows 2-3 different ways to do it (say a web app, a phone app or a
  chat bot), with effort, cost and the biggest risk of each, and recommends one. It also
  mentions things you didn't ask: tools that already do this, APIs that make it easy, limits
  like app store rules.
- Asks how much time it's worth: an afternoon, a few days, a week or two. This is a budget.
  If the idea doesn't fit, it gets smaller, not longer.
- Shows two plain lists: **Kept in v1** and **Cut from v1**.
- Writes the story of the finished thing *before* building it:
  - a launch-day press release, if it's for the public
  - a short "what changes for you" note, if it's for a team
  - a friendly note to yourself a month from now, if it's just for you
- Asks the hard questions a sceptic would ask ("why not just use X?", "will you still open it
  after week one?"). If the story can't be made convincing, it says so and suggests holding off.

### `/design`: who it's for and how it should feel
- Who the 1-2 users are, what each needs done, and where they'll be (on a phone in a hurry, at
  a desk).
- **How it talks to them:** tone, words to use and avoid, and how error messages read. You see
  sample lines and can change them. These rules are saved, so every later change sounds the same.
- Up to 3 main journeys, as simple steps.
- **A mock-up**, in the form that fits:
  - an app or website: 2 clickable wireframes (grey boxes, real words) to open in your browser
  - a command-line tool: what the terminal will show, including errors
  - a chat bot: sample conversations, including when it gets confused
  - an API: sample requests, answers and error messages
- **Optional:** 2 polished, full-colour versions of the main screens to choose from.
- Skipped for small or behind-the-scenes changes.

### `/plan`: how to build it
- Picks the technology for a new project (a well-known, boring choice unless there's a reason).
- Splits the work into small **slices**. Each one ends in something you can see, with a short
  checklist for "done". Slice 1 is always "set up the project and get every check passing".
- Lists every file it will touch and every edge case it can think of.
- Asks you yes or no on each **one-way door**: a decision that's hard to undo later, like where
  data is stored, or which paid service to use. Building can't start until you've answered all of them.
- Runs a **pre-mortem**: "It's three months later and this failed. Why?" It names the three
  likeliest reasons and how the plan avoids them.
- Puts any "go live" steps aside for `/ship`, so nothing gets published during building.

### `/build`: build it
- First checks that every one-way door has your yes. Just typing `/build` doesn't count.
- Builds slice by slice, writing tests as it goes, until every check passes.
- Matches the design: the layout, the words and the colours you picked.
- Never deploys or publishes anything.
- **At the end, it starts the app on your computer** and gives you the link (or the command)
  plus 2-3 things to try. You click around and say what to change before moving on.

### `/check`: three independent checkers at once
Three separate AI agents look at the work at the same time. They never saw your chat, so they
judge the result, not the intentions:
- **Review:** reads the code for bugs that slip past tests. *Example:* "a habit called `a,b`
  breaks the CSV export".
- **QA:** uses the real app the way a person would, on desktop and phone sizes, including every
  "what can go wrong" path. *Example:* "on a small phone the Export button is hidden".
- **`/personas` (optional, offered after the checks):** 5-6 pretend users, from someone who
  has never opened a terminal to someone who could reverse engineer the app, each played by its
  own agent. Each starts from installing, then tries everything that person would find, and
  notes what breaks and what works but confuses them. *Example:* "the beginner didn't know that
  Finalize moves files, so she stopped". One merged list in `docs/sdlc/qa/`, with screenshots.
  Uses test data only.
- **Security:** looks for ways someone could misuse it. *Example:* "changing the number in the
  link shows another user's data".

You get one answer: **READY**, or **NOT READY** with what to fix.

### `/ship`: save it, back it up, put it live
- Double-checks every checker passed for *this* feature (an old pass doesn't count).
- Shows you the release notes. After your yes, it saves (commits), labels the version (tags)
  and backs it up to GitHub.
- **If the plan has a go-live step:** it first does a full dress rehearsal on your computer with
  the real services, shows you the result, and only then asks "go live?". After your second yes
  it publishes and checks the live version works.
- Suggests an optional clean-up (`/audit`) and adds it to your to-do list.

## Optional extras

### `/explain`: see it as pictures
Offered as a yes/no after `/design`, `/plan` and `/build`, and added to your to-do list.
- **`flows`** (after design): every main journey drawn as a diagram, including **everything
  that can go wrong** (no internet, wrong input, slow reply, logged out) and the exact message
  the user sees each time. That list becomes the checklist for planning and testing.
- **`plan`** (after plan): the main parts and how they talk to each other, plus how data is
  stored, if it's stored. Only offered when the plan is big enough to need it.
- **`built`** (after build): what was actually built, and **where it differs from the plan**.

Diagrams show as pictures on GitHub and in VS Code. For a deeper architecture report, see
[pratexplain](https://github.com/prathamplaystore/pratexplain).

### `/audit <area>`: clean up
One area per run, on a separate branch that's never merged without you. Add `report only` to just
get a list.

| Area | What it looks for |
|---|---|
| `slop` | dead code, copies of the same thing, leftovers from AI edits |
| `tests` | tests that pass without proving anything, tests that fail at random |
| `deps` | outdated packages (safe updates only) |
| `perf` | the slowest build step or the heaviest page |
| `agent-docs` | wrong or outdated instructions for the AI |
| `fuzz` | weird or huge inputs that might crash it |

You can run it on a schedule: `/schedule every Monday 9am: /audit slop pr`.

### `/verify`: quick health check
Runs every check (style, types, tests, build) and shows a pass/fail table. Every step uses it.

### `/looks`: did the screens change by accident?
For web apps. Compares screenshots with saved ones and flags changes the plan didn't ask for.

## It keeps your chat light

AI agents get worse as a conversation fills up. So any work that doesn't need you goes to
**separate helper agents**, which do the heavy lifting and send back a short summary:

- `/check`: review, QA and security run as three helpers at once.
- `/explain`: one helper per diagram, all at once.
- `/personas`: one helper per pretend user, all at once, each in its own browser.
- `/build`: each slice is built by its own helper. Independent slices run at the same time,
  each in its own copy of the project, then get merged.
- `/verify`: a helper runs the checks and returns only the table and the errors, not pages of logs.
- `/plan`: in an existing project, helpers read different parts of the code at the same time.
- `/design`: each mock-up option is made by its own helper.
- `/scope`: web research for existing tools goes to a helper.
- `/audit`: the clean-up runs in a helper, one per area.
- `/ship`: the dress rehearsal runs in a helper.

Your main chat keeps only the decisions and summaries. In agents without helpers (like agy),
the same work runs in the chat, and only the summary is shown.

## Use other AI tools too

During `/setup` it asks which other AI tools you have, and you pick all that you want:
Antigravity (agy), Codex, Claude with another model (Sonnet, Haiku), a local model (LM Studio,
Ollama, opencode, pi) or an API key. It marks the ones it found installed.

Then some steps get a **second opinion** or a **parallel check** from them. For example,
`/check` and `/audit` run Claude's own helpers and an agy pass at the same time and merge what
both found. `/plan` gets a second pre-mortem. Drafts like commit messages can go to a local model.

- Your choice is saved as a short `## Models` section in `CLAUDE.md`, with a suggested
  "which tool for which step" line. Edit it any time.
- **Force a model for any step** by saying so: "use codex for review", "check with agy only".
- How to call each tool lives in `.claude/models.md`, which is only read when it's needed, so
  your chat stays light. Each outside answer is saved to a file and summed up in a few lines.
- It stays within each company's terms: only the official, unmodified tools, signed in as you,
  in read-only mode, one bounded call per task, never touching their login tokens. Private
  documents never go to cloud models.
- Another model's finding is a lead, not a verdict: it gets checked against the code first.

## What it never does without asking

- Write code before you've agreed on what to build.
- Start building while a hard-to-undo decision is still open.
- Deploy or publish anything before `/check` has passed, the rehearsal has run, and you've said yes.
- Make a GitHub repo public.
- Commit secrets, passwords or `.env` files.
- Merge clean-up branches.
- Add a rule to `CLAUDE.md`. When you correct it, it suggests a rule on your to-do list, and
  only adds it if you say yes.

## Words you'll see

| Word | Meaning |
|---|---|
| Agent / helper | A separate AI worker that does one job and reports back |
| Slice | One small piece of the build that you can see working on its own |
| One-way door | A decision that's hard to undo later, so you confirm it |
| Appetite | How much time the idea is worth: a budget, not a guess |
| Commit / push | Save a version / copy it to GitHub |
| Tag | A label on a saved version, like "v1 of the export feature" |
| Deploy / go live | Put it on the internet for others to use |
| Worktree | A second copy of the project, so two helpers don't step on each other |
| Mermaid | A way of writing diagrams as text that GitHub shows as pictures |
| Format hook | Tidies each file automatically after the AI edits it |

## Tips

- One feature at a time. For a tiny tweak, `/build` and `/check` are enough. Anything touching
  logins, payments or personal data should go through every step.
- Your open work lives in `TODOS.md`. Lines starting **You:** need you; **Claude:** lines are
  for the agent. Every reply that leaves work open ends with a short numbered **Pending** list.
- Choices always come numbered, recommended answer first, so you can reply with just "2".
- Running several features at once? Use one session per feature, each in its own worktree
  (`claude -w`).

## Works in

| Where | How to start | What's different |
|---|---|---|
| Claude Code: terminal, desktop app, IDE | `/setup` | Everything works. |
| Claude Code cloud sessions and claude.ai projects | `/setup` (plugin on your account) | Works on the session's repo and branch; no new repo is made. |
| Claude Agent SDK | ask "run setup" | Load skills with `settingSources: ["user", "project"]` and allow the `Skill` tool. |
| Codex (CLI, IDE, app) | `$setup` | Reads `AGENTS.md`; steps are copied to `.agents/skills/` so `$scope`, `$plan`... work. |
| Antigravity (`agy`) | `/setup` | Same as Codex. Helpers run in the chat itself. In agy, `/plan` can trigger agy's own planning mode, so type "run plan" if that happens. |
| T3 Code | say "use the setup skill" | Runs Claude Code or Codex underneath; its `/` menu shows only T3's own commands. |
| Other agents (Cursor, Gemini CLI, Copilot...) | "follow `skills/setup/SKILL.md`" | They read `AGENTS.md`; ask for steps by name ("run review"). |
| Plain chat, no file access | paste `SKILL.md` | You get the files to create. |

If a command isn't in the `/` menu yet, ask by name: "run scope: <idea>". Without helper
agents, the checks run in the same chat and the agent says they weren't independent.

## What's in this repo

```
.claude-plugin/          plugin and marketplace manifests (plugin name: project-setup)
skills/setup/SKILL.md    the /setup instructions
skills/setup/HELP.md     what /setup help shows
skills/setup/template/   what /setup copies into a project
  CLAUDE.md  AGENTS.md  TODOS.md
  .claude/models.md      how to call other AI tools, read only when needed
  .claude/settings.json  .claude/hooks/format.py
  .claude/skills/        scope design explain plan build check review qa personas security ship verify audit looks
  .claude/agents/        reviewer qa persona security test-audit looks explainer verifier
```

To change how the steps behave, edit the files in `skills/setup/template/`. Helpers use your
session's model; set `model: sonnet` in `skills/setup/template/.claude/agents/*.md` to make them
cheaper.

## Troubleshooting

- **`/setup` isn't in the `/` menu:** check the plugin is installed and on (`/plugin`), or that
  `SKILL.md` sits directly in `~/.claude/skills/setup`. Then start a new session.
- **The new commands don't show after setup:** ask by name ("run scope: <idea>"). They appear
  in your next session.
- **A step says a command doesn't exist:** run `/setup` again. It re-checks and fixes `CLAUDE.md`.
- **If another `/setup` exists:** use the full name, `/project-setup:setup`.

## Contributing

Ideas and pull requests are welcome, especially support for more languages and better
templates. Keep the template short: everything in `CLAUDE.md` is read in every session.

## Thanks

Ideas borrowed with thanks: Amazon's Working Backwards (press release and FAQ) and one-way vs
two-way doors, Basecamp's Shape Up (appetite), and the pre-mortem as Shreyas Doshi champions
it. Several workflow ideas (the `/audit` areas, one-question-at-a-time scoping, plan slices
with pass/fail checks, second-model reviews, Codex `agents/openai.yaml`) come from Shantanu
Goel's [skills](https://github.com/shantanugoel/skills).

## License

MIT
