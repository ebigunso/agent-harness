# Plan: Decision records at intent altitude: the owner's three answers of 2026-12-15 written into the final set

- status: active
- generated: 2026-12-15
- last_updated: 2026-12-15
- work_type: docs

## Goal
- The proposed records ADR-D-0129, 0131, 0132, 0133, 0136 and 0145 of pull request 122 say what the owner ratified on 2026-12-15 (brief, "Three questions raised on pull request 122, 2026-12-15"), each change named in its record as changed from the old record on his word, and the set comes back to him for acceptance by name.

## Definition of Done
- Each of the three ratified answers is written into the records it names, and nothing beyond it changes any decision's outcome; a further difference of outcome found on the way is reported and not made.
- Each record whose outcome changes says so in More Information: changed from which old record, in which case, on the owner's word of 2026-12-15.
- A Gemini 4 Neon consultation on how the answers are represented is held and recorded: the initial drafts, what Neon proposed, and what was taken or kept and why.
- The package validator and the smoke tests pass; `git diff --check` is clean; every record name a changed line cites resolves.

## Planner-added requirements
- Each Worker report gives each line before and after, the case in which the outcome changes and the brief line that ratifies it, and any line of the plugin's text that now contradicts the record. Needed because: the brief allows only these three changes of outcome, and the plugin's text carries the same rules.
- A pointer to another record is checked against that record's Decision and Not covered. Needed because: reviews of this run found pointers to records that do not hold the clause.

## Scope / Non-goals
- Scope: ADR-D-0129, 0131, 0132, 0133, 0136, 0145; a plugin reference only where it contradicts the record as ratified, named in the Decision Log before it is changed.
- Non-goals:
  - The corrections plan's held Task_6, which this plan's Task_1 replaces.
  - Whether an unbriefed goal envelope starts on a waiver or a relay (ADR-D-0134, ADR-D-0137): raised, unchanged.
  - Acceptance, retirement of the old records, the plugin version, the merge: they follow his word.

## Design
- Chosen: three parallel writing tasks, one per answer; then one Neon session challenges the three drafts as a set for complexity and representation; the Orchestrator decides what is taken, and anything that would change an outcome beyond the answers goes to Counsel. No alternative required beyond that consultation, which is the owner's request.

## Context (workspace)
- Governing brief: `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md`, amended by Counsel with the owner's answers of 2026-12-15 (b7fd6de0): "Go ahead with those three, then bring me back the final set. Try out the Neon consultation idea in this work where applicable, so we can also test if that helps."
- Branch `feature/2026-12-08/decision-records-final-set` in `<working tree>`, after c30e5e40.
- Models, `docs/coding-agent/rules/common.md`: writing Workers on Claude Opus 5.5 at high reasoning effort; Gemini 4 Neon at high reasoning effort through Orca for the challenge; the rigorous review to GPT-6.3 Astra at high reasoning effort through Orca; the Auditor on Fable 5.2 at high reasoning effort.

## Open Questions (max 3)
- None.

## Assumptions
- The answers' examples (a report whose publication waits while the customer data it collects is in conflict; permission to publish reviewed work) illustrate the decisions and are not written into the records as their scope.

## Tasks

### Task_1: Planning for an action that needs permission later
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0136-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0145-*.md
- depends_on: []
- description: |
  The brief's first answer: a unit can plan for an action that will need permission later; the action waits for that permission; the work undertaken must still be justified by what was agreed; a plan to ask before the action settles when to ask, and leaves any other question on it, such as a conflict between statements, unanswered; work that relies on the answer waits for it; the Orchestrator decides how to arrange the rest. Write it into ADR-D-0145 (Decision, Why, Validation) and ADR-D-0136 (lines 26, 31, 35, 46, 53 as each needs), so that stating the action as waiting answers only its timing. More Information of each names the change from ADR-D-0065:32 and the case (an action stated as waiting that is also held for another reason), on the owner's word of 2026-12-15.
- acceptance:
  - The records say the answer and nothing beyond it; the change is named.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "From plugins/coding-agent-orchestration-harness: python scripts/validate_harness_package.py and python scripts/run_validation_smoke_tests.py; from the root: git diff --check"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each changed line against the brief's answer and the old record; no outcome changed beyond the answer"

### Task_2: Standing approvals
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0129-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0131-*.md
- depends_on: []
- description: |
  The brief's second answer: an accepted standing approval is evidence of what its giver has already decided; the general decision states whose authority it carries and what makes it trustworthy; what each approval settles depends on what it was given for, which the entry states; acceptance and merge that keep their own decision still wait. Write it into ADR-D-0131 (Decision, Why, Not covered, Validation) and ADR-D-0129's line on what a standing approval supports. More Information names any case decided differently from ADR-D-0052, on the owner's word of 2026-12-15.
- acceptance:
  - As Task_1.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_3: A better design
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0132-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0133-*.md
- depends_on: []
- description: |
  The brief's third answer: a departure from a means in the brief uses the same test as other design findings; a change to what people experience from the feature reaches the person directing the work, even if that person never uses it; the cost of the improvement has no bearing; the run settles changes to its own mechanics, such as how it counts progress. Write it into ADR-D-0133 (lines 27, 55-56 and whatever else says "that person would experience") and check ADR-D-0132 says the same. More Information names the change from ADR-D-0054:28 and the case (a change only a customer experiences, in a part the person directing the work never uses), on the owner's word of 2026-12-15.
- acceptance:
  - As Task_1.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_4: Neon consultation and integration
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0129-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0131-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0132-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0133-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0136-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0145-*.md
- depends_on: [Task_1, Task_2, Task_3]
- description: |
  A Gemini 4 Neon session at high reasoning effort, started through Orca, reads the three answers in the brief and the drafts, and challenges how they are represented: accumulated complexity, constraints taken as given, what can be removed, bolder alternatives. The Orchestrator records the drafts' approach, each proposal, and what is taken or kept and why, and has what is taken written by the Worker that drafted the record. A proposal that would change an outcome beyond the answers goes to Counsel and is not made.
- acceptance:
  - The consultation and its dispositions are in the Decision Log.
- validation:
  - kind: command
    required: true
    owner: orchestrator
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

## Task Waves (explicit parallel dispatch sets)

- Wave 1 (parallel): [Task_1, Task_2, Task_3]
- Wave 2: [Task_4]

## Rollback / Safety
- Edits to six proposed records on an unmerged branch; reverting the commits undoes them. Nothing is accepted, retired or merged. The push goes under the standing approval for a reviewed change whose closing audit holds nothing.

## Progress Log (append-only)
- 2026-12-15: Plan drafted after the brief's amendment (b7fd6de0).

## Decision Log (append-only; re-plans and major discoveries)
- 2026-12-15: The corrections plan's Task_6 is replaced by Task_1 here, on the owner's answer.

## Notes
- None.
