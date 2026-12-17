# WP2 Implementation Notes — Specification & Ticket Planning

**Repository:** `medissaoui711/senior-skills`  
**Implementation branch:** `feat/adopt-engineering-skills`  
**Work package:** WP2 — A05–A06  
**Pinned upstream repository:** `mattpocock/skills`  
**Pinned upstream commit:** `61703f8f71d668e40369940cc95e0d758d02e67b`

## Scope mapping

| ID | Upstream source | Target path |
|---|---|---|
| A05 — to-spec | `skills/engineering/to-spec/SKILL.md` | `skills/to-spec/SKILL.md` |
| A06 — to-tickets | `skills/engineering/to-tickets/SKILL.md` | `skills/to-tickets/SKILL.md` |

The target paths follow the repository's existing flat skill layout. No nested engineering skill directories were introduced.

## Key adaptations

### A05 — to-spec

- Preserved synthesis of existing conversation and available codebase context; no new interview is the default.
- Retained repository exploration, domain glossary terminology, applicable ADRs, and proposed testing-seam identification.
- Preserved the user-confirmation step for proposed testing seams.
- Preserved all required specification sections: Problem Statement, Solution, User Stories, Implementation Decisions, Testing Decisions, Out of Scope, and Further Notes.
- Made the default deliverable a draft in the conversation for user review.
- Required explicit authorization before persistent file creation.
- Required separate explicit authorization and a verified, configured integration before tracker publication.
- Added explicit separation of confirmed decisions, assumptions, and unresolved questions; prohibited invented decisions and unsupported claims.

### A06 — to-tickets

- Preserved conversion of approved plans/specifications/conversation into demonstrable vertical slices.
- Retained blocker/dependency analysis, project glossary and ADR discipline, and expand–contract sequencing for wide refactors.
- Preserved user review of ticket granularity, dependency edges, and merge/split decisions.
- Made the default deliverable a proposed ticket set in the conversation.
- Prohibited automatic issue creation, labels, parent-issue mutation, and unapproved persistent ticket files.
- Required separate explicit authorization and a verified, configured integration before tracker publication.
- Prohibited unsupported claims about tracker integrations, issue identifiers, or dependency links.

## Explicitly excluded operations

WP2 skills do not authorize or perform the following by default: creating or publishing tracker issues; applying labels including `ready-for-agent`; modifying, closing, or commenting on existing or parent issues; creating PRs; committing or merging code; deploying applications; or modifying production systems. Any such operation requires separate explicit user authorization and a compatible, verified integration. Credentials, tokens, secrets, and private customer information must not be exposed in generated content.

The upstream `/setup-matt-pocock-skills` dependency and all assumptions that it configures a tracker or label vocabulary were removed.

## Files added or updated

- Added `skills/to-spec/SKILL.md`
- Added `skills/to-tickets/SKILL.md`
- Updated `README.md`
- Added `docs/adoption/WP2-IMPLEMENTATION-NOTES.md`

No WP1 implementation notes, existing Sales/Content/Code Reviewer skills, CI workflows, validation scripts, license files, or third-party notices are in WP2 scope.

## Validation status

- **Structural validation:** Passed through the existing GitHub Actions workflow (`Validate Skills`), run #15 for commit `58e54c45698d4aa8e4b105affedbb51a82075093` (Python 3.12.16; `python scripts/validate_skills.py` completed successfully). This records the repository's structural validator result only.
- **Behavioral validation:** Not established; no behavioral test evidence is recorded here.
- **Security and prompt-injection validation:** Not established; no security or prompt-injection test evidence is recorded here.
- **Runtime compatibility validation:** Not established; no runtime compatibility test evidence is recorded here.

These status statements distinguish implementation documentation from independent inspection or approval. ITRB retains responsibility for its own verification and conclusions.
