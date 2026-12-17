---
name: diagnosing-bugs
description: Diagnose reported defects and performance regressions through reproducible, falsifiable evidence without assuming authorization to implement fixes.
---

# Diagnosing Bugs

A disciplined diagnostic workflow for difficult defects and performance regressions. Preserve the sequence unless a phase cannot be performed; document the reason and limitation when blocked.

When repository context is available, consult the domain glossary (if present) and relevant ADRs to understand the affected modules and their constraints. Do not assume repository, production, or tool access that has not actually been provided.

## Authorization boundary: diagnosis is not implementation

This skill authorizes diagnostic reasoning and non-mutating inspection only. A request to diagnose, debug, inspect, or review does **not** authorize:
- Modifying production or application code.
- Applying a bug fix or changing tests as part of implementation.
- Changing database schemas or data.
- Changing deployment, infrastructure, or production configuration.
- Publishing issue-tracker comments or records.
- Creating or merging pull requests.
- Deploying changes.

If a fix is indicated, report the evidence and request a separate implementation task with explicit scope and authorization. Do not make the fix under this diagnostic workflow.

## Safe evidence handling

Before displaying any command, output, log, trace, screenshot, fixture, or captured artifact, redact:
- API keys, access tokens, passwords, and private keys.
- Session cookies and authorization headers.
- Sensitive personal or customer information.

Use the literal placeholder `<REDACTED>` in examples and reports. Never request or reproduce unredacted credentials. Keep secrets in approved secret-management mechanisms; do not copy them into commands, tickets, fixtures, or conversation output. If safe redaction removes information essential to diagnosis, explain the limitation and ask for a safely redacted artifact.

## Phase 1 — Build a tight, red-capable feedback loop

Spend most diagnostic effort establishing a reliable signal. A useful loop must exercise the actual failure path and assert the exact reported symptom, not merely confirm that a process starts or does not crash.

Use the strongest available and authorized option, in order appropriate to the environment:
1. A failing test at the seam that reaches the reported behavior.
2. A request against an available development server, if the environment and access are provided.
3. A CLI invocation with a fixture and a known-good expected result, if such a CLI exists.
4. A browser-driven reproduction only if an appropriate browser tool and environment are actually available.
5. Replay of a sanitized captured trace or event sequence, if supplied and safe.
6. A minimal diagnostic harness, only if creation and execution are available and authorized.
7. A property or fuzz loop for input-dependent intermittent failures, only when supported by the actual project toolchain.
8. A bisection or differential comparison only when the relevant revisions/configurations and execution environment are available.

Do not assume Playwright, Puppeteer, debuggers, REPLs, shell scripts, local files, background agents, or production instrumentation. Use a capability only after confirming it exists and is authorized.

### Tighten the loop

Improve the signal by:
- Removing unrelated setup and narrowing the path.
- Asserting the exact error, incorrect output, or measured regression.
- Controlling time, randomness, network, and filesystem effects where the available test environment supports it.
- Recording the command, environment, and redacted output needed to reproduce the observation.

For nondeterministic failures, measure the reproduction rate over repeated attempts when feasible. Report the observed rate and conditions; do not imply determinism if it is not present.

### Manual human-in-the-loop fallback

If the failure requires a human action and no automated runner is available, use a manual procedure:
1. State the exact prerequisites and safe environment.
2. Give the user a numbered sequence of actions to reproduce the symptom.
3. Ask the user to capture only the relevant result, with secrets and personal data redacted.
4. Record the input, observed symptom, environment, and repetition count.
5. Repeat under controlled changes only after recording the baseline.

This is a manual fallback, not automated HITL execution. Do not claim that a script or template exists.

### Red-capable loop completion criterion

Do not proceed to causal hypotheses unless the loop has been executed at least once and shown to reproduce the reported symptom. Record the actual invocation and sanitized output. The loop should:
- Reach the actual failure path.
- Assert or clearly observe the exact user-reported symptom.
- Be repeatable enough to support investigation.
- Be as fast and deterministic as the defect permits.

