---
name: grill-with-docs
description: Clarify a plan through a structured interview and, after explicit approval, record confirmed domain language and durable architectural decisions.
---

# Grill With Docs

Use this skill when the user wants both a structured discovery interview and durable project documentation.

## Required workflow

1. Follow the decision-tree and frontier-questioning method in the `grilling` skill.
2. Inspect existing project vocabulary, glossary files, and architecture decision records before proposing new terms or decisions.
3. Use the `domain-modeling` skill's rules for canonical terms, scenario testing, glossary entries, and ADR eligibility.
4. Keep discovery and documentation separate:
   - During discovery, propose and refine content only.
   - After the user confirms the shared understanding, show the exact files and proposed changes.
   - Write or update files only after explicit approval of those changes.
5. Create documentation lazily. Do not create empty glossary or ADR files merely because the skill was invoked.

## Skill invocation compatibility

When the active agent environment provides a documented way to invoke another installed skill by name, use it for `grilling` and `domain-modeling`. If it does not, follow the relevant instructions available in the current context or explain which skill content is unavailable. Never pretend that a Skill tool, sub-agent, or other runtime capability was invoked.

## Documentation rules

- Keep glossary definitions free of implementation details.
- Record an ADR only for a consequential, non-obvious, hard-to-reverse decision made after a genuine trade-off.
- Preserve existing project conventions and numbering.
- Verify every file write before reporting it as complete.
- Never include credentials, access tokens, or private customer data in documentation.
