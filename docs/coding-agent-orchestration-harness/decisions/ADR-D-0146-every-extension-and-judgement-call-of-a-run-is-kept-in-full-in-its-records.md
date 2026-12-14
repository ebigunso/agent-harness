---
status: proposed
adr_type: design
date: 2026-12-15
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Fable 5.2", "Claude Opus 5.5"]
informed: []
supersedes: ["ADR-D-0042-every-extension-is-recorded-and-the-audit-marks-which-bear-on-direction-for-closeout.md"]
superseded_by: null
depends_on: ["ADR-D-0136-a-brief-authorizes-a-plan-or-goal-envelope-only-on-a-closed-review-and-an-audit-holding-nothing.md"]
---

# ADR-D-0146: Every extension and judgement call of a run is kept in full in the run's records, where the person directing the work can read it, whether or not it is shown to that person

## Context and Problem Statement

Terms used here: the person directing the work is the one who says what the work should do and how the project should look, and judges what is built from its behaviour. The Orchestrator session is a session that holds the Orchestrator role and plans, dispatches and reports the work. The value audit is the independent grading of a run's plan and result against the value documents (ADR-D-0129). An extension is an item that no value document states and that the audit lets through as a cheap-to-undo extension of statements it names (ADR-D-0136). A judgement call is a choice made without the person directing the work, reported by a Worker or ruled by the Orchestrator.

A run starts and goes on without the person directing the work reading its plan, extensions included (ADR-D-0136), and it makes judgement calls of its own as it goes. All of these are decisions made below the level at which that person was consulted, and that person has to be able to see what was decided for the product in their absence, without reading every plan. Only part of it is shown to that person (ADR-D-0128). What is not shown, if it is not kept, is lost to that person. The fork is what a run keeps of what it decided without that person, and whether what is not shown is kept as well.

## Decision

- Every item the value audit lets through as an extension is recorded in the run's records, with the statements the audit's verdict named as the ones it extends.
- The run's judgement calls, the choices Workers reported and the rulings the Orchestrator made, are kept in the run's records in full.
- What is so recorded stays in the run's records, whether or not it is shown to the person directing the work, where that person can read it.

## Why

The person directing the work should be able to see what was decided for the product in their absence and to correct it; the product philosophy's "The line" has it that "a decision made for someone and never mentioned has left them unable to correct it". Only part of what a run decided is pushed to that person; the rest is written down all the same, where that person can read it, so nothing is lost, only not pushed.

## Rejected Alternatives

None.

## Decision Boundary

Not covered: which of the recorded items the person directing the work is shown, who marks them and when they are shown (ADR-D-0128); what an extension is and when it lets a plan start (ADR-D-0136); the run record a run keeps beside its units and what that one document holds (ADR-D-0138); where in the run's records the extensions and the judgement calls are written, and in what form.

## Validation

The decision is broken where:

- an extension the audit let through is absent from the run's records, or is there without the statements the verdict named for it;
- a judgement call a run made without the person directing the work is absent from the run's records, or is kept there in part;
- something so recorded was taken out of the run's records, an item not shown to that person included;
- the records that hold these are kept where that person cannot read them.

## Revisit When

- The premise that what is kept in the run's records is not lost to the person directing the work, whether or not it is shown, fails: that person is found unable to find there, afterwards, what a run decided without them.

## More Information

With ADR-D-0128, replaces ADR-D-0042 in full; the decision carried here is the same. Carried here from it: that every extension, with the statements it extends, and every judgement call is kept in the run's records, and that an item not shown stays there, where the person directing the work can read it. Source of intent: `docs/coding-agent/briefs/completed/value-level-operation-brief.md`, "Stops during a run" and "Lifecycle". Related: ADR-D-0128 (what that person is shown of what is recorded), ADR-D-0129 (the value audit), ADR-D-0136 (extensions as a condition of authorization), ADR-D-0138 (the run record).
