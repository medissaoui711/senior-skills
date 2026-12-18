---
name: writing-for-agents
description: Write or improve agent-facing skills and instructions by controlling context pointers, information hierarchy, cognitive load, and completion criteria.
---

# Writing for agents

Use when creating or editing an agent-consumed document: a skill, repository instruction file, workflow guide, or document reached through a context pointer. Packaging differs; the writing principles are shared.

When the document is a skill, read [SKILL-MECHANICS.md](SKILL-MECHANICS.md) for frontmatter, invocation choice, and router-skill trade-offs.

## Context pointers
A context pointer identifies material outside the current context and states when to retrieve it. A skill description and a line in a repository instruction file are both pointers. Its wording determines whether and when the target is reached.

A useful pointer states what the material contains and which distinct task branches require reading it. Sharpen a weak pointer before inlining its target. Keep descriptions short because always-loaded text consumes context on every turn.
- Put the main trigger first.
- Use one clear trigger per distinct branch.
- Collapse synonyms that repeat the same branch.
- Avoid repeating identity or purpose obvious from the target.

## Two kinds of load
- **Context load:** material always present in the agent's working context, whether relevant or not.
- **Cognitive load:** the human's effort to remember which documents exist and when to use them.

A pointer keeps detail outside context until needed, at the cost of the pointer itself. Material without a pointer relies on the human to find it. Preserve human agency where judgment matters; reduce needless navigation elsewhere.

## Information hierarchy and progressive disclosure
Separate **steps** (ordered actions) from **reference** (rules, definitions, facts consulted as needed). Place each item at the lowest level that keeps it reliable:
1. **In-file steps:** the primary sequence of actions.
2. **In-file reference:** material every relevant branch needs, or a compact peer set easier to use together.
3. **Disclosed reference:** supporting detail in a separate file reached through a clear pointer.

Progressive disclosure keeps the main path legible by moving branch-specific detail behind a pointer. Inline what every path needs; disclose what only some paths need. Do not split merely to reduce token count if the pointer makes essential information hard to find.

## Co-location and sprawl
Keep a concept's definition, rules, examples, and caveats together under one heading. Co-location avoids assembling one concept from scattered fragments. It differs from duplication: duplication repeats a meaning; scattering fragments one meaning.

Avoid sprawl. Use the hierarchy to disclose reference material and split by genuine task branch or sequence. Keep each file focused on one coherent purpose.

## Steps and completion criteria
Every actionable step should end with an observable completion criterion. A strong criterion is clear, demanding enough to require the actual work, and checkable by another person or deterministic check. Sharpen a vague criterion before splitting a sequence. Split only when later steps demonstrably tempt premature completion and a real context boundary will hide them; an inline helper does not.

## When to split
Split when a real difference in task branch, sequence, ownership, or invocation means different readers need different material. Keep the common core in one place and disclose specialized material through a direct pointer. Avoid files that merely repackage nearby content. For skill-specific splitting and routing, use [SKILL-MECHANICS.md](SKILL-MECHANICS.md).

## Leading words and precise language
Use compact, familiar concepts as anchors for repeated behavior when they make instructions shorter and more precise. Define uncommon terminology locally. Prefer positive descriptions of desired behavior. Retain prohibitions only for necessary hard boundaries and pair them with the safe action.

## Pruning and single sources of truth
- Keep each rule or fact in one authoritative location; link rather than duplicate.
- Treat configuration, scripts, directory structure, and command help as sources of truth. Do not copy easily discoverable facts unless lookup is costly or rationale is otherwise invisible.
- Remove stale, irrelevant, or redundant lines.
- Test whether an instruction changes behavior; delete no-ops.
- Keep descriptions and pointers lean because they are loaded more often than detailed reference.

## Completion criteria
A document is ready when its reader can identify when to use it, follow its hierarchy without losing essential information, complete steps against observable criteria, and locate supporting material through valid pointers. Confirm relative links resolve and frontmatter follows the repository's actual validator.
