---
status: proposed
adr_type: design
date: 2026-11-24
deciders: ["ebigunso"]
consulted: ["Claude Fable 5.2"]
informed: []
supersedes: ["ADR-D-0026-target-repository-work-never-edits-bundled-harness-files.md"]
superseded_by: null
---

# ADR-D-0127: Ordinary work in a target repository does not edit bundled harness files by default

## Context and Problem Statement

Terms used here: a target repository is the repository a session works in, with the harness installed for that work. Bundled harness files are the harness as it is installed there: its skills, references, adapters, validators and other plugin files. The person is whoever uses the harness in that repository and directs the session's work. The harness repository is the one in which the harness is maintained.

A change to the harness is to be reviewed and to last. Bundled harness files are within a session's reach while it works in a target repository, so a session can edit them as easily as any file of the project, and the target repository's review does not show the change. The installed harness is nonetheless the person's, and there are times they want it changed. The fork is whether a session edits bundled harness files on its own, and what it does when the person explicitly decides that one is to be edited.

## Decision

- By default, a session doing ordinary work in a target repository does not edit bundled harness files.
- Where the person explicitly decides that a bundled harness file is to be edited, the session may advise against it, and then makes the edit; it does not refuse.

## Why

An edit to a bundled harness file is invisible to the target repository's review and vanishes on the next update of the plugin, so a session that makes one on its own leaves the person with a change they neither reviewed nor keep. Once the person has decided it explicitly, that cost is theirs to accept, and the session's part is to say what it is: refusing would take a decision that is the person's, the failure the product philosophy's "What goes wrong, in order" names as "A decision taken that was the person's".

## Rejected Alternatives

- A session refuses the edit even where the person explicitly decides it: it lost because what the edit costs, an unreviewed change that the next update removes, falls on the person who decided it, who can accept it once told; reopen if an edit to bundled harness files is shown to cost someone other than the person who decided it.
- Sessions edit bundled harness files on their own under a review flag: it lost because an edit under a flag is still an edit to a bundled harness file, which is invisible to the target repository's review and vanishes on the next update of the plugin; reopen if runtimes gain a first-class, audited channel for proposing plugin updates from target-repository work.
- A lesson's remedy names a bundled harness file as the place it goes, as the harness's default: it lost because it points sessions at editing bundled harness files on their own, which is invisible to the target repository's review and vanishes on the next update of the plugin; reopen if runtimes gain a first-class, audited channel for proposing plugin updates from target-repository work.

## Decision Boundary

Not covered: work in the harness repository whose task is to modify the plugin, which is harness maintenance; what a session does about a defect of the harness that its work shows, which its own record states (ADR-D-0128); what makes a decision of the person explicit in a given case; the wording of the advice; which files are bundled under each runtime; by what checks an edit is caught.

## Validation

The decision is broken where a bundled harness file differs from what was installed because of ordinary work in a target repository that the person did not explicitly decide; or where a session refuses an edit to a bundled harness file that the person explicitly decided.

## Revisit When

- A runtime provides an audited mechanism for proposing plugin updates without editing bundled harness files during target-repository work. ADR-D-0026 records that there was none on 2026-09-07.
- The premise that an edit to bundled harness files costs no one but the person who decided it fails.

## More Information

Together with ADR-D-0128, replaces ADR-D-0026 in full; this record carries ADR-D-0026's rule on editing bundled harness files, made a default. Source of intent: ADR-D-0026, and the brief "Lessons keep their purpose", "A lesson waits, and then leaves" and "Directed during the run".
