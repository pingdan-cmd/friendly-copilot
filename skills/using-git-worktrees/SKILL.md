---
name: using-git-worktrees
description: Use when work should be isolated from the current checkout before implementation
---

# Using Git Worktrees

## Procedure

1. Check `git status`; do not hide uncommitted user changes.
2. Create a branch and worktree in a sibling directory.
3. Run the project's setup and baseline tests in the worktree.
4. Do the work there; keep the original checkout untouched.
5. Remove the worktree only after merge or explicit discard.

## Guardrails

- Never force-remove a dirty worktree.
- Do not move or delete the user's files.
- If the project has no test baseline, record that before starting.
