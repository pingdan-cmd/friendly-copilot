---
name: using-friendly-copilot
description: Use when starting any conversation or task - establishes the skill-first rule for this plugin and routes to brainstorming, planning, execution, debugging, review, verification, worktrees or skill authoring
---

# Using friendly-copilot

## The rule

Before any response or action — including a clarifying question or opening a file — check whether one of this plugin's skills applies. If there is even a small chance it applies, load it first. Announce: “Using [skill] to [purpose].” Then follow it.

User instructions and project rules override these skills. A dispatched subagent with a specific task may skip this entry skill.

## Route

| Situation | Load first |
|---|---|
| New feature, change, unclear request | `brainstorming` |
| Requirements are settled; need a step-by-step plan | `writing-plans` |
| Execute a written plan with checkpoints | `executing-plans` |
| Execute a plan through fresh subagents | `subagent-driven-development` |
| Several independent tasks can run in parallel | `dispatching-parallel-agents` |
| Write or change code | `test-driven-development` |
| Bug, failure, unexpected behavior | `systematic-debugging` |
| About to say “done” or “fixed” | `verification-before-completion` |
| Ask for a review | `requesting-code-review` |
| Respond to review feedback | `receiving-code-review` |
| Isolate work in a branch/worktree | `using-git-worktrees` |
| Merge, PR, keep or discard a branch | `finishing-a-development-branch` |
| Author a new skill | `writing-skills` |

## Red flags

| Thought | Reality |
|---|---|
| “This is just a small task” | Small tasks still get the relevant process skill. |
| “I need context first” | Skill check comes before exploration. |
| “I remember the skill” | Read the current version; do not rely on memory. |
| “The skill is overkill” | Use it or state why it does not apply. |
| “I’ll just do one thing first” | Check before acting. |

## Boundaries

- This plugin bundles no knowledge base, credentials or user data. Use your own MCP or external store when context is needed.
- Do not dispatch work to external platform models. Delegate to Claude Code subagents when delegation is useful.
