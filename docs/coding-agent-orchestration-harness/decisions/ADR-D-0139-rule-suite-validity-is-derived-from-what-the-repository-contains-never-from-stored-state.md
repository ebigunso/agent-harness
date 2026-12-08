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

# ADR-D-0139: Rule-suite validity is derived from what the repository contains each time it is needed, never trusted from stored state

## Context and Problem Statement

A repository rule suite goes stale when the sources it was written from change: validation commands, build manifests, agent instruction files, review policy. Something has to decide whether the suite is still valid. A judgment of validity that is stored, as a status flag or as a "last verified" commit, does not serve this: a flag is one more thing that can be stale, and squash and rebase merges erase the commits a comparison would need. The fork is whether the suite's validity is stored and trusted, or derived each time from what the repository contains.

## Decision

Rule-suite validity is derived from what the repository contains each time it is needed, never trusted from stored state, and a Git commit SHA is not a freshness baseline.

## Why

A stored status is one more thing that can be stale, and it fails in the worst direction: it says "fresh" precisely when nobody has looked, while squash and rebase merges erase the commits a SHA baseline would compare against. This serves the engineering philosophy's "Contents that say what is so": "A later worker can rely only on what is honest about its own standing."

## Rejected Alternatives

- A durable status flag in the index: rejected outright; it reintroduces the staleness it is meant to detect.
- A commit SHA baseline: it lost because squash and rebase merges erase the commits it would compare against; reopen if the repository's merge policy guarantees linear history with preserved commits.

## Decision Boundary

Not covered: the validity conditions and the refresh triggers themselves, which are the `rulebook` skill's text; the drift heuristics, which live in the `rulebook` skill and the sidecar schema; how a refresh is triggered and how far it reaches (ADR-D-0140); where the suite's lifecycle data is kept (ADR-D-0141).

## Validation

The decision is broken where:

- a stored "fresh" or "verified" state, a status flag included, decided whether a rule suite is valid;
- a field of the rule suite stored a judgment of its validity, and that judgment was trusted in place of one derived from what the repository contains when the judgment is needed;
- a Git commit SHA served as the baseline against which a rule suite's freshness was judged, or a commit baseline decided whether a rule suite is valid.

## Revisit When

- Runtimes gain lifecycle hooks that observe source changes directly and can maintain freshness without stored state or prompt cost (none on 2026-09-07).
- Repeated refresh misses show the derivation needs a stricter sidecar schema; that is a schema change, not a return to stored status.
- The repository's merge policy guarantees linear history with preserved commits.

## More Information

With ADR-D-0140, replaces ADR-D-0025 in full; the decision carried here is the same. Carried here from it: that validity is derived each time it is needed and never trusted from stored state, and that a Git commit SHA is not a freshness baseline. Related: ADR-D-0141 (the sidecar that holds the suite's lifecycle data).
