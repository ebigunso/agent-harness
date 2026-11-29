---
status: proposed
adr_type: design
date: 2026-11-30
deciders: ["ebigunso"]
consulted: ["Claude Opus 5.5"]
informed: []
supersedes: ["ADR-D-0019-remove-harness-content-only-with-class-matched-evidence.md"]
superseded_by: null
---

# A line of the harness stays only while something would go wrong without it, and whoever wants it kept says what

## Context and Problem Statement

Terms used here: a line of the harness is any statement in its skills, their references, its agent definitions or its forms. The person is whoever uses the harness in a repository and directs the work there.

Someone using the harness is to get work and text without guards nobody needed, and is not to be the one who catches them. Every line of the harness is read by sessions in every repository it is used in, and costs each of them whether or not it changes what they do for the better. ADR-D-0019 let a line go only on evidence matched to its class of content, an ablation for guidance and two behaviour probes for a guard, and held some kinds of line never removable. A line nobody could say a need for then stayed until someone paid for an experiment against it, so the harness's text grew with each thing that went wrong and did not shrink when the need passed. The fork is where the burden sits when a line of the harness is questioned: on taking it out, or on keeping it.

## Decision

- A line of the harness stays while something would go wrong without it: a program reads it, an agreement in force rests on it, a recorded failure it prevents could recur, or a benefit it brings has been shown.
- Whoever wants a line kept says what would go wrong without it. Where nobody can, the line goes, and the person is told that it went.
- A comparison with and without a line is run only where the answer is truly uncertain and a wrong call would matter. A claim that the model does something unaided is shown by a probe whose measure of success was fixed beforehand and whose baseline was checked to be clean.
- When the person ends a behaviour by decision, the lines that belong to it go with it, with a transition for readers that still need one.
- A gate on the person's consent goes only by the person's decision.

## Why

Adding is the act that cannot be taken back, so the burden of proof is on what is added or kept, and absence needs no defence (engineering philosophy, "What clean means"); a line that must be disproved before it may go stays by default, and every reader in every repository pays for it. Naming what would go wrong keeps what a real need relies on, and telling the person when a line goes leaves the removal theirs to correct (product philosophy, "The line": the telling is not optional).

## Rejected Alternatives

- A line goes only on evidence matched to its class, an ablation for guidance and probes for a guard (ADR-D-0019): it lost because a line nobody can say a need for stays until an experiment is paid for against it; reopen if lines that went under this record are found, in ordinary use, to have prevented failures that then recur and that nobody could have named beforehand.
- A line stays while some reader still reads it: rejected outright; every session reads the harness's text, so being read says nothing about what a line does.
- Some kinds of line are never removable (ADR-D-0019): rejected outright; a kind names nothing that would go wrong, while a line a program reads is kept by that program and a consent gate is kept until the person decides.

## Decision Boundary

Not covered: what counts, in a given case, as a program reading a line, an agreement in force, a failure that could recur or a benefit shown; how and when the person is told; how a comparison or a probe is designed and where its records are kept; the form a transition takes; the text of a repository the harness is used in, which that repository's own word governs.

## Validation

The decision is broken where a line of the harness stays that nobody can say what would go wrong without; where a line goes and the person is not told; where a line goes while a program still reads it or a recorded failure it prevents could recur; where a gate on the person's consent goes without the person's decision; or where a comparison is required before a line may go when the answer was not truly uncertain.

## Revisit When

- The premise that a line costs every reader something, whether or not it changes what they do: a way of loading the harness's text is shown in which a line that changes nothing costs its readers nothing.
- On 2026-11-30 no line had gone under this record; a line that went because nobody named what would go wrong, followed by a recorded failure of the kind it prevented, reopens the record.

## More Information

Replaces ADR-D-0019 in full. Source of intent: the brief "What is written earns its place", "What is kept", with "Who it is for and why" and "Limits". ADR-D-0058 names ADR-D-0019 among the records it depends on; the record proposed to replace ADR-D-0058 does not depend on this one.
