---
name: to-tickets
description: Turn an approved plan, specification, or conversation into a reviewable set of vertical-slice ticket proposals with blockers and dependencies.
disable-model-invocation: true
---

# To Tickets

Convert an approved plan, specification, or relevant conversation into a **proposed ticket set**. The default deliverable is a reviewable breakdown in the conversation, not published issues or persistent ticket files.

## Working principles

- Work from the approved plan/specification and context already available. Do not silently expand scope.
- Prefer independently demonstrable end-to-end vertical slices over horizontal layer-by-layer tasks.
- Identify blockers and dependency edges explicitly. A ticket with no genuine blocker can start immediately.
- Use project glossary terminology and respect applicable ADRs.
- Inspect relevant repository context when available; distinguish observed facts from assumptions and unknowns.
- Preserve the expand–contract approach for wide, mechanical refactors that cannot safely land as independent vertical slices.
- Do not invent repository facts, implementation choices, acceptance evidence, tracker identifiers, or dependency links.

## Process

### 1. Gather context

Use the supplied approved plan, specification, and conversation. If the user provides a reference to an accessible specification or issue, read the relevant content before deriving tickets. If a reference cannot be accessed, state that limitation and do not infer its contents.

### 2. Explore the codebase when available

Inspect relevant code and project documentation when repository access is available and useful. Use the domain glossary consistently and respect relevant ADRs. Identify existing patterns and constraints only when verified. Consider preparatory refactoring where it materially reduces implementation risk; explain why rather than adding speculative work.

### 3. Draft vertical slices

Break the work into narrow, complete paths through the relevant layers (for example, data, API, UI, and tests where those layers exist). Each slice should be independently demonstrable or verifiable and sized to be actionable in a fresh work session.

For each proposed ticket, include:
- **Title:** short, descriptive, and domain-aligned.
- **What to build:** the end-to-end behavior delivered from the user's perspective.
- **Blocked by:** only the tickets that genuinely gate starting this work, or "None (can start immediately)".
- **Acceptance criteria:** observable, verifiable outcomes, without claiming they have already passed.
- **Assumptions / open questions:** include only when relevant.

Prefer preparatory refactoring first when necessary, but do not create refactor-only tickets without a clear rationale.

### 4. Handle wide refactors with expand–contract

A wide refactor is a mechanical change (such as renaming a shared column or retyping a widely used symbol) whose blast radius spans many callers and where a single vertical slice cannot remain green.

Sequence it as:

1. **Expand:** introduce the new form alongside the old form so existing callers continue to work.
2. **Migrate:** move callers in batches sized by blast radius (for example, package or directory). Each batch depends on the expand step; keep the old form available so intermediate states can remain compatible.
3. **Contract:** remove the old form only after all callers have migrated. This ticket depends on every migration batch.
4. **Integrate and verify:** when individual batches cannot remain green independently, make the integration sequence and its final verification dependency explicit. Do not promise green intermediate states when only the final integrated result can be verified.

Do not force a wide refactor into artificial vertical slices.

### 5. Present for user review

Present the proposed breakdown as a numbered list in dependency order (blockers before dependents). For every ticket, show its title, blockers, delivered behavior, and acceptance criteria.

Ask the user to review:
- Whether each ticket is too coarse or too fine.
- Whether each blocking edge is a genuine prerequisite.
- Whether tickets should be merged or split.
- Whether any scope, sequencing, or acceptance criterion needs correction.

Iterate on the proposal until the user approves the breakdown. Approval of the breakdown is not authorization to publish it.

### 6. Publish or persist only with separate authorization

- Do not create GitHub issues, Linear issues, or records in any other tracker automatically.
- Do not apply `ready-for-agent` or any other labels.
- Do not modify, close, or comment on parent or existing issues.
- Do not create `.scratch` files or other persistent ticket/specification files without explicit user authorization identifying the intended destination/action.
- Publishing requires separate explicit authorization for the specific tracker operation and a verified, configured integration available in the current environment. Do not imply an integration exists merely because a tracker is named in the plan.
- If authorization or a verified integration is absent, return the proposed ticket set in the conversation and state that nothing was published.
- Never claim issue creation, tracker integration, native dependency edges, or publication unless the operation actually succeeded and the resulting identifiers/links are available.

## Safety boundaries

This skill does not authorize creating PRs, committing or merging code, deploying applications, or modifying production systems. Those actions require separate explicit user authorization and a compatible, verified integration. Do not expose credentials, tokens, secrets, or private customer information in ticket titles, descriptions, or acceptance criteria.
