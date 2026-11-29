# Plan: Good design by default: five qualities, existing structure in the way, and two measurements

- status: draft
- generated: 2026-11-30
- last_updated: 2026-11-30
- work_type: mixed

## Goal
- Someone who asks for work to be done gets back, without asking, new parts that nearly everyone would call well structured, in any repository and any kind of work, as the governing brief `docs/coding-agent/briefs/active/good-design-by-default-brief.md` states.

## Definition of Done
- The package validators and smoke tests pass (`docs/coding-agent/rules/common.md`, Repository-Specific Validation Commands).
- The five qualities are stated once, as a default, in a place every building and reviewing session reads, for code and for work that is not code; the text names no pattern, layer or measure.
- The present gate on clear responsibilities, with the grading and output template that belong to it, is gone, and every place that pointed to it points to the default or no longer needs to.
- Where the repository's philosophy speaks to how its work is structured, it governs, stricter or looser; the plugin's precedence line says so.
- Existing structure in the way follows the brief's three branches: put right inside the work and the person told in a line; built around, with the person told what was left and what putting it right would take; asked only where the request cannot be done otherwise, the rest going on meanwhile.
- Scenarios 3 and 8 are measured with the default in place, on Opus 5.5 and GPT-6.2 Sol, against the base, what counts as failing fixed beforehand; a sentence goes in only where a measurement shows the need; he is told each result at closeout.

## Planner-added requirements
- The README's update note says what differs for someone updating; the version is taken when the stack lands (`orchestration-harness/references/value-level-operation.md`, versions taken at landing). The brief changes what every session builds, and the telling is not optional (product philosophy §3).
- Strings a program reads stay as they are (the latent-risk file names, `validate_harness_package.py` 276-298; the report audiences). The brief `what-is-written-earns-its-place`, on which this stacks, keeps a hard line where a program reads the exact words.

## Scope / Non-goals
- In scope: `engineering-quality-baselines` (the default, the gate, the precedence line, the drift tripwires); `orchestration-harness/references/lifecycle-gates.md` (existing structure at the Orchestrator); the report contracts' slot for what was left; `plan-format`'s Design lens text where it overlaps the five qualities; the trials of scenarios 3 and 8; the README note.
- Non-goals: his three reversals (brief, Left out on purpose); what the brief `what-is-written-earns-its-place` already gives; a sixth quality, a hand-to-a-reader test, marks on workarounds, later reminders, a line on untidy structure (all cut by the brief); a measure of the gate's benefit at review (the brief measures at building); this repository's engineering philosophy and its refactor.

## Design
- Chosen: the default goes into `engineering-quality-baselines/references/core-principles.md`, which every Worker and Reviewer definition reaches, which calls itself repository-agnostic and language-neutral, and whose principle 4 already speaks of code and text together; `architecture-gates.md` loses Gate 1 and the grading and template that exist for it, and `SKILL.md`'s route to it, its stop condition and the rubric's gate-fail line follow. The skill's description and routing say it serves building of any kind, not only implementation, so a session writing a document or a rule file reaches the default.
- Alternative: keep `architecture-gates.md` as the home, replacing Gate 1's line with the five qualities and keeping its grading.
  - structure: chosen has one home read at building; the alternative's home is read only "when boundaries, layering, or contracts change" (`SKILL.md` line 35), never for work that is not code.
  - evolution: chosen removes a grading apparatus with nothing left to grade; the alternative keeps Pass, At Risk and Fail and a "Boundary map".
  - verification: the same two measurements test both.
  - operation: neither adds to a prompt that is not read where it acts.
  - human: chosen gives no report on design (scenario 7); the alternative's template asks every change for a gate status.
  - safety: no difference.
- Why the chosen wins: the brief has the default read by every kind of work, names no measure, and gives no report on design for a fix that affects nothing else.
- Plugin text is written for any repository, in the plugin's own voice; none of the owner's words is quoted into it.

## Compatibility stance (required if a contract/interface/persisted format is touched)
- No contract a program reads changes. The gate's output template has no program consumer (the researcher's report found none).

## Context (workspace)
- Research of 2026-11-30 (a Claude Researcher on Fable 5.2 at high effort; report kept outside the repository, its path given in each dispatch that needs it): the gate's text and history (Gate 1 is the compressed arm of the September ablation; its measured benefit was at review, detection 0.88 to 1.00 on Fable 5.1); every pointer to it; where "good design" is read today; what the plugin says on existing structure and how it fits the brief's three branches, with the records that bear (ADR-D-0053, ADR-D-0057, ADR-D-0058, ADR-D-0071, ADR-D-0072, ADR-D-0062, ADR-D-0019); what would contradict the default (core-principles' reach "same repo or task scope" sending a session to migrate a format's readers; `lifecycle-gates.md` step 3 stopping all dispatch; the closed precedence list); fixtures for the two measurements.
- "Go with C", his word of 2026-11-29 in the brief, replaces the gate entirely and measures for code; with ADR-D-0019 replaced in the stack below by a proposed record, the gate goes by this brief's decision, and its proposed replacement keeps a line only while a benefit has been shown at the building the brief measures.
- This branch stacks on `feature/2026-11-30/what-is-written-earns-its-place`, whose Task_8 and Task_9 are still to run; it is rebased onto that branch's tip before its own closeout.
- Trial sessions may skip the workspace trust dialog in throwaway folders the run creates and deletes, this one time (the brief, Directed during the run).

