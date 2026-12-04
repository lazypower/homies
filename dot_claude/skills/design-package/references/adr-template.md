# ADR template

Write one ADR per real decision: a choice where a reasonable person would
have picked a different option and the choice shapes the design. Naming a
variable is not an ADR. Choosing one-way replication over sync is.

File name: `docs/adr/ADR-NNN-<slug>.md`, numbered in order, slug naming the
decision ("mirror-without-authority"), not the topic ("replication").

The title states the decision as a sentence. The pull quote under the
metadata is the one or two lines a reader should remember.

```markdown
# ADR-NNN: <The decision, as a sentence>

- **Status:** Proposed | Accepted | Superseded by ADR-NNN
- **Date:** YYYY-MM-DD
- **Deciders:** <user> (product), <agent> (analysis)

> <The decision and its main consequence in one or two lines.>

## Context

<What forced the choice: the requirement, constraint, or measured fact.
Cite measurements with how they were taken. Keep to what a reader needs to
judge the decision.>

## Decision

- <Each element of the decision as a bullet, concrete enough to check
  against code.>

## Alternatives considered

- **<Alternative>.** <Why it lost, in one or two sentences. Name the cost,
  not just "too complex".>

## Consequences

- <What becomes true, including what gets worse. Accepted risks go here
  and in docs/hardening.md.>
- <Links to the spec sections that implement it.>
```

## Rules

- When a later round changes a decision, edit the ADR and note the
  amendment in Status, or supersede it with a new ADR. Never leave two ADRs
  that disagree.
- Codex findings that were accepted as risks are recorded under
  Consequences with a one-line reason.
- An ADR describes the decision, not the conversation that produced it.
