---
name: design-package
description: Run a design from first conversation to build-ready package. Interview the user, have a worker session write DESIGN.md plus ADRs, specs, roadmap, and hardening notes, review every claim against the real code and data, then validate with Codex under a simplicity governor before handing off to build sessions. Use when the user wants to design a new tool, service, or major feature ("let's design X", "write up the design", "I want an ADR set for this", "spec this out before we build", "design doc for..."), even if they only ask for one of the pieces. Not for a one-off ADR on an existing system with no package around it.
---

# Design package

Take an idea to a reviewed, build-ready design package in four phases:
interview, generate, validate out of family, hand off. The orchestrating agent
(you) owns judgment and verification. A worker session owns the writing. Codex
owns the adversarial read. The user owns only the decisions that are theirs.

## Axioms

These hold in every phase. Each one exists because its absence produced a
wrong or overbuilt design at least once.

1. **Simplicity governs.** If the design reaches security-tool complexity
   (policy engines, key hierarchies, multi-party approval for a single-user
   tool), stop. Start over from the requirements and carry forward what the
   iteration taught. A second, smaller design beats a hardened large one.
2. **One authority per fact.** Every fact has one owner. A wire contract shared
   by two components is code both sides import, not a fixture or a doc each
   side copies.
3. **Check each claim against its mechanism.** A doc that says "doesn't sync"
   while describing one-way replication is wrong in a way readers act on.
   Read the sentence, then read the mechanism it describes, and make them agree.
4. **Measure before stating.** "Every record has a source field" is a query,
   not a belief. Run it against real data before writing it down.
5. **Point-in-time state comes from the service at use time.** Never design
   text injected at session start that carries counts, status, or freshness.
   Injected text is stale the moment it lands. Static guidance at session
   start is fine; live state is fetched when needed.
6. **Agent-facing text is written by its consumer.** Orientation blocks, tool
   descriptions, and instructions an agent will read are drafted by the agent
   that will consume them and shipped as static text, quoted verbatim in the
   spec.
7. **Run a cross-document consistency check after every round.** Every edit
   to one doc can contradict another. Check the whole package, not the diff.
8. **Decide what you can.** Naming, file layout, error shapes, defaults with
   an obvious right answer: decide, record in an ADR if it is a real decision,
   move on. Bring the user only what is genuinely theirs: product scope,
   trust boundaries, cost, where it runs, what it must never do.
9. **Commit locally; the user gates remotes.** Never push, open a PR, or
   publish without an explicit go.

## Phase 1: interview

Goal: a written frame the user agrees with. Keep it conversational, a few
questions at a time, not a form.

Pin down:

- **Domain.** What problem, for whom, in the user's words. Learn the
  vocabulary; it becomes the names in the design.
- **Constraints.** Where it runs, who operates it, what it must integrate
  with, what it can depend on, how many users.
- **Non-goals.** What it will not do. Push for these; they carry as much
  design weight as goals and stop scope creep in later phases.
- **Posture.** Optional or required? What happens to the rest of the system
  when it is down? What data does it hold, and who can read it?

Surface questions the user has not considered and would want an opinion on:
failure modes, retention, deletion and retraction, multi-machine behavior,
upgrade and version skew, what an agent sees versus what a human sees, cost
of operating it a year from now. Offer a recommended answer with each.

