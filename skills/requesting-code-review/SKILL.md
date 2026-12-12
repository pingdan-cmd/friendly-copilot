---
name: requesting-code-review
description: Use when a change is ready for an independent review or a second pair of eyes
---

# Requesting Code Review

## Rule

Ask for review with a packet, not a vague “look at this”. The reviewer must be able to check the change without reconstructing your context.

## Packet

- Goal and acceptance criteria
- Files changed and why
- Test/verification commands and results
- Known risks and open questions
- What not to change

## Procedure

1. Prepare the packet.
2. Use a read-only `verifier` subagent or a human reviewer.
3. Ask for findings ordered by severity; require file/line evidence.
4. Do not self-approve or ignore a critical finding.

## Output

Findings, evidence, decision, follow-up.