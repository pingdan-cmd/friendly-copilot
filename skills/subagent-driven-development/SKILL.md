---
name: subagent-driven-development
description: Use when a ready plan should be implemented through fresh Claude Code subagents, one task at a time, with review between tasks
---

# Subagent-Driven Development

## Rule

Use Claude Code subagents for execution, not external platform models. Give each subagent one task, one write scope and one verification command. Review before starting the next task.

## Procedure

1. Prepare the task packet: goal, files, interfaces, test, verification, stop conditions.
2. Dispatch a fresh `executor` subagent for the task (Task tool or `/agents`).
3. When it returns, inspect the diff and run the verification yourself.
4. Dispatch a read-only `verifier` subagent for an independent check when risk is non-trivial.
5. Fix or re-dispatch only within the same scope.
6. Mark the task done with evidence; continue.

## Guardrails

- Never let two subagents write the same file concurrently.
- Do not accept a subagent's claim without running the stated check.
- Keep the plan and task status current.
