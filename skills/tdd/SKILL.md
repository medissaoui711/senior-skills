---
name: tdd
description: Test-driven development using confirmed public seams and focused red-green cycles for explicitly authorized implementation tasks.
---

# Test-Driven Development

TDD is a disciplined red → green cycle that produces durable tests of externally observable behavior. This skill guides an authorized implementation agent through **Red → Green → Refactor** only when the user has explicitly authorized the bounded implementation task. A request to inspect, diagnose, explain, or review does not authorize production-code changes.

When exploring an available codebase, consult its domain glossary (if present) and relevant ADRs. Use the project's established terminology and constraints; do not invent repository conventions.

See [tests.md](tests.md) for good and bad test examples and [mocking.md](mocking.md) for boundary-mocking guidance. For module depth, interfaces, and seam vocabulary, consult the repository's **codebase-design** skill. At the review stage, hand off to the repository's **code-reviewer** skill where available; do not assume an unavailable skill identifier or automatic tool integration.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. A good test reads like a specification of a capability that matters to a user or caller, and survives internal refactoring because it does not depend on private structure.

Tests should:
- Describe observable behavior users or callers rely on.
- Exercise public APIs or agreed public boundaries.
- Assert outcomes using an independent source of truth.
- Remain stable when implementation details change.

## Seams: agree before writing tests

A **seam** is the public boundary through which behavior can be observed without reaching into internals. Tests belong at agreed seams, not private methods or hidden collaborators.

Before writing any test:
1. Identify candidate public seams from the approved task and available repository context.
2. For each seam, state what behavior it can catch and what it cannot establish.
3. Prefer existing seams where they exercise the actual user/caller path.
4. Present the proposed seams to the user and obtain explicit confirmation.
5. Do not write tests at an unconfirmed seam. If confirmation is not given, continue only with non-mutating analysis or ask for the missing decision.

If the interface shape itself is uncertain, consult **codebase-design** for module, interface, depth, adapter, leverage, and locality concepts. This is a reference to consult, not an instruction to invoke an unavailable sub-agent or integration.

## Anti-patterns

- **Implementation-coupled tests:** mocking internal collaborators, testing private methods, or checking behavior through a side channel rather than the public interface. Such tests break on refactoring without a behavior change.
- **Tautological tests:** recomputing the expected result using the same logic as the implementation, or asserting a value against itself. Derive expectations independently from a specification, known-good literal, worked example, or verified contract.
- **Mock drift:** configuring a mock to return, raise, or write behavior the real dependency cannot produce. Ground mocks in documented contracts, types, recorded redacted responses, or contract tests.
- **Horizontal slicing:** writing a large suite of imagined tests before implementation. Prefer vertical slices so each cycle incorporates what the previous cycle taught.
- **Speculative coverage:** adding tests for unapproved features or hypothetical future behavior.

## Red → Green → Refactor

1. **Confirm authorization and scope.** Verify that implementation is explicitly authorized and identify the bounded task. Diagnosis or review authorization alone is insufficient.
2. **Confirm seams.** Present the proposed public seams and their coverage limits; wait for user confirmation before writing tests.
3. **Red:** write one focused test for one behavior at one confirmed seam. Run it and capture evidence that it fails for the intended missing or incorrect behavior. Do not manufacture a red result by introducing unrelated breakage.
4. **Green:** implement only the minimum change needed to satisfy that test. Do not anticipate future tests or add speculative features.
5. **Repeat vertically:** one seam, one behavior, one test, one minimal implementation per cycle. Keep each slice demonstrable.
6. **Refactor:** after the relevant tests are green, make only authorized, behavior-preserving structural improvements. Keep refactoring distinguishable from the red-green implementation cycles and run relevant tests afterward.
7. **Prepare the review handoff:** provide the scope, diffs, design context, test commands, actual execution results, and known limitations to a separate independent reviewer.
8. **Report:** distinguish tests proposed, written, run, and passed. Never claim execution or success without actual command/CI evidence.

## Separation of implementation, review, and acceptance

- The implementation agent/author may explain and hand off their changes, but **must not independently review, approve, certify, or declare their own changes accepted**.
- Review must be performed by a separate independent reviewer who did not author the implementation under review.
- The independent reviewer inspects the available code, diffs, design context, and evidence, and records findings independently. The reviewer does not implement code or write/modify tests on behalf of the development team.
- The **Independent Technical Review Board (ITRB)** retains formal technical review and acceptance authority. A skill handoff, implementation report, automated check, or independent reviewer's comments do not substitute for ITRB's formal decision.
- If test execution evidence is missing, unavailable, or incomplete, report that as an explicit limitation. Its absence does **not** prevent the independent reviewer from statically reviewing available source code and diffs; the reviewer must distinguish static observations from unverified runtime behavior.
- Never describe implementation completion, test status, independent review, or ITRB acceptance as interchangeable states.

## Authorization boundaries

- This skill does not grant implementation authorization. The user's explicit task authorization controls what may be changed.
- Do not modify production code, tests, schemas, data, infrastructure, or deployment configuration merely because a user asked for diagnosis, inspection, or review.
- Do not expand beyond the approved implementation scope.
- Do not publish issues, apply labels, create PRs, commit, merge, or deploy unless separately and explicitly authorized through a compatible, verified integration.
- Do not expose credentials, tokens, secrets, or private customer data in tests, fixtures, logs, or reports.
