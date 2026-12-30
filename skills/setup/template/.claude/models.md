# Using other models

Read this only when a step uses another model (CLAUDE.md `## Models`, or the user asks: "use
codex for review", "check with agy too"). The user's choice always wins over the `Per step` line.

## Rules (the tools' terms of service)
- Only the official, unmodified tools, signed in with the user's own accounts. Never wrap one
  as a proxy or API endpoint for something else.
- Never read, copy or pass on their login tokens or stored credentials. Read API keys only
  from the environment, never print them.
- Read-only: outside tools never edit the project. Give them the question and let them read;
  you apply anything worth applying.
- One bounded call per task, with a timeout. No retry loops, no fan-out across accounts. If a
  tool fails or isn't signed in, say so and carry on without it.
- Never send private documents (finances, contracts, personal notes, credentials) to a cloud
  model. Those go only to a local model, or not at all.

## How to call them
Run from the project folder. Each call writes its answer to `docs/sdlc/<step>-<tool>.md`
(e.g. `review-agy.md`), and you report back only its main findings in a few lines.

| Tool | Command (read-only, bounded) |
|---|---|
| Antigravity (agy) | `agy -p "<self-contained task>" --mode plan --output-format json --print-timeout 300s` (read `response` and `status`) |
| Codex | `codex exec --sandbox read-only "<task>"` |
| Claude, another model | `claude -p --model sonnet "<task>"` (or `haiku`, `opus`), with only read tools allowed |
| LM Studio | its local server (`lms server start`), OpenAI-style API at `http://localhost:1234/v1` |
| Ollama | `ollama run <model> "<task>"` |
| opencode / pi | their non-interactive run command, read-only |
| API key | the provider's official SDK or HTTP API, key from the environment |

The prompt must stand on its own: the other tool sees nothing of this session. Say what to
read (files, the diff), what to look for, and the shape of the answer (ranked findings with
`path:line`).

## Where they help
- `/check` and `/audit`: run the outside pass at the same time as this session's own helpers
  (in the background, so they overlap), then merge: findings both raised first, then each
  one's own, and say which tool found what.
- `/plan`: a second pre-mortem. `/review`, `/security`: a second opinion.
- Drafts (commit messages, boilerplate docs): a local model, if the user set that.
A second model's finding is a lead, not a verdict: check it against the code before acting.
