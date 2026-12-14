# Plan: Decision records at intent altitude: corrections to the final set before acceptance

- status: active
- generated: 2026-12-15
- last_updated: 2026-12-15
- work_type: docs

## Goal
- The 30 proposed records of pull request 122 (ADR-D-0119 to ADR-D-0145, ADR-I-0008 to ADR-I-0010) carry no discrepancy that the owner's direction of 2026-12-15 sends for correction: the findings on proposed records in Counsel's research note `docs/coding-agent/briefs/active/adr-intent-coverage-astra.md` (main checkout, untracked, Counsel's), the open review threads of pull request 122, and the plugin text those threads show at odds with a proposed record. Each correction keeps the ratified intent; one that would change what a decision decides is made only where Counsel directed it and is named to Counsel for the owner, otherwise raised and not made.

## Definition of Done
- Every finding the note makes on a proposed record (the P rows) has one disposition in the Decision Log: corrected (record and line), kept with the reason, or raised to Counsel as a possible change of decision.
- Every open review thread on pull request 122 is answered on its merits, fixed or with the reason it stands.
- No proposed record's decision changes except as Counsel's message of 2026-12-15 directs (a deferred outward act is discounted for starting a unit only when the timing of its permission is the sole reason to hold it; an accepted standing approval counts where it applies without overruling a separate condition, merge authorization included); each such change is stated in the record's More Information as changed from the old record and named in the report to Counsel.
- The package validator and the smoke tests pass; `git diff --check` is clean; every record filename a changed line cites resolves.

## Planner-added requirements
- Each Worker report lists, per finding it was given, the line before and after, and says whether the change alters what the decision decides in any case, with the case. Needed because: the brief's rule that no decision's outcome changes unless the owner says so cannot be checked without it.
- An act stays an act, a limit stays a limit, a conditional keeps its condition; no qualifier is added beyond the finding's correction. Needed because: earlier units of this run found conditions inverted and qualifiers imported from the plugin's text (`docs/coding-agent/plans/completed/decision-records-at-intent-altitude-authorization-area-plan.md`, Progress Log).
- A pointer to another record is checked against that record's Decision and Not covered. Needed because: reviews of this run found pointers to records that do not hold the clause (pull request 122, review threads of 2026-12-08).

## Scope / Non-goals
- Scope: the 30 proposed records; `plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/lifecycle-gates.md`; `plugins/coding-agent-orchestration-harness/skills/rulebook/references/bootstrap-lifecycle.md`, `plugins/coding-agent-orchestration-harness/skills/rulebook/references/rule-suite-templates.md`, `plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/rule-suite-fast-path.md` and `docs/coding-agent/rules/index.md` for ADR-D-0143; the `last_updated` of `docs/coding-agent/rules/orchestrator.md` and `docs/coding-agent/rules/worker.md`; this run's records.
- Non-goals:
  - The note's findings on accepted records outside the set (the M rows with no P successor, the L and S rows): unrelated records are left out.
  - Marking records accepted, retiring the 18 old records, the plugin version: the change that follows acceptance.
  - The seven unchecked records of the last area.
  - Any answer the owner has not given: whether an unbriefed goal envelope can start on a waiver or a relay (ADR-D-0134, ADR-D-0137, carried unchanged from ADR-D-0064 and ADR-D-0065) is raised to Counsel and not changed.

## Design
- Chosen: four parallel writing tasks by record cluster, no file owned by two, plus the Orchestrator's own edit of the two rule dates. No alternative required: the change touches no responsibility, contract, persisted state, new component, trust boundary or hot path beyond aligning the plugin's refresh trigger with ADR-D-0143.

## Context (workspace)
- Governing brief: `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md`, ratified 2026-11-02. The owner's direction, relayed by Counsel over Orca on 2026-12-15 (message "PR 122 corrections before owner acceptance"): "Send the discrepancies for correction, then bring back the final set". Acceptance and merge stay his.
- Branch `feature/2026-12-08/decision-records-final-set` in `<working tree>`, main 32dad2f8 merged in (3336341e).
- Models, `docs/coding-agent/rules/common.md` as of 32dad2f8: writing Workers on Claude Opus 5.5 at high reasoning effort; the rigorous review to a Codex session on GPT-6.3 Astra at high reasoning effort, standard speed, started through Orca; the Auditor on Fable 5.2 at high reasoning effort.

## Open Questions (max 3)
- None blocking. Raised to Counsel, not blocking: the unbriefed goal envelope on a waiver or relay (Non-goals).

## Assumptions
- The note's line references count from the first front-matter delimiter at e33d5c0f; the records are unchanged since, so they hold.

## Tasks

### Task_1: The authority records
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0129-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0131-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0134-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0136-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0145-*.md
- depends_on: []
- description: |
  The note's section "Audit, permission and scope of a grant", rows naming P129, P131, P134, P136 and P145. (1) ADR-D-0145:23-24 and ADR-D-0136:26, 31, 35, 46 and 53: an action stated as waiting for its moment is discounted for starting the unit only where the decision at its moment is the sole reason it would be held (`value-audit-mandate.md`:57-62, "when that test is the only reason for the grade"); the discount reaches the coverage and no-hold conditions alike, any other reason holds it as any item, and the act itself still waits. (2) ADR-D-0136:26, ADR-D-0129:22-26 and ADR-D-0131: an accepted standing approval in effect is evidence of the authority for the act it covers, within its grant, given by its giver and not the Orchestrator's word; it settles no separate question of scope or value and overrules no separate condition, merge authorization included; where another record keeps a person's judgement on a result (ADR-D-0075:22-24), a standing approval for the merge does not stand in for it; and naming or approving an outward act in advance, in a unit or an envelope (ADR-D-0145:17,23, ADR-D-0131:22,27), never admits it to autonomous execution in a goal run (ADR-D-0085:23,42). (3) ADR-D-0136:35 (the shortcuts "only a verdict that grades every item" and "An item stated in no document but cheaply undone is let through"), with line 28 that refers to such extensions: limited to auditable items and extensions of statements the verdict names. (4) ADR-D-0129:52: the Validation line tests who set or could change the binding grade, not that the Orchestrator formed its own reading (ADR-D-0130). (5) ADR-D-0134:31 ("once a judge has checked the unit" made timing-neutral) and 0134:53 (non-trivial work).
- acceptance:
  - Each line the description names is corrected or reported kept with the reason; (1) and (2) are written into More Information as changed from ADR-D-0065 or ADR-D-0052 wherever they decide a case differently from it.
  - The records stay separate as the owner directed on 2026-12-14; no new split or join.
  - Planner-added requirements met.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "From plugins/coding-agent-orchestration-harness: python scripts/validate_harness_package.py and python scripts/run_validation_smoke_tests.py; from the root: git diff --check"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each changed line against the note's finding, the old record and the brief; no decision changed beyond the two directed corrections"

### Task_2: Discoveries, overlap and the replan text
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0123-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0140-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0144-*.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/lifecycle-gates.md
- depends_on: []
- description: |
  ADR-D-0144 (note, "Mid-run change, units and completion", rows M57 → P144 and M71/72 and P144): the before-action reading of a discovery scoped so that a reversible in-task repair a Worker may do and report under ADR-D-0118 is not failed by line 56; recognizing work already assigned kept distinct from absorbing new scope; the existence of a consumer asked only where uncertain, apart from consent to change a known dependency. `lifecycle-gates.md`:75 (review thread on line 64): the special case asks the person only where step 3 pauses, and then what depends on it waits and only independent work goes on, as step 3 states; where step 3 does not pause, the one-line notice of step 3; either way a change to the design goes through step 4. ADR-D-0123 (row M44 → P123): cheap undo distinguished from consequential rework, severity prevailing, in Decision and Validation, with no new rework threshold beyond what ADR-D-0044:24-26 has. ADR-D-0140:19 (row M55 → P140): the premise limited to the class at issue.
- acceptance:
  - As Task_1's first and third bullets.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_3: Notice and experience
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0124-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0127-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0128-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0132-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0133-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0146-*.md
- depends_on: []
- description: |
  The note's section "Discussion, visibility and timing" and the P132 row of the last section. ADR-D-0124: withholding tied to the first read, distinct from closing the run. ADR-D-0127: the priority of required consent and acceptance (irreversible or outward-facing acts, acceptances) over option comparison at both handoffs, as ADR-D-0059 had it. ADR-D-0128: a notice required by another record stays outside the selection test ("and no others"). ADR-D-0132: the title promises what the body says (escalated at once), the file name kept so that pointers (ADR-D-0144:10 and others) stay valid; and at lines 28-30, 46 and 57, where the protections apply in a goal run, audited or not: the reading sealed until grades are fixed and the comparison both ways only where an audit runs (ADR-D-0082:23,38; ADR-D-0129:46 and ADR-D-0130:41 leave goal mode out), with no new audit implied for a run that has none; anything broader is reported as a possible change and not made. ADR-D-0133: whose experience counts, read as ADR-D-0132 reads it; if the record then decides a case differently from ADR-D-0054, report it as a possible change and do not make it. ADR-D-0128 (note row M42 → P128): apply the one-decision test as the brief reads it plainly (brief, answer of 2026-11-25) to keeping complete, readable records of every judgement call and every extension with the statements supporting it (lines 23-25, 52-55) against the selection of what is shown, under each alternative the record weighs (lines 38-42); report the result. Where the clause binds under every weighed alternative, draft it as a record of its own under the provisional name ADR-D-0146 and report it as a new split; where it turns on one weighed way against every one, which the owner left open (brief, answer of 2026-12-14), make no split and report it as raised.
- acceptance:
  - As Task_1's first and third bullets.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_4: Remaining records and the sidecar's trigger
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0119-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0120-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0138-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-I-0008-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0147-*.md
  - plugins/coding-agent-orchestration-harness/skills/rulebook/references/bootstrap-lifecycle.md
  - plugins/coding-agent-orchestration-harness/skills/rulebook/references/rule-suite-templates.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/rule-suite-fast-path.md
- depends_on: []
- description: |
  ADR-D-0119:38 (row M34 → P119/120): the rejected alternative's reason states the risk without the reversed nesting. ADR-D-0120: "only that person's own act ratifies anything" read within that person's remit, if the text leaves it open. ADR-D-0138:31,57: "reached between units" does not suppress a stop report or a required notice. ADR-D-0138 (note row M51 → P138): the one-decision test for the human-only scenario limit, reporting by scenario kept with it (lines 28, 54, 68), against the run's decision and each alternative the record weighs (lines 39-42), as Task_3 states for ADR-D-0128; a split, if made, is drafted under the provisional name ADR-D-0147. ADR-I-0008:28: the compatibility condition stated for the runtimes sharing discovery. ADR-D-0143 (review thread on line 21): the plugin text opens the sidecar only for lifecycle work on the rules: a task not about the rules that edits a refresh-source path, CI, validation, build or agent-instruction files does not open it as a step of that task, and the refresh it calls for is lifecycle work of its own, kept as a trigger; in `bootstrap-lifecycle.md`:153-157, `rule-suite-fast-path.md` and `rule-suite-templates.md`:48-53. The ADR-D-0143 record itself is unchanged; the Orchestrator mirrors the template's wording into `docs/coding-agent/rules/index.md`:26-31.
- acceptance:
  - As Task_1's first and third bullets; the plugin text change states only what ADR-D-0143 and ADR-D-0142 already decide.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_5: Integration of any split
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0128-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0136-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0138-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0139-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0146-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0147-*.md
  - docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md
- depends_on: [Task_1, Task_3, Task_4]
- description: |
  The Orchestrator's, after Wave 1, only if a split was made. Number the actual splits consecutively from ADR-D-0146; repair pointers and replacement claims to the split clause (ADR-D-0136:46,64 and ADR-D-0138:68 for retention; ADR-D-0139:38,55 for scenario reporting and the joint replacement of ADR-D-0051); update the set to be accepted by name in the run record and the pull request description. No split: nothing to do.
- acceptance:
  - Every pointer to a split clause resolves to its new record; the set named for acceptance matches the files.
- validation:
  - kind: command
    required: true
    owner: orchestrator
    detail: "As Task_1, and every ADR filename a changed line cites resolves"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

## Task Waves (explicit parallel dispatch sets)

- Wave 1 (parallel): [Task_1, Task_2, Task_3, Task_4]
- Wave 2: [Task_5]

## Rollback / Safety
- Edits to proposed records and three plugin references on an unmerged branch; reverting the commits undoes them. Nothing is accepted, retired or merged by this plan. The push goes under the standing approval for a reviewed change whose closing audit holds nothing; acceptance and merge wait for the owner.

## Progress Log (append-only)
- 2026-12-15: Plan drafted; main 32dad2f8 merged in.
- 2026-12-15: Plan review by a Codex session on GPT-6.3 Astra (high, standard speed) started through Orca: six open, then two, then one, each taken in; closed with nothing open at 66ddd505. The Orchestrator's reading written to the readings file before the plan-draft audit.
- 2026-12-15: Plan-draft audit dispatched to `coding-agent-orchestration-harness:harness-auditor`, Fable 5.2 at high reasoning effort, verbatim: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-corrections-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: none.`

## Decision Log (append-only; re-plans and major discoveries)
- 2026-12-15: Plan review (GPT-6.3 Astra through Orca) found six open; all taken into the tasks: the sole-reason discount reaches ADR-D-0136's coverage and no-hold lines too; ADR-D-0085 kept for outward acts in a goal run; ADR-D-0132 for audited and unaudited goal runs; the ADR-D-0128 and ADR-D-0138 split candidates tested; `rule-suite-templates.md` and `index.md` added for ADR-D-0143; independent work only in `lifecycle-gates.md`.
- 2026-12-15: Kept by the Orchestrator, with the note's own verdict: the rows the note marks "covered" or "keep" on proposed records (M24 → P143, M25 → P141/142, M I6 → P I8/9/10 beyond line 28, M46 → P126, M45 → P124/125's directed join, M52 → P129/130/131's structure, M54 → P133's kind, M55 → P140 beyond line 19), and in mixed rows every part the tasks above do not name. Raised to Counsel and not changed: whether an unbriefed goal envelope starts on a waiver or a relay (ADR-D-0134:23-25, ADR-D-0137:24,44). The remaining dispositions are filled in from the Worker reports and the review.

## Notes
- The rule dates of `orchestrator.md` and `worker.md` (review threads of 2026-12-14) are set by the Orchestrator to the date of their edit, 2026-12-08; `common.md` carries main's 2026-12-15, later than its edit here.
