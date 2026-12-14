---
status: proposed
adr_type: design
date: 2026-12-08
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Fable 5.2", "Claude Opus 5.5"]
informed: []
supersedes: ["ADR-D-0057-a-discovered-issue-reopens-the-design-and-never-slips-into-the-change.md"]
superseded_by: null
depends_on: ["ADR-D-0134-non-trivial-work-is-authorized-only-by-the-person-directing-the-work.md", "ADR-D-0136-a-brief-authorizes-a-plan-or-goal-envelope-only-on-a-closed-review-and-an-audit-holding-nothing.md", "ADR-D-0132-a-finding-that-would-change-what-someone-experiences-reaches-the-person-at-once.md", "ADR-D-0118-a-worker-decides-what-is-inside-its-work-and-refers-what-reaches-beyond.md", "ADR-D-0072-whether-a-consumer-exists-is-asked-only-where-no-accessible-source-settles-it.md"]
---

# ADR-D-0144: What is found during authorized work never slips into the current change; a change to the design goes back through the gate that admitted the plan

## Context and Problem Statement

Terms used here: the person directing the work is the one who says what the work should do and how the project should look, and judges what is built from its behaviour. The Orchestrator is the session role that plans, dispatches and reports the work. The value audit is the independent grading of a run's plan and result against the value documents, which are the brief and the philosophies. The shape of something other work could rely on is what that work would have to fit, such as an interface, a schema or a boundary.

What is built is to be what a gate admitted, and the work is to go on when something turns up in the course of it. Issues are found by everyone taking part, the Orchestrator included. Ruled into the current change by the Orchestrator, a discovery grows the work past what any gate admitted, on the Orchestrator's judgement alone and seen by nobody outside it. Put aside for a plan of its own whatever it is, it stalls work on things that belong to the task's design. Brought to the person directing the work whenever it changes a shape, it spends that person's attention on changes nothing relies on. The fork is what happens to a discovery made during authorized work, whoever makes it: where it goes, what stands between it and being built, and when that person is asked.

## Decision

- This applies to anything found during authorized work, whoever finds it, any dispatched agent or the Orchestrator itself.
- The Orchestrator reads each discovered issue as within the task as given, as a change to the design, or as a matter for later.
  - Within the task as given: it is fixed in place, since it was always part of it; this is not a revision of the plan and asks nothing.
  - A change to the design: it revises or extends the current plan.
  - A matter for later: it is noted for its own task.
- An issue is never absorbed into the current change as if it had been part of the task, whoever found it.
- A plan revised or extended mid-run goes back through the gate that admitted it, for what changed, before any of the change is built. The revision is reviewed. Then, under a ratified brief, the plan as it now stands is judged as a whole, and not against the issue that prompted it, on the conditions ADR-D-0136 states; without a brief, the person directing the work explicitly approves the revision or explicitly waives the approval step (ADR-D-0134). The audit's scope test, which escalates expansion beyond the brief, applies to the revision as to a draft, and each piece the revision adds is asked what it is for and what it costs. No extension is built on the Orchestrator's judgement alone.
- That reading is of the implementation design. A finding that bears on the design in ADR-D-0132's sense, because acting on it would change what someone experiences from the feature, is still escalated at once as a value question with the part it concerns held, as ADR-D-0132 states.
- Material discoveries are written into the plan record and surfaced at the next report or integration point.
- Within work already authorized, a discovery that calls for an irreversible or outward-facing action always needs the confirmation of the person directing the work, and so does, without a brief, one that is a change to the design.
- For a discovery that changes the shape of something other work could rely on, the run makes the change and tells that person in a line, where what it can read settles that nothing relies on it. That person is asked only where that is not settled: about the change, where something is found to rely on it, and whether a consumer exists only where what the run can read does not settle it (ADR-D-0072). Only that confirmation falls away: a change that revises or extends the plan still goes back through the gate above.
- The initial authorization of a plan and every other consent gate stay governed by their own records (ADR-D-0134, ADR-D-0136).

## Why

A discovered issue reopens the design rather than slipping in, and the risk is the same whoever found it: an issue the Orchestrator or a reviewing agent finds and folds into the change grows it as surely as one a Worker does. Revising or extending a plan does no harm as long as the whole is still kept in line with every criterion set for the work, and the only way to know that it is, is to put the plan as it now stands back through the gate that admitted it; a change to the design judged by the Orchestrator alone, or graded only against the issue that prompted it, is where scope creep and tunnel vision get in. Asking that person about a shape that the run can see nothing relies on is what the product philosophy's "What goes wrong, in order" names "The person's attention, spent on what could have been settled", and being told is what leaves that person able to correct it.

