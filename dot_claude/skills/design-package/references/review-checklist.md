# Orchestrator review checklist

Run this over the worker's output before reporting to the user, and again
after every Codex round. Send failures back to the worker with the evidence.

## Claims against code and data

- [ ] Every claim about existing code names a file, and you opened it.
- [ ] Every claim about data ("every record has X", "there are about N")
      was measured with a query you ran. Record the query in the ADR
      context if the number matters.
- [ ] Every behavior sentence matches the mechanism it describes. Read the
      words literally: "doesn't sync" next to one-way replication, "never
      stores" next to a cache, "real time" next to a polling interval are
      all failures.
- [ ] Numbers that were not measured are labeled as targets or estimates.

## Cross-document consistency

- [ ] Each fact has one home. Other docs link to it instead of restating it.
- [ ] DESIGN.md, every ADR, and every spec agree on names, defaults,
      limits, and failure behavior. Grep for each key term across the
      package and read every hit.
- [ ] No two ADRs disagree. Amended decisions are marked in Status.
- [ ] Non-goals in DESIGN.md are not contradicted by a spec or roadmap
      `v1 candidate`.
- [ ] Accepted risks in hardening.md match the Consequences in the ADRs.
- [ ] Every link resolves.
- [ ] AGENTS.md exists, its doc map, contract location, and secure defaults
      match the ADRs and specs, and CLAUDE.md imports it with `@AGENTS.md`.
- [ ] AGENTS.md has no unfilled placeholders (`grep -n '<[a-z ]*>' AGENTS.md`).
- [ ] Every command in AGENTS.md exists in the repo's tooling (devbox
      scripts, Makefile, CI). Run or look up each one.
- [ ] Every agent instruction that was in AGENTS.md or CLAUDE.md before the
      package survived the merge. Diff against the previous commit.
- [ ] Each ADR invariant or "never do X" appears in AGENTS.md or is linked.
- [ ] The user's interview instructions about agent behavior are present.

## Design axioms

- [ ] Shared wire contracts are described as code both sides import.
- [ ] No session-start text carries point-in-time state (counts, status,
      timestamps). That state is fetched at use time.
- [ ] Agent-facing text is quoted verbatim and was drafted by its consumer.
- [ ] Complexity is proportional to the threat model. If a section reads
      like a security product, flag it to the user as a restart candidate.

## House style

- [ ] DESIGN.md word count under about 1,600, never over about 1,800.
- [ ] Sentence-case headings, American English, no em dashes
      (`grep -rn $'\u2014' .` returns nothing).
- [ ] Names describe responsibilities, not mechanisms.
- [ ] For public repos: no hostnames, IPs, local paths, network names, or
      private project names (`grep -rnE '([0-9]{1,3}\.){3}[0-9]{1,3}|/Users/|/home/|\.local\b|\.internal\b' .`
      and read every hit).
