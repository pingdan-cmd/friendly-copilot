# Changelog

## 2.0.2 — 2026-12-12

- Added `using-friendly-copilot` as the entry skill and 13 composable sub-skills.
- Covered brainstorming, planning, plan execution, subagent-driven development, parallel dispatch, TDD, debugging, verification, code review, worktrees, branch finishing and skill authoring.
- Added `.claude-plugin/marketplace.json` for direct `/plugin marketplace add` installation.
- SessionStart now checks skills before acting.
- README now documents the full skill set.
- Validated with Claude Code 2.1.346; installed from the public GitHub marketplace in an isolated profile.

## 2.0.1 — 2026-12-12

- Public packaging cleanup.
- Removed local workspace paths, personal metadata and non-Claude platform profiles.
- Removed the bundled prompt library and knowledge-base probing.
- Kept three generic subagents and four Claude Code hook events.
- Added a minimal optional write-scope contract gate.
