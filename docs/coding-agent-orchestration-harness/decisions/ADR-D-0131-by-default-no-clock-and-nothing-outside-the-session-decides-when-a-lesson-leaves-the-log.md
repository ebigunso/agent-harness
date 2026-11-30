---
status: proposed
adr_type: design
date: 2026-11-24
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.2"]
informed: []
supersedes: []
superseded_by: null
---

# ADR-D-0131: By default, no clock and nothing outside the session decides when a lesson leaves the log

## Context and Problem Statement

Terms used here: a lesson is what a session records of a mistake so that the same mistake is not made twice. The log is where a repository's lessons are kept while they wait. A lesson leaves the log when it is deleted, moves into the repository's rules, or moves somewhere in the person's own scope. The person is whoever uses the harness in a repository and directs the session's work.

The log is to keep its purpose in every repository the harness is used in, whatever kind of work is done there, and a log whose entries leave only in occasional clean-ups on no trigger loses that purpose without anyone noticing. Something has to decide when a lesson leaves. The harness's default has to work where no automation is available to the person, while a person who controls their repository's automation may want to use it. The fork is whether the harness's default rests on a pace or a mechanism outside the session, or on moments in the session's own work.

## Decision

- By default, a lesson's leaving is decided at moments that occur in the work of any repository.
- The default assumes that nothing outside the session is available: no clock decides it, and nothing else outside the session does, whether a fixed pace, a schedule of runs or a job in a repository's automation.
- A person who controls their repository's automation and wants a lesson's leaving automated may have it.

## Why

A fixed pace does not give a good experience and runs do not occur at a fixed cadence, and a job in a repository's automation depends on the repository and can be out of reach where the repository is not wholly the person's; the default is for every repository the harness is used in, and not for one kind, so it cannot rest on any of these. Where the person does control the automation and chooses to use it, that reason does not hold for them, and holding them to the default would take a decision that is theirs, the failure the product philosophy's "What goes wrong, in order" names as "A decision taken that was the person's".

## Rejected Alternatives

- A clock, a count of runs, or a job in the repository's automation clears the log as the harness's default: it lost on what a default may assume, because runs occur at no fixed cadence and the automation depends on the repository and may be out of the person's reach; reopen if something outside the session is shown to be there, and the person's to change, in every repository the harness is used in.

## Decision Boundary

Not covered: which moments decide a lesson's leaving; which of the ways of leaving a lesson takes; what is asked of the person and what is done unasked, of which the part on new obligations has its own record (ADR-D-0129); what happens when a log has grown too large; where what leaves the log is kept; a log several people share; how a person's own automation of a lesson's leaving is set up, or what it does.

## Validation

The decision is broken where, by the harness's default, a lesson's leaving is done by, or waits on, a fixed pace, a run's schedule, a job in the repository's automation, or anything else outside the session that is not the person; where the harness's handling of lessons works only in repositories of one kind of work or with automation the person controls; or where the harness's text stops a person who controls their repository's automation from automating a lesson's leaving.

## Revisit When

- The premise that runs occur at no fixed cadence and that a repository's automation may be out of the person's reach fails for the repositories the harness is used in: something outside the session is shown to be there, and the person's to change, in every one of them.

## More Information

Source of intent: the brief "Lessons keep their purpose", "Who it is for and why", "A lesson waits, and then leaves", "When it is decided", "Directed during the run" and "Left out on purpose".