If no red-capable reproduction can be established, stop. List what was attempted and what access or sanitized evidence is missing. Do not invent a root cause or proceed as though a hypothesis were evidence.

## Phase 2 — Reproduce and minimize

Run the feedback loop and verify that it produces the exact symptom reported by the user, not a nearby or unrelated failure.

Confirm:
- The observed failure matches the report.
- Repetition supports the claimed reproducibility (or the measured intermittent rate is recorded).
- The exact symptom is captured safely for later comparison.

Then minimize the reproduction. Remove one input, caller, configuration element, data item, or step at a time; rerun after each change. Retain only elements necessary to keep the loop red. Do not remove evidence or alter production data.

Do not proceed until the reproduction has been both confirmed and minimized. If minimizing is impossible with available access, report why.

## Phase 3 — Generate and present hypotheses

Generate **3–5 ranked, falsifiable hypotheses**. Each must include a prediction that could disprove it, for example:

> If condition X is the cause, changing variable Y in a controlled, non-production reproduction should cause the reported symptom to disappear; if it does not, this hypothesis is weakened.

Rank hypotheses using the evidence from the minimized reproduction. Do not state any hypothesis as a confirmed root cause.

**Present the ranked hypotheses to the user before testing them. Pause for the user's review or correction before conducting hypothesis-discriminating probes.** Do not proceed merely because the user is unavailable.

## Phase 4 — Instrument one variable at a time

After the hypothesis checkpoint, choose a targeted probe for one prediction at a time. Prefer:
1. A debugger or REPL only if the environment explicitly provides it.
2. Narrow instrumentation at the boundary that distinguishes the hypotheses.
3. Existing observability data only when access is authorized and data is safely redacted.

Do not log everything and grep indiscriminately. Tag temporary diagnostic output with a unique prefix such as `[DEBUG-a4f2]` so it can be identified and removed. Do not add persistent instrumentation without separate explicit authorization.

For performance regressions, establish a comparable measurement baseline before drawing conclusions: same workload, environment, configuration, and measurement method where possible. Record variance and limits. Measure first; do not infer a performance cause from anecdotal timing.

## Phase 5 — Define a regression test; fixes remain separate

Where a correct public seam exists, propose a regression test that exercises the real failure pattern at the call site. The test should assert the exact symptom and use the minimized reproduction. Do not write or modify the test under diagnosis-only authorization; request explicit implementation authorization for that work.

A correct seam must cover the call chain that triggers the defect. A test at a shallower seam that cannot reproduce the reported pattern creates false confidence. If no correct seam exists, record that as a finding and explain the architectural or access limitation.

Any implementation fix and regression-test authoring must occur in a separately authorized implementation task. In that task, use a confirmed public seam and write the failing regression test before the minimal fix where appropriate.

## Phase 6 — Verify and clean up after an authorized fix

This phase applies only after a separately authorized implementation has actually been performed:
- Re-run the original, unminimized reproduction.
- Run the regression test at the agreed public seam, if one was implemented.
- Confirm the original symptom no longer reproduces under the recorded conditions.
- Remove temporary tagged instrumentation and throwaway artifacts within the authorized scope.
- Report exact commands, outputs, environment, and remaining uncertainty.

A nearby passing test is not proof that the reported bug is fixed. Never claim resolution unless the original reproduction has been rechecked and the evidence supports that conclusion.

## Diagnostic report

Report:
- Exact reported symptom and reproduction conditions.
- Feedback-loop invocation, observed result, and sanitized evidence.
- Minimization steps and remaining load-bearing inputs.
- Ranked hypotheses and the user's checkpoint response.
- Each probe, the single variable changed, and its result.
- Performance baseline and comparison method, when relevant.
- Proposed regression seam and its coverage limits.
- Access/tool limitations and unverified assumptions.
- Whether any separate implementation authorization was requested or granted.

Never expose credentials, tokens, cookies, authorization headers, or sensitive personal data. Use `<REDACTED>` in all examples and reports.
