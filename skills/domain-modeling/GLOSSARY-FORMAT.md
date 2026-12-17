# GLOSSARY.md Format

## Structure

```md
# {Context Name}

{One or two sentences describing this context and why it exists.}

## Language

**Order**:
{A concise definition of the term.}
_Avoid_: Purchase, transaction

**Customer**:
A person or organization that places an **Order**.
_Avoid_: Client, buyer, account
```

## Rules

- Be opinionated: choose one canonical term and list alternatives under `_Avoid_`.
- Keep definitions to one or two sentences and define what the concept is.
- Bold other glossary terms used inside a definition.
- Include only concepts specific to this project's domain.
- Group terms under headings when useful; otherwise keep a flat list.
- Keep implementation details, API contracts, and architecture decisions out of the glossary.

## Single-context and multi-context repositories

- **Single context:** use one root `GLOSSARY.md`.
- **Multiple contexts:** use a root `GLOSSARY-MAP.md` linking to each context's `GLOSSARY.md` and describing important relationships.
- If neither exists, propose the appropriate structure and create it only after explicit approval and when the first term is confirmed.