## Rejected Alternatives

- Every discovery outside the task as given is put aside for a plan of its own: it lost because it would stall work on things that belong to the task's design, when revising or extending the plan keeps the whole in line once the revision passes the gate; reopen if revisions are found to carry, past the audit, work the brief did not ask for.
- A discovery ruled into the current change by the Orchestrator alone: it lost because scope creeps and nobody outside the Orchestrator sees the growth; reopen if the re-admission is found to cost more than the growth it prevents.
- The person directing the work is brought into a discovery only for a changed shape or for an irreversible or outward-facing action, with no brief as under one: rejected outright; without a brief, a change to the design would be built on the Orchestrator's judgement alone.
- Only one kind of agent's findings are read this way: rejected outright; an issue found by any other party, the Orchestrator included, would be folded into the change on the Orchestrator's judgement alone.
- The person directing the work is asked about every change to the shape of something other work could rely on: it lost because where what the run can read settles that nothing relies on it, the question is already answered; reopen if a change made on that ground is found to have broken something that relied on the shape.

## Decision Boundary

Not covered: what a Worker decides and does inside its own work, and that what reaches beyond that work goes to the Orchestrator when the Worker meets it (ADR-D-0118), and the report shape in which a finding is surfaced; what counts as material for the plan record; what counts as the shape of something other work could rely on, and what it takes for what a run can read to settle that nothing relies on it; how that person is asked and told; the wording of the replan procedure, which the skills own; who makes the value audit's judgement and on what evidence (ADR-D-0129), its position and procedure, which the plugin's text states, and its dispatch (ADR-D-0050); the conditions under which a plan is authorized at all (ADR-D-0134, ADR-D-0136); a small change built without a plan (ADR-D-0140); how a finding bears on the design in what someone experiences, and what follows (ADR-D-0132).

## Validation

The decision is broken where:

- something found during authorized work, by whoever found it, that was not within the task as given was absorbed into the current change as if it had been; or something found went ahead without having been read as within the task, a change to the design or a matter for later, other than what is inside a Worker's work and can be undone, which the Worker decides, does and reports (ADR-D-0118);
- a dispatched agent's report did not say what it found and what it did inside its own work, or what reached beyond that work was not referred when met;
- any of a revision or extension of a plan was built before the plan review of it had closed with nothing open, or before, under a brief, the value audit of the plan as it then stood had let it through, or, without one, the person directing the work had approved it or waived its approval;
- a finding that bears on the design in ADR-D-0132's sense was handled as a matter of the implementation design alone;
- a material discovery is absent from the plan record, or was not surfaced at the next report or integration point;
- an irreversible or outward-facing action that a discovery called for was taken without that person's confirmation;
- a changed shape was built without that person being asked where it was not settled that nothing relies on it, or without that person being told where it was; or that person was asked, under a brief, about one that what the run could read had settled, for no other reason than that it changed a shape.

## Revisit When

- A revision of a plan is found built before its re-admission.
- On 2026-10-08 no plan had been revised or extended mid-run under these terms; a change to the design found built on the Orchestrator's judgement alone, or an issue found absorbed into a change, reopens this record.
- The premise that a run judges soundly whether what it can read settles that nothing relies on a shape no longer holds: a shape changed on that ground is found to have broken something that relied on it.

## More Information

Replaces ADR-D-0057 in full. Changed from it: ADR-D-0057 had the confirmation of the person directing the work sought for every discovery that changes the shape of something other work could rely on; this record has that person told where what the run can read settles that nothing relies on it, and asked only where that is not settled. Everything else ADR-D-0057 decided is carried. Source of intent: `docs/coding-agent/briefs/completed/process-principles-in-the-plugin-brief.md`, "The process principles" and "Limits"; for what changed, the brief "Decision records at intent altitude", "Directed during the run". Related: ADR-D-0118 (what a Worker may act on alone), ADR-D-0072 (when that person is asked whether a consumer exists), ADR-D-0134 (the authority on which work starts), ADR-D-0136 (when a ratified brief authorizes a plan), ADR-D-0137 (a change after execution starts needs fresh authorization), ADR-D-0132 (findings that change what someone experiences), ADR-D-0129 (the value audit), ADR-D-0140 (a small change).
