---
name: writing-skills
description: Use when authoring or updating a skill - keep it triggerable, testable and free of personal or local data
---

# Writing Skills

## Procedure

1. Define the trigger: when should the agent load this skill?
2. Write a description with concrete situations and user phrases.
3. Give a short procedure, output contract and stop conditions.
4. Put detailed references in `references/`; keep SKILL.md scannable.
5. Test with a fresh subagent: does it trigger, follow and verify?
6. Remove personal paths, credentials, customer data and local knowledge.

## Frontmatter

```yaml
---
name: skill-name
description: Use when ...
---
```

## Rule

A skill is a procedure, not a data dump. If it needs a knowledge base, connect it through an external interface instead of bundling it.
