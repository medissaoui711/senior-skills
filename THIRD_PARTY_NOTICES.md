# Third-party notices

## Matt Pocock — skills

Upstream project: https://github.com/mattpocock/skills  
Pinned upstream commit: `61703f8f71d668e40369940cc95e0d758d02e67b`

Adopted and adapted skills:
- `research`: primary-source research, claim-level citations, evidence distinctions, temporal/version context; removed mandatory background-agent dispatch and added untrusted-source, privacy, and verified-persistence safeguards.
- `writing-for-agents`: context pointers, context/cognitive load, information hierarchy, progressive disclosure, co-location, completion criteria, splitting, leading words, and pruning; adapted mechanics to this repository's validator and runtime-neutral capabilities.
- `handoff`: concise transfer, freshness caveats, relevant skill suggestions, artifact references, and redaction; response delivery is default, with file persistence and external transmission gated by explicit authorization.
- `improve-codebase-architecture`: derived from the upstream architecture-review skill in the pinned `mattpocock/skills` revision; adapted for this repository's flat skill layout and validator, with review-only boundaries, evidence-backed findings, and no required sub-agent dispatch, HTML/temp-file/browser workflow, code modification, or repository side effects.
- `retro`: derived from `skills/engineering/retro/SKILL.md` in the pinned upstream revision; preserves session-evidence-based retrospective categories, implementation/review separation, deterministic guardrails for mechanical issues, reviewer standards for judgment, and severity-ordered recommendations. Adapted for user-requested operation, verifiable session-source access, this repository's frontmatter validator, and strict no-mutation, privacy, and authorization boundaries.
- `pr`: derived from `skills/engineering/pr/SKILL.md` in the pinned upstream revision. Preserves concise PR-body structure, selection and placement of the smallest useful visual (pseudocode, call tree, component tree, file tree, Mermaid, or diff), concrete before/after evidence, one-way/two-way-door reasoning, and blast-radius communication. Adapted to require truthful evidence, concise proportional prose, privacy safeguards, and an explicit boundary between PR description and independent code review.

### Additional attribution — Dex Horthy / Humanlayer

The `pr` skill's Summary visual menu (pseudocode, call trees, component trees, file trees, Mermaid, and diffs) and its visual-placement guidance are adapted from Dex Horthy's `show-me` skill in the Humanlayer project:
- Author: [Dex Horthy](https://github.com/dexhorthy)
- Upstream project: [Humanlayer](https://github.com/humanlayer)
- Source identified by upstream `skills/engineering/pr/CREDITS.md`: [show-me skill](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md)

This is copied/adapted guidance with attribution, not a runtime dependency. The `pr` skill does not require `show-me` to be installed or invoked.

### MIT License

Copyright (c) 2026 Matt Pocock

MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Additional notices

No additional upstream attribution notices were identified in the four pinned source files inspected for this adoption. The repository's existing root `LICENSE` is retained unchanged.
