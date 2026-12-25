---
name: looks
description: Optional gate — pixel-compare the UI against committed baseline screenshots. Run when UI or styling changed.
context: fork
agent: looks
disable-model-invocation: true
---

Compare the app's screens against the baselines in `tests/looks/` and judge every difference against `docs/sdlc/scope.md`. Write `docs/sdlc/looks.md`.

The file `docs/sdlc/looks.md` is the required deliverable: the user asked for it, and the next
stage reads it from disk. Write it even when the answer is "nothing to review" or "not
applicable", then return a three-line summary. Do only this step, then stop.
