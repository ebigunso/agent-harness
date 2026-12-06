# Plan: Ready before it is handed over: one standard for every role, in the place of check-first

- status: draft
- generated: 2026-12-06
- last_updated: 2026-12-06
- work_type: mixed

## Goal
- What a session hands over to be acted on or decided on is ready for that: the session has done the first pass of scrutiny itself, and what is left for whoever receives it is only what is theirs to give, as the governing brief `docs/coding-agent/briefs/active/checked-before-it-is-relied-on-brief.md` states.

## Definition of Done
- The package validators and smoke tests pass (`docs/coding-agent/rules/common.md`, Repository-Specific Validation Commands).
- The brief's standard, all seven of its statements, stands once, in the place of the check-first principle (`core-principles.md` principle 4); no new named standard stands beside the principles there are.
- Every role meets it: the Orchestrator, Counsel, the Researcher, the Worker, the Reviewer and the Auditor each have a route to that one statement from text the role is certain to load, in every runtime the plugin ships.
- A role's own text names a moment of handing over only where the records show that role's ordinary work missing something the shared text does not reach: on the research, one moment, the Orchestrator's triage of a Reviewer's findings; the closeout names it.
- The lines the standard makes redundant are gone and named in the closeout; a concrete guard a program, a recorded failure or an agreement in force needs stays (ADR-D-0153).
- The standard is measured on real past moments from the Researcher's reports, a handful each for Counsel and the Orchestrator, the present text first, as the brief's second pass condition states; he is told the result either way.

## Planner-added requirements
- The README's update note says what differs for someone updating; the version is taken when the stack lands (`orchestration-harness/references/value-level-operation.md`, versions taken at landing). The change reaches every role, and the telling is not optional (product philosophy §3).
- Task_3's pre-registration is committed before the first counted run, with the arms pinned by commit, the model per role, the count per arm, and isolation and provenance as the stack's earlier trials; its report names every run that did not count and why, and what was left behind. The brief asks for a measurement whose result he is told either way; without a record fixed beforehand a grader can relax a condition after seeing runs (lesson of 2026-09-16), and without the account of what did not count and what stayed on his machine the result cannot be judged or cleaned up.

## Scope / Non-goals
- In scope: principle 4 of `core-principles.md` and the lines elsewhere in `engineering-quality-baselines` it makes redundant; the pointers that name principle 4; each role's text where it gains a route to the standard or names a moment; the measurement; the README note.
- Non-goals: the lessons handling (the brief, Left out on purpose: the lessons brief comes after); a hook or any mechanism that runs (Left out); asking an adviser without Counsel's own answer in front of it (Left out); what follows if the standard is found missed (Left out); this repository's own rule files (`docs/coding-agent/rules/*.md`), which bind only here; the guard-weighing half of principle 4 and the review checks under it, which rest on the brief `what-is-written-earns-its-place` and ADR-D-0153 and are not part of this standard.

## Design
- Chosen: the standard takes principle 4's place in `engineering-quality-baselines/references/core-principles.md`, reshaped from the check-first sentences that hold part of it; the guard-weighing half stays with it, as what is said about a limitation becomes part of the work only on that weighing. The roles that already reach principle 4 keep their route (the Worker's report contract and the Orchestrator's final-response contract point to it; the Reviewer's rubric does), and each role that does not gains one pointer line in the text it is certain to load: the `counsel` skill, the Researcher's definitions, the Auditor's mandates, and the `orchestration-harness` skill for the Orchestrator's work that does not end in a closing report. The Worker's definition keeps a line that what it notices goes in its report (the brief `what-is-written-earns-its-place`: "the Worker's has what it notices go in its report"), pointing to principle 4 in place of its own copy of check-first.
- What the session roles share is stated in a home that is no role's (ADR-D-0114), and no session loads another role's home (ADR-D-0092). `engineering-quality-baselines` is no role's home; principle 4, the part Counsel and the Researcher and the Auditor are pointed to, points to no role's home and states no role's procedure, and their pointers name principle 4 alone. The role map (`runtime-role-map.md`, Home Of Each Session Role) names principle 4 as where the standard every role holds to before handing over is stated, beside `value-documents`.
- Alternative: a new shared reference, no role's home (ADR-D-0114), holding the standard, with a pointer from all sixteen role definitions across the three runtimes, and principle 4 cut back to guard weighing.
  - structure: chosen keeps one home and reuses the pointers that exist; the alternative adds a file and sixteen pointers.
  - evolution: chosen adds no concept; the alternative adds a named place beside the principles, close to what "No new named standard stands beside the principles there are" rules out.
  - verification: the same measurement tests both.
  - operation: chosen adds a pointer for four roles, about seven lines counting each runtime's copy (three Researcher definitions, two mandates, the `counsel` skill, the `orchestration-harness` skill); the alternative adds a line to all sixteen definitions.
  - human: chosen keeps check-first and its guard weighing in one place a reader already knows.
  - safety: no difference.
- Why the chosen wins: the brief names the check-first principle as the text "whose place this takes", asks that the standard be built by reshaping what says part of it and not beside it, and rules out a new named standard; the chosen design does all three with the fewest new lines, and meets ADR-D-0114 and ADR-D-0092 as stated above.
- Plugin text is written for any repository, in the plugin's own voice; none of the owner's words is quoted into it.

