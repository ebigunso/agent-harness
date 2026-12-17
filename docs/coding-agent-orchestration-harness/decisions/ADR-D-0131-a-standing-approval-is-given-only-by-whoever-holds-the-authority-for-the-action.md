---
status: proposed
adr_type: design
date: 2026-11-24
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.1", "Claude Fable 5.2", "Claude Opus 5.5", "Gemini 4 Neon"]
informed: []
supersedes: ["ADR-D-0052-the-orchestrator-never-grades-its-own-run-and-its-reading-is-compared-only-after-the-grades-are-fixed.md"]
superseded_by: null
---

# ADR-D-0131: A standing approval is the accepted word of whoever holds the authority for an action, and settles only what it was given for, never an act that keeps its own acceptance

## Context and Problem Statement

Terms used here: the person directing the work is the one who says what the work should do and how the project should look, and judges what is built from its behaviour. The product owner is whoever is entitled to state the product's values and to answer product-level questions for that work; when the person directing the work owns the product, both are that person. The Orchestrator session is a session that holds the Orchestrator role and plans, dispatches and reports the work. A repository's rule files are the files that hold the rules its runs work under, which the Orchestrator writes.

An action of a run can wait for the decision of whoever holds the authority for it; one that cannot be undone or that reaches outside the work waits for that decision at its moment (ADR-D-0145). What the holder of the authority for an action has approved for all future runs is to hold, so that a run does not stop on something already answered. Such an approval is kept in the repository's rule files, and two things fail to serve it: the Orchestrator writes those files, so an entry there is by itself no more than the Orchestrator's word, and the person directing the work does not hold the authority for every action in every repository. The fork is who can give an approval for all future runs, when an entry that states one counts, what one settles, and which acts one can stand in for.

## Decision

- A standing approval is an approval for all future runs given by whoever holds the authority for that action in that repository, recorded in that repository's rule files.
- The entry records who gave it.
- The person directing the work may grant one only within that person's own authority.
- The Orchestrator writes the entry, and the entry counts only once the giver has accepted it and it records that acceptance, so a file the Orchestrator can write never becomes a source the Orchestrator decides.
- An accepted standing approval is evidence of what its giver has already decided: it settles what it was given for, as its entry states it, and no other question, even one the action it covers raises.
- A standing approval never discharges acceptance of a decision record, a change to a philosophy, plan approval, or acceptance of another standing approval.
- A standing approval may cover a merge only where that repository's rule files allow it and only when given by the product owner of that repository.

## Why

An approval reaches no further than the authority of the one who gives it, and an entry the Orchestrator wrote is that person's approval only when that person has accepted the entry itself. A standing approval given within its giver's authority and accepted as written is a yes given once beforehand by the one entitled to give it, and it answers beforehand only the question its giver decided: read as answering more, it would settle questions its giver was never asked. One thing such a yes answers beforehand is what the product philosophy's "The line" has wait: "What cannot be undone, and what reaches outside the work, waits for the person's yes".

## Rejected Alternatives

- A standing approval given by the person directing the work for any action, authority or not: rejected outright; an approval reaches no further than the authority of the one who gives it.
- Taking scope or product intent from an accepted standing approval, so that a permission to act also says the work around the act is wanted: rejected outright; its giver decided only what it was given for, and for that the approval alone establishes the authority.

## Decision Boundary

Not covered: how a standing approval is recorded and brought to its giver, and the words in which its entry states what it was given for; under which heading and in which rule file an entry is kept, and when an accepted entry takes effect; who holds the authority for each action in a repository, which that repository's rules state; whether a repository's rules allow a merge to be covered; that a goal branch merges only on a human's authorization given on a verified completion report (ADR-D-0075); that any irreversible or outward-facing action is outside a goal loop's envelope (ADR-D-0085); which actions wait for a decision at their moment, what a plan that contains one must state, and what a standing approval in effect does for an irreversible or outward-facing action in a unit being authorized (ADR-D-0136, ADR-D-0145); that a grade of the value audit may be supported by an accepted standing approval (ADR-D-0129); what else the value audit does with an action a standing approval covers, which the audit's own text states; the rules that acceptance of a decision record, a change to a philosophy and plan approval each keep, which their own records and texts state; the entry that admits Counsel's relays and how the answer to it travels (ADR-D-0111, ADR-D-0112).

## Validation

The decision is broken where:

- an action went ahead on a standing approval given by someone who does not hold the authority for that action in that repository;
- an entry counted that does not record who gave it and that person's acceptance of it, or counted before that acceptance;
- a standing approval was taken to settle a question it was not given for, as its entry states it;
- acceptance of a decision record, a change to a philosophy, plan approval or acceptance of another standing approval was taken as given by a standing approval;
- a merge went ahead on a standing approval in a repository whose rule files do not allow it, or on one the product owner of that repository did not give.

## Revisit When

- The premise that an approval reaches no further than the authority of the one who gives it no longer holds.
- The premise that the Orchestrator can write the file in which an entry is kept, so that an entry without its giver's recorded acceptance is the Orchestrator's word alone, no longer holds.

## More Information

With ADR-D-0129 and ADR-D-0130, replaces ADR-D-0052 in full; the decision carried here is the same, except in one case. Carried here from it: every clause on standing approvals. Changed from it, on the word of the person directing the work of 2026-12-15 (the brief "Decision records at intent altitude", "Three questions raised on pull request 122, 2026-12-15", "Standing approvals": "What each approval settles depends on what that particular approval was given for."): ADR-D-0052 bound who may give a standing approval, kept four acts from it and set the terms for a merge, but when an approval supported a grade (its Validation: "A verdict supports each grade by quoting a value document or an accepted standing approval") it did not restrict that support to what the approval was given for; here an approval settles only what it was given for, so an approval cited for a question it was not given for, such as whether the work around a covered publish is in scope or a conflict between statements bearing on it, settles nothing of that question, which stays open. ADR-D-0052 excluded goal mode as a whole and stated no mode for standing approvals; this record states none. Source of intent: `docs/coding-agent/briefs/completed/value-level-operation-brief.md`, "Stops during a run" (who gives a standing approval; a merge approval in a repository the person directing the work does not own is the product owner's to give; merge looseness is a per-repository matter for that repository's rule files). Related: ADR-D-0145 (an action no standing approval covers, in a unit authorized by a ratified brief), ADR-D-0112 and ADR-D-0111 (the standing approval that admits Counsel's relays), ADR-D-0138 (publication where a standing approval covers it).