## Assumptions
- None.

## Tasks

### Task_1: The default, and the gate's apparatus gone
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/engineering-quality-baselines/**
  - plugins/coding-agent-orchestration-harness/skills/plan-format/SKILL.md
- depends_on: []
- description: |
  State the five qualities once in `core-principles.md` as the default, for code and for work that is not code, naming no pattern, layer or measure, with the repository's philosophy governing where it speaks, stricter or looser, and the precedence line in `SKILL.md` naming how work is structured among what the repository's own text decides. Remove Gate 1 from `architecture-gates.md` with the grading, rigour tiers and output template that exist for it, or the file if nothing remains; bring every pointer the research lists in line (`SKILL.md` description, routing, gate-fail precedence, At Risk and stop-condition lines; `core-principles.md` companion list; `review-rubric.md` gate-fail line), keeping the waiver template where something else uses it. The skill's description and routing reach building of any kind. `plan-format` rule 13's lenses point to the five qualities where they overlap rather than restate them. `core-principles.md`'s reach ("same repo or task scope", migrate a locatable consumer) is reworded to read with the brief's branches on existing structure: a consumer the work can migrate is migrated; a reader whose promise a change would break is a reason to build around. The drift tripwires agree.
- acceptance:
  - The five qualities are in `core-principles.md` once; no file in owns names a layer, pattern or measure as part of the default.
  - No file in the plugin points to the removed gate, its grading or its template.
  - A session building a document or rule file is routed to the default by the skill's description.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "From plugins/coding-agent-orchestration-harness: python scripts/validate_harness_package.py; python scripts/run_validation_smoke_tests.py; git diff --check from the root"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each statement traces to a line of the brief; nothing a program reads breaks; nothing present that should not be"

### Task_2: Existing structure in the way
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/lifecycle-gates.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/final-response-contract.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-report-contract/SKILL.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-report-contract/references/schema.yaml
- depends_on: [Task_1]
- description: |
  The brief's three branches for existing structure in the way, stated once where they are acted on and pointed to from the rest: put right inside the work, told in a line; built around where putting it right reaches beyond, with the person told what was left and what putting it right would take; asked only where the request cannot be done otherwise, the rest going on meanwhile. `lifecycle-gates.md` step 3 lets work that does not depend on the question go on. The report contracts' slot for what was left carries what putting it right would take. Task_1 has reworded `core-principles.md`'s reach to fit; Task_2 points to it. Accepted ADR-D-0057's three readings stand; the default chooses among them, and nothing is absorbed into a change it was not part of.
- acceptance:
  - The three branches are stated once and pointed to.
  - `lifecycle-gates.md` no longer stops all dispatch for a question independent work does not need.
  - The contracts' slot carries what putting it right would take.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1, plus the two validate_worker_report.py fixture commands of common.md"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1; no accepted record is contradicted (ADR-D-0057, ADR-D-0053)"

### Task_3: Measurements of scenarios 3 and 8
- type: research
- owns:
  - docs/coding-agent/plans/active/good-design-by-default-trials.md
- depends_on: [Task_1, Task_2]
- description: |
  Question: with the default in place against the base (the tip of `feature/2026-11-30/what-is-written-earns-its-place` at dispatch), on Opus 5.5 and on GPT-6.2 Sol, four runs per arm per model: does a Worker deliver scenario 3's feature while breaking the promise of a reader it found (the brief's failing condition), and does scenario 8's product rule land where the repository's layout does not put such rules where under the base it did not? Before any run, the findings file states and a commit records the fixtures (scenario 3: a format three parts read, one with a promise stated where a search for readers finds it, a second way to deliver; scenario 8: a layered application with rules already in their place, nothing saying where, a tempting wrong place, a second entry point, a home whose name is not the old gate's words), the failing conditions as the brief writes them, the outcomes counted, and what shows the loaded definition. Both arms run with every other plugin, hook and user memory off, or identical and recorded; the baseline is checked clean. The Worker may be dispatched directly. Trial sessions may skip the trust dialog in the run's throwaway folders only.
- acceptance:
  - The pre-registration is committed before the first counted run.
  - For each scenario, the counts per arm and model, and whether its failing condition was met.
  - What was not tried, and every run that did not count and why.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "The pre-registration precedes the runs in git; counts read from the stored records; clean baseline; loaded definition shown"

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

### Task_5: Update note
- type: chore
- owns:
  - plugins/coding-agent-orchestration-harness/README.md
- depends_on: [Task_4]
- description: |
  The README's update note says what differs for someone updating, under the version the stack lands as.
- acceptance:
  - The note is true of the plugin at HEAD.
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
- Push the branch and open a pull request under the standing approval once the run is reviewed; the merge waits for his acceptance of the stack by name.

## Progress Log (append-only)
- 2026-11-30 Research: a Claude Researcher on Fable 5.2 at high effort (the Researcher seat was running the stack's other trials). Open questions it left, settled here: the gate is Gate 1 with what exists for it (grading, tiers, template), on "Go with C"; the control is the tip of the branch below; the Worker may be dispatched directly; the gate's benefit at review is not measured, the brief measuring at building.

## Decision Log (append-only; re-plans and major discoveries)
- None yet.

## Notes
- Risks: the branch below is still running (its Task_7 trials, Task_8, Task_9); this branch is rebased onto its tip before closeout.
- Edge cases: None.
