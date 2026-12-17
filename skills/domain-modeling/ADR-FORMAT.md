# ADR Format

ADRs live in `docs/adr/` and use sequential numbering: `0001-short-decision-title.md`.

Create the directory only when the first approved ADR is needed.

## Minimal template

```md
# {Short title of the decision}

{One to three sentences covering the context, decision, and reason.}
```

## Optional sections

Add these only when they preserve information a future maintainer will need:

- **Considered Options** — meaningful alternatives and why they were rejected.
- **Consequences** — non-obvious effects of the decision.
- **Status** — proposed, accepted, superseded, or deprecated, if the repository uses status metadata.

## When to record an ADR

All three must be true:

1. The decision is hard or costly to reverse.
2. The decision would be surprising without an explanation.
3. The choice followed a genuine trade-off among alternatives.

Examples include architectural shape, integration patterns between bounded contexts, technology choices with material lock-in, ownership boundaries, deliberate deviations from common practice, and constraints not visible in code.

## Numbering and supersession

Inspect the existing ADR directory before choosing the next number. When a decision changes, add a new ADR that references the superseded decision. Do not delete historical ADRs merely because implementation has evolved.
