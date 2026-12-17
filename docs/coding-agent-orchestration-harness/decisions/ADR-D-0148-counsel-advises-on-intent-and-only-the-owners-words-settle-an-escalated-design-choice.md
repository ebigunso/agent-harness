---
status: proposed
adr_type: design
date: 2026-12-18
deciders: ["ebigunso"]
consulted: ["Gemini 4 Neon"]
informed: []
supersedes: ["ADR-D-0097-counsel-may-give-an-orchestrator-session-its-own-reading-marked-as-its-own.md"]
superseded_by: null
depends_on: ["ADR-D-0034-counsel-is-a-separate-session-at-the-level-of-behaviour-and-decisions.md", "ADR-D-0112-the-persons-word-reaches-an-orchestrator-session-in-it-or-by-counsels-quoted-relay.md"]
---

# ADR-D-0148: Counsel can advise on intent, but only the owner's words settle an escalated design choice

## Context and Problem Statement

The owner directs the work. Counsel discusses the intended result with the owner. The Orchestrator plans and directs the work under the brief. Counsel can often explain what the owner meant when the brief leaves room for judgement.

Using the owner's personal experience to filter every question can hide a decision about customers. An owner who never uses checkout may still need to decide who can buy. Letting Counsel answer that question from its understanding of the discussion would transfer the decision to Counsel.

## Decision

- Counsel may give the Orchestrator its own reading of the owner's intent when asked or when it sees the work diverging from the owner's words. Counsel identifies it as its own. The Orchestrator weighs it like any other inference. Counsel reports each reading to the owner at closeout.
- For ordinary questions from the Orchestrator, the options must differ in what the owner would experience. Otherwise Counsel leaves the call to the Orchestrator and gives no answer about the task.
- A design question escalated under ADR-D-0132 reaches the owner even when only other people experience the difference. Where the owner has already answered the exact question and a relay is permitted, Counsel may quote that answer. A choice reserved for a fresh decision goes to the owner.
- Counsel's reading cannot settle an escalated choice, supply consent, extend a delegation or lift a hold. A reading that would materially change the intended result, reach outside the work, commit to something irreversible or touch a reserved matter still goes to the owner.

## Why

The product philosophy's “The line” calls for reporting decisions made for someone and preserving consent. A labelled reading gives the run the benefit of Counsel's knowledge while keeping the owner's ability to direct the experience of everyone served.

## Rejected Alternatives

- Allow quotations alone. The run would lose useful context or interrupt the owner about ordinary inferences. Reopen if the run routinely treats advice as permission.
- Apply the owner's personal experience test to every design question. Reject this because it excludes decisions about people the owner serves.
- Accept an unmarked reading or let Counsel clear a design hold with its own judgement. Reject both because the owner could lose a choice without knowing it.
- Bring every reading to the owner immediately. It would interrupt work even for reversible inferences within authority. Reopen if reporting those readings at closeout comes too late to correct them.

## Decision Boundary

ADR-D-0132 determines which findings require a decision and which work waits. ADR-D-0100 and ADR-D-0112 govern the owner's words and their relay. ADR-D-0102 and ADR-D-0103 govern task direction and advice. This decision gives Counsel no authority to approve a change or direct implementation.

## Validation

An escalated change to customer eligibility must reach the owner unless the owner's own words already settle it under the relay rules. A suggestion by Counsel alone leaves the decision open. An internal choice between equivalent ways of counting progress stays with the Orchestrator. An unmarked reading, an omitted report at closeout or reliance on advice to cross a consent boundary breaks this decision.

## Revisit When

Revisit if Counsel starts managing tasks through frequent readings, a reading is treated as an owner decision, or a design choice affecting customers still fails to reach the owner.

## More Information

Proposed full replacement for ADR-D-0097. It preserves Counsel's advisory role and distinguishes escalated design choices from ordinary questions. See the brief “Decision records at intent altitude”, the owner's direction of 2026-12-18 and ADR-D-0127 on presenting choices through people's experiences.
