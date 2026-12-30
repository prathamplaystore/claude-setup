# What /setup gave this project

One feature at a time goes through these steps. Each writes `docs/sdlc/<step>.md`, then stops
so you can read it and say what to change.

| Step | What it does | You get |
|---|---|---|
| `/scope <idea>` | For a new idea, first offers 2-3 different directions (app, web, bot...) with trade-offs and things you didn't think of; then asks only what's still open, one question at a time, sets an appetite (how much time it's worth), shows you a launch-day press release (an internal announcement for team changes, a friendly explainer for a tool just for you) and asks you the sceptic's FAQ questions for anything users will see, decides build or hold | direction, press release, appetite, in/out of scope, how we'll know it worked |
| `/design` | Defines your users and the voice and writing style for them, maps up to 3 key flows, and mocks the experience: 2 clickable wireframes for screens, sample sessions for a CLI, sample conversations for a bot, sample requests for an API. Optionally 2 high-fidelity looks. Skipped for internal or one-line changes | `design.md`, `docs/design/` mocks, a Voice section in CLAUDE.md |
| `/plan` | Designs it without writing code: picks the stack for a new project, fits the appetite by cutting scope, options for big choices, every file to touch, hard-to-undo decisions for you to confirm, a pre-mortem, slices with pass/fail checks, an end-to-end demo | `plan.md` |
| `/build` | Builds the plan with tests until `/verify` passes; a new project's first slice scaffolds the stack and fills in the real commands; slices that touch separate files run as parallel agents; ends by starting the app locally for you to try | working code, `build-notes.md` |
| `/check` | Runs `/review`, `/qa` and `/security` at the same time as three independent agents, then gives one READY / NOT READY | all three reports |
| `/review` | A fresh agent hunts for bugs, regressions and scope creep in the change | `review.md` |
| `/qa` | A fresh agent runs the real app (Playwright for web, real requests for APIs, the real binary for CLIs) against scope's success criteria | `qa.md`, e2e tests |
| `/security` | A fresh agent audits the change: OWASP Top 10, STRIDE, secrets, missing auth checks | `security.md` |
| `/ship` | Checks every gate is passed for THIS feature, shows the release notes, and after your OK commits, tags and pushes, then, if the plan has a Go live step, rehearses it on your machine, shows you, and goes live after another yes; adds an optional `/audit` to TODOS.md | `ship.md`, a tag |
| `/explain <flows\|plan\|built>` | Optional, offered after `/design`, `/plan` and `/build` (and added to TODOS.md). Separate agents draw small diagrams in parallel: every flow with its unhappy paths and what the user sees; the planned components, main sequence and an ERD if data is stored; what was actually built and how it differs from the plan | `docs/sdlc/explain/` (Mermaid, renders on GitHub) |
| `/verify` | Lint, types, tests and build, any time | a pass/fail table |
| `/looks` | Pixel-compares screens against baselines when the UI changed | `looks.md` |
| `/audit <target>` | One clean-up on its own branch: `slop`, `tests`, `agent-docs`, `perf`, `deps` or `fuzz`; "report only" changes nothing | `audits.md`, maybe a PR |

Say "review with <model>" for a second opinion from another model. Open work is in `TODOS.md`;
rules go into CLAUDE.md only after you confirm them. Without slash commands, ask by name:
"run plan".
