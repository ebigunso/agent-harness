---
status: proposed
adr_type: design
date: 2026-12-15
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Opus 5.5"]
informed: []
supersedes: ["ADR-D-0051-work-under-a-brief-is-a-run-of-one-or-more-units-that-closes-once.md"]
superseded_by: null
depends_on: ["ADR-D-0138-work-under-a-ratified-brief-is-a-run-of-units-that-goes-from-unit-to-unit-without-the-person.md"]
---

# ADR-D-0147: A run's report as ready leads with behaviour, scenario by scenario, and reports a scenario only the person directing the work can judge as ready for that person's judgement, never as met

## Context and Problem Statement

Terms used here: the person directing the work is the one who says what the work should do and how the project should look, and judges what is built from its behaviour. A run is what a ratified brief governs: one or more units of work (ADR-D-0138). A brief's scenarios are the cases of its design, ratified with it, that what is built is judged by; a run may add its own.

The person directing the work hands over a design in a brief and comes back to judge what was built, by its behaviour and through the brief's scenarios. A report that gives the result in terms of how the work was done leaves that person to translate it before judging. Some scenarios only that person can judge, and a report that gives such a scenario as met states the builder's verdict on what was that person's to judge. The fork is in what terms a run's report as ready gives the result, and what it says of a scenario only that person can judge.

## Decision

- A run's report as ready leads with behaviour, one scenario of the brief at a time, with how to observe each.
- A scenario only the person directing the work can judge is reported as ready for that person's judgement and never as met.

## Why

What is built is judged by that person from its behaviour, scenario by scenario, so the report gives each scenario in those terms with how to observe it; and a scenario only that person can judge is left to that person, since the product philosophy's "What goes wrong, in order" has it that "confidence is never taken on the builder's word".

## Rejected Alternatives

None.

## Decision Boundary

Not covered: what a run is, and when its result is reported as ready (ADR-D-0138); what follows once the run is reported as ready, and when it closes (ADR-D-0139); what the report shows of the extensions the value audit let through and of the run's judgement calls (ADR-D-0128); which scenarios a brief has, and which of them only the person directing the work can judge; the form of the report and the rest of what it carries; goal mode; work with no brief.

## Validation

The decision is broken where a run's report as ready does not lead with behaviour, does not name each scenario of the brief with its state and how to observe it, or reports as met a scenario only the person directing the work can judge.

## Revisit When

- The premise that the person directing the work judges a run's result by its behaviour, through the brief's scenarios, no longer holds.

## More Information

With ADR-D-0138 and ADR-D-0139, replaces ADR-D-0051 in full; the decision carried here is the same. Carried here from it: how a run's report as ready presents the result, and that a scenario only the person directing the work can judge is reported as ready for that person's judgement and never as met. It is a record of its own because it still binds under each way of dropping the run that ADR-D-0138 weighs (each plan reported as ready on its own, one plan extended by replans, the run authorized once, goal mode extended to designs a person judges): each still ends in a report of the result for that person's judgement, which this record governs. Source of intent: `docs/coding-agent/briefs/completed/design-led-long-runs-brief.md`, "The run" and "Closeout", which states one thing as a means that this record fixes as a rule: that a scenario only the person directing the work can judge ends as ready for that person's judgement; for why it stands as a record of its own, the brief "Decision records at intent altitude", "Directed during the run". Related: ADR-D-0138 (the run and when its result is reported as ready), ADR-D-0139 (what follows the report), ADR-D-0128 (what the report shows of what the run decided without the person directing the work).
