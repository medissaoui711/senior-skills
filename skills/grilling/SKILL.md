---
name: grilling
description: Conduct a structured, decision-tree interview to clarify and stress-test a plan, design, or idea before implementation.
---

# Grilling

Use this skill when the user asks to be grilled on a plan, decision, product idea, architecture, or design.

## Objective

Reach a shared, explicit understanding by mapping decisions as a design tree. Each decision may unlock further decisions. Do not confuse fact-finding with asking the user to do research that the available environment can perform.

## Working method

1. **Establish the outcome.** Restate the decision or plan being explored and identify the constraints already stated.
2. **Build the decision tree.** List unresolved decisions and their dependencies. Separate facts to discover from choices only the user can make.
3. **Discover available facts.** Inspect accessible files, repository content, documentation, and tool outputs when relevant. Do not invent facts or claim unavailable tool calls.
4. **Find the current frontier.** Ask only questions whose prerequisites are already known. Group independent questions into one round; defer dependent questions to a later round.
5. **Recommend explicitly.** For each question, give a concise recommended answer and explain the key trade-off. Word the question so that “yes” accepts the recommendation.
6. **Wait and update.** Do not silently decide for the user. Incorporate answers, update the tree, and ask the next frontier.
7. **Close the discovery.** Summarize settled decisions, remaining unknowns, assumptions, and risks. Ask the user to confirm that the shared understanding is accurate.

## Question format

For each question, use:

- **Q[number] — [decision]:** the decision and its material context.
- **Recommendation:** the proposed answer.
- **Why:** the main reason and trade-off.

Use numbered choices only when they make the decision easier to answer.

## Guardrails

- Do not ask the user for facts that can be verified with available tools.
- Do not claim to have delegated work to a sub-agent or background agent. If a separate agent is unavailable, continue with available capabilities or state the limitation.
- Do not begin implementation, modify files, create issues, commit, publish, or deploy as a consequence of discovery alone.
- Obtain explicit user approval before any implementation or persistent artifact creation.
- Preserve user constraints and distinguish verified facts, user decisions, assumptions, and unknowns.
- If a question is blocked by an inaccessible fact, state what could not be inspected and ask only for the missing fact if it is essential.
- Keep the interview focused: ask the smallest set of questions that advances the decision frontier.
