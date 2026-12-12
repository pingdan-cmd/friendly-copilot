---
name: systematic-debugging
description: Use when something fails, behaves unexpectedly or a previous fix did not work - find the root cause before editing
---

# Systematic Debugging

## Rule

Do not guess-and-check. Reproduce, isolate, explain, then fix. After three failed fixes, stop and question the design or assumptions.

## Procedure

1. **Reproduce**: capture the exact command, input, environment and error.
2. **Isolate**: narrow the smallest failing case; compare with a working case.
3. **Explain**: state a falsifiable root-cause hypothesis and test it.
4. **Fix**: change the cause, not the symptom; add a regression test.
5. **Verify**: run the failing case, the regression test and the relevant suite.

## Output

Root cause, evidence, fix, regression test, remaining uncertainty.

## Stop

If the cause is still unknown, do not ship a speculative patch. Report what was ruled out.