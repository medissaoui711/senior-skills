# Skill mechanics

This companion covers skill-specific decisions: frontmatter, invocation, and router skills. Broader writing principles live in [SKILL.md](SKILL.md).

## Frontmatter
Follow the target repository's actual format and validator. Inspect a known-valid skill and validation code first. This repository accepts exactly:

```yaml
---
name: directory-name
description: A concise, trigger-oriented description.
---
```

The `name` must match the skill directory and use lowercase letters, digits, or hyphens. The one-line `description` is required. Do not add unsupported fields such as argument hints or invocation flags unless the repository format and validator are deliberately changed through separately authorized work.

## Invocation trade-offs
Agent runtimes differ. Some discover skills from descriptions and may invoke them autonomously; others expose skills only through explicit user selection or configured tools. A skill file alone does not prove support for a Skill tool, automatic discovery, background agents, or cross-skill invocation.

Choose based on capabilities actually available:
- **Automatic discovery:** use a concise description with distinct task triggers only when the runtime demonstrably indexes descriptions and can select skills.
- **Explicit selection:** make the skill easy for a human to identify when discovery is absent or uncertain.
- **Shared reference:** use a normal companion document when skills cannot reliably invoke one another.

Do not encode runtime-specific controls in frontmatter unless supported by both the repository validator and target runtime.

## Splitting by invocation
Split when another independently triggered task needs a distinct body, or a human needs a separate entry point. The added description and file must reduce the cost of reaching the right instructions. Keep shared principles in one authoritative reference.

## Router skills
A router helps a human choose among skills by describing each purpose and selection condition. It is a navigation aid, not an execution mechanism, and cannot guarantee another skill is invoked. If runtime-mediated invocation is unavailable, the human must select the destination skill or provide its instructions directly.

## Verification
1. Compare frontmatter with a known-valid repository skill.
2. Confirm directory name and `name` match.
3. Confirm every relative link resolves from the skill directory.
4. Remove untested runtime capability claims.
5. Run the existing validator when the environment permits.
