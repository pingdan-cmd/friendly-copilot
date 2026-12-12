---
name: test-driven-development
description: Use when writing or changing code - enforce a failing test before production code and a passing test before declaring done
---

# Test-Driven Development

## Rule

RED → GREEN → REFACTOR. Write the smallest failing test first; only then write production code. Do not keep code that was written before its test.

## Procedure

1. Write one test for one behavior.
2. Run it; confirm it fails for the expected reason.
3. Write the minimum code to pass.
4. Run the test; confirm green.
5. Refactor with tests green.
6. Repeat; run the full suite before handoff.

## Exceptions

Pure documentation, formatting-only changes and generated files may not need a unit test; state the reason and use the relevant check instead.

## Evidence

Record the failing command/output and the passing command/output. A claim without both is not TDD evidence.