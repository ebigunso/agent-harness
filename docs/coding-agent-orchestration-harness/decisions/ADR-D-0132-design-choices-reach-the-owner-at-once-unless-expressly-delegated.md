---
status: proposed
adr_type: design
date: 2026-11-24
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Fable 5.2", "Claude Opus 5.5", "Gemini 4 Neon"]
informed: []
supersedes: ["ADR-D-0053-a-design-level-finding-is-escalated-by-the-orchestrator-with-the-part-it-concerns-held.md"]
superseded_by: null
---

# ADR-D-0132: Design choices reach the owner at once unless expressly delegated

## Context and Problem Statement

Terms used here: the person directing the work is the one who says what the work should do and how the project should look, and judges what is built from its behaviour. Counsel is the session role that person talks with about what the product does or should do. The Orchestrator session is a session that holds the Orchestrator role and plans, dispatches and reports the work. The design is the experience someone gains from the feature. The value audit is the independent grading of a run's plan and result against the value documents, which are the brief and the philosophies.

The person directing the work, called the owner here, may want to choose a better design before work builds on the original one. The owner may also have entrusted that very choice to the run. Asking again in that case defeats the delegation. Treating a request to explore as permission to adopt an alternative creates the opposite risk. Neither the cost of a change nor whether the owner uses the feature tells the run who should decide.

## Decision

- Anything noticed during a run that suggests a better design exists is recorded as a finding, with the Orchestrator's reading of it: it bears on the design, or it is trivial.
- A finding bears on the design when acting on it would change what someone experiences from the feature, whether or not the person directing the work uses what it would change. What acting on it would cost is not the measure, in either direction: a finding is neither raised nor withheld for being cheap or expensive to act on. The test is the same for every finding, whatever it is a finding about. A change to the run's own mechanics, such as how it counts progress, changes nothing anyone experiences, and the run settles it.
- Where the owner expressly delegated the design choice, the Orchestrator records the delegation, decides within its limits and reports the choice and its consequences with the result. Permission to investigate alone leaves adoption open. Audit holds, consent and required team approvals still apply.
- For every other finding bearing on design, the Orchestrator raises the choice at once with the owner as a question about the experience at stake. Only the work that depends on the answer waits.
- A finding read as trivial is not escalated as a question about the design, however cheap acting on it would be; it stays in the run's records.
- A finding's reading decides that and nothing else. Whatever else carries a matter is unchanged by it: a judgement call or an extension that bears on direction is marked by the audit and shown to that person as ADR-D-0128 states, and what the audit reports to Counsel during a run is reported as ADR-D-0124 states, whatever reading the finding has.
- Where a value audit judges the run, a goal run's included, the Orchestrator's reading does not stand unchecked. The value audit compares the reading of every recorded finding, in both directions, the next time it judges the run after the finding is recorded, and only after its own grades are fixed; until then it does not open the reading.
  - It names each finding read as trivial that it judges to bear on the design. The same test of delegation applies to those findings and to any the Orchestrator missed. The audit cannot grant authority.
  - It names each finding read as bearing on the design that it judges trivial, so that a trivial finding is kept from the person directing the work by more than the Orchestrator's own reading. The Orchestrator releases the part held for such a finding and withdraws its question, unless that person has already answered, in which case the answer stands. A finding so named whose question has not yet been sent is not sent.

## Why

The product philosophy's “What goes wrong, in order” values asking in time to prevent the wrong result and sparing people decisions they have already entrusted to the run. Independent comparison checks which choices the owner hears about, while reporting a delegated tradeoff leaves the owner able to correct it.

## Rejected Alternatives

