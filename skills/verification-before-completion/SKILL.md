---
name: verification-before-completion
description: Use before saying done, fixed, passing or complete - require fresh evidence for every claim
---

# Verification Before Completion

## Rule

No completion claim without a fresh check. “It should work” is not evidence.

## Checklist

- Acceptance criteria: each one checked
- Tests: relevant suite run, with command and result
- Build/type/lint: run if the project has them
- Diff: reviewed for scope creep, debug leftovers and secrets
- Manual path: exercised when automation cannot cover it
- Unverified: listed explicitly

## Output

```text
Status: done / partial / blocked
Verified: <commands and results>
Unverified: <items and why>
Boundary: <risks>
```

If a required check cannot run, say so; do not mark the task done.