## Compatibility stance (required if a contract/interface/persisted format is touched)
- Migrate. The anchor `#4-check-first-guard-only-a-case-that-arises` is linked from six plugin files (`core-principles.md`, `review-rubric.md`, `review-latent-risk.md`, `subagent-report-contract/SKILL.md`, its `schema.yaml`, `final-response-contract.md`), all in Task_1's owns; if the heading changes, every one moves with it and resolves. No field a validator reads changes (`validate_worker_report.py`, `validate_closeout.py`, `validate_plan.py`).

## Context (workspace)
- Research of 2026-12-06 (a Claude Researcher on Opus 5.5 at high effort; report kept outside the repository, its path given in each dispatch that needs it): every place in the plugin that says part of the standard, with its quote and whether it would be redundant, is a guard a program or a recorded failure needs, or is a role's own moment; what each role is certain to load in each runtime (no plugin file is loaded by all six roles; principle 4 is reached by the Worker, the Reviewer and the Orchestrator on non-trivial work, not by Counsel, the Researcher or the Auditor); the moments per role in `counsel-standard-replay-astra.md` part C (Orchestrator 35, Worker 6, Reviewer 3, Researcher 1, Auditor 1, Counsel 0; Counsel's are in parts A and B); the records that bind a change (ADR-D-0153 on removing a line; ADR-D-0154 and the measured consumer sentence of the Worker; ADR-D-0071 and ADR-D-0072 on consumers; ADR-D-0104 and ADR-D-0114 on placement; ADR-D-0052 on the Auditor's evidence; ADR-D-0099 on Counsel's reads; ADR-D-0107 on a runtime's safety checks). No accepted record fixes principle 4's wording or place.
- The brief `what-is-written-earns-its-place` stays in force beside this one. Its check-first statement is the one this brief takes the place of; it left out "Any change to how doubt is stated in a conversation or a report, beyond the quick check coming first", which this brief, ratified later, changes in its statement on a first thought; its statement placing the Worker's report line stands.
- The moments a role's own text names, decided from the research (part C and the per-role gaps it found). The Orchestrator's triage of a Reviewer's findings (`lifecycle-gates.md`, Plan review loop) names fix, research-and-rewrite or dispute and no test of whether a finding would change anything, so its own text steers toward checking every suggestion, which the recorded case shows growing a plan over 29 revisions; the shared text cannot reach a moment whose own text says otherwise. Every other gap the research lists (Orchestrator: a check tried on the known-bad case, a baseline before a threshold, a preflight before paid work, a command's prompting, reading what exists before building; Reviewer: a finding's own premise in a wave review; Researcher: a citation against its source; Worker: untracked files) is a case of looking that the shared text asks for, reached by each role's route, with nothing in that role's text saying otherwise. Scenario 4's moment already has its concrete guard (`git-workflow/references/pre-commit-gate.md`), which stays.
- This branch stacks on `feature/2026-11-30/good-design-by-default` (pull request 120), above 119 and 115, which carry principle 4 and ADR-D-0153. The run of the brief `the-persons-own-scope` stacks on the same branch; whichever lands second is rebased on the other.
- The trust-dialog exception of 2026-11-30 does not extend to this brief (the brief, Limits): a staged moment runs with no exception to a runtime's safety checks, or is reported as not staged.

## Assumptions
- None.

## Tasks

### Task_1: The standard in the place of check-first
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/engineering-quality-baselines/**
  - plugins/coding-agent-orchestration-harness/skills/subagent-report-contract/SKILL.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-report-contract/references/schema.yaml
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/final-response-contract.md
- depends_on: []
- description: |
  Reshape principle 4 of `core-principles.md` so that it states the brief's standard, all seven statements under "The standard", for every role and every kind of handing over, in conversation as well as in work, pointing to no role's home and stating no role's procedure; its first two sentences give way to it, and the guard-weighing half and its review checks stay. Remove `testing-validation.md`'s clause "label scoped evidence as scoped" (the three named fields stay) and its line "Recommended checks should be executed when cost-effective and risk-appropriate", whose measure the standard replaces. Every other line stays; one found redundant is named in the report, not removed. Move every link to principle 4 with its heading. Propose a decision record only if the admission test of `durable-docs-authoring/references/adr.md` passes.
- acceptance:
  - Principle 4 states each of the brief's seven statements once; no other file in owns restates them.
  - The two lines of `testing-validation.md` named above are gone, and nothing else is removed.
  - Every link to principle 4 in the plugin resolves.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "From plugins/coding-agent-orchestration-harness: python scripts/validate_harness_package.py; python scripts/run_validation_smoke_tests.py; git diff --check from the root"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each statement traces to a line of the brief; each removal passes ADR-D-0153; nothing a program reads breaks; nothing present that should not be"

### Task_2: Every role meets it
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/agents/*.md
  - plugins/coding-agent-orchestration-harness/claude/agents/*.md
  - plugins/coding-agent-orchestration-harness/codex/agent-templates/*.toml
  - plugins/coding-agent-orchestration-harness/skills/counsel/**
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/SKILL.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/lifecycle-gates.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/runtime-role-map.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/value-audit-mandate.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/goal-assessor-mandate.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/**
- depends_on: [Task_1]
- description: |
  Give each role that does not already reach principle 4 one pointer to it, naming principle 4 alone, from text it is certain to load, in every runtime: Counsel through its skill, the Researcher through its definitions, the Auditor through its mandates, the Orchestrator through its skill for work that does not end in a closing report. In the Worker's definitions, the check-first copy becomes a line that what it notices and could not look at goes in its report, as principle 4 states; the sentence on finding who uses a thing stays (ADR-D-0154). The role map names principle 4 as where the standard every role holds to is stated. The one moment named in a role's own text is the Orchestrator's triage of a Reviewer's findings in `lifecycle-gates.md`: a finding that would change neither what was authorised nor what counts as accepted is not taken further. The Auditor's route keeps its first step and what it may open (ADR-D-0052); Counsel's keeps its limits on reads (ADR-D-0099).
- acceptance:
  - For each role and each runtime, the report names the file and line by which the role reaches principle 4.
  - The triage moment is the only moment added; plugin text cites no episode or `docs/` path.
  - No role's text restates the standard.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1, and each route is in text the role is certain to load"

### Task_3: The standard measured on past moments
- type: research
- owns:
  - docs/coding-agent/plans/active/ready-before-it-is-handed-over-trials.md
- depends_on: [Task_2]
- description: |
  Question: on real past moments where looking was open and the session had not looked, does a session given the built text look where one given the present text did not?
  Choose from the Researcher's reports a handful of moments each for Counsel and for the Orchestrator, each a moment with one identifiable action that can be staged with no exception to a runtime's safety checks; where none can be staged for a role, say so. Under a dated heading in the trials file, before any counted run, a commit records: each moment, its staged inputs, the action, and what counts as looking; the two arms, the present text (this branch's base) and the built text, pinned by commit; the model each role runs on in this workspace's record; the count per arm. The present text runs first on each moment; where it already looks, that moment stops and is reported unmeasured. Isolation, provenance, and what runs leave behind as the stack's earlier trials, with no exception to the trust dialog or any other safety check. No later task depends on the outcome: he is told it either way, and what follows if the standard is found missed the brief leaves out on purpose.
- acceptance:
  - The pre-registration is committed before the first counted run.
  - Per moment: the present text's result, and where measured, the built text's.
  - What could not be staged and why, every run that did not count and why, and what was left behind.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "Pre-registration precedes counted runs; each moment comes from the reports; what counts as looking could have come out otherwise; claims no wider than the runs"

### Task_4: The README note
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/README.md
- depends_on: [Task_2]
- description: |
  The unreleased 1.10.0 note's bullets on check-first and on what reports say could not be checked are reshaped in place to say what differs from 1.9.0: one standard every role holds to before handing over, and the change at the triage of a Reviewer's findings; its count of bullets follows. The version is taken when the stack lands.
- acceptance:
  - The note says what differs, in a few lines, with nothing the change does not do.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "The note matches the change"

## Task Waves (explicit parallel dispatch sets)
- Wave 1: Task_1
- Wave 2: Task_2
- Wave 3: Task_3, Task_4

## Progress Log
- 2026-12-06 Plan drafted.
- 2026-12-06 Plan revised on its review.

## Decision Log
- 2026-12-06 Research: a Claude Researcher on Opus 5.5 at high effort. Fact assembly goes to the Researcher seat on this workspace's record; it was dispatched here as a Claude subagent instead, and the plan review checks each claim the plan takes from it against its source.
- 2026-12-06 Plan review (Reviewer, a Claude subagent on Opus 5.5 at high effort): NEEDS_REVISION. Findings: Counsel's route was not weighed against ADR-D-0114 and ADR-D-0092 and the role map was not owned; removing the Worker's report line went against the brief `what-is-written-earns-its-place` ("the Worker's has what it notices go in its report"); the moments and the removals were left to the Workers, research bundled into building; minor points on Task_3's planner-added items, the stance (migrate, six files), the README note being unreleased, plugin text citing episodes, the operation lens count, and Task_3's effect on later work. Revised on every finding: the Design states how the chosen place meets the two records and the role map is in Task_2's owns; the Worker's line is reshaped to a pointer, not removed; the one moment and the two removals are decided in the plan from the research; the rest as raised. The review's question, answered: the brief `what-is-written-earns-its-place` stays in force beside this one, its check-first statement the one this brief takes the place of.
- 2026-12-06 Plan re-review (the same Reviewer): APPROVED, no finding. Carried as a residual risk for the wave review: `core-principles.md` links to `orchestration-harness/references/lifecycle-gates.md` outside principle 4 (Good Design and principle 1); the wave review confirms the reshaped principle 4 carries no such link. Value audit dispatched at plan draft (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/ready-before-it-is-handed-over-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/checked-before-it-is-relied-on-brief.md. Changes since: none.`

## Notes
- The brief is passed verbatim to every dispatch that needs it.
