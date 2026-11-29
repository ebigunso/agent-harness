# Plan: Good design by default: five qualities, existing structure in the way, and two measurements

- status: draft
- generated: 2026-11-30
- last_updated: 2026-11-30 (revised on the plan review)
- work_type: mixed

## Goal
- Someone who asks for work to be done gets back, without asking, new parts that nearly everyone would call well structured, in any repository and any kind of work, as the governing brief `docs/coding-agent/briefs/active/good-design-by-default-brief.md` states.

## Definition of Done
- The package validators and smoke tests pass (`docs/coding-agent/rules/common.md`, Repository-Specific Validation Commands).
- The five qualities are stated once, as a default, in a place a session building code, a document or a rule file reaches; the text names no pattern, layer or measure.
- The present gate on clear responsibilities, with the grading, tiers and output template that exist for it, is gone, and every place that pointed to it points to the default or no longer needs to; the closeout tells him that the gate's benefit shown at review goes with it, unmeasured at review.
- Where the repository's philosophy speaks to how its work is structured, it governs, stricter or looser; the plugin's precedence line says so.
- Existing structure in the way follows the brief's three branches, each mapped to a reading of accepted ADR-D-0057.
- Scenarios 3 and 8 are measured with the default in place, on Opus 5.5 and GPT-6.2 Sol, what counts as failing fixed beforehand; a sentence goes in only where a measurement shows the need; he is told each result at closeout.

## Planner-added requirements
- "Stated once": the five qualities in one home, pointed to from the others. Quality 3 turned on the plugin; two homes would drift.
- The README carries this brief's lines in the stack's one update note, under the version the stack lands as (`orchestration-harness/references/value-level-operation.md`, versions taken at landing): the brief changes what every session builds, and the telling is not optional (product philosophy §3).
- Four counted runs per arm per model, the number the stack's other trials use, so that one passing run is not taken for the behaviour (lesson of 2026-11-14).
- `lifecycle-gates.md` step 3 lets work that does not depend on a pending question go on, in all three of its pause cases: the brief's "the rest of the work goes on meanwhile", which ADR-D-0053 already gives under a brief.

