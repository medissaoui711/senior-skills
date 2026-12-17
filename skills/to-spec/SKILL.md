---
name: to-spec
description: Synthesize conversation and available repository context into a structured technical specification draft for user review.
disable-model-invocation: true
---

# To Spec

Turn the relevant conversation and available codebase context into a structured technical specification. The default deliverable is a **draft for user review**, not a published issue or a saved file.

## Working principles

- Synthesize what is already known; do not conduct a new interview by default.
- Explore relevant repository context when it is available and useful. Be explicit when repository access is unavailable or incomplete.
- Reuse the project's domain glossary terminology and respect applicable Architecture Decision Records (ADRs).
- Separate confirmed decisions, assumptions, and unresolved questions. Never present an assumption as an agreed decision.
- Do not invent implementation decisions, architecture, tests, repository facts, user stories, or constraints. If information is missing, record the gap.
- Prefer concise, decision-rich specifications. Include only user stories and details supported by the available context.

## Process

1. **Establish the scope.** Identify the feature, problem, intended users, constraints, and relevant conversation context. Do not restart discovery with an interview unless the user asks or a critical ambiguity prevents a useful draft.
2. **Inspect available project context.** When repository access is available, inspect relevant modules, existing patterns, domain glossary entries, and applicable ADRs. Distinguish observed repository facts from assumptions. Do not claim to have inspected inaccessible files.
3. **Identify testing seams.** Propose the highest useful seam for verifying external behavior. Prefer existing seams over new ones; explain any proposed new seam and why it may be needed. Avoid inventing tests or claiming that tests exist.
4. **Confirm proposed seams.** Present the proposed testing seams and ask the user to confirm or correct them before treating them as settled testing decisions. If confirmation is pending, mark it clearly in the draft.
5. **Prepare the specification.** Use the required sections below. Mark each relevant statement as a confirmed decision, assumption, or unresolved question where its status could otherwise be ambiguous.
6. **Present for review.** Return the complete draft in the conversation. Invite corrections to scope, decisions, stories, and testing seams. Do not persist or publish it by default.
7. **Persist or publish only when separately authorized.** Creating or updating a persistent file requires explicit user authorization identifying the intended destination/action. Publishing to an issue tracker requires separate explicit authorization and a verified, configured integration. Authorization to draft does not authorize saving or publishing.

## Specification template

## Problem Statement

Describe the problem from the affected user's perspective. State unknowns rather than filling them with guesses.

## Solution

Describe the proposed user-visible outcome. Distinguish confirmed scope from assumptions and unresolved choices.

## User Stories

Use a numbered list in this form when supported by context:

1. As an <actor>, I want <feature>, so that <benefit>.

Include stories that are relevant and grounded in the available evidence; do not inflate the list to appear exhaustive.

## Implementation Decisions

Record decisions actually made, which may include affected modules, interfaces, architectural choices, schema changes, API contracts, and important interactions. Do not invent decisions. Avoid specific file paths or code snippets unless a precise prototype artifact is essential to preserve a decision; if included, identify it as prototype-derived.

For clarity, group entries under:
- **Confirmed decisions**
- **Assumptions**
- **Unresolved questions**

## Testing Decisions

Describe the desired observable behavior and the proposed testing seams. Prefer existing seams when known. Identify modules or flows to verify only when supported by repository or conversation evidence. Record prior-art test patterns only if actually found. Clearly mark proposed seams awaiting user confirmation; do not claim tests were implemented or run.

## Out of Scope

List explicit exclusions and reasonable boundaries supported by the conversation. Mark uncertain exclusions as assumptions or questions.

## Further Notes

Capture dependencies, risks, constraints, references, and outstanding information that does not fit elsewhere. Do not include credentials, tokens, secrets, or private customer information.

## Authorization boundaries

- Drafting in the conversation is the default and does not require persistent changes.
- Never create, overwrite, or update a file, document, or other persistent artifact without explicit user authorization.
- Never publish an issue, apply a label, create a PR, commit, merge, deploy, or modify production systems as part of specification drafting.
- Issue-tracker publication requires a separate explicit authorization for the specific publication action and a verified, configured integration that is actually available in the current environment. If either is absent, provide the draft and state that publication was not performed.
- Do not claim a specification was saved, published, or linked to a tracker unless the operation actually succeeded and the resulting reference is available.
- Redact secrets and sensitive customer information from all generated content.
