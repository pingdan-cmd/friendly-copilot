---
name: dispatching-parallel-agents
description: Use when several independent tasks can be executed at the same time without overlapping writes
---

# Dispatching Parallel Agents

## Rule

Parallelism is allowed only when tasks are independent and their write scopes do not overlap. One agent per task; one owner per file.

## Procedure

1. List tasks and exact write scopes.
2. Reject or serialize any pair with overlapping files.
3. Give each agent the same contract shape: goal, files, test, verification, stop conditions.
4. Run tasks in parallel; collect results.
5. Verify each result independently; integrate in a deterministic order.
6. Run the combined acceptance check.

## Stop

If tasks share state, schema, migration or a generated file, run them sequentially. Do not merge parallel results without a final verification.
