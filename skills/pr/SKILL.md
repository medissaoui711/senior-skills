---
name: pr
description: "Use when composing or revising a pull request body; present the change clearly for review without performing or claiming an independent code review."
---

# PR body composition

Write a concise, review-friendly pull request body that helps a reviewer understand the change, inspect the relevant evidence, and assess merge risk. This skill composes the PR description; it does not perform an independent code review and must never imply that the PR has passed review.

## Default structure

Use only the sections that add value. Prefer this compact structure:

```markdown
## Summary

<smallest useful visual representation of the change>

## Evidence

- **Before:** <verified baseline behavior or state>
- **After:** <verified changed behavior or state>

## Merge Danger

**Door:** <one-way or two-way>

**Blast Radius:** <concise scope label>

<brief explanation when risk needs context>
```

Omit a section when it would be empty, redundant, or misleading. Do not add a preamble. Keep prose brief and use the project's domain terminology. If a project glossary is available, follow it; do not invent terminology or imply that a glossary was inspected when it was not.

## Summary: choose the smallest useful visual

Select the representation that makes the key change easiest to understand. Use one primary representation by default; add another only when it answers a distinct reviewer question. Place each visual beside the short explanation it supports.

- **Pseudocode** — logic or algorithm changes.
- **Call tree** — runtime control flow, call paths, or sequencing.
- **Component tree** — UI structure, state ownership, and meaningful module boundaries.
- **File tree** — file responsibility or broad structural refactors; keep it shallow.
- **Mermaid** — component interaction, control flow, or data flow when a diagram is clearer than prose.
- **Diff sketch** — the change itself when surrounding structure is already familiar.

For component, file, call-tree, or state changes, show only the relevant nodes and boundaries. Use a full block only when most of it is new, omitted context would obscure ownership/order, or the reviewer needs a copyable target shape. Avoid decorative diagrams, duplicated visuals, excessive detail, and visuals that merely restate the prose.

Example pseudocode:

```text
on(save)
  if content is unchanged
    return cached result
  write new content
  invalidate cache
```

Example call tree:

```text
submitForm
  createSession
    persistPrompt
    launchAgent
  navigateToSession
```

Example component tree:

```text
<SessionPage>
  useSessionEvents()
  <SessionToolbar>
    <RunSkillButton />
```

Example shallow file tree:

```text
src/
├── commands/       # parses user actions
├── sessions/       # owns session state
└── transport/      # sends API requests
```

Example Mermaid flow:

```mermaid
sequenceDiagram
    participant User
    participant UI
    participant API
    User->>UI: submit change
    UI->>API: send request
    API-->>UI: return result
```

Use a diff sketch when the delta is the point. Match its shape to the topic (component, file layout, call path, state, or control flow), and do not fabricate surrounding code.

## Evidence: concrete before and after

Show what changed and how that conclusion is supported.

- Prefer exact, relevant evidence: test names and results, command output, observable behavior, screenshots for visual changes, or a focused before/after example.
- For visual changes, use screenshots only when they are available and materially help; do not invent or imply screenshots exist.
- For execution-based evidence, identify the actual command or test and report its observed result accurately.
- Distinguish verified results from expected outcomes, assumptions, and work not yet tested.
- If no meaningful before/after evidence is available, say what remains unverified and what evidence should be collected. Never manufacture a passing test, benchmark, output, or baseline.
- Keep evidence focused on the changed behavior rather than pasting entire logs.

## Merge Danger: reversibility and blast radius

State whether the merge is a **one-way door** or a **two-way door**:

- **Two-way door:** reasonably cheap and practical to reverse or roll back.
- **One-way door:** destructive, externally consequential, difficult to reverse, or dependent on a hard-to-undo migration or decision.

Explain the reasoning briefly when the label is not self-evident. Do not call a change reversible merely because a revert commit is technically possible; consider data loss, external side effects, compatibility, and operational recovery.

Give the **Blast Radius** as a short scope label, then mention concrete affected surfaces when needed (for example: API consumers, persisted data, authentication, deployment, mobile layout, or downstream integrations). Base the assessment on the actual diff and known dependencies. If the impact cannot be established from available context, state that limitation rather than guessing.

## Writing and integrity rules

- Write for the reviewer, not as a marketing announcement.
- Lead with the essential change and omit generic claims such as "fully tested" unless evidence supports them.
- Do not turn the PR body into a full change log or duplicate every commit message.
- Do not include unrelated implementation detail, speculative benefits, or unsupported performance/security claims.
- Do not expose secrets, credentials, private customer data, or sensitive logs in diagrams, diffs, or evidence.
- Keep the description proportional to the change. A small change may need only a short summary and evidence.
- Do not state or imply that independent review, approval, CI, or merge has occurred unless that status is explicitly verified from authoritative evidence.

## Boundary: description is not review

This skill creates or revises PR-body text only. It does not establish correctness, inspect every changed line as a reviewer, approve the PR, satisfy branch protections, or authorize merge. A clear and persuasive description is not evidence that the implementation is correct or independently reviewed. Preserve review findings and approval decisions for the designated reviewers and repository process.
