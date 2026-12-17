# Installation

Each skill is a self-contained directory under `skills/`. Copy the skill directories you want to use; do not replace or delete the destination folder wholesale.

## Claude Code

Copy selected skill directories from `skills/` into `.claude/skills/` in your project. Preserve skills already installed there.

## Codex

Copy selected skill directories from `skills/` into `.agents/skills/` in your project. Preserve skills already installed there.

## claude.ai

Upload one skill directory as a ZIP through the product's skill settings, following the current interface instructions.

## Supporting files

Keep each skill's `SKILL.md` and any companion Markdown files together in the same skill directory. Relative links between those files must remain intact.

## Updates

When updating a skill, compare the incoming directory with the installed version first. Merge intentional changes; do not delete unrelated skills or local customizations. No version numbers are used in skill directory names.
