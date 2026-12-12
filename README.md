# 友好的副驾驶 / friendly-copilot

A Claude Code plugin with **14 composable skills** for brainstorming, planning, subagent execution, TDD, debugging, review and verification.

It is intentionally generic:

- **Skill-first.** `using-friendly-copilot` tells the agent to load the relevant skill before acting.
- **Subagents, not platform models.** Execution can be delegated to Claude Code subagents.
- **No bundled knowledge base.** The plugin ships no personal or organizational context; connect your own MCP or external store when needed.
- **No acceptance theater.** Stop is an advisory closeout message, not a substitute for verification.

## Skills

| Skill | Use it when |
|---|---|
| `using-friendly-copilot` | Starting any task; routes to the right skill |
| `brainstorming` | The request is new, ambiguous or expensive to undo |
| `writing-plans` | Requirements are settled; need an executable plan |
| `executing-plans` | A written plan should be executed with checkpoints |
| `subagent-driven-development` | A plan should run through fresh subagents |
| `dispatching-parallel-agents` | Several tasks are independent and non-overlapping |
| `test-driven-development` | Writing or changing code |
| `systematic-debugging` | A bug or unexpected failure needs root cause |
| `verification-before-completion` | Before saying done, fixed or passing |
| `requesting-code-review` | A change is ready for an independent review |
| `receiving-code-review` | Review feedback needs a measured response |
| `using-git-worktrees` | Work should be isolated from the current checkout |
| `finishing-a-development-branch` | Merge, PR, keep or discard a branch |
| `writing-skills` | Authoring or updating a skill |

Skills auto-trigger from their descriptions. You can also invoke the entry skill explicitly.

## What is inside

```text
.claude-plugin/plugin.json
.claude-plugin/marketplace.json
.claude-plugin/icon.png
skills/using-friendly-copilot/SKILL.md
skills/brainstorming/SKILL.md
skills/writing-plans/SKILL.md
skills/executing-plans/SKILL.md
skills/subagent-driven-development/SKILL.md
skills/dispatching-parallel-agents/SKILL.md
skills/test-driven-development/SKILL.md
skills/systematic-debugging/SKILL.md
skills/verification-before-completion/SKILL.md
skills/requesting-code-review/SKILL.md
skills/receiving-code-review/SKILL.md
skills/using-git-worktrees/SKILL.md
skills/finishing-a-development-branch/SKILL.md
skills/writing-skills/SKILL.md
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

## Subagents

Claude Code supports custom subagents in `agents/` (Markdown + YAML frontmatter). This plugin ships three:

| Agent | Role | Access |
|---|---|---|
| `intake` | Decide whether work can start; ask at most one question | read-only |
| `executor` | Execute one approved slice | read/write/bash |
| `verifier` | Re-run checks and report gaps | read-only |

The main agent delegates with the Task tool or `/agents`. It does **not** dispatch the task to external platform models.

## Install

### Claude Code marketplace

```bash
/plugin marketplace add pingdan-cmd/friendly-copilot
/plugin install friendly-copilot@friendly-copilot-marketplace
```

### Local plugin directory

```bash
claude --plugin-dir /path/to/friendly-copilot
```

Or unzip the release asset and point `--plugin-dir` at the extracted `friendly-copilot/` folder.

Requirements: Claude Code with plugin support; Python 3.10+ on `PATH`; Windows/macOS/Linux.

## Hooks

| Event | What it does |
|---|---|
| SessionStart | Injects the skill-first bootstrap |
| UserPromptSubmit | Emits a clarification card only for very short prompts; a stop card for high-risk wording |
| PreToolUse | If a project opts in with `.friendly-copilot/contract.json`, checks the target against `write_set`; otherwise passes |
| Stop | Emits an advisory closeout `systemMessage`; never blocks |

## Boundaries

- PreToolUse is a local write-scope gate, not a correctness proof.
- Stop does not perform acceptance.
- High-risk actions (delete, publish, permissions, install, payment) need human approval.
- No knowledge base, credentials, local paths or user data are bundled.
- License: MIT.
