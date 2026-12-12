---
name: writing-plans
description: Use when requirements are settled and a multi-step change needs an implementation plan before code is touched
---

# Writing Plans

## Rule

Write a plan that a competent engineer who has never seen this project can execute. Assume they know the language, but not your decisions. Include exact files, interfaces, tests and verification.

## Procedure

1. Read the approved spec and map the files to create or change.
2. Split the work into tasks that each produce an independently testable result.
3. For every task list: files, exact steps, test first, verification command, and commit point.
4. Put risks, rollback and out-of-scope items in the header.
5. Save the plan where the user prefers (default `docs/friendly-copilot/plans/YYYY-MM-DD-<name>.md`).

## Task shape

```markdown
### Task N: <deliverable>
- Files: <paths>
- Test: <failing test to add>
- Steps: <small actions>
- Verify: <command and expected result>
- Commit: <message>
```

## Stop

Do not implement while writing the plan. If a task cannot be verified, split it until it can.