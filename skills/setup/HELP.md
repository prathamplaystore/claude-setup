# What /setup gave this project

One feature at a time goes through these steps. Each writes `docs/sdlc/<step>.md`, then stops
so you can read it and say what to change.

| Step | What it does | You get |
|---|---|---|
| `/scope <idea>` | Asks only what the code can't answer, one question at a time; cuts the idea to the smallest useful version; decides build or hold | problem, in/out of scope, how we'll know it worked |
| `/plan` | Designs it without writing code: options for big choices, every file to touch, edge cases, slices with pass/fail checks, an end-to-end demo | `plan.md` |
| `/build` | Builds the plan with tests until `/verify` passes; slices that touch separate files run as parallel agents | working code, `build-notes.md` |
| `/check` | Runs `/review`, `/qa` and `/security` at the same time as three independent agents, then gives one READY / NOT READY | all three reports |
| `/review` | A fresh agent hunts for bugs, regressions and scope creep in the change | `review.md` |
| `/qa` | A fresh agent runs the real app (Playwright for web, real requests for APIs, the real binary for CLIs) against scope's success criteria | `qa.md`, e2e tests |
| `/security` | A fresh agent audits the change: OWASP Top 10, STRIDE, secrets, missing auth checks | `security.md` |
| `/ship` | Checks every gate is passed for THIS feature, shows the release notes, and after your OK commits, tags and pushes | `ship.md`, a tag |
| `/verify` | Lint, types, tests and build, any time | a pass/fail table |
| `/looks` | Pixel-compares screens against baselines when the UI changed | `looks.md` |
| `/audit <target>` | One clean-up on its own branch: `slop`, `tests`, `agent-docs`, `perf`, `deps` or `fuzz`; "report only" changes nothing | `audits.md`, maybe a PR |

Say "review with <model>" for a second opinion from another model. Open work is in `TODOS.md`;
rules go into CLAUDE.md only after you confirm them. Without slash commands, ask by name:
"run plan".
