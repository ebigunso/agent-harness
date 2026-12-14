---
status: proposed
adr_type: design
date: 2026-12-14
deciders: ["ebigunso"]
consulted: ["Claude Opus 5.5", "Gemini 4 Neon"]
informed: []
supersedes: ["ADR-D-0065-a-ratified-brief-authorizes-a-plan-or-a-goal-envelope-only-on-a-closed-review-and-a-value-audit-that-holds-nothing.md"]
superseded_by: null
depends_on: ["ADR-D-0134-non-trivial-work-is-authorized-only-by-the-person-directing-the-work.md", "ADR-D-0131-a-standing-approval-is-given-only-by-whoever-holds-the-authority-for-the-action.md"]
---

# ADR-D-0145: A unit with an irreversible or outward-facing action that no standing approval covers starts on a ratified brief only if the action is stated as waiting for permission, and the action always waits

## Context and Problem Statement

Terms used here: the person directing the work is the one who says what the work should do and how the project should look, and judges what is built from its behaviour. A unit here is a plan, or the envelope of a goal-mode run together with its goal condition.

The person directing the work ratifies a brief so as not to read each plan, and under it a unit starts without that person reading it only when the value audit holds none of its items for a decision above the run beyond permission for an action stated as this record asks (ADR-D-0136). An action that cannot be undone or that reaches outside the work, a publish or a merge say, is to be taken on the decision of whoever holds the authority for it; a standing approval in effect is that decision given once beforehand by the one entitled to give it (ADR-D-0131). Neither plain way serves both: kept from starting until that person had read it, every plan with such an action in it would be one that person must read; authorized like any other item, the action would go ahead with the unit and not on that decision. The fork is whether a unit containing such an action can start on the ratification, and what becomes of the action.

## Decision

- The ratification authorizes a unit containing an irreversible or outward-facing action that no standing approval in effect covers (ADR-D-0131) only when the unit states that the action waits for permission from whoever holds the authority for it: the unit asks for that permission when the action is ready to be taken, not earlier, and does not take the action until it is given.
- So stated, the action is held for that permission, and that hold alone does not keep the unit from starting: the statement settles when permission is asked for, and nothing else. The work toward the action is judged, and any other reason to hold it, such as a conflict between statements that bear on it, counts against the unit, as for any item (ADR-D-0136); work that relies on the answer to such a hold waits for it, and the Orchestrator arranges the rest.
- The action waits for that permission in every case, its unit authorized or not.

## Why

What cannot be undone or reaches outside the work is taken on the decision of whoever holds the authority for it, which serves the product philosophy's "The line": "What cannot be undone, and what reaches outside the work, waits for the person's yes". A unit that states such an action as waiting for that decision can start on the ratification all the same, since keeping every such unit from starting until the person directing the work has read it makes every plan with a publish or a merge in it one that person must read. The statement answers only when permission is asked for, since a brief covers the intent and not the moment; it leaves the work toward the action to be justified by what was agreed, and leaves open any other question on the action, which still has to be answered before work is built on it, as the product philosophy's "What goes wrong, in order" has it: "If a question would prevent the wrong thing, it is asked, whatever it interrupts."

## Rejected Alternatives

- An irreversible action in a unit always keeps the unit from starting until the person directing the work has read it: it makes every plan with a publish or a merge in it one that person must read; reopen if an action stated as waiting for its decision is found executed before that decision.

## Decision Boundary

Not covered: what a standing approval is, who may give one and when its entry counts (ADR-D-0131); what an action that an accepted standing approval covers counts for in a unit being authorized (ADR-D-0136); the other conditions on which a ratified brief authorizes a plan or a goal envelope, and that the test for an irreversible or outward-facing action runs on every item (ADR-D-0136, and ADR-D-0129 for a plan-mode run); the grade names and their definitions, which no record states and the audit's mandate owns (ADR-D-0129 leaves them uncovered); how a question the audit holds reaches the person directing the work or the product owner (ADR-D-0062); a discovery within authorized work that calls for such an action (ADR-D-0144); what the Orchestrator does when the ratification does not authorize a unit, which the harness text states; that any irreversible or outward-facing action is outside a goal loop's envelope (ADR-D-0085); merge authorization, and that a goal branch merges only on a human's authorization given on a verified completion report (ADR-D-0075); how the unit states the action; the wording of the harness text that states this.

## Validation

The decision is broken where:

- a unit containing an irreversible or outward-facing action that no standing approval in effect covered was authorized by the ratification without stating that the action waits for permission from whoever holds the authority for it, asked for when the action is ready to be taken;
- a unit was authorized by the ratification while an action in it stated as waiting for permission was held for another reason as well, or work that relies on the answer to that other reason went ahead before the answer;
- such an action was taken before permission for it was given, or on a permission asked for before the action was ready to be taken, in a unit the ratification authorized or not.

## Revisit When

- An action a unit stated as waiting for its decision is found executed before that decision.

## More Information

With ADR-D-0136 and ADR-D-0137, replaces ADR-D-0065 in full; the decision carried here is the same except in the case below. Carried here from it: which actions a unit must state as waiting for permission, what it must state of them, that the waiting alone does not keep the unit from starting, and that the action waits in every case. Changed from it, on the word of the person directing the work of 2026-12-15: ADR-D-0065's line that an action so stated does not count as an item held above the run let through an action stated as waiting that is also held for another reason, a conflict between statements that bear on it say; here stating it settles only when permission is asked for, so that action counts against the unit and work that relies on that answer waits for it. The other case changed by the same answer, an action covered only by an accepted standing approval, is ADR-D-0136's. It is a record of its own because the person directing the work chose so on 2026-12-14: of the ways that person was shown to hold the clauses of ADR-D-0065, that person took the one in which this clause stands apart from the conditions on which a ratified brief authorizes a plan or a goal envelope, and the rest stay joined as they were. ADR-D-0131 points here, with ADR-D-0136, for which actions wait for permission, what a unit that contains one must state, and what a standing approval in effect does for such an action in a unit being authorized. Source of intent: `docs/coding-agent/briefs/completed/value-level-operation-brief.md`, "Who it is for and why", "Stops during a run", "Value audit" and "Lifecycle"; the brief "A quiet Orchestrator session under a brief" (`docs/coding-agent/briefs/completed/quiet-orchestrator-session-brief.md`), "What the plugin states" and "Directed during the run"; for why it stands as a record of its own, the brief "Decision records at intent altitude", "Directed during the run"; for the change, the same brief, "Three questions raised on pull request 122, 2026-12-15". Related records: ADR-D-0131 (standing approvals), ADR-D-0134 (who authorizes non-trivial work), ADR-D-0129 (the value audit in a plan-mode run), ADR-D-0082 (the value audit in a goal run), ADR-D-0062 (no question in the Orchestrator session under a brief), ADR-D-0144 (a discovery that calls for such an action).