Make small implementation calls yourself and state them in one line ("I'll
use SQLite for the mirror; say so if you want otherwise"). Do not hand the
user a menu of mechanisms.

Before reading the codebase for prior decisions, check the user's memory
system if one exists. Store decisions as they are made.

Exit when you can write the frame in under 15 lines: product promise,
in-scope surface, out-of-scope, non-goals, constraints, open questions. Show
it to the user and get a go.

## Phase 2: generate the package

### Package layout

```
DESIGN.md                 8-minute read, the front door
AGENTS.md                 agent instructions, written for this repo
CLAUDE.md                 imports @AGENTS.md (added to an existing file)
devbox.json               dependencies for the build
docs/
  adr/ADR-NNN-<slug>.md   one per real decision
  spec/<area>.md          implementor detail
  roadmap.md              tagged ideas, not commitments
  hardening.md            deployed services only
```

Templates for each live in `references/`. Read the one you need when you
need it:

- `references/design-template.md` for DESIGN.md: sections, word budget, diagram
- `references/adr-template.md` for ADRs: what counts as a decision, format
- `references/spec-guide.md` for docs/spec: contract, lifecycle, agent-facing text
- `references/roadmap-template.md` for docs/roadmap.md and its tags
- `references/hardening-template.md` for docs/hardening.md
- `references/agents-template.md` for AGENTS.md and CLAUDE.md
- `references/devbox-template.json` for devbox.json
- `references/review-checklist.md` for the orchestrator's review pass

### House style

- DESIGN.md is at most an 8-minute read: about 1,600 words, never over about
  1,800. Count with `wc -w`. Decisions and alternatives go in ADRs;
  implementor detail goes in specs. If DESIGN.md is long, move text out, do
  not compress it into jargon.
- Sentence-case headings. American English. No em dashes; use hyphens,
  commas, or periods.
- Name by responsibility, not mechanism. "Mirror" and "reconcile", not
  "SyncManager" and "DiffProcessor".
- Lead each section with its conclusion.
- No internal detail in anything headed for a public repo: no hostnames, IPs,
  local paths, network names, or private project names. Use placeholders
  (`<server>`, `<host>`).

### Agent instructions for the target repo

AGENTS.md is written for this repository, not filled in from a template.
`references/agents-template.md` gives the structure and the floor of
sections; the text is the worker's own, true for this repo.

1. **Read the target repo first.** Existing AGENTS.md, CLAUDE.md,
   CONTRIBUTING, README, Makefile or devbox scripts, CI config, and the
   language's conventions in the code.
2. **Merge, never clobber.** Keep every existing instruction in AGENTS.md
   or CLAUDE.md and integrate the package's sections around it. If
   CLAUDE.md has content of its own, add `@AGENTS.md` to it instead of
   replacing it. Flag conflicts to the user; do not resolve them silently.
3. **Carry extension instructions in,** each as its own section in the
   agent's words: every invariant or "never do X" the ADRs establish, the
   user's instructions from the interview about how agents should work
   here, existing repo-level rules, and domain-specific operating
   instructions (for example, a memory system the repo uses).
4. **Write it for this repo.** Real commands from the repo's tooling, real
   paths, real module names. Cut any generic sentence that is not true
   here. No `<placeholders>` left.

### Worker and orchestrator

Start one worker session (a separate session or a subagent with write access
to the repo) and give it: the frame from phase 1, the decisions made so far,
the templates above, the house style, and the paths to the code it describes.
One worker writes the whole package so the voice and facts stay consistent.

You do not write the docs. You review them. Before reporting anything to the
user, run `references/review-checklist.md` over the worker's output:

- Check every factual claim about existing code against the code. Open the
  file. Run the query.
- Check every claim about behavior against the mechanism it describes.
- Run the cross-document consistency check.
- Check the word count and the house style.

Send corrections back to the worker as a list with the evidence for each.
Repeat until the review comes back clean. Then report to the user: what the
package says in five lines, the decisions you made on their behalf, and the
open questions that are theirs.

## Phase 3: out-of-family validation

Run the `codex-loop` skill in Mode A (design audit) against the package. Codex
is a different model family, so it catches what Claude-on-Claude review
misses. Write the scope governor into the frame before round 1:

```
Adversarial design review of the package in <repo>. Read DESIGN.md first,
then docs/. Do not write code.

Product promise: <one line>.
In scope: <the surface users and agents touch>.
Out of scope: <actors who already own the host or data dir; enterprise-only
controls; anything listed in non-goals>.

Simplicity governs. Reject mechanism for rare cases. A finding whose fix
adds more complexity than the risk it answers should be recorded as an
accepted risk, not fixed. Hunt for: claims that contradict their mechanism,
facts with two owners, silent data loss, states that do not fail closed,
complexity out of proportion to the threat.

Report findings as: [P1|P2|P3] <one line> - <file>:<section>. Then stop.
```

Rules:

- Cap at about 3 rounds. Run one more only if the user asks.
- Triage each finding: fix it (back through the worker, then the review
  checklist), record it as an accepted risk in `docs/hardening.md` or the
  relevant ADR, or reject it.
- After each round, run the cross-document consistency check again.
- A growing pile of findings in one area is a sign the design is wrong
  there, not that it needs more patches. Apply axiom 1.

Report to the user as two lists, one line each:

```
Accepted
- <finding> - <what changed, which doc>
Rejected or accepted as risk
- <finding> - <why: out of scope / rare case / complexity exceeds risk>
```

Commit the package locally after the final round with a short message.

## Phase 4: build handoff

This happens after the skill's work, but write the handoff so it is ready:

1. **Contract package first.** The shared wire contract (types, versions,
   validation) is built as one package both sides import. Nothing else
   starts until it exists, because everything else depends on it.
2. **Then parallel sessions, one per repo or component,** each importing the
   contract. Each brief names the docs it implements, the files it owns, and
   what done looks like.

Give the user the brief for each session and let them start them.

## Anti-patterns

- Writing the docs yourself and calling the review done. The orchestrator
  verifies; it does not author.
- A DESIGN.md that grows past 1,800 words because "everything matters."
- Asking the user to choose between three storage engines.
- Folding every Codex finding in. Most belong in accepted risks.
- Session-start text that says "3 hosts, last seen 2h ago."
- A doc claim nobody checked against code because it sounded right.
