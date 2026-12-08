---
status: proposed
adr_type: design
date: 2026-11-24
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Opus 5.5"]
informed: []
supersedes: ["ADR-D-0025-rule-suite-freshness-is-derived-from-repository-facts.md"]
superseded_by: null
---

# ADR-D-0140: Rule-suite refresh is targeted and triggered by observed facts, and bootstrap is never a per-task ritual

## Context and Problem Statement

A repository rule suite goes stale when the sources it was written from change: validation commands, build manifests, agent instruction files, review policy. When it has, a refresh has to bring it back, and something has to decide when one is due. A stored flag does not serve this: it says "fresh" precisely when nobody has looked. Nor does elapsed time, which is not a change to any source. A full bootstrap or a repository-wide scan on every task would miss nothing, but staleness is a rare event and the cost would land on every task. The fork is what triggers work to bring the suite up to date and how far that work reaches: what is observed of the repository and the work, or a flag, a schedule or every task.

## Decision

Refresh of a rule suite is targeted and triggered by observed facts about the repository and the work, never by elapsed time or a stored flag; bootstrap is never a per-task ritual.

## Why

A rule suite goes stale when the sources it was written from change, so what shows that a refresh is due is a fact observed about them or about the work, while a stored flag fails in the worst direction: it says "fresh" precisely when nobody has looked. A full bootstrap or a repository-wide scan on every task makes the cost land on every task to catch a rare event, against the product philosophy's "What it must not be": "Not heavier than the request. A small ask gets a small process."

## Rejected Alternatives

- A durable status flag in the index: rejected outright; it reintroduces the staleness it is meant to detect.
- Full bootstrap or a repository-wide scan on every task: rejected outright; the cost lands on every task to catch a rare event.

## Decision Boundary

Not covered: the validity conditions and the refresh triggers themselves, and when a bootstrap is run and what it does, which are the `rulebook` skill's text; which sections a refresh touches and the drift heuristics, which live in the `rulebook` skill and the sidecar schema; how the suite's validity is judged (ADR-D-0139).

## Validation

The decision is broken where:

- a refresh of a rule suite was triggered by elapsed time or a stored flag, or by something other than observed facts about the repository and the work;
- a refresh rewrote the whole rule suite where only a part of it needed attention;
- bootstrap of a rule suite was run as a ritual of every task.

## Revisit When

- Runtimes gain lifecycle hooks that observe source changes directly and can maintain freshness without stored state or prompt cost (none on 2026-09-07).
- Repeated refresh misses show the derivation needs a stricter sidecar schema; that is a schema change, not a return to stored status.

## More Information

With ADR-D-0139, replaces ADR-D-0025 in full; the decision carried here is the same. Carried here from it: that refresh is targeted, what triggers one and what never does, and that bootstrap is never a per-task ritual. ADR-D-0139 carries the rejected alternative of a durable status flag as well, for its own decision.