- Raise every design choice immediately. This makes the owner repeat decisions already delegated. Reopen if the limits of delegation regularly prove unclear.
- Defer all reversible improvements to closeout. The owner could first learn of a reserved choice after other work relies on it. Reopen if owners consistently prefer to delegate those choices.
- The audit alone selects which findings reach that person, at the points of the run where it judges: it lost because a finding noticed between those points would wait for the next one while work piles onto the design it questions, and because the audit sees the work only where the workflow places it; reopen if the Orchestrator's readings are found wrong so often that the comparison does the selecting anyway.
- The Orchestrator selects and nobody compares: rejected outright; the party whose work a finding would hold decides alone whether it is raised.
- The whole run stops for a finding: it lost because only the part the finding concerns is in question; reopen if work continued outside a held part is found to have needed redoing once the decision came.
- Cost of the change decides whether a finding is raised: rejected outright; it measures the run's convenience, not the design.

## Decision Boundary

Not covered: that a departure from a way of doing something written in a brief is a finding, read by this record's test, and how the item that departs is judged (ADR-D-0133); which runs the value audit judges and over what (ADR-D-0129 for a plan-mode run, ADR-D-0082 for a goal run); in a plan-mode run, the evidence on which the audit grades and what a grade holds (ADR-D-0129), and that what else the Orchestrator writes for comparison is not opened before the grades are fixed (ADR-D-0130); the grade names and their definitions, which the audit's mandate owns; what Counsel hears from the audit during a run, which is nothing about findings (ADR-D-0124); what is shown of a run's extensions and judgement calls when the work is reported to that person as ready for their judgement (ADR-D-0128); Counsel's pause (ADR-D-0123); how a question travels to the person directing the work and what counts as the answer (ADR-D-0112); what the Orchestrator does with a discovery inside authorized work that is not a finding about the design (ADR-D-0144), and what a Worker may act on alone (ADR-D-0118); how far the part a finding concerns extends in a given run, a goal loop included; the words by which a reading is written; where findings and readings are kept and in what form, at which points of a run the value audit judges it, and so which of its judgements is the next after a finding is recorded, and the route by which a question is sent and withdrawn, all of which the plugin's text states.

## Validation

The decision is broken where:

- something noticed during a run that suggested a better design was recorded nowhere, or was recorded without the Orchestrator's reading;
- the run made a design choice outside the authority granted, mistook exploration for delegation, or failed to report a delegated tradeoff with the result,
- a design choice outside the delegation was raised late or dependent work proceeded before the answer,
- a finding was raised, or withheld, on the ground of what acting on it would cost;
- more of a run was held for a finding than the part it concerns;
- a finding read as trivial was put to that person as a question about the design with no judgement of the audit behind it;
- a change to the run's own mechanics was put to that person as a question about the design;
- in a run a value audit judges, a reading of a finding was compared by nobody, was compared in one direction only, or was before the audit while its grades were still open;
- a finding the audit judged to bear on the design bypassed the same decision about delegation, or a hold specific to a finding remained after the audit named it trivial without an answer from the owner,
- an answer that person had already given was set aside because the audit later named the finding trivial.

## Revisit When

- Findings escalated during runs are found to be ones the person directing the work would rather have seen only at the end.
- The audit's comparison is found naming findings the Orchestrator read as trivial, run after run.
- Findings the audit named trivial are found to be ones the person directing the work wanted to decide.
- Work continued outside a held part is found to have needed redoing once the decision came.
- A choice outside the delegation reaches the owner only at closeout, or a delegated decision takes the owner by surprise.

## More Information

Proposed replacement for ADR-D-0053 in full, alongside ADR-D-0133, which states that a departure from a means is a finding. ADR-D-0053's line that the audit sends nothing about findings to Counsel is held by ADR-D-0124 ("During a run Counsel hears from the value audit of one thing only"). The owner's direction of 2026-12-18 distinguishes express delegation from investigation. Source of intent: `docs/coding-agent/briefs/completed/design-led-long-runs-brief.md`, "A better design noticed mid-flight" and "What a design is". Of what this record decides, that brief states one thing as a means: that the part a finding concerns waits while the rest of the run continues. Related: ADR-D-0128 (what is shown of a run's extensions and judgement calls), ADR-D-0129 and ADR-D-0130 (the value audit and the comparison of the Orchestrator's reading), ADR-D-0144 (discoveries within authorized work), ADR-D-0082 (what a held item does to a goal loop).
