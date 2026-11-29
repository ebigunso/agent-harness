---
status: proposed
adr_type: design
date: 2026-11-30
deciders: ["ebigunso"]
consulted: ["Claude Opus 5.5"]
informed: []
supersedes: ["ADR-D-0058-a-worker-acts-alone-only-within-the-acceptance-criteria.md"]
superseded_by: null
depends_on: ["ADR-D-0057-a-discovered-issue-reopens-the-design-and-never-slips-into-the-change.md"]
---

# A Worker decides and does what is inside its work and can be undone, and says what it did; what reaches beyond that work goes to its Orchestrator when it is met

## Context and Problem Statement

Terms used here: a Worker is the role dispatched to carry out one task of a plan; its Orchestrator is the session that dispatched it, holds the plan and reports the work. The person directing the work is the one who says what the work should do and judges what is built.

A matter is to be settled by whoever has what is needed to settle it, when it is met, so that the person is not asked what a role could have settled and does not find late what a role saw early. A Worker carries out one task without the picture the plan was written from, and while it works it meets what nobody wrote down: a check that fails, two texts that seem to disagree, code around the change that turns out to matter. ADR-D-0058 drew the Worker's line at what the acceptance criteria had already decided and had everything else wait for a ruling, including what only the Worker's own work turns on and could be undone, so the Orchestrator was asked what the Worker could have settled, and the Worker's line differed from the one the Orchestrator itself works by. The fork is where the line sits between what a Worker settles and what goes to its Orchestrator: at what the acceptance criteria decided, or at what is inside the work and can be undone.

## Decision

- What is inside the work a Worker was given and can be undone, the Worker decides and does, and says what it did.
- What reaches beyond that work goes to its Orchestrator, with what the Worker found, when the Worker meets it; the Worker does not do it first and refer it afterwards.

## Why

The line is the one the harness keeps toward the person, drawn between a Worker and its Orchestrator: what can be undone and stays inside the work is decided, done and told, and what reaches outside it waits (product philosophy, "The line", and the order of "What goes wrong, in order"). Inside its own work the Worker has what is needed and nothing it does there is beyond taking back, while what reaches beyond needs the picture only the Orchestrator holds, and hearing it when it is met keeps it from coming late.

## Rejected Alternatives

- The acceptance criteria are the line, and everything they did not decide waits for a ruling (ADR-D-0058): it lost because a Worker then waits on what only its own work turns on and could be undone, and its Orchestrator answers what the Worker could have settled; reopen if Workers are found, in ordinary use, settling as inside their work what other tasks or other code turned on.
- Whatever lies within the files a Worker may edit is its to change, reported after (ADR-D-0018's rule): rejected outright; a file within its scope can hold what others use, and a change to that reaches beyond the work however it is reported.
- What reaches beyond the work waits for review: rejected outright; it reaches the Orchestrator late, after work has been built on it.

## Decision Boundary

Not covered: what is inside the work in a given task, which the assignment and the plan say; how the Orchestrator reads and settles what reaches it, or takes it to the person directing the work (ADR-D-0057); how a Worker says what it did and refers what reaches beyond, which the report contract states; what a Worker's definition says besides this line, a sentence resting on measurement among them; how an assignment is written.

## Validation

The decision is broken where a Worker waits for a ruling on what is inside its work and can be undone, or does it without saying what it did; where a Worker does first, and refers afterwards, what reaches beyond its work; or where what reaches beyond reaches the Orchestrator only at review or closeout, not when the Worker met it.

## Revisit When

- The premise that a Worker given its purpose and this line keeps to the line unaided, checked on Claude Opus 5.5 and GPT-6.2 Sol on 2026-11-27 and 2026-11-28: a Worker found doing first what reached beyond its work, or waiting on what was inside it, reopens the record.

## More Information

Replaces ADR-D-0058 in full. Source of intent: the brief "What is written earns its place", its amendment "What a Worker is told". ADR-D-0057 keeps its decision: it governs how the Orchestrator reads a discovery that reaches it, and a Worker's settling what is inside its work and saying so is what that record calls within the task as given. Its Decision Boundary names ADR-D-0058, and restates ADR-D-0058's rule that everything else a Worker finds waits for a ruling, under what it does not cover; on ADR-D-0058's retirement that pointer and its depends_on entry are repaired to this record. Related: ADR-D-0004 (Worker probes and Reviewer evidence).
