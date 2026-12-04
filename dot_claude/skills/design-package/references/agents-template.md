# AGENTS.md template

AGENTS.md is vendor neutral, so Codex and other agents read it. Claude Code
reads CLAUDE.md, so the repo's CLAUDE.md must import it with the line
`@AGENTS.md`. A new CLAUDE.md is that one line; an existing one with content
of its own gets the line added, never replaced.

This skeleton gives structure and the minimum set of sections. It is not
text to fill in. Write AGENTS.md for an agent arriving cold to implement the
design in this repository: about 400 to 600 words plus repo-specific
sections. It points at the docs rather than restating them, so it cannot
drift from them.

Before writing:

1. **Read the target repo.** Existing AGENTS.md, CLAUDE.md, CONTRIBUTING,
   README, Makefile or devbox scripts, CI config, and the language's
   conventions in the code.
2. **Merge, never clobber.** Keep every existing agent instruction and
   integrate these sections around it. Flag conflicts to the user instead
   of resolving them silently.
3. **Carry extension instructions in,** each as its own section in your own
   words: every invariant or "never do X" from the ADRs (or a link to it),
   the user's interview instructions about how agents work here, existing
   repo-level rules, and domain-specific operating instructions such as a
   memory system the repo uses. The sections below are the floor, not the
   ceiling.
4. **Make every line true here.** Real commands from the repo's tooling,
   real paths, real module names. Cut any generic sentence that does not
   hold for this repo. No `<placeholders>` survive.

```markdown
# Agent instructions for <name>

<Name> is <one sentence: what it does and for whom>. Read DESIGN.md before
changing anything. It is an 8-minute read and orients everything below.

## Doc map

- `DESIGN.md`: what this is, how it works, non-goals.
- `docs/adr/`: one file per decision, with alternatives and consequences.
- `docs/spec/`: the implementation contract. <One line per spec file.>
- `docs/roadmap.md`: ideas, not commitments. Do not build from it unasked.
- `docs/hardening.md`: secure defaults, operator steps, accepted risks.

## Precedence

- ADRs are decisions. If one looks wrong, propose a new ADR that
  supersedes it. Do not relitigate it in code or quietly work around it.
- Specs are the implementation contract. Build to them.
- DESIGN.md orients. Where it and a spec differ, the spec wins and
  DESIGN.md gets fixed.
- Code and spec never drift silently. A change to behavior updates the
  spec in the same commit; a spec that cannot be met gets raised, not
  ignored.

## The contract

The wire contract lives in `<package path>`. Every consumer imports it.
Never redefine its types, copy them into fixtures, or hand-write a second
version. Contract changes follow the versioning rule in
`docs/spec/contract.md`.

## Simplicity governs

Prefer the smallest change that meets the spec. Do not add mechanism for
rare cases or enterprise-only controls; those are recorded as accepted
risks in `docs/hardening.md`. If a change heads toward security-tool
complexity (policy engines, key hierarchies, layered approvals), stop and
raise it with the user instead of building it.

## Secure defaults are requirements

Every item under "Secure defaults" in `docs/spec/contract.md` and
`docs/hardening.md` is a requirement with a test, not a suggestion. Do not
weaken one to make something else pass.

## Tooling

All tools come from `devbox.json`. Run `devbox run check` before
committing. Do not install toolchains globally or add a dependency outside
devbox.

## Docs

- Sentence-case headings, American English, no em dashes.
- Name things by responsibility, not mechanism.
- Docs describe the system, not the session that changed it.
- DESIGN.md stays under about 1,800 words; move detail to an ADR or spec.

## Public repo

This repo is public. Commits, PR text, code comments, and docs carry no
internal detail: no hostnames, IPs, local paths, network names, or private
project names. No session links, session IDs, or AI attribution trailers.

## Remotes

Commit locally. The user gates every push, PR, tag, and release.
```

Check AGENTS.md against the package after every round, like any other
doc: the doc map lists files that exist, the contract path is real, and
the secure defaults it names match the specs.
