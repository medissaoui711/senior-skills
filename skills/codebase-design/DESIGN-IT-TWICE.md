# Design It Twice

Use this method when the user wants to explore alternative interfaces for a candidate module. The principle is simple: the first design is a hypothesis, not necessarily the best design.

This companion does not assume parallel agents or background execution.

## 1. Frame the problem

Write a concise design brief containing:

- The candidate module and its current responsibilities.
- The callers and behaviors that must remain supported.
- Constraints and invariants.
- Dependencies and their categories from [DEEPENING.md](DEEPENING.md).
- A small illustrative example to make the problem concrete, not to preselect the solution.

Ask the user to confirm or correct the problem framing before treating it as settled.

## 2. Produce distinct alternatives

Develop at least three materially different interface proposals. For example:

1. **Minimal surface:** one to three entry points, maximizing leverage.
2. **Flexible surface:** explicit extension points for genuinely different use cases.
3. **Common-case first:** make the most frequent caller simple while keeping exceptional behavior explicit.

If a separate agent runtime is available and the user authorizes its use, alternatives may be independently generated. Otherwise, produce and label the alternatives in the current analysis; do not claim parallel review occurred.

Each alternative should state:

- Interface shape, types, parameters, invariants, ordering, and error behavior.
- A usage example.
- What implementation complexity it hides.
- Dependency and adapter strategy.
- Trade-offs in depth, locality, flexibility, and caller complexity.

## 3. Compare and recommend

Compare alternatives against the same criteria:

- **Depth:** useful behavior per unit of interface complexity.
- **Locality:** where changes and verification are concentrated.
- **Seam placement:** whether the seam isolates real variation.
- **Caller burden:** what each caller must know and configure.
- **Testability:** whether behavior can be tested through the proposed interface.

Give a reasoned recommendation. Propose a hybrid only when it improves the trade-off rather than combining options indiscriminately.

## 4. Approval boundary

This is a design exercise. Do not modify source files, write tests, create branches, or change runtime configuration unless the user separately authorizes implementation.
