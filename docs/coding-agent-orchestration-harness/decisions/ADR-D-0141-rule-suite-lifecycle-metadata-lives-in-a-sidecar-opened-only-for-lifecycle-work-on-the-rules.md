---
status: proposed
adr_type: design
date: 2026-12-08
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Fable 5.2", "Claude Opus 5.5"]
informed: []
supersedes: ["ADR-D-0024-rule-suite-lifecycle-metadata-lives-in-a-sidecar.md"]
superseded_by: null
---

# ADR-D-0141: Rule-suite lifecycle metadata lives in a sidecar that agents open only for lifecycle work on the rules

## Context and Problem Statement

A repository's rule suite is read on most non-trivial tasks, and its index most often of all, so what those files hold is paid for by every task that reads them. The same suite also needs machine-oriented lifecycle data, of use only when the rules themselves are being set up, repaired or brought up to date. Kept in the files agents read on every task, that data is paid for by tasks it does nothing for; kept in a file of its own, it is still paid for by them if an occasion worded broadly enough to arise in any task opens that file. The fork is whether lifecycle data rides in the files agents read every task or in a file they open only when doing lifecycle work, and what counts as such work.

## Decision

- Lifecycle metadata about a rule suite lives in a sidecar of its own, and none of it is in the index or the role rule files.
- Agents open the sidecar only for lifecycle work on the rules. An occasion qualifies only if it arises when the rules themselves are being set up, repaired or brought up to date, and never as a step of a task that is not about the rules.
- The index stays a low-token routing file, and role rule files carry operating policy only.

## Why

Every byte in the index is paid on every task that reads it, while lifecycle data is needed on a few; putting the two together taxes the common path to serve the rare one, and the tax grows silently as the metadata grows. The engineering philosophy's "Where the value is" counts that cost against whatever is written: a sentence is worth the behaviour it changes for the better, "less what it costs every agent that has to read it".

## Rejected Alternatives

- Keep all lifecycle metadata in the index: it lost because the index is paid for on every task that reads it; reopen if runtimes gain a way to load rule files lazily by section so index size stops costing context.
- Keep only skeleton rule files and rediscover repository truth each task: rejected outright; it removes the durable operating contract the suite exists to provide.

## Decision Boundary

Not covered: which occasions are lifecycle work on the rules, which the plugin's text states and may add to; the sidecar's name and schema, the set of role files, and the bootstrap write order and success marker, which the `rulebook` skill states; how the suite's validity is judged (ADR-D-0139) and how a refresh is triggered (ADR-D-0140).

## Validation

The decision is broken where:

- a task that is not about the rules opened the sidecar;
- lifecycle data about a rule suite is kept in the index or in a role rule file;
- the index carries more than routing, or a role rule file more than operating policy.

## Revisit When

- Runtimes gain portable lifecycle hooks that maintain rule freshness without prompt-token cost (none of Copilot, Claude Code, or Codex had them on 2026-09-07).
- Rule files become loadable by section on demand.

## More Information

Replaces ADR-D-0024 in full. Changed from it: ADR-D-0024 listed the occasions on which agents read the sidecar; this record states what an occasion has to be to qualify and leaves which ones those are to the plugin's text. Source of intent: the brief "Decision records at intent altitude", "Directed during the run". Related: ADR-D-0139 and ADR-D-0140 (the suite's validity and its refresh), ADR-I-0007 (validators enforce contracts, not prose).
