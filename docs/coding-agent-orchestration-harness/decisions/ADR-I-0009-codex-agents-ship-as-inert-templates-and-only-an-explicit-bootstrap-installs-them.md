---
status: proposed
adr_type: implementation
date: 2026-11-24
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Opus 5.5"]
informed: []
supersedes: ["ADR-I-0006-runtime-adapters-live-outside-other-runtimes-discovery-scans.md"]
superseded_by: null
---

# ADR-I-0009: Codex agents ship as inert templates that only an explicit bootstrap installs, and nothing in the plugin source tree is a live Codex agent

## Context and Problem Statement

Codex reads custom agents only from its own agent directories after they are installed, so the harness's Codex agents reach Codex only by being installed into a Codex agent scope, and each is to register there once and in the form written for it. A Codex agent file kept live in the plugin's source tree would register or not as Codex's scanning decides, and a duplicate or malformed registration appears at runtime in Codex, not in this repository's diff. The fork is whether the plugin source tree may hold live Codex agents, and, if not, in what form the plugin ships them and how they come to be installed.

## Decision

Codex agents ship as inert templates that only an explicit bootstrap installs into a Codex agent scope; nothing in the plugin source tree is a live Codex agent.

## Why

Codex scanning behavior is not under this repository's control, and duplicate or malformed agent registrations surface only when a user opens Codex, so the layout and the way the Codex agents ship and are installed have to make them impossible rather than rely on review to notice them.

## Rejected Alternatives

- Live Codex agents inside the plugin tree, relying on Codex to ignore them until installed: rejected outright; Codex scanning behavior is not under this repository's control.
- Manual copy steps for Codex instead of a bootstrap: it lost because a bootstrap installs the correct agent and reference files while preserving the user's instructions; reopen if Codex ships plugin-installed custom agents directly.

## Decision Boundary

Not covered: the bootstrap's flags, the Codex agent scopes it installs into, and which files it copies, which change through the codex-harness-bootstrap skill; the specific directory names, which change through the runtime-adapter-contract skill; where each runtime's adapter files live in relation to the other runtimes' scans (ADR-I-0008).

## Validation

The decision is broken where:

- the plugin source tree holds a live Codex agent: a file that Codex registers as an agent from its path in the source tree;
- the plugin ships a Codex agent in any form other than an inert template;
- a harness Codex agent is installed into a Codex agent scope by anything other than an explicit bootstrap.

## Revisit When

- Codex supports plugin-shipped custom agents without installation.

## More Information

With ADR-I-0008 and ADR-I-0010, replaces ADR-I-0006 in full; the decision carried here is the same. Carried here from it: that Codex agents ship as inert templates that only an explicit bootstrap installs, and that nothing in the plugin source tree is a live Codex agent. The reason manual copy steps lost comes from ADR-I-0002, which chose the bootstrap over them.
