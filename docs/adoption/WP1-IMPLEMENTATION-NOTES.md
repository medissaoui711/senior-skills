# WP1 Implementation Notes — Discovery & Design Skills

**Repository:** `medissaoui711/senior-skills`  
**Implementation branch:** `feat/adopt-engineering-skills`  
**Work package:** WP1 — A01–A04  
**Status:** Implemented; structural validation passed. Behavioral, security/prompt-injection, and runtime compatibility validation not yet established.

## Validation status

- **Structural validation:** Passed through the existing GitHub Actions workflow (`Validate Skills`) for the WP1 implementation commit.
- **Behavioral validation:** Not yet established; no behavioral test evidence is recorded.
- **Security and prompt-injection behavior testing:** Not yet established; no security or prompt-injection test evidence is recorded.
- **Runtime compatibility testing:** Not yet established; no runtime compatibility test evidence is recorded.

## Scope mapping

| ID | Upstream skill | Target path | Decision |
|---|---|---|---|
| A01 | `skills/productivity/grilling` | `skills/grilling/` | Adapted |
| A02 | `skills/engineering/grill-with-docs` | `skills/grill-with-docs/` | Adapted |
| A03 | `skills/engineering/domain-modeling` | `skills/domain-modeling/` | Adapted |
| A04 | `skills/engineering/codebase-design` | `skills/codebase-design/` | Adopted with review |

## Target-layout compatibility decision

The target repository currently uses a flat skill layout: each immediate child of `skills/` is a skill directory containing `SKILL.md`. Its validator inspects only those immediate child directories, and the README/install instructions copy those directories directly into the Claude Code or Codex skill folder.

Therefore WP1 uses the equivalent flat destinations `skills/<skill-name>/` rather than nesting them under `skills/engineering/`. This preserves the existing validator and installation behavior. No existing Sales, Content, or Code Reviewer directory is moved or renamed.

## Adaptations

- **A01 grilling:** retained frontier-based decision-tree interviewing and recommendation-led questions. Removed mandatory sub-agent dispatch; fact-finding uses only available tools. Explicitly blocks implementation and persistent changes until approval.
- **A02 grill-with-docs:** replaced the source-specific Skill-tool assumption with documented-runtime invocation and a truthful fallback. Preserved discovery confirmation and lazy document creation.
- **A03 domain-modeling:** retained glossary discipline, scenario testing, code cross-checking, and selective ADR criteria. Added explicit approval before persistent writes and preserved existing ADR history.
- **A04 codebase-design:** retained deep-module/interface/seam vocabulary and design principles. Adapted the companion design exercise so it works without parallel agents and never claims unavailable dispatch.

## Companion files

Included:
- `skills/domain-modeling/ADR-FORMAT.md`
- `skills/domain-modeling/GLOSSARY-FORMAT.md`
- `skills/codebase-design/DEEPENING.md`
- `skills/codebase-design/DESIGN-IT-TWICE.md`

Not copied:
- `skills/productivity/grilling/agents/openai.yaml`: runtime-specific metadata not verified as compatible with both target platforms; omitted.
- Any source setup scripts or agent-dispatch configuration: not required by WP1 and not portable by assumption.

## Boundaries

WP1 does not modify the existing `code-reviewer`, add the third-party license notice, add WP2–WP7 skills, or create tracker items, PRs, or deployments. Automated validation and regression evidence are tracked in later work packages.
