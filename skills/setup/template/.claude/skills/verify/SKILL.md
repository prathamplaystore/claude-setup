---
name: verify
description: Run this project's lint, type-check, tests and build from CLAUDE.md and report pass or fail. Use after any code change, before saying work is done.
---

# Verify

Run each check listed under "Commands" in CLAUDE.md that exists: lint, format check,
type-check, tests, build. Run them all even if one fails.
If only the format check fails (common where the format hook doesn't run), run the formatter
once and check again.

Report a short table (check, pass/fail, time) and the exact failing output. If a command
in CLAUDE.md is wrong or missing, say so and fix CLAUDE.md, never the definition of success.
Don't change product code from here unless the user or the calling stage asked you to.
