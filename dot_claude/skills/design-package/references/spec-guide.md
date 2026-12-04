# Spec guide

Specs hold what an implementor needs and a DESIGN.md reader does not. Split
by responsibility; most packages need two or three files. Sentence-case
headings, conclusions first, tables for fields and endpoints.

## contract.md

The wire contract and the rules around it.

```markdown
# Contract spec

## Wire contract
<Every message or endpoint: name, direction, fields with types and
constraints, error shapes. One table per message. State the version field
and the compatibility rule (e.g. server accepts current and previous).>

## Authorization
<Who may call what, how credentials are presented and checked, what a
rejected call returns.>

## Secure defaults
<What the app enforces with no configuration: limits, timeouts, refusal
of unsafe settings.>

## Changes <dependency> needs
<Changes required in other components, each concrete enough to become
its own task.>
```

The contract is built as a package both sides import. The spec describes
it; the code is the authority. Say so at the top of the file once the
package exists.

## lifecycle.md

How things are created, change state, and go away.

```markdown
# Lifecycle spec

## Credentials
<Issue, store, rotate, revoke.>

## <Enrollment or setup>
<Step by step, with idempotency stated: what a rerun does.>

## Lifecycle
<States and transitions, as a table or short list. What happens on
failure at each step.>

## Admin commands
<Each command, what it does, what it prints.>

## Edge cases
<Each as: situation, behavior, why. Only cases that are likely or
destructive; rare cases with no data-loss path go to accepted risks.>
```

## agent-orientation.md (when agents consume the system)

Agent-facing text, quoted verbatim, exactly as it will ship.

```markdown
# Agent orientation spec

## Session-start block
<The static text an agent sees at session start, verbatim in a code block.
No counts, statuses, or timestamps: point-in-time state is fetched from
the service when used.>

## Tool descriptions
<Each tool's name, description, and parameters, verbatim.>

## <Other surfaces>
<URI formats, output shapes the agent parses.>
```

The agent that will consume this text drafts it. The worker pastes it
verbatim; the orchestrator checks it against the tool behavior in
contract.md.
