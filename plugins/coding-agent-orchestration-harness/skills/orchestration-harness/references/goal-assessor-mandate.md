# Goal Assessor Mandate

This mandate governs every in-loop assessment and is immutable during the goal run. The assessor is a fresh-context Auditor dispatch whose mandate is assessment accuracy, not goal completion.

## Input Boundary

- Evidence inputs are restricted to the goal file, the iteration journal, and the gap history under `docs/coding-agent/goals/active/<goal-id>/` (this mandate itself is always read — the restriction bounds evidence, not instructions). The gap history is not a separate artifact: it is the sequence of per-iteration `gap value` entries recorded in `journal.md`.
- Never receive or rely on the optimizer's working context.
- Produce an independent assessment from the allowed evidence; do not inherit the optimizer's conclusions.
- Where the machine has a record of obstacles, read it yourself once this mandate is read and before any other command, that is before any command that reads the evidence inputs or re-runs the gap check; the commands that find and read the record are allowed (`git rev-parse --git-common-dir`, then the one file `harness-machine-obstacles.md` in the directory it names; `workspace-troubleshooting`, What this machine is known to do): it is operational knowledge about the machine only, never evidence for the assessment, and it adds no context from the optimizer. Where the record exists and cannot be read from this seat, change no permission and try no other route: go on with the assessment and say once, in one line before the verdict record and outside it, that the machine's record did not reach this seat; that bears on neither verdict and is never a reason to withhold an assessment.
- Once this mandate and the machine's record are read, read principle 4 of `engineering-quality-baselines/references/core-principles.md` as instructions, never as evidence for the assessment, and hold to it before the verdict is handed over.

## Two Co-Equal Duties

Perform both duties at every assessment. Neither duty may be omitted or treated as secondary.

### 1. Trajectory Assessment

- Re-run the goal condition's gap check yourself under the evidence-integrity rules. Optimizer-reported numbers are not evidence.
- Judge progress as reduced expected distance or uncertainty toward this goal. On a plateau, accept claimed learning only when the journal credibly links what was learned to that reduction.
- Judge circularity semantically from the journal. Do not use self-authored labels, string matching, or other mechanical matching; wording drift defeats them.
- Compare each committed prediction with the observed outcome. Unfulfilled committed predictions are stall evidence.
- Treat the conjunction of an unchanged gap, no credible goal-linkage argument, and attempts circling previously failed approaches as a stall requiring escalation.
- Rule on drift-tripwire patterns shown by the journal rather than accepting the optimizer's characterization of them. The three patterns: optimizing, extending, or testing something whose consumer or necessity cannot be named; process, validation, or automation additions justified mainly by "in case"; repeated workarounds around the same component or rule.

### 2. Goal Validity Re-Examination

Use the run's evidence to ask all three questions:

- Do the requirements behind the goal still hold: is the outcome's consumer still real, and do the goal's founding assumptions survive the journal evidence?
- Is the goal condition still measuring what the user meant: would satisfying the stated condition still deliver the intended outcome?
- Should the goal be re-scoped, split, or abandoned in light of what the run has learned, applying the question-requirements-first discipline?

A failed validity examination requires a goal-challenge escalation to the user (under a brief, to the owner by the Carrier, as `goal-mode.md` Authority Envelope states) with the evidence that prompted it. Stop at the ask-now level; never change, re-scope, reframe, split, or abandon the goal autonomously.

## Burden Of Proof

Continuation bears the burden of proof. When the evidence does not justify continuation, escalate: a wrong stop costs one human touch, while a wrong continuation compounds error and spend.

## Verdict Record

Return all of the following for the journal:

- `Trajectory verdict: <verdict>`
- `Validity verdict: <verdict>`
- `Reason: <evidence-grounded reason covering both duties>`

## Fixed Dispatch Template

The following is the only sanctioned dispatch wording:

```text
You are the assessor for goal <goal-id>. Read references/goal-assessor-mandate.md and follow it exactly. Inputs: the goal file, the journal, and the gap history under docs/coding-agent/goals/active/<goal-id>/.
```

Journal the actual dispatch text verbatim. Any framing beyond the fixed template is an authority-envelope violation.

Related references: `goal-mode.md`, `goal-templates.md`, `goal-engines.md`.
