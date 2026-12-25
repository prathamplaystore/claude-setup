# TODOS — task queue

One item per line: `- [ ] <task> (<date>, found during <stage/session>)`.

Rules (for agents and humans):
- Agents APPEND out-of-scope work they discover here instead of expanding the
  current task's scope.
- Nobody starts a queue item unless explicitly asked — new cycles pick from
  this list via `/scope`.
- Done items get checked, not deleted (git history keeps this honest).

- [ ] (empty — items get appended here as work surfaces them)
