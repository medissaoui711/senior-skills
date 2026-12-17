---
name: codebase-design
description: Design deep modules with small, useful interfaces, deliberate seams, testability, leverage, and locality.
---

# Codebase Design

Design **deep modules**: substantial behavior behind a small, coherent interface, placed at a deliberate seam and testable through that interface. The goal is leverage for callers, locality for maintainers, and testability for everyone.

## Shared vocabulary

Use these terms consistently:

- **Module:** anything with an interface and an implementation; may be a function, class, package, or larger slice. Avoid using “component” or “service” as a substitute when discussing module depth.
- **Interface:** everything a caller must know to use a module correctly: types, invariants, ordering, error modes, configuration, and performance characteristics.
- **Implementation:** the behavior behind the interface.
- **Depth:** the amount of useful behavior a caller can access per unit of interface complexity. Deep modules hide substantial complexity behind a small interface; shallow modules expose nearly as much complexity as they hide.
- **Seam:** the location where behavior can be changed without editing the caller or the implementation that uses it.
- **Adapter:** a concrete implementation that satisfies an interface at a seam.
- **Leverage:** capability delivered to callers relative to the interface they must learn.
- **Locality:** the degree to which changes, bugs, knowledge, and verification remain concentrated in one place.

## Deep versus shallow

A deep module has a small, stable interface and hides meaningful behavior. A shallow module exposes many methods, parameters, or configuration options while doing little internally.

When evaluating a design, ask:

- Can the number of entry points be reduced?
- Can parameters and configuration be simplified?
- Can more complexity be hidden behind the interface?
- Does the module remove complexity from callers, or merely forward it?
- Is the seam real, or is it indirection without a second justified adapter?

## Design principles

1. **Depth belongs to the interface.** Internal implementation may contain smaller parts and internal seams that are not exposed to callers.
2. **Deletion test.** Imagine deleting the module. If complexity disappears, it may be a pass-through. If complexity spreads across callers, the module may be earning its place.
3. **Interface is the test surface.** Tests should exercise observable behavior through the same interface callers use.
4. **Do not invent seams.** A seam is justified when behavior genuinely varies or at least two adapters are warranted, commonly production and test adapters.
5. **Inject dependencies.** Prefer passing dependencies through a clear interface over constructing hidden dependencies internally.
6. **Control side effects.** Keep pure decisions separate from I/O and externally visible mutations where practical.
7. **Optimize for change.** Favor designs that localize likely changes and keep callers insulated from implementation details.

## Designing for testability

- Accept dependencies rather than constructing them invisibly.
- Return explicit results where practical instead of hiding behavior in side effects.
- Keep the public surface small.
- Test outcomes through the module's interface, not private implementation state.
- Use realistic adapters for local substitutes and mocks for true external dependencies.

## Companion guidance

- [DEEPENING.md](DEEPENING.md) describes dependency categories, seam discipline, and testing strategy.
- [DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md) provides a runtime-independent way to compare alternative interfaces without assuming parallel sub-agents exist.
