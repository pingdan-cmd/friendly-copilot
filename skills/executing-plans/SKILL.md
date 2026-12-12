---
name: executing-plans
description: Use when a written implementation plan exists and the work should be executed in order with checkpoints
---

# Executing Plans

## Rule

Execute one task at a time, verify it, then move on. Do not rewrite the plan silently; if reality differs, stop and update the plan with the user.

## Procedure

1. Read the whole plan and run the baseline tests.
2. Pick the next unchecked task; announce it.
3. Follow the task's test-first steps exactly.
4. Run the task's verification; record the command and result.
5. Mark the task done only with evidence; commit if the plan says so.
6. Repeat. Run the full acceptance check at the end.

## Stop

- Baseline is already red: report it before adding changes.
- A task fails twice: switch to `systematic-debugging`.
- The plan is wrong: update the plan and ask before continuing.

## Output

Changed files, commands run, evidence, unfinished tasks, boundaries.