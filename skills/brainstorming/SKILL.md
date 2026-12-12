---
name: brainstorming
description: Use when a request is new, ambiguous, creative or expensive to undo - turn it into an agreed spec before writing code or changing behavior
---

# Brainstorming

## Rule

Do not write code or change behavior until the user has approved a short spec. Ask one question at a time; prefer inspecting the project over asking what you can find out yourself.

## Procedure

1. Restate the problem in one or two sentences.
2. Find the current behavior, constraints and users; read the relevant files.
3. Ask only the question that most changes the design. Offer a recommended default.
4. Present 2-3 approaches with trade-offs; recommend one.
5. Present the design in small chunks: scope, non-goals, flows, data, failure modes, acceptance.
6. Get explicit approval; then save the spec where the user prefers (default `docs/friendly-copilot/specs/YYYY-MM-DD-<name>.md`).

## Spec minimum

- Problem and users
- In scope / out of scope
- Main flow and edge cases
- Data and interfaces
- Risks and rollback
- Acceptance checks

## Stop

If a requirement is still ambiguous, stop and ask one focused question. Do not start implementation with an unapproved guess.