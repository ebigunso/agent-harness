---
status: proposed
adr_type: design
date: 2026-11-24
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Fable 5.2", "Claude Opus 5.5"]
informed: []
supersedes: ["ADR-D-0045-during-a-run-counsel-hears-from-the-audit-only-of-an-item-let-through-on-a-provisional-statement.md"]
superseded_by: null
---

# ADR-D-0124: During a run, and before its first read of the result, Counsel hears from the value audit only of an item let through on a provisional statement

## Context and Problem Statement

Terms used here: the person directing the work is the one who says what the work should do and how the project should look, and judges what is built from its behaviour. Counsel is the session role that person talks with about what the product does or should do. The Orchestrator session is a session that holds the Orchestrator role and plans, dispatches and reports the work. A run is the work done under one ratified brief, and a result is what a run built. The value audit is the independent grading of a run's plan and result against the value documents, which are the brief and the philosophies, and a verdict is what it states of them. Counsel's read of a result is Counsel's own account of the result, given to that person. A statement marked provisional is one those documents mark as not yet settled.

Counsel may pause part of a run where continuing without that person's decision would be severe (ADR-D-0123), and it can pause in time only what it sees. It is also kept from following the run: it reads no plan and no diff (ADR-D-0099), so that the session that person talks with is not drawn into the work and its read of the result is its own. Left at that, between the hand-over of a brief and the closeout it would see only the questions the Orchestrator session escalates, and what the value audit marks of what the run decided reaches that person only when the work is reported as ready (ADR-D-0128). Work that rests on a statement not yet settled can then be built on, unseen by Counsel, until it is done; and reporting everything to Counsel as the run goes would have Counsel monitoring the run and forming its read of the result with the audit's in hand. The fork is what reaches Counsel from the audit during a run and before its first read of the result, and who chooses it.

## Decision

- During a run, and before its first read of the result, Counsel hears from the value audit of one thing only: an item the audit lets through, graded as covered or as a cheap-to-undo extension, that rests on a statement marked provisional. Nothing else of a verdict reaches Counsel before that read.
- In a run under a brief each such item reaches Counsel at once, as the audit stated it and with nothing of the Orchestrator's added, and once for as long as it is unchanged. The Orchestrator session neither selects among such items nor judges one too small to send: the finding is the audit's.
- A report is neither a stop nor a grade. It adds no gate and removes none: the work proceeds as the audit's verdict leaves it, and an item free to go ahead stops only where Counsel pauses it (ADR-D-0123).
- A report goes to Counsel and not to the person directing the work. It reaches that person during the run only if Counsel raises it. What the audit marks for that person's eyes is shown when the work is reported as ready, as ADR-D-0128 states, and a report is a limited exception to that.
- Counsel's first read of a result is formed without what the value audit marks, apart from what reached Counsel during the run.

## Why

A statement marked provisional is the one mark already in the value documents that says a statement is not yet settled, so work resting on one is where the failure the product philosophy's "What goes wrong, in order" names "The wrong thing, built confidently" is likeliest to start, and Counsel can pause in time only what it sees. The audit is the one to find such items because it already reads every item and is the party the Orchestrator cannot frame (ADR-D-0129); the Orchestrator choosing what Counsel hears would be an account of its own work. A read Counsel formed with what the audit marks in hand would no longer be independent of the audit.

## Rejected Alternatives

- Counsel receives every verdict, or every item the audit marks, as the run goes: it lost because Counsel would be monitoring the run and its first read of the result would no longer be independent; reopen if matters Counsel would have paused are found to have passed without reaching it.
- Nothing reaches Counsel during a run beyond escalated questions: it lost because the pause then depends on chance; reopen if reports of items let through on a provisional statement are found never to have led Counsel to raise anything with that person.
- The Orchestrator session reports to Counsel what it judges Counsel would want to know: rejected outright; the party whose work may be paused would choose what the pausing party sees.

## Decision Boundary

Not covered: whether a brief carries a list of things to watch for (ADR-D-0125); the pause itself (ADR-D-0123); what Counsel may say to an Orchestrator session (ADR-D-0097, ADR-D-0100, ADR-D-0102); what the audit's grades hold (ADR-D-0129), and its dispatch (ADR-D-0050); what that person is shown of what a run decided (ADR-D-0128); the questions the Orchestrator session escalates, and a finding that bears on the design (ADR-D-0132); where Counsel's read of a result goes (ADR-D-0103); what Counsel reads of the work (ADR-D-0099); what Counsel's read holds, when it is given, and when what the audit marks reaches Counsel after that read; the audit's positions; how a statement is marked provisional, how a verdict shows the mark, how a report travels between sessions and where it is written down, all of which the plugin's text states.

## Validation

The decision is broken where:

- an item the audit let go ahead on a statement marked provisional did not reach Counsel during the run, reached it late, or reached it with an account of the Orchestrator's added;
- anything else of a verdict reached Counsel before its first read of the result;
- an Orchestrator session chose which such items to send;
- a report was treated as a stop or as a grade: work free to go ahead waited on a report that Counsel had not answered with a pause, or a held item went ahead because it had been reported;
- Counsel had anything of what the value audit marks, apart from what reached it during the run, before its first read of the result was formed.

## Revisit When

- A matter Counsel would have paused is found to have passed without reaching it.
- An item let through on a provisional statement is found not sent by the Orchestrator session, or sent with an account of its own added.
- Reports of items let through on a provisional statement are found never to have led Counsel to raise anything with the person directing the work.
- The premise that a read Counsel forms with what the audit marks in hand is no longer independent of the audit no longer holds.

## More Information

With ADR-D-0125, replaces ADR-D-0045 in full. Related: ADR-D-0123 (the pause this serves), ADR-D-0129 (the value audit), ADR-D-0128 (what that person is shown of what the audit marks), ADR-D-0099 (Counsel's reach), ADR-D-0103 (where Counsel's read of a result goes). Source of intent: `docs/coding-agent/briefs/completed/value-level-operation-brief.md`, "Roles and sessions".
