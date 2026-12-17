---
status: proposed
adr_type: implementation
date: 2026-11-24
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Fable 5.2", "Claude Opus 5.5"]
informed: []
supersedes: ["ADR-I-0006-runtime-adapters-live-outside-other-runtimes-discovery-scans.md"]
superseded_by: null
---

# ADR-I-0010: All skills live in one shared tree that every runtime's manifest points at

## Context and Problem Statement

Each runtime the harness supports reads the harness's skills from where its manifest points, and what the skills say is to be the same whichever runtime reads them. Skills kept apart by runtime do not serve this: one runtime's copy can drift from another's, or conflict with it. The fork is whether all skills live in one tree that every runtime's manifest points at, or skills are kept apart by runtime.

## Decision

All skills live in one shared tree that every runtime's manifest points at.

## Why

What can stay the same across runtimes is kept in one place so that no runtime's copy drifts from or conflicts with another's, and what differs by runtime is contained and kept small. This serves the engineering philosophy's "Where it goes", which has each thing written once.

## Decision Boundary

Not covered: the tree's directory name and the manifest formats, which change through the runtime-adapter-contract skill; where each runtime's adapter files live (ADR-I-0008).

## Validation

The decision is broken where:

- a skill lives outside the shared tree;
- a runtime's manifest points at a skills tree other than the shared one, or at none.

## Revisit When

- The premise that the skills are something that can stay the same across the runtimes, so that keeping them apart would only let the copies drift or conflict, no longer holds.

## More Information

With ADR-I-0008 and ADR-I-0009, replaces ADR-I-0006 in full; the decision carried here is the same, and ADR-I-0006 gave no reason for it. Carried here from it: that all skills live in one shared tree that every runtime's manifest points at.
