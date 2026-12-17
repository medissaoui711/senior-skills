# WP3 Implementation Notes — TDD and Bug Diagnosis

**Repository:** `medissaoui711/senior-skills`  
**Branch:** `feat/adopt-engineering-skills`  
**Scope:** WP3 — A07 (`tdd`) and A08 (`diagnosing-bugs`)  
**Pinned upstream:** `mattpocock/skills`  
**Pinned upstream commit:** `61703f8f71d668e40369940cc95e0d758d02e67b`

## Source-to-target mapping

| ID | Pinned upstream source | Target |
|---|---|---|
| A07 — tdd | `skills/engineering/tdd/SKILL.md` | `skills/tdd/SKILL.md` |
| A07 — supporting tests | `skills/engineering/tdd/tests.md` | `skills/tdd/tests.md` |
| A07 — supporting mocking | `skills/engineering/tdd/mocking.md` | `skills/tdd/mocking.md` |
| A08 — diagnosing-bugs | `skills/engineering/diagnosing-bugs/SKILL.md` | `skills/diagnosing-bugs/SKILL.md` |

All targets use the repository's flat `skills/<name>/` layout. The TDD skill links to `tests.md` and `mocking.md` relative to its own directory.

## Adaptations

### A07 — TDD

- Preserved Red → Green as the focused implementation cycle and the principles of behavior-based public-interface tests, agreed seams, independent assertions, anti-mock-drift discipline, and vertical slices.
- Requires explicit implementation authorization; diagnosis, inspection, and review requests alone do not authorize code changes.
- Requires proposed public testing seams and their coverage limits to be presented and confirmed before writing tests.
- Keeps one seam and one behavior per cycle; minimal implementation follows a demonstrated failing test.
- Keeps refactoring in the review stage, with a handoff to the repository's actual `code-reviewer` skill where appropriate.
- Replaced the upstream unavailable `code-review` identifier with the repository's `code-reviewer` name and references `codebase-design` for seam/interface vocabulary.
- Preserved and adapted the supporting examples and boundary-mocking guidance without assuming a specific test runner.

### A08 — diagnosing-bugs

- Preserved the ordered workflow: establish red-capable loop, reproduce and minimize, rank falsifiable hypotheses, user checkpoint, one-variable probes, performance baseline, regression seam, post-fix verification, and cleanup.
- Enforces a pause for user review of 3–5 ranked hypotheses before hypothesis-discriminating tests.
- Separates diagnosis from implementation; fixes, test changes, schema/data changes, infrastructure changes, tracker publication, PRs, and deployments require separate explicit authorization.
- Requires safe redaction of secrets and personal data with `<REDACTED>`.
- Replaced the unavailable `scripts/hitl-loop.template.sh` assumption with a documented manual human-in-the-loop procedure. No automated HITL execution is claimed.
- Bounds browser automation, debuggers, REPLs, production access, shell scripts, local files, trackers, and agents to capabilities that are actually available and authorized.
- Requires stopping when no red-capable reproduction can be established; no unsupported root-cause or fix claims.

## Supporting file references and link status

- `skills/tdd/SKILL.md` references `[tests.md](tests.md)` and `[mocking.md](mocking.md)`.
- Both referenced files are included in the same target directory.
- Link targets are structurally present in this commit; this is not a substitute for independent runtime/document-renderer verification.

## Files added or changed

- Added `skills/tdd/SKILL.md`
- Added `skills/tdd/tests.md`
- Added `skills/tdd/mocking.md`
- Added `skills/diagnosing-bugs/SKILL.md`
- Updated `README.md`
- Added `docs/adoption/WP3-IMPLEMENTATION-NOTES.md`

No other paths are in WP3 scope.

## Cross-cutting open finding

`F-WP2-001 — Invocation Metadata Compatibility` remains **LOW / POTENTIAL RISK / OPEN** as reported by ITRB. No unsupported frontmatter fields, including `disable-model-invocation`, have been added. Whether invocation behavior is compatible must be verified in the intended target runtime environments. This WP3 work does not resolve or claim resolution of that finding.

## Authorization and safety boundaries

The TDD skill requires explicit implementation authorization and confirmed testing seams. The diagnosing-bugs skill is diagnostic only and does not authorize implementation. Neither skill grants permission to publish issues, apply labels, create PRs, commit, merge, deploy, or modify production systems without separate explicit authorization and a compatible, verified integration. Secrets and sensitive personal data must be redacted.

## Validation status

- **Structural validation:** Passed through the existing GitHub Actions workflow (`Validate Skills`), run #17: [workflow run](https://github.com/medissaoui711/senior-skills/actions/runs/50123136418), validating implementation commit `fe0f52bd31b8a789b12ad28e402acd97d25c9e5f`. The `python scripts/validate_skills.py` step completed successfully. This records only the repository validator's structural result.
- **Behavioral validation:** Not established by this implementation task.
- **Security and prompt-injection validation:** Not established by this implementation task.
- **Target-runtime compatibility:** Not established. Invocation behavior, skill activation, and relative-link handling require verification in intended runtime environments.
- **Independent review:** Not performed by the implementation agent; ITRB retains exclusive responsibility for independent inspection and decision.

Structural validator success, if observed, establishes only what that repository validator checks. It does not establish TDD behavior, diagnostic effectiveness, security, prompt-injection resistance, or runtime compatibility.
