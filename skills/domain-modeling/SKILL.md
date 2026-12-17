---
name: domain-modeling
description: Establish consistent domain language, test domain concepts against scenarios, and record approved glossary terms and consequential architectural decisions.
---

# Domain Modeling

Actively build and sharpen the project's domain model. Challenge ambiguous terms, test relationships with concrete scenarios, and record confirmed language and decisions only with the required approval.

## File structure

For a single bounded context, the conventional structure is:

```text
/GLOSSARY.md
/docs/adr/0001-decision-slug.md
```

For multiple bounded contexts, use a root `GLOSSARY-MAP.md` to point to each context's glossary. System-wide ADRs may live under `docs/adr/`; context-specific ADRs may live beside the relevant context.

Create these artifacts lazily. Do not create empty directories or placeholder files.

## During discovery

### Challenge terminology

Compare user language with the existing glossary. If a term conflicts, explain the discrepancy and ask which meaning is intended. Propose a canonical term for vague or overloaded language, but do not silently rename established concepts.

### Test concepts with scenarios

Use concrete normal, edge, and failure scenarios to test domain relationships. Identify ownership, lifecycle, invariants, and boundaries between concepts. Distinguish domain rules from implementation choices.

### Cross-check repository evidence

When the user describes existing behavior, inspect available code and documentation when access permits. Report contradictions with exact evidence. If the relevant code is unavailable, mark the claim unverified rather than guessing.

## Glossary rules

- Record only project-specific domain concepts, not generic programming vocabulary.
- Define what a concept is in one or two concise sentences.
- Choose one canonical term and list misleading alternatives under `Avoid`.
- Bold other glossary terms when they appear in a definition.
- Keep implementation details, API shapes, and architecture decisions out of the glossary.
- Use the companion [GLOSSARY-FORMAT.md](GLOSSARY-FORMAT.md).

## ADR rules

Offer an ADR only when all three conditions hold:

1. The decision is meaningfully hard to reverse.
2. A future maintainer would find the choice surprising without context.
3. A genuine trade-off among alternatives was considered.

Use [ADR-FORMAT.md](ADR-FORMAT.md). Keep ADRs concise; include alternatives or consequences only when useful. Number new ADRs after inspecting the existing sequence. When a decision changes, add a new ADR that supersedes the old one; preserve repository history rather than deleting prior records unless the repository's approved policy explicitly requires otherwise.

## Authorization and integrity

- Discovery and proposed wording do not authorize persistent changes.
- Before writing a glossary, ADR, or map, present the exact proposed change and obtain explicit user approval.
- Do not modify code, tests, or production systems as part of domain modeling.
- Verify writes and report the exact paths changed.
- Never fabricate repository inspection, decisions, or file-write results.
