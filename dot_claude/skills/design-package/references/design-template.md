# DESIGN.md template

DESIGN.md is the front door: a reader who stops here should know what the
thing is, how it works, what it will not do, and where to read more. Budget
about 1,600 words, never over about 1,800 (`wc -w DESIGN.md`). When over
budget, move detail to an ADR or spec and link it.

Section budgets are guides, not quotas.

```markdown
# <Name> design

## What this is

<2-4 sentences. What it does, for whom, and its relationship to what already
exists. State whether it is optional and what happens to everything else when
it is down.> (~120 words)

## Diagram

<One diagram, ASCII or Mermaid, showing components, the direction data
flows, and the trust boundary. Label arrows with what moves, not with
protocol names alone.>

## How it works

<One subsection per responsibility, named by what it does (e.g. "Reconcile",
"Search"), not by the code that does it. Each leads with one sentence of what
it guarantees, then how. Link the ADR behind each decision.> (~600 words)

### <Responsibility one>

### <Responsibility two>

## Security

<Summary only: who can read what, how clients authenticate, what is stored
and where, what the app enforces by default. Link docs/hardening.md for
operator steps and accepted risks.> (~200 words)

## Non-goals

<Bulleted. Each says what it will not do and, in a clause, why. These carry
as much weight as goals.>

## Posture

<How the thing behaves under failure, version skew, and growth: fails
closed or open, what degrades, what never blocks the rest of the system.>

## Open questions

<Questions that are the user's to answer, each with a recommended answer.
Remove a question once decided and record the decision in an ADR.>

## Further reading

- [ADRs](docs/adr/) - one per decision
- [Contract spec](docs/spec/contract.md)
- [Lifecycle spec](docs/spec/lifecycle.md)
- [Roadmap](docs/roadmap.md)
- [Hardening](docs/hardening.md)
```

## Checks before calling it done

- Every sentence that describes behavior matches the mechanism in the specs.
- Every number (counts, sizes, limits) was measured or is labeled a target.
- No facts duplicated from a spec in a form that can drift; link instead.
- No internal hostnames, IPs, local paths, or private names.
