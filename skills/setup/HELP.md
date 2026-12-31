# What /setup gave this project

Build one feature at a time with these steps, in order. Each step does one job, saves its notes
in `docs/sdlc/`, then stops so you can read them and say what to change.

```
/scope → /design → /plan → /build → /check → /ship
```

| Step | In plain words | You get |
|---|---|---|
| `/scope <idea>` | Decides what to build. Offers 2-3 ways to do it, asks how much time it's worth, shows **Kept** and **Cut** lists, and writes the story of the finished thing first (a press release, a team note, or a note to yourself), then asks the hard questions | `scope.md` |
| `/design` | Who it's for, how it should talk to them, the main journeys, and a mock-up you can open: wireframes, sample terminal output, sample chats or sample API replies. Optionally 2 polished looks | `design.md`, mock-ups in `docs/design/` |
| `/plan` | How to build it: the tech, small slices with "done" checklists, and a yes/no from you on each hard-to-undo decision. Go-live steps are kept for `/ship` | `plan.md` |
| `/build` | Builds it slice by slice, with tests, until every check passes. Never deploys. Ends by starting the app on your computer for you to try | the working app, `build-notes.md` |
| `/check` | Three independent checkers at once: code review, real-use testing (QA) and security. One READY / NOT READY. Then offers `/personas` | `review.md`, `qa.md`, `security.md` |
| `/ship` | Confirms every check passed, shows release notes, and after your yes saves, tags and backs up. If the plan goes live: a full rehearsal on your computer first, then live after a second yes | `ship.md`, a version tag |

**Optional extras**

| Step | In plain words | You get |
|---|---|---|
| `/explain flows\|plan\|built` | Diagrams, offered after design, plan and build: every journey with everything that can go wrong; how the parts fit; what was built versus the plan | `docs/sdlc/explain/` |
| `/personas` | 5-6 pretend users, from a complete beginner to a power user, each an agent using the real app from install to every feature. Finds what breaks and what works but confuses | `docs/sdlc/qa/` |
| `/audit <area>` | One clean-up on its own branch: `slop`, `tests`, `deps`, `perf`, `agent-docs` or `fuzz`. Add "report only" to just get a list | `audits.md` |
| `/verify` | Quick health check: style, types, tests, build | a pass/fail table |
| `/looks` | For web apps: did any screen change by accident? | `looks.md` |
| `/review`, `/qa`, `/security` | Run one of `/check`'s checkers on its own | its report |

Heavy work (checks, slices, diagrams, mock-ups) runs in separate helper agents, so this chat
stays short and sharp. Other AI tools you picked at setup (agy, Codex, local models...) are listed in CLAUDE.md
`## Models` and give second opinions in `/plan`, `/check`, `/review`, `/security` and `/audit`.
Force one any time: "use codex for review".
Open work is in `TODOS.md`. Rules go into CLAUDE.md only after you say yes. If a command
isn't in the `/` menu, ask by name: "run plan".
