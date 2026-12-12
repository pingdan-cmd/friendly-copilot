# 友好的副驾驶 / friendly-copilot

A small Claude Code plugin for **intake → execution → verification → closeout**.

It is intentionally generic:

- **No platform-model routing.** Work is delegated to Claude Code subagents.
- **No bundled knowledge base.** The plugin ships no personal or organizational context; connect your own MCP or external store when needed.
- **No acceptance theater.** Stop is an advisory closeout message, not a substitute for verification.

## What is inside

```text
.claude-plugin/plugin.json
skills/friendly-copilot/SKILL.md
agents/intake.md
agents/executor.md
agents/verifier.md
hooks/hooks.json
hooks/session_start.py
hooks/user_prompt.py
hooks/pre_tool.py
hooks/stop.py
tests/test_plugin_contract.py
```

## Subagents, not platform dispatch

Claude Code supports custom subagents in `agents/` (Markdown + YAML frontmatter). This plugin ships three:

| Agent | Role | Access |
|---|---|---|
| `intake` | Decide whether work can start; ask at most one question | read-only |
| `executor` | Execute one approved slice | read/write/bash |
| `verifier` | Re-run checks and report gaps | read-only |

The main agent delegates with the Task tool or `/agents`. It does **not** dispatch the task to external platform models.

## Install (local)

```bash
claude --plugin-dir /path/to/friendly-copilot
```

Or unzip the release asset and point `--plugin-dir` at the extracted `friendly-copilot/` folder.

Requirements: Claude Code with plugin support; Python 3.10+ on `PATH`; Windows/macOS/Linux.

## Hooks

| Event | What it does |
|---|---|
| SessionStart | Injects a short generic workflow bootstrap |
| UserPromptSubmit | Emits a clarification card only for very short prompts; a stop card for high-risk wording |
| PreToolUse | If a project opts in with `.friendly-copilot/contract.json`, checks the target against `write_set`; otherwise passes |
| Stop | Emits an advisory closeout `systemMessage`; never blocks |

## Boundaries

- PreToolUse is a local write-scope gate, not a correctness proof.
- Stop does not perform acceptance.
- High-risk actions (delete, publish, permissions, install, payment) need human approval.
- No knowledge base, credentials, local paths or user data are bundled.
- License: MIT.