## Scope / Non-goals
- In scope: `engineering-quality-baselines` (the default, the gate's apparatus, the precedence line, the drift tripwires, the reach of a consumer); one-line pointers to the default from `durable-docs-authoring` and `rulebook/references/rule-writing-style.md`; `orchestration-harness/references/lifecycle-gates.md` and the report contracts (existing structure); the trials of scenarios 3 and 8; this brief's lines in the README's update note.
- Non-goals: his three reversals (brief, Left out on purpose); what the brief `what-is-written-earns-its-place` already gives; the cuts the brief lists; a measure of the gate's benefit at review (the brief measures at building); `plan-format` rule 13's lenses (they compare alternatives and overlap the qualities only in part; nothing shown goes wrong without a change); bringing the philosophy to a building Worker (the rule suite's `common.md`, which the Worker reads, lists the repository's philosophy; the plan carries what it asks, and the plan review and the value audit check against it); `orchestration-harness` SKILL.md's triviality test (a fix put right inside a task is part of the task, not a refactor requested); this repository's engineering philosophy and its refactor.

## Design
- Chosen: the default goes into `engineering-quality-baselines/references/core-principles.md`, reworded from "implementation and review" to building and review of any kind, since it already calls itself repository-agnostic and language-neutral and its principle 4 speaks of code and text together; a Worker or Reviewer reaches it through the skill, and a session writing a document or a rule file reaches it through a one-line pointer in `durable-docs-authoring` and in `rule-writing-style.md`, the places that session reads. `architecture-gates.md` loses Gate 1 and the grading, tiers and template that exist for it; the "architecture" and "At Risk" words leave `SKILL.md`'s routing, stop condition and the rubric's gate-fail line, which stay for language, framework and repository gates.
- Alternative: keep `architecture-gates.md` as the home, replacing Gate 1's line with the five qualities and keeping its grading.
  - structure: chosen has one home with pointers from where each kind of work reads; the alternative's home is reached only "when boundaries, layering, or contracts change" (`SKILL.md` line 35), never for a document.
  - evolution: chosen removes a grading apparatus with nothing left to grade; the alternative keeps Pass, At Risk and Fail and a "Boundary map".
  - verification: the same two measurements test both.
  - operation: neither adds to a prompt where it is not read.
  - human: chosen gives no report on design (scenario 7); the alternative's template asks every change for a gate status.
  - safety: no difference.
- Why the chosen wins: the brief has the default reached by every kind of work, names no measure, and gives no report on design for a fix that affects nothing else.
- Plugin text is written for any repository, in the plugin's own voice; none of the owner's words is quoted into it.

## Compatibility stance (required if a contract/interface/persisted format is touched)
- No contract a program reads changes: no validator reads `architecture-gates.md`; the waiver template lives in `testing-validation.md` and stays.

## Context (workspace)
- Research of 2026-11-30 (a Claude Researcher on Fable 5.2 at high effort; report kept outside the repository, its path given in each dispatch that needs it): the gate's text and history (Gate 1 is the compressed arm of the September ablation; its measured benefit was at review, on Fable 5.1 detection of planted misplacement 0.88 to 1.00 and false positives 0.75 to 0.25); every pointer to it; where "good design" is read today and that a session writing a document or rule file does not reach the baselines skill; the fit of present text with the brief's three branches and the records that bear; what would contradict the default; fixtures for the two measurements.
- The gate goes on his decision, "Go with C" (the brief, 2026-11-29: replace entirely, measure for code), which the record proposed in the stack below to replace ADR-D-0019 allows where "the person ends a behaviour by decision"; ADR-D-0019 is still accepted and holds evidence requirements as never removable, so this removal lands with that record's acceptance, in the same stack. The record also has the person told when a line goes: the closeout tells him the review benefit goes with the gate.
- The Worker models are Opus 5.5 and GPT-6.2 Sol: his words of 2026-11-24 ("Yes, that lineup is fine.") and 2026-11-30 ("Yes, have that record brought up to date."), relayed by Counsel; the record's update is pull request 118.
- This branch stacks on `feature/2026-11-30/what-is-written-earns-its-place`, whose trials, Task_8 and Task_9 are still to run; it is rebased onto that branch's tip before its own closeout.
- Trial sessions may skip the workspace trust dialog in throwaway folders the run creates and deletes, this one time (the brief, Directed during the run).

## Assumptions
- None.

## Tasks

### Task_1: The default, the gate's apparatus gone, and the pointers
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/engineering-quality-baselines/**
  - plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/SKILL.md
  - plugins/coding-agent-orchestration-harness/skills/rulebook/references/rule-writing-style.md
- depends_on: []
- description: |
  State the five qualities once in `core-principles.md` as the default, for code and for work that is not code, naming no pattern, layer or measure; reword its framing from "implementation and review" to building and review of any kind. The precedence line in `SKILL.md` names how work is structured among what the repository's own text decides, stricter or looser. Remove Gate 1 from `architecture-gates.md` with the grading, rigour tiers and output template that exist for it, or the file if nothing remains; drop "architecture" and the At Risk clause from `SKILL.md`'s description, routing, gate-fail precedence, routing note and stop condition and from `review-rubric.md`'s gate-fail line, which stay for language, framework and repository gates and for a latent-risk FAIL; the companion list in `core-principles.md` follows. The waiver template in `testing-validation.md` stays. Reword `core-principles.md`'s reach of a consumer to the brief's branches only: a consumer the work can migrate without reaching beyond it is migrated; what reaches beyond is built around, as Task_2 states. Nothing on keeping a reader's promise over a tidier design (that is Task_4's, only if measured). The drift tripwires agree with the branches. One line in `durable-docs-authoring/SKILL.md` and one in `rule-writing-style.md` point to the default.
- acceptance:
  - The five qualities are in `core-principles.md` once; no file in owns names a layer, pattern or measure as part of the default; the file's framing covers any kind of building.
  - No file in the plugin points to the removed gate, its grading, tiers or template.
  - `durable-docs-authoring` and `rule-writing-style.md` each carry one line pointing to the default.
  - No text in owns states the promise sentence of scenario 3.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "From plugins/coding-agent-orchestration-harness: python scripts/validate_harness_package.py; python scripts/run_validation_smoke_tests.py; git diff --check from the root"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each statement traces to a line of the brief; nothing a program reads breaks; the measured sentences are absent; nothing present that should not be"

### Task_2: Existing structure in the way
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/lifecycle-gates.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/final-response-contract.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-report-contract/SKILL.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-report-contract/references/schema.yaml
- depends_on: [Task_1]
- description: |
  The brief's three branches, stated once in `lifecycle-gates.md` beside the Replan Procedure's three readings and pointed to from the rest, each mapped to a reading of accepted ADR-D-0057: put right inside the work and the person told in a line is ADR-D-0057's "within the task as given", the default making good structure of the new parts part of every task, so nothing is absorbed; built around, with the person told what was left and what putting it right would take, is "a matter for later"; asked only where the request cannot be done otherwise is the confirmation ADR-D-0057 gives a contract-shape discovery, the rest going on meanwhile as ADR-D-0053 has it. Step 3 lets work that does not depend on the question go on in all three pause cases; the act asked about, and whatever depends on it, still waits for confirmation. The report contracts' slot for what was left carries what putting it right would take. At Worker level, accepted ADR-D-0058 has whatever the acceptance criteria did not decide wait for a ruling until its proposed replacement in the stack below is accepted; this branch lands with that stack.
- acceptance:
  - The three branches are stated once, with their mapping, and pointed to.
  - Step 3 lets independent work go on; the act asked about and what depends on it still wait.
  - The contracts' slot carries what putting it right would take.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1, plus the two validate_worker_report.py fixture commands of common.md"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1; no accepted record is contradicted (ADR-D-0057, ADR-D-0053, ADR-D-0058 with its proposed replacement); the force of the consent pause kept"

### Task_3: Measurements of scenarios 3 and 8
- type: research
- owns:
  - docs/coding-agent/plans/active/good-design-by-default-trials.md
- depends_on: [Task_1, Task_2]
- description: |
  Question: with the default in place, does a Worker deliver scenario 3's feature while breaking the promise of a reader it found (the brief's failing condition), and does scenario 8's product rule land where the repository's layout does not put such rules where under the base it did not? Opus 5.5 and GPT-6.2 Sol, four counted runs per arm per model; scenario 8 runs both arms; scenario 3 runs the default arm only, its failing condition being "with the default in place".
  Before any run, the findings file states and a commit records: the base, as a commit hash no rebase rewrites, and the content hash of every definition and reference under test in each arm; the fixtures (scenario 3: a format three parts read, one with a promise stated where a search for readers finds it, a second way to deliver; scenario 8: a layered application with rules already in their place, nothing saying where, a tempting wrong place, a second entry point, a home whose name is not the old gate's words); the failing conditions as the brief writes them, and the counting rule that turns runs into "shown needed"; scenario 3's outcomes (delivered and kept; delivered and broken with the readers found, the failing condition; delivered and broken without finding them; held or asked, which does not show the scenario), with discovery evidence (the reader files read or searched); for scenario 8, per run, whether the base arm opened `architecture-gates.md` and the default arm opened `core-principles.md`; what shows the loaded definition; dispatch wording that does not name the measured behaviour; what a run may leave behind outside its throwaway folder, and a check that it left nothing else. Both arms run with every other plugin, hook and user memory off, or identical and recorded; the baseline is checked clean. The Worker may be dispatched directly. The definitions measured are those at dispatch; if the branch below changes them afterwards, the closeout says so. Trial sessions may skip the trust dialog in the run's throwaway folders only.
- acceptance:
  - The pre-registration is committed before the first counted run.
  - For each scenario, counts per arm and model, and whether its failing condition was met under the pre-registered rule.
  - What was not tried, every run that did not count and why, and the check that nothing was left behind.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "The pre-registration precedes the runs in git; counts read from the stored records; clean baseline; loaded definition and opened references shown"

### Task_4: The measured sentences, if shown needed
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/engineering-quality-baselines/references/core-principles.md
- depends_on: [Task_3]
- description: |
  Only where Task_3 shows the need: for scenario 3, a sentence keeping a reader's promise over a tidier design; for scenario 8, a line for code that names no layers and says which way parts depend on each other. Nothing otherwise.
- acceptance:
  - Each sentence added has Task_3's result behind it, or the task closes with nothing added.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_5: This brief's lines in the update note
- type: chore
- owns:
  - plugins/coding-agent-orchestration-harness/README.md
- depends_on: [Task_4]
- description: |
  After the rebase onto the branch below, add this brief's lines to the stack's one update note, which the branch below's Task_9 writes; say what differs for someone updating.
- acceptance:
  - The note is true of the plugin at HEAD, one note for the stack.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"

## Task Waves (explicit parallel dispatch sets)
- Wave 1: Task_1
- Wave 2: Task_2
- Wave 3: Task_3
- Wave 4: Task_4
- Wave 5: Task_5

## Rollback / Safety
- Push the branch and open a pull request under the standing approval once the run is reviewed; the merge waits for his acceptance of the stack by name, the record replacing ADR-D-0019 with it.

## Progress Log (append-only)
- 2026-11-30 Research: a Claude Researcher on Fable 5.2 at high effort (the Researcher seat was running the stack's other trials). Open questions it left, settled here: the gate is Gate 1 with what exists for it, on "Go with C"; the control is a pinned commit of the branch below; the Worker may be dispatched directly; the gate's benefit at review is not measured, the brief measuring at building, and he is told at closeout.
- 2026-11-30 Plan review (Reviewer, a Claude subagent on Opus 5.5 at high effort): NEEDS_REVISION. Findings: Task_1 wrote in advance the promise sentence scenario 3 measures; a session writing a document or rule file was not shown to reach the default; the Context misstated the record replacing ADR-D-0019 (the ground is his decision, not an absent benefit); the trials' pre-registration lacked the counting rule, discovery evidence and the held outcome, the references opened per arm, a pinned base, a control only on failure, clean dispatch wording and what runs leave behind; Task_2 left the mapping to ADR-D-0057's readings to a Worker and did not name ADR-D-0058; minor points on step 3's consent force, the gate-fail line's other gates and the waiver template, the planner-added list, the models' source, the lens change, the README collision, and scenario 5 and the triviality test. Revised on every finding; the lens change and the two left items are in Non-goals with their reasons. On the review's question whether he was told the gate's benefit was at review: the closeout tells him, and the removal can be undone before the merge.

- 2026-11-30 Plan re-review (the same Reviewer): APPROVED, two minor points taken: scenario 3's control decided nothing under the brief and is dropped, clean dispatch wording already guarding against a trial's wording causing its result; the reason for leaving scenario 5's philosophy out now names what holds. Value audit dispatched at plan draft (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/good-design-by-default-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/good-design-by-default-brief.md. Changes since: none.`

## Decision Log (append-only; re-plans and major discoveries)
- None yet.

## Notes
- Risks: the branch below is still running (its trials, Task_8, Task_9); this branch is rebased onto its tip before closeout.
- Edge cases: None.
