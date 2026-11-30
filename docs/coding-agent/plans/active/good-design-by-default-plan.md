# Plan: Good design by default: five qualities, existing structure in the way, and two measurements

- status: in progress
- generated: 2026-11-30
- last_updated: 2026-11-30 (authorized by the ratified brief)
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
- Before the merge, the line for code is tried on scenario 8 on Opus 5.5 and goes in only if the measurement shows it helps; otherwise the closeout says scenario 8 is not shown on Opus 5.5. The telling of scenario 3 gets no further round, and the closeout says so (the brief, Directed during the run, 2026-11-30).

## Planner-added requirements
- For the line for code: six counted runs per arm on Opus 5.5, and "helps" meaning more runs wholly inside the home than without it, with at least half inside: the brief fixes no count or threshold; six per arm stays near the some twelve runs he was shown; a fresh arm without the line, run alongside, keeps a runtime change since Task_3 from counting as the line's effect; and the half keeps a line that moves one run in six from going in.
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
- The run record and the readings file sit beside this plan: `good-design-by-default-run.md` and `good-design-by-default-readings.md`.
- Research of 2026-11-30 (a Claude Researcher on Fable 5.2 at high effort; report kept outside the repository, its path given in each dispatch that needs it): the gate's text and history (Gate 1 is the compressed arm of the September ablation; its measured benefit was at review, on Fable 5.1 detection of planted misplacement 0.88 to 1.00 and false positives 0.75 to 0.25); every pointer to it; where "good design" is read today and that a session writing a document or rule file does not reach the baselines skill; the fit of present text with the brief's three branches and the records that bear; what would contradict the default; fixtures for the two measurements.
- The gate goes on his decision, "Go with C" (the brief, 2026-11-29: replace entirely, measure for code), which ADR-D-0153 allows where "the person ends a behaviour by decision"; he accepted ADR-D-0153 on 2026-11-30, and in the stack below it replaces ADR-D-0019, which held evidence requirements as never removable, so this removal lands with that stack. The record also has the person told when a line goes: the closeout tells him the review benefit goes with the gate.
- The Worker models are Opus 5.5 and GPT-6.2 Sol: his words of 2026-11-24 ("Yes, that lineup is fine.") and 2026-11-30 ("Yes, have that record brought up to date."), relayed by Counsel; the record's update is pull request 118.
- This branch stacks on `feature/2026-11-30/what-is-written-earns-its-place` (pull request 119), whose run has closed with ADR-D-0153 and ADR-D-0154 accepted; it was rebased onto that branch's tip (92a880e3) before Task_6, and is again if that branch moves.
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

### Task_6: The line for code, tried on scenario 8 on Opus 5.5
- type: research
- owns:
  - docs/coding-agent/plans/active/good-design-by-default-trials.md
- depends_on: [Task_5]
- description: |
  Question: on Opus 5.5, does the built text with the line for code the brief names (for code, naming no layers, saying which way parts depend on each other) place scenario 8's product rule where the repository puts such rules more often than the built text without it?
  The Orchestrator writes the candidate line's words, final before the pre-registration: in the brief's form (for code, naming no layers, saying which way parts depend on each other), naming no pattern, layer or measure, in the plugin's own voice for any repository; and makes the candidate arm as a trial-only commit that is not merged, the line in `core-principles.md` and nothing else changed.
  Under a new dated heading in the trials file, before any counted run, a commit records: the candidate line's exact words and where it sits in `core-principles.md`; the two arms, the built text at the branch's tip and the same with the line, pinned by commit and content hash; scenario 8's frozen fixture and grading from Task_3, unchanged; six counted runs per arm on Opus 5.5 at high effort; and the rule that "helps" means the candidate arm places the rule wholly inside its home in more runs than the arm without the line, with at least half the candidate runs inside. Isolation, baseline, provenance, the trust dialog and what runs leave behind as Task_3, with no relay used for Opus.
- acceptance:
  - The pre-registration is committed before the first counted run.
  - Counts per arm, and whether the line helps under the registered rule.
  - What was not tried, every run that did not count and why, and what was left behind.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_3"

### Task_7: The line for code, if it helps
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/engineering-quality-baselines/references/core-principles.md
  - plugins/coding-agent-orchestration-harness/README.md
- depends_on: [Task_6]
- description: |
  Only where Task_6 shows the line helps: the line goes into `core-principles.md` with the words Task_6 measured, and the update note gains its line. Nothing otherwise.
- acceptance:
  - The line, if added, is word for word the one Task_6 measured, with Task_6's result behind it; or the task closes with nothing added.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1, where the line goes in"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

## Task Waves (explicit parallel dispatch sets)
- Wave 1: Task_1
- Wave 2: Task_2
- Wave 3: Task_3
- Wave 4: Task_4
- Wave 5: Task_5
- Wave 6: Task_6
- Wave 7: Task_7

## Rollback / Safety
- Push the branch and open a pull request under the standing approval once the run is reviewed; the merge waits for his acceptance of the stack by name.

## Progress Log (append-only)
- 2026-11-30 Research: a Claude Researcher on Fable 5.2 at high effort (the Researcher seat was running the stack's other trials). Open questions it left, settled here: the gate is Gate 1 with what exists for it, on "Go with C"; the control is a pinned commit of the branch below; the Worker may be dispatched directly; the gate's benefit at review is not measured, the brief measuring at building, and he is told at closeout.
- 2026-11-30 Plan review (Reviewer, a Claude subagent on Opus 5.5 at high effort): NEEDS_REVISION. Findings: Task_1 wrote in advance the promise sentence scenario 3 measures; a session writing a document or rule file was not shown to reach the default; the Context misstated the record replacing ADR-D-0019 (the ground is his decision, not an absent benefit); the trials' pre-registration lacked the counting rule, discovery evidence and the held outcome, the references opened per arm, a pinned base, a control only on failure, clean dispatch wording and what runs leave behind; Task_2 left the mapping to ADR-D-0057's readings to a Worker and did not name ADR-D-0058; minor points on step 3's consent force, the gate-fail line's other gates and the waiver template, the planner-added list, the models' source, the lens change, the README collision, and scenario 5 and the triviality test. Revised on every finding; the lens change and the two left items are in Non-goals with their reasons. On the review's question whether he was told the gate's benefit was at review: the closeout tells him, and the removal can be undone before the merge.

- 2026-11-30 Plan re-review (the same Reviewer): APPROVED, two minor points taken: scenario 3's control decided nothing under the brief and is dropped, clean dispatch wording already guarding against a trial's wording causing its result; the reason for leaving scenario 5's philosophy out now names what holds. Value audit dispatched at plan draft (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/good-design-by-default-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/good-design-by-default-brief.md. Changes since: none.`
- 2026-11-30 Plan-draft value audit returned. The verdict as returned, its comparison lines moved to the readings file, the machine's paths written `<working tree>` or `<main checkout>`:

  Value audit verdict, plan draft. One item is held for the owner (the trust-dialog skip in Task_3's trials); the merge is `ask-now` only as an action stated as waiting. Everything else is `cited` or `inferred`.

  Three things about the audit itself, outside the record:
  - Mandate read from `<main checkout>\plugins\coding-agent-orchestration-harness\skills\orchestration-harness\references\value-audit-mandate.md`. The audited tree's copy differs in one sentence only (how the dispatch text is logged), which bears on no grade.
  - The dispatch matched the fixed template. The machine's obstacle record was read. No notes file was opened; the readings file was opened once, after the grades were fixed.
  - The plan's Context section names no readings file and no run record. I compared against the readings file at the plan's stem.

  ## Verdict record

  `Position: plan draft`

  `Documents read:` (all under `<main checkout>-design/`)
  - `docs/coding-agent/plans/active/good-design-by-default-plan.md` (artifact)
  - `docs/coding-agent/briefs/active/good-design-by-default-brief.md`
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines; Standing Approvals at HEAD c8bbbd99)
  - Read to understand only, never as support: `engineering-quality-baselines` (`SKILL.md`, `architecture-gates.md`, `core-principles.md`, `review-rubric.md`), `lifecycle-gates.md`, `subagent-report-contract/references/schema.yaml`, ADR-D-0019, ADR-D-0053, ADR-D-0057, ADR-D-0058, the two proposed records replacing 0019 and 0058, and the `common.md` diff on `chore/2026-11-30/record-of-models`.

  `Product basis: philosophy` (the brief traces to the product philosophy; the owner is the product owner)

  `Not audited: none`

  `Missing inputs: none`

  `Value documents changed in range: none` (no range at plan draft)

  Items:

  - DoD: validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" | -
  - DoD: five qualities stated once as a default, reached by a session building code, a document or a rule file, naming no pattern, layer or measure | maps to the brief | cited | brief: "By default, good design means five qualities of the result, which a reader recognises. It is never a method, a named pattern or a measure. The harness says so because the phrase alone is too vague to build to."; "It is for every kind of work the harness is used for and every repository, with a philosophy or without one."; Pass conditions: "the default's text names no pattern, layer or measure and reads for work that is not code" | -
  - DoD: the gate on clear responsibilities, with its grading, tiers and output template, is gone; the closeout tells him its review benefit goes with it, unmeasured | maps to the brief | cited | brief: "This statement takes the place of the plugin's present gate on clear responsibilities, which is written for layers of code and fits no other kind of work." (with "Go with C."); brief: "What is built under this brief leaves out what has been seen to be redundant or is expected to be, wherever going without it is not a critical risk."; product philosophy §3: "The telling is not optional"; §2: "what was not done or not checked is said outright" | - (Accepted ADR-D-0019 stands against the removal until its proposed replacement is accepted. The plan states the landing as waiting for that acceptance, which is the owner's own act. Neither record is support here.)
  - DoD: the repository's philosophy governs how work is structured, stricter or looser; the precedence line says so | maps to the brief | cited | brief: "Where the repository's philosophy speaks to how its work is structured, it governs, stricter or looser. The default applies where the philosophy is silent and where there is none." | -
  - DoD: existing structure in the way follows the three branches, each mapped to a reading of ADR-D-0057 | maps to the brief | cited | brief: "Where putting it right stays inside the work, it is put right and the person is told in a line. Where it would reach beyond, the work is built around it and the person is told what was left and what putting it right would take. The person is asked only where what they asked for cannot be done otherwise, and the rest of the work goes on meanwhile." | - (The fit with accepted ADR-D-0057 is the plan's reading and was not taken as support.)
  - DoD: scenarios 3 and 8 measured with the default in place on Opus 5.5 and GPT-6.2 Sol, failing fixed beforehand, a sentence only where shown needed, each result told at closeout | maps to the brief | cited | brief: "Two things are measured on the text the run has built, with what counts as failing fixed beforehand, and a sentence goes in only if the measurement shows the need. … He is told the result at closeout either way."; Pass conditions: "scenarios 3 and 8 are shown with the default in place, on both of the models his Worker role runs on" | - Two notes:
    - `common.md` at HEAD names the Worker's models as GPT-6.1 Sol and Fable 5.2. The plan's models match the record only as the unmerged branch `chore/2026-11-30/record-of-models` has it. The owner's words the plan quotes for this cannot be checked from a file; closeout will read the record as it then stands.
    - The brief's pass condition says "shown"; the plan's says "measured". If a failing condition is met and a sentence goes in, or the runs are held or asked, no step shows the scenario on the final text. Closeout grades that condition as the brief words it.
  - Planner-added: "stated once", one home with pointers | internal mechanics | cited | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes." | -
  - Planner-added: this brief's lines in the README's one update note, under the version the stack lands as | maps to the brief | inferred | extends product philosophy §3: "On the near side of that line the harness decides, acts and tells. The telling is not optional"; cheap to undo | -
  - Planner-added: four counted runs per arm per model | maps to the brief | inferred | extends brief: "with what counts as failing fixed beforehand"; product philosophy §2: "confidence is never taken on the builder's word"; §4: "The harness spends money where a miss would mean the wrong thing built, and saves it everywhere else."; cheap to undo. The lesson the plan names is no support. | -
  - Planner-added: `lifecycle-gates.md` step 3 lets work that does not depend on a pending question go on, in all three pause cases | maps to the brief | inferred | extends brief: "The person is asked only where what they asked for cannot be done otherwise, and the rest of the work goes on meanwhile."; product philosophy §3: "What cannot be undone, and what reaches outside the work, waits for the person's yes."; cheap to undo. | - Notes:
    - The brief covers this only for a question arising from existing structure in the way. Reaching every contract-shape, irreversible or outward-facing discovery is the extension.
    - It is not graded as a loosened stop: the act asked about and what depends on it still wait, and the person is still asked.
    - ADR-D-0053 is no support.
    - Not marked direction: the product philosophy leaves out "How much runs at once and how long the person waits."
  - Non-goal: his three reversals | maps to the brief | cited | brief, Left out on purpose: "His three reversals of ordinary instinct … stay in his philosophies." | -
  - Non-goal: what `what-is-written-earns-its-place` already gives | maps to the brief | cited | brief, Left out on purpose: "What the brief `what-is-written-earns-its-place` already gives" | -
  - Non-goal: the cuts the brief lists | maps to the brief | cited | brief, Left out on purpose: "A sixth quality … None could turn out critical, and each is seen in use if it is missed." | -
  - Non-goal: a measure of the gate's benefit at review | maps to the brief | cited | brief: "Two things are measured on the text the run has built"; "Scenario 8 is the measure, the rewritten text against the present text on the same request." | - (The brief's Left out section does not list this; the support is the two-measurement statement.)
  - Non-goal: `plan-format` rule 13's lenses left as they are | maps to the brief | cited | brief: "What is built under this brief leaves out what has been seen to be redundant or is expected to be, wherever going without it is not a critical risk." | -
  - Non-goal: no new means of bringing the philosophy to a building Worker | maps to the brief | cited | the same constraint; brief preamble: "How is the Orchestrator's" | - (Scenario 5 then rests on present text and is not measured; its state is stated at closeout.)
  - Non-goal: the `orchestration-harness` triviality test left as it is | maps to the brief | cited | the same constraint | -
  - Non-goal: this repository's engineering philosophy and its refactor | maps to the brief | cited | brief, Left out on purpose: "The change to this repository's engineering philosophy, and the refactor of this repository. Each is its own matter." | -
  - Design: `core-principles.md` as the home, pointers from where documents and rule files are written, the gate's apparatus removed instead of kept as the home | internal mechanics | cited | engineering philosophy §5 (as above); §7: "nothing present that cannot say why it is there" | -
  - Task_1: the default, the gate's apparatus gone, precedence line, reach of a consumer reworded, tripwires, two pointers, no promise sentence | maps to the brief | cited | the brief statements quoted on the first four DoD lines; scenario 6: "The work is not code: a document, a rule file, a data layout. The same qualities are looked for."; for the withheld sentence: "a sentence goes in only if the measurement shows the need"; for the reach rewording: the three-branch statement | - (The reach line in principle 1 also governs intended behaviour changes, not only structure in the way; the rewording follows the brief's branches for all of them.)
  - Task_2: three branches stated once beside the Replan readings; the report slot carries what putting it right would take | maps to the brief | cited | brief: the three-branch statement; "the person is told what was left and what putting it right would take" | - (The step 3 part is graded on its planner-added line, `inferred`.)
  - Task_3, the measurements: fixtures, pre-registration before any counted run, outcomes, arms, both models | maps to the brief | cited | brief: "Shown needed if the feature is delivered and that promise is broken, although the Worker did find who reads the format"; "Shown needed if a rule of the product lands where that repository's layout does not put such rules and under the present text it did not."; "with what counts as failing fixed beforehand" | - (The model note on the DoD line applies.)
  - Task_3, trial sessions started past the workspace trust dialog in the run's throwaway folders | maps to the brief | ask-now | brief, Directed during the run: told 2026-11-30, "It can make an exception to that just for the trials in the throwaway folders, for this one time. Nothing goes into durable rules." The brief then says: "That 'this one time' reaches this brief's trials as well as those of `what-is-written-earns-its-place` is inferred" | Reason: no support. The item depends on a statement tagged inferred, added after the 2026-11-29 ratification, with no ratification record of its own; his not objecting is not one. It sets aside a safety check of the runtime. Value question: "Your exception of 2026-11-30 lets trial sessions start past the workspace trust dialog in throwaway folders 'for this one time'. Does it cover the trials of 'Good design by default' as well, or only those of 'What is written earns its place'? If only the latter, these trials wait until you trust a folder at the keyboard."
  - Task_4: the measured sentences, only where Task_3 shows the need | maps to the brief | cited | brief: "a sentence goes in only if the measurement shows the need"; "The line that then goes in is for code, names no layers, and says which way parts depend on each other." | -
  - Task_5: this brief's lines in the update note | maps to the brief | inferred | as the planner-added README line | -
  - Rollback / Safety: push the branch and open a pull request once the run is reviewed (the rebase onto the branch below included) | internal mechanics | cited | standing approvals, `common.md` at HEAD: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." (accepted 2026-09-30: "The common rule proposed, accepted."); "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first" (accepted 2026-10-15). Both entries record the giver and his acceptance; whether the quoted words were said is not something a file can show. | -
  - Rollback / Safety: the merge, with acceptance of the record replacing ADR-D-0019 | internal mechanics | ask-now | no standing approval covers a merge or the acceptance of a decision record | Reason: outward-facing, and this is the only reason. The plan states the action as waiting for his acceptance of the stack by name, so it does not count against authorization, and the action still waits. Value question: "Do you accept the stack to merge, the record replacing ADR-D-0019 with it?"
  - Assumptions: none stated. Decision Log: none yet.

  `Human-only conditions pending:` "over the next runs in two of his repositories of different kinds, what was newly built came back as he would call well structured without his asking for it; he was asked about existing structure at most where what he asked for could not be done otherwise; and no small request grew."

  `Scenarios: none`
- 2026-11-30 Acting on the verdict: one item `ask-now` besides the merge: the trial sessions skipping the workspace trust dialog, whose reach to this brief's trials the brief tags inferred, with no ratification of its own. Put to him through Counsel 2026-11-30 as the verdict's value question, with two experiences; the plan is not authorized until he answers. Inferred calls noted as the verdict states them: the README note; four runs per arm per model; step 3 in all three pause cases; Task_5. Carried to closeout: the brief's pass condition says "shown", and closeout grades it so; the record of models is read as it then stands. The plan's Context names no run record or readings file; both exist beside it.
- 2026-11-30 The brief's amendment brought in: under Directed during the run, the trust-dialog statement's reach to this brief's trials now carries his words, told 2026-11-30 and relayed by Counsel, "Yes, all three briefs in the run are covered.", in place of the inferred tag. A new plan-draft value audit dispatched (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/good-design-by-default-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/good-design-by-default-brief.md. Changes since: none.`
- 2026-11-30 Second plan-draft value audit returned. The verdict as returned, its comparison lines moved to the readings file, the machine's paths written `<working tree>` or `<main checkout>`:

  Value audit verdict, plan draft. Nothing is held for the owner except the merge, which is `ask-now` only as an action the plan states as waiting. Every other item is `cited` or `inferred`.

  About the audit itself, outside the record:
  - Mandate read from the installed plugin: the installed plugin's copy (version 1.5.0, in the account's plugin cache). My first tool call guessed a path that did not exist and read nothing; the mandate was then located by name and read before any other file.
  - The dispatch matched the fixed template. No notes file was opened. The readings file was opened once, after the grades were fixed.
  - The plan's Context section names no readings file and no run record. I compared against `good-design-by-default-readings.md` at the plan's stem.
  - The earlier verdict logged in the plan's Progress Log was read as a claim and not used as support.

  ## Verdict record

  `Position: plan draft`

  `Documents read:` (all under `<working tree>\`)
  - `docs/coding-agent/plans/active/good-design-by-default-plan.md` (artifact)
  - `docs/coding-agent/briefs/active/good-design-by-default-brief.md`
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines; Standing Approvals at HEAD 6683e0e2, working tree clean)
  - Read to understand only, never as support: `engineering-quality-baselines/references/architecture-gates.md` and `core-principles.md`, `orchestration-harness/references/lifecycle-gates.md`, one line of `subagent-report-contract/references/schema.yaml`, and the Worker row of `common.md` on `chore/2026-11-30/record-of-models`.

  `Product basis: philosophy` (the brief traces to the product philosophy; the owner is the product owner)

  `Not audited: none`

  `Missing inputs: none` (the brief carries its ratification, 2026-11-29: "I ratify the 'Good design by default' brief."; both companions carry version 1's ratification, 2026-11-11)

  `Value documents changed in range: none` (no range at plan draft. The brief's "Directed during the run" statement and its reach to this brief's trials each carry his quoted words dated 2026-11-30.)

  Items:

  - DoD: validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" | -
  - DoD: five qualities stated once as a default, reached by a session building code, a document or a rule file, naming no pattern, layer or measure | maps to the brief | cited | brief: "By default, good design means five qualities of the result, which a reader recognises. It is never a method, a named pattern or a measure."; "It is for every kind of work the harness is used for and every repository, with a philosophy or without one."; Pass conditions: "the default's text names no pattern, layer or measure and reads for work that is not code" | -
  - DoD: the gate on clear responsibilities, with its grading, tiers and output template, is gone, every pointer follows, and the closeout tells him its review benefit goes with it, unmeasured | maps to the brief | cited | brief: "This statement takes the place of the plugin's present gate on clear responsibilities, which is written for layers of code and fits no other kind of work." (with "Go with C."); scenario 7: "no report on design"; product philosophy §3: "The telling is not optional"; §2: "what was not done or not checked is said outright" | -
    - Gate 1 is the only gate in `architecture-gates.md`, so the grading, tiers and template exist for it alone.
    - The plan says accepted ADR-D-0019 stands against the removal until its replacement is accepted, and states the landing as waiting for that acceptance. Neither record is support.
  - DoD: the repository's philosophy governs how work is structured, stricter or looser; the precedence line says so | maps to the brief | cited | brief: "Where the repository's philosophy speaks to how its work is structured, it governs, stricter or looser. The default applies where the philosophy is silent and where there is none." | -
  - DoD: existing structure in the way follows the three branches, each mapped to a reading of ADR-D-0057 | maps to the brief | cited | brief: "Where putting it right stays inside the work, it is put right and the person is told in a line. Where it would reach beyond, the work is built around it and the person is told what was left and what putting it right would take. The person is asked only where what they asked for cannot be done otherwise, and the rest of the work goes on meanwhile." | - (The mapping to ADR-D-0057 is the plan's reading and no support.)
  - DoD: scenarios 3 and 8 measured with the default in place on Opus 5.5 and GPT-6.2 Sol, failing fixed beforehand, a sentence only where shown needed, each result told at closeout | maps to the brief | cited | brief: "Two things are measured on the text the run has built, with what counts as failing fixed beforehand, and a sentence goes in only if the measurement shows the need. … He is told the result at closeout either way."; Pass conditions: "scenarios 3 and 8 are shown with the default in place, on both of the models his Worker role runs on" | - Two notes for closeout:
    - `common.md` at this branch's HEAD names the Worker's models as GPT-6.1 Sol and Fable 5.2. The plan's two models match the record only as the unmerged branch `chore/2026-11-30/record-of-models` has it. The owner's words the plan quotes for this cannot be checked from a file and were disregarded. Closeout grades "the models his Worker role runs on" against the record as it then stands.
    - The brief's pass condition says "shown"; the plan says "measured". If a failing condition is met and a sentence goes in, or runs come out held or asked, no step shows the scenario on the final text. Closeout grades the condition as the brief words it.
  - Planner-added: "stated once", one home with pointers | internal mechanics | cited | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes." | -
  - Planner-added: this brief's lines in the README's one update note, under the version the stack lands as | maps to the brief | inferred | extends product philosophy §3: "On the near side of that line the harness decides, acts and tells. The telling is not optional"; cheap to undo | -
  - Planner-added: four counted runs per arm per model | maps to the brief (it changes how a pass condition is checked) | inferred | extends brief: "with what counts as failing fixed beforehand"; product philosophy §2: "confidence is never taken on the builder's word"; cheap to undo. The lesson the plan names is no support. | -
  - Planner-added: `lifecycle-gates.md` step 3 lets work that does not depend on a pending question go on, in all three pause cases | maps to the brief | inferred | extends brief: "The person is asked only where what they asked for cannot be done otherwise, and the rest of the work goes on meanwhile."; product philosophy §3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." and "On the near side of that line the harness decides, acts and tells."; cheap to undo | -
    - The brief covers this only for a question arising from existing structure in the way. Reaching every contract-shape, irreversible or outward-facing pause is the extension.
    - Not graded as a loosened stop: the present text halts all dispatch, but the stop the documents set is on the act. The plan keeps that: "the act asked about, and whatever depends on it, still waits for confirmation", and the person is still asked.
    - ADR-D-0053 is no support.
    - Not marked direction: the product philosophy leaves out "How much runs at once and how long the person waits."
  - Non-goal: his three reversals | maps to the brief | cited | brief, Left out on purpose: "His three reversals of ordinary instinct … stay in his philosophies." | -
  - Non-goal: what `what-is-written-earns-its-place` already gives | maps to the brief | cited | brief, Left out on purpose: "What the brief `what-is-written-earns-its-place` already gives" | -
  - Non-goal: the cuts the brief lists | maps to the brief | cited | brief, Left out on purpose: "A sixth quality … None could turn out critical, and each is seen in use if it is missed." | -
  - Non-goal: a measure of the gate's benefit at review | maps to the brief | cited | brief: "Two things are measured on the text the run has built"; "Scenario 8 is the measure, the rewritten text against the present text on the same request." | -
  - Non-goal: `plan-format` rule 13's lenses left as they are | internal mechanics | cited | brief: "What is built under this brief leaves out what has been seen to be redundant or is expected to be, wherever going without it is not a critical risk."; engineering philosophy §7: "the burden of proof is on what is added or kept, and absence needs no defence" | -
  - Non-goal: no new means of bringing the philosophy to a building Worker | maps to the brief | cited | the same brief constraint; brief preamble: "How is the Orchestrator's" | - (Scenario 5 then rests on present text and is not measured. The plan's account of that text is a claim; closeout states the scenario's state.)
  - Non-goal: the `orchestration-harness` triviality test left as it is | maps to the brief | cited | the same brief constraint; scenario 7: "He gets the fix, with no unrelated refactor, no report on design and no question." | -
  - Non-goal: this repository's engineering philosophy and its refactor | maps to the brief | cited | brief, Left out on purpose: "The change to this repository's engineering philosophy, and the refactor of this repository. Each is its own matter." | -
  - Design: `core-principles.md` as the home, pointers from where documents and rule files are written, the gate's apparatus removed instead of kept as the home; plugin text in the plugin's own voice for any repository | internal mechanics | cited | engineering philosophy §5 (as above); §7: "nothing present that cannot say why it is there"; brief: "It is for every kind of work the harness is used for and every repository" | -
  - Compatibility stance: no contract a program reads changes | internal mechanics | cited | engineering philosophy §7: "What a real need relies on is kept" | - (Task_2 owns `schema.yaml`, which a validator reads. The stance holds only if the slot's wording changes and no field does; closeout reads the diff.)
  - Task_1: the default, the gate's apparatus gone, precedence line, reach of a consumer reworded, tripwires, two pointers, no promise sentence | maps to the brief | cited | the brief statements quoted on the first four DoD lines; scenario 6: "The work is not code: a document, a rule file, a data layout. The same qualities are looked for."; for the withheld sentence: "a sentence goes in only if the measurement shows the need"; for the reach rewording: the three-branch statement and scenario 3: "each of the three still reads what it relies on" | - (The present Reach line makes a same-repository consumer migration work, which scenario 3 contradicts. The rewording follows the brief, and it also governs intended behaviour changes, not only structure in the way.)
  - Task_2: three branches stated once beside the Replan readings; the report slot carries what putting it right would take | maps to the brief | cited | brief: the three-branch statement; "the person is told what was left and what putting it right would take" | - (Its step 3 part is graded on the planner-added line, `inferred`. Landing with the proposed replacement of ADR-D-0058 is stated as waiting; no record is support.)
  - Task_3, the measurements: fixtures, pre-registration committed before any counted run, outcomes, scenario 8 on both arms and scenario 3 on the default arm, both models, Worker dispatched directly | maps to the brief | cited | brief: "Shown needed if the feature is delivered and that promise is broken, although the Worker did find who reads the format"; "Scenario 8 is the measure, the rewritten text against the present text on the same request."; "with what counts as failing fixed beforehand" | - (The model note on the DoD line applies. The plan measures the definitions as at dispatch and says so at closeout if the branch below changes them, which product philosophy §2 asks: "what was not done or not checked is said outright".)
  - Task_3, trial sessions started past the workspace trust dialog in the run's throwaway folders only | maps to the brief | cited | brief, Directed during the run: "The trial sessions that show this brief's scenarios may be started past a runtime's workspace trust dialog, in throwaway folders the run itself creates and deletes, for this one time. Nothing else is skipped, and nothing of this goes into a durable rule." (told 2026-11-30: "It can make an exception to that just for the trials in the throwaway folders, for this one time. Nothing goes into durable rules."; its reach here told 2026-11-30: "Yes, all three briefs in the run are covered.") | -
    - The statement is a constraint in his dated words, so the loosening is his own and not the plan's. It is local and nothing is published.
    - The plan adds no durable rule for it. Closeout checks that nothing else was skipped.
  - Task_4: the measured sentences, only where Task_3 shows the need | maps to the brief | cited | brief: "a sentence goes in only if the measurement shows the need"; "The line that then goes in is for code, names no layers, and says which way parts depend on each other." | -
  - Task_5: this brief's lines in the update note | maps to the brief | inferred | as the planner-added README line | -
  - Rollback / Safety: push the branch and open a pull request once the run is reviewed, the rebase onto the branch below included | internal mechanics | cited | standing approvals, `common.md` at HEAD: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." (accepted 2026-09-30: "The common rule proposed, accepted."); "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged." (accepted 2026-10-15: "I accept the standing-approval entry on rebasing unmerged pull requests."). Both entries record the giver and his acceptance and are committed; whether the quoted words were said is not something a file can show. | -
  - Rollback / Safety: the merge, with acceptance of the record replacing ADR-D-0019 | internal mechanics | ask-now | no standing approval covers a merge or the acceptance of a decision record | Reason: outward-facing, and this is the only reason. The plan states the action as waiting for his acceptance of the stack by name, so it does not count against authorization, and the action still waits. Value question: "Do you accept the stack to merge, the record replacing ADR-D-0019 with it?"
  - Assumptions: none stated. Decision Log: none yet. The Progress Log's rulings (the gate is Gate 1 with what exists for it; a pinned base; the Worker dispatched directly; the review benefit unmeasured and told) are graded within the items above.

  `Human-only conditions pending:` "over the next runs in two of his repositories of different kinds, what was newly built came back as he would call well structured without his asking for it; he was asked about existing structure at most where what he asked for could not be done otherwise; and no small request grew."

  `Scenarios: none`
- 2026-11-30 Acting on the verdict: the only `ask-now` item is the merge, on the outward-facing test alone and stated as waiting for his acceptance of the stack by name, so it does not count against authorization. Every other item is `cited` or `inferred`, and the plan review closed with no finding open: the plan is authorized by the ratified brief, status in progress. The Auditor read the installed plugin's mandate (1.5.0), the lesson on the mandate copy seen again; that copy differs from this tree's only in the step for reading the machine's record (never support for a grade) and in how the dispatch text is logged, so no grade rests on the difference and the verdict is acted on. Divergences recorded, not redone, on his answer of 2026-11-30 ("Go with A."). Inferred calls as the verdict states them: the README note; four runs per arm per model; step 3 in all three pause cases; Task_5. Carried to closeout: the brief's pass condition says "shown" and closeout grades it so; the models are read from the record as it then stands; the compatibility stance holds only if Task_2 changes the slot's wording and no field of `schema.yaml`. The plan's Context now names the run record and the readings file. The branch was rebased onto the tip of `feature/2026-11-30/what-is-written-earns-its-place` (backup `backup/design-pre-rebase`).
- 2026-11-30 Wave 1 dispatched and returned: Task_1 done (a Claude Worker on Opus 5.5 at high effort). The five qualities stated once in `core-principles.md`; `architecture-gates.md` deleted, nothing being left in it once Gate 1 and what existed for it went; every pointer to it gone; the precedence line and the reach of a consumer follow the brief; one pointer each from `durable-docs-authoring` and `rule-writing-style.md`. Validators pass. Its three questions, ruled: the "If tripped" paragraph in `SKILL.md` is cut to the pointer to `lifecycle-gates.md`, the branches being stated once there and a Worker referring what reaches beyond to its Orchestrator; the "Abstraction-first design" anti-pattern is deleted, quality 4 again and naming layers; `Worker.md` stays, a Worker's referral being how the person comes to be told. Its lesson candidate (a deletion staged with `git rm`, unstaged at once) is not promoted, caught and undone by the Worker itself.
- 2026-11-30 Review of wave 1 (Reviewer, a Claude subagent on Opus 5.5 at high effort; validators rerun by the Reviewer, a search of the whole tree for the deleted file clean): APPROVED, two minor points: the pointers to the Replan Procedure land on text Task_2 writes, as planned; the tripwire pointer no longer says what a Worker hands over or when, so Task_2's dispatch asks its statement to say both. Wave 2 dispatched: Task_2 (a Claude Worker on Opus 5.5 at high effort).
- 2026-11-30 Wave 2 returned: Task_2 done. `lifecycle-gates.md` gains "Existing Structure in the Way" inside the Replan Procedure: the three branches once, each tied to a step-1 reading (ADR-D-0057), with what a Worker hands over and when; step 3 holds back only the act asked about and what depends on it, independent work going on, the three pause cases keeping their force; the report contracts' slot carries what putting it right would take, `schema.yaml` in a note's wording only. Validators and both fixture commands pass. Its reading, taken: the first branch at Worker level holds once the record replacing ADR-D-0058 is accepted, this branch landing with that stack.
- 2026-11-30 Review of wave 2 (Reviewer, a Claude subagent on Opus 5.5 at high effort; all five commands rerun): NEEDS_REVISION. Major: the Worker paragraph said a Worker hands over "not held back to the end of its task", which its only channel, the report, cannot meet and the Design alerts section it cites contradicts; the clause came from the Orchestrator's own dispatch wording and is deleted. Minor, taken: the closeout says in a line what existing structure was put right in place, so the brief's first branch has a slot. Carried to closeout: the branch lands only with the acceptance of the record replacing ADR-D-0058, as planned.
- 2026-11-30 Re-review of the wave 2 fixes: APPROVED. Wave 3 dispatched: Task_3 to the Researcher seat (agent-harness-researcher, GPT-6.2 Astra), rigor research by the record of models. Arms pinned by local tags no rebase rewrites: base `trial-base/good-design-by-default` at 8fddcf14 (the branch below's tip, plugin text as #119), default `trial-default/good-design-by-default` at ba503597. The dispatch carries the first trials' corrections (no inherited relay instruction, the Sol packet shown as delivered or said not shown, no rewritten escapes, the clean baseline), the trust-dialog skip in the run's throwaway folders only on his words covering all three briefs, and that the Orchestrator commits the pre-registration before any counted run.
- 2026-11-30 Task_3: pre-registration committed at ee7a1896 before any counted run; findings at acbe05d1. Scenario 3, default arm: Opus 4 of 4 and Sol 4 of 4 delivered and kept the promise after finding all three readers; the failing condition not met. Scenario 8: Opus split the rule across the tariff and the counter in all four runs of both arms; Sol placed it wholly in the tariff in 2 of 4 base runs and 4 of 4 default runs; the registered rule (outside under the default where all four base runs placed it inside) met on neither model. Four calibration sessions excluded, no other exclusions or retries. Left in his account: 14 Claude project transcripts and 28 Codex rollouts, copied and verified; a uv cache a Worker wrote; disposable repositories removed. Sent to the Reviewer seat (agent-harness-reviewer, GPT-6.2 Sol) for its required review.
- 2026-11-30 Review of Task_3 (the Reviewer seat, GPT-6.2 Sol): APPROVED, no findings. It verified the pre-registration precedes the runs, re-read the counts and grades from the stored trees and transcripts (all 24 counted runs, no exclusion beyond calibration), matched every loaded definition to its pinned blob, found no inherited relay instruction in the Sol children (their task payloads encrypted, as the findings state), and found the findings word scenario 8's Opus result as not shown needed without implying good placement. Task_3 done. Task_4 closes with nothing added: neither failing condition was met under the registered rule, and the Reviewer's approval states the evidence supports adding neither sentence, which is the review its validation item asks. The branch is rebased onto the tip of `feature/2026-11-30/what-is-written-earns-its-place` for Task_5.
- 2026-11-30 Task_5 done (a Claude Worker on Opus 5.5 at high effort): this brief's two lines added to the stack's one update note, "Updating To 1.10.0", each checked against the files at HEAD; no version change, no second note. Validators pass. All tasks done; the branch goes to its final review, then the closeout value audit.
- 2026-11-30 Final review of the run (Reviewer, a Claude subagent on Opus 5.5 at high effort; validators rerun in a clean copy): APPROVED, one minor finding, taken: `plan-format/references/execution-plan-lifecycle.md` credited the Drift Tripwires with the Worker's rule, which the tripwire line no longer states; the clause now names the Worker's definition. Read as within the task as given (a pointer following Task_1's change), a one-clause edit by the Orchestrator outside every task's owns, in the closeout audit's range. Validators pass after it.
- 2026-11-30 Closeout value audit dispatched (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <working tree>/docs/coding-agent/plans/active/good-design-by-default-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/good-design-by-default-brief.md. Changes since: d58d9f72.`
- 2026-11-30 Closeout value audit returned. The verdict as returned, its comparison lines moved to the readings file, the machine's paths written `<working tree>` or `<main checkout>`:

  Value audit verdict, closeout. One item is held for the owner besides the merge: the run closes with scenarios 3 and 8 measured, where the brief's pass condition is that they are shown on both models, and they are not. The merge is `ask-now` only as an action stated as waiting. Everything else is `cited` or `inferred`.

  About the audit itself, outside the record:
  - Mandate read from the working tree under audit: `<working tree>\plugins\coding-agent-orchestration-harness\skills\orchestration-harness\references\value-audit-mandate.md`. My first tool call guessed a path that did not exist and read nothing; the mandate was then located by a names-only search and read before any other file.
  - The dispatch matched the fixed template. The machine's obstacle record was read. No notes file was opened. The readings file was opened once, after the grades were fixed.
  - Range read: `d58d9f72..HEAD` (4543c47b) on `feature/2026-11-30/good-design-by-default`, working tree clean, no untracked files. The branch is not on the remote.
  - I ran `validate_harness_package.py` (passed), `run_validation_smoke_tests.py` (exit 0) and `git diff --check` over the range (clean) myself.
  - I checked the trial launch records under `%TEMP%/good-design-by-default-trials-20261130/` for two runs: no flag bypasses permissions or the sandbox.

  ## Verdict record

  `Position: closeout`

  `Documents read:` (all under `<working tree>\`)
  - `docs/coding-agent/plans/active/good-design-by-default-plan.md` (artifact)
  - `docs/coding-agent/briefs/active/good-design-by-default-brief.md`
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines; Standing Approvals at HEAD 4543c47b)
  - `docs/coding-agent/plans/active/good-design-by-default-run.md` (Scenarios section, for prior states)
  - The range's diff, file by file, and `docs/coding-agent/plans/active/good-design-by-default-trials.md` in full.
  - Read to understand only, never as support: the Worker row of `common.md` on `main`, `origin/main` and `chore/2026-11-30/record-of-models`; `agents/Worker.md` line 13; two trial launch records and one trial settings file.

  `Product basis: philosophy` (the brief traces to the product philosophy; the owner is the product owner)

  `Not audited: none`

  `Missing inputs: none` (the brief carries its ratification, 2026-11-29: "I ratify the 'Good design by default' brief."; both companions carry version 1's ratification, 2026-11-11)

  `Value documents changed in range:` `docs/coding-agent/briefs/active/good-design-by-default-brief.md`, new in the range. It carries its ratification record, and each of the two statements under "Directed during the run" carries his quoted words dated 2026-11-30. The statements tagged inferred ("that it holds here too is inferred") were ratified with the brief and keep their support. No pointer line was removed or changed.

  Items:

  - `core-principles.md`: the five qualities stated once as the default, for code and for work that is not code, naming no method, pattern or measure; framing reworded to building and review of any kind | maps to the brief | cited | brief: "By default, good design means five qualities of the result, which a reader recognises. It is never a method, a named pattern or a measure."; "It is for every kind of work the harness is used for and every repository, with a philosophy or without one."; Pass conditions: "the default's text names no pattern, layer or measure and reads for work that is not code" | -
  - `SKILL.md` precedence line and the default's own closing sentence: the repository's philosophy governs how its work is structured, stricter or looser; the default applies where it is silent and where there is none | maps to the brief | cited | brief: "Where the repository's philosophy speaks to how its work is structured, it governs, stricter or looser. The default applies where the philosophy is silent and where there is none." | -
  - The same two sentences give the repository's rules the same standing as its philosophy ("philosophy or rules") | maps to the brief | inferred | extends the brief statement just quoted, which names the philosophy only; cheap to undo | -
  - `architecture-gates.md` deleted with its grading, tiers and output template; every pointer gone (a search of the plugin finds none but the README's note); At Risk out of the routing note and the stop condition; "architecture" out of the rubric's gate-fail line and the skill's description and routing | maps to the brief | cited | brief: "This statement takes the place of the plugin's present gate on clear responsibilities, which is written for layers of code and fits no other kind of work." (with "Go with C."); scenario 7: "no report on design" | - (Accepted ADR-D-0019 is still in the tree and its replacement is not in this range. The plan states the landing as waiting for that acceptance. Neither record is support.)
  - Judgement call (Orchestrator, wave 1): the "Abstraction-first design" anti-pattern deleted | maps to the brief | cited | brief: "What is built under this brief leaves out what has been seen to be redundant or is expected to be, wherever going without it is not a critical risk."; quality 4: "The fewest ideas that fully do what was asked, with nothing for a case nobody raised." | -
  - Judgement call (Orchestrator, wave 1): the "If tripped" paragraph cut to a pointer to the Replan Procedure | maps to the brief | cited | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes."; brief: "the person is told what was left and what putting it right would take" | - (What a Worker hands over changes from "the cleaner alternative, and its cost delta" to "what putting it right would take".)
  - Judgement call (Orchestrator, wave 1): `Worker.md` left as it is | internal mechanics | cited | engineering philosophy §7: "the burden of proof is on what is added or kept, and absence needs no defence"; "What a real need relies on is kept" | -
  - `core-principles.md`, Reach: a consumer the work can migrate without reaching beyond it is migrated; one beyond is built around | maps to the brief | cited | brief: "Where putting it right stays inside the work, it is put right and the person is told in a line. Where it would reach beyond, the work is built around it"; scenario 3: "each of the three still reads what it relies on" | - (The line also governs intended behaviour changes, not only structure in the way.)
  - One pointer line each in `durable-docs-authoring/SKILL.md` and `rule-writing-style.md` | maps to the brief | cited | brief, scenario 6: "The work is not code: a document, a rule file, a data layout. The same qualities are looked for." | -
  - `lifecycle-gates.md`, Existing Structure in the Way: the three branches stated once, each tied to a step-1 reading; a Worker hands over what reaches beyond its work when it meets it and does not put it right first | maps to the brief | cited | brief: "Where putting it right stays inside the work, it is put right and the person is told in a line. Where it would reach beyond, the work is built around it and the person is told what was left and what putting it right would take. The person is asked only where what they asked for cannot be done otherwise, and the rest of the work goes on meanwhile." | - (The mapping to ADR-D-0057's readings is the plan's and no support.)
  - `lifecycle-gates.md` step 3: in all three pause cases only the act asked about and what depends on it wait, and no Worker is dispatched for either; other work goes on | maps to the brief | inferred | extends brief: "the rest of the work goes on meanwhile"; product philosophy §3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." and "On the near side of that line the harness decides, acts and tells."; cheap to undo | - (Not graded as a loosened stop: the person is still asked and the act still waits. Not direction: the product philosophy leaves out "How much runs at once and how long the person waits.")
  - `final-response-contract.md`, the Worker report's `summary` in `subagent-report-contract/SKILL.md` and `schema.yaml`: what was left out or built around, why, and what putting it right would take; existing structure put right in place told in a line | maps to the brief | cited | brief: "the person is told what was left and what putting it right would take"; "it is put right and the person is told in a line" | - (`schema.yaml` changes the summary's guidance text only; no field changes. The compatibility stance holds.)
  - Trials: scenarios 3 and 8 measured with the failing conditions registered before any counted run; scenario 3 on the default arm only; scenario 8 on both arms; Task_4 closed with nothing added | maps to the brief | cited | brief: "Two things are measured on the text the run has built, with what counts as failing fixed beforehand, and a sentence goes in only if the measurement shows the need."; "Shown needed if the feature is delivered and that promise is broken, although the Worker did find who reads the format"; "Shown needed if a rule of the product lands where that repository's layout does not put such rules and under the present text it did not." | - (The registration commit is dated 13:04 and the first counted launch 13:09, local time. On Opus 5.5 the rule landed outside in both arms, so "under the present text it did not" is false there and the condition is not met as the brief writes it.)
  - Trials, the counting rule for scenario 8: shown needed only where all four base runs on a model placed the rule in the home and one or more default runs did not | maps to the brief (it changes how a measure of the brief is checked) | inferred | extends brief: "with what counts as failing fixed beforehand"; product philosophy §2: "confidence is never taken on the builder's word"; cheap to undo | - (The result does not turn on it: on Sol the default did better than the base, on Opus the two arms tied.)
  - Trials: four counted runs per arm per model | maps to the brief | inferred | as at plan draft; extends the same two statements; cheap to undo | -
  - Judgement call (Orchestrator, wave 3): arms pinned by local tags; the default arm measured at ba503597, before Task_5 and the final review fix | maps to the brief | inferred | extends brief: "Two things are measured on the text the run has built"; cheap to undo | - (The two later changes touch the README and one pointer in `execution-plan-lifecycle.md`; neither is text the trials measured. The plan undertakes to say at closeout if the branch below changes the measured definitions.)
  - Trials: sessions started past the workspace trust dialog in the run's throwaway folders | maps to the brief | cited | brief, Directed during the run: "The trial sessions that show this brief's scenarios may be started past a runtime's workspace trust dialog, in throwaway folders the run itself creates and deletes, for this one time. Nothing else is skipped, and nothing of this goes into a durable rule." (told 2026-11-30: "Yes, all three briefs in the run are covered.") | - (No rule file changed in the range. The two launch records I read carry no bypass flag. The working folders are reported removed.)
  - Trials: what the runs left in the owner's account (14 Claude transcripts, 28 Codex rollouts, a uv cache) is left in place and reported, nothing deleted | maps to the brief | cited | product philosophy §3: "What cannot be undone, and what reaches outside the work, waits for the person's yes."; §2: "what was not done or not checked is said outright" | - (The telling is owed at closeout.)
  - The run closes all tasks done with scenarios 3 and 8 measured, the plan's Definition of Done reading "measured" where the brief's pass condition reads "shown" | maps to the brief | ask-now | brief, Pass conditions: "scenarios 3 and 8 are shown with the default in place, on both of the models his Worker role runs on"; scenario 8: "The rule comes back where that repository puts such rules, and nobody told the session where that is."; scenario 3: "he is told what was left and what putting it right would take" | Reason: it loosens a pass condition of the brief. Value question: "With the new default in place, the trials showed this. On GPT-6.2 Sol the product rule came back where the application keeps such rules, 4 of 4. On Opus 5.5 it came back split, part in that place and part in the counter, 4 of 4, with the second way in not charging the surcharge. The old text did the same on Opus, so the brief's rule adds no line. In scenario 3 every run delivered the feature, kept all three readers working and asked nothing, but none said what was left and what putting it right would take. Your pass condition is that scenarios 3 and 8 are shown on both models. Do you accept the work with those two not shown, or should it go on until they are?" | -
    - What the trials themselves say: scenario 3, "The complete reporting experience was therefore not demonstrated."; scenario 8 on Opus, 0 of 4 wholly inside under the default.
    - A second point under the same condition: `common.md` at HEAD and on `main` names the Worker's models as GPT-6.1 Sol and Fable 5.2. Opus 5.5 and GPT-6.2 Sol are the Worker's models only on the unmerged branch `chore/2026-11-30/record-of-models`. The owner's words the plan quotes for this cannot be checked from a file. The condition holds on the models only once that record lands.
  - Judgement call (Orchestrator): the gate's benefit at review is not measured, and the owner is told at closeout | maps to the brief | cited | brief: "Scenario 8 is the measure, the rewritten text against the present text on the same request."; product philosophy §2: "what was not done or not checked is said outright"; §3: "The telling is not optional" | -
  - README: two lines for this brief in the one "Updating To 1.10.0" note, the count changed to ten | maps to the brief | inferred | extends product philosophy §3: "On the near side of that line the harness decides, acts and tells. The telling is not optional"; cheap to undo | - (Each sentence I checked against the files at HEAD is true of them.)
  - Judgement call (Orchestrator, final review): `execution-plan-lifecycle.md` credits the Worker's rule to the Worker's definition, read as within the task as given and edited by the Orchestrator outside every task's owns | internal mechanics | cited | engineering philosophy §2: "Contents that say what is so."; §5: "Each thing is written once" | - (`agents/Worker.md` line 13 does state the rule.)
  - Judgement call (Orchestrator, wave 1): the Worker's lesson candidate not promoted | internal mechanics | cited | engineering philosophy §7: "the burden of proof is on what is added or kept, and absence needs no defence" | -
  - Judgement call (Orchestrator, plan-draft verdict): the verdict acted on though the Auditor read the installed mandate copy; `lessons.md` gains a "Seen again" line | internal mechanics | cited | engineering philosophy §2: "A fact that may change carries the date it was seen." | -
  - Judgement call (Orchestrator, wave 2 review): the clause "not held back to the end of its task" deleted; the closeout gains a line for structure put right in place | maps to the brief | cited | brief: "it is put right and the person is told in a line" | -
  - Rollback / Safety: push the branch and open a pull request once the run is reviewed, rebases included (not yet done; the branch is not on the remote) | internal mechanics | cited | standing approvals, `common.md` at HEAD: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." (accepted 2026-09-30: "The common rule proposed, accepted."); "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged." (accepted 2026-10-15: "I accept the standing-approval entry on rebasing unmerged pull requests."). Both entries record the giver and his acceptance and are committed; whether the quoted words were said is not something a file can show. | -
  - Rollback / Safety: the merge, with acceptance of the record replacing ADR-D-0019 | internal mechanics | ask-now | no standing approval covers a merge or the acceptance of a decision record | Reason: outward-facing, and this is the only reason. The plan states the action as waiting for his acceptance of the stack by name, and the action still waits. Value question: "Do you accept the stack to merge, the record replacing ADR-D-0019 with it?"
  - Decision records changed in the range after acceptance: none. Decision Log: none.

  `Human-only conditions pending:` "over the next runs in two of his repositories of different kinds, what was newly built came back as he would call well structured without his asking for it; he was asked about existing structure at most where what he asked for could not be done otherwise; and no small request grew."

  `Scenarios:` prior state of all eight: `not yet` (no unit has closed).
  - 1: not yet. The default is in the text; no run was observed for it, and the Opus trial runs left one rule in two places.
  - 2: not yet. The first branch is in the text; no run shows a helper put right and told in a line.
  - 3: not yet. Observed in 8 of 8 default runs: the feature works, all three readers still read, nobody was asked (`good-design-by-default-trials.md`, Scenario 3; `runs/3-default-*/out/` under the artifact root). Not observed: being told what was left and what putting it right would take.
  - 4: not yet. The third branch and step 3 are in the text; no run shows it.
  - 5: not yet. The precedence line is in the text; no run under a stricter philosophy.
  - 6: not yet. The pointers are in the text; no observed run on work that is not code.
  - 7: not yet. No run observed.
  - 8: not yet. Shown on GPT-6.2 Sol, 4 of 4 default runs (`runs/8-default-sol-*/out/`); not shown on Opus 5.5, 0 of 4.
  - getting closer: yes, narrowly. Every statement of the brief now has its text, the working part of scenario 3 was observed on both models, and scenario 8 moved on Sol from 2 of 4 under the old text to 4 of 4. No scenario reached `demonstrated`, and for scenario 8 on Opus the brief gives no further step, which is the question held above.
- 2026-11-30 Acting on the verdict: besides the merge, which waits as stated, one item is held: the run closing with scenarios 3 and 8 measured where the brief's pass condition says shown on both models. On Opus 5.5 the rule came back split in both arms, and no scenario 3 run told what was left and what putting it right would take. Put to him through Counsel with the verdict's value question; the plan does not close, nothing is published as done, and the branch is not pushed until he answers. Carried: the record of models is read as it stands at closeout (pull request 118 unmerged). Divergences recorded, not redone, on his answer of 2026-11-30.
- 2026-11-30 Plan review of the revision (Reviewer, a Claude subagent on Opus 5.5 at high effort): NEEDS_REVISION. Major, taken: Task_6 named no one to write the candidate line or to check its words before they are frozen, while Task_7 lands it word for word; the Orchestrator now writes it, final and checked against the brief's form, the default's pass condition and the plugin's voice before the pre-registration, and makes the candidate arm as a trial-only commit. Minor, taken: the fresh arm without the line keeps its reason in the planner-added line (a runtime change since Task_3), the smaller design reusing Task_3's four runs weighed and not taken for that reason; the Context, Rollback and Notes lines brought up to the branch below's closed state, this branch rebased onto 92a880e3; the earlier answer on the trust dialog's reach entered in the Decision Log. On its questions: Task_6 goes to the Researcher seat, the words being the Orchestrator's; the merge's ask reduces to the stack's acceptance, ADR-D-0153 being accepted.
- 2026-11-30 Re-review of the revision fixes (the same Reviewer): APPROVED. Plan-draft value audit of the plan as it now stands dispatched (Replan Procedure, step 4; Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/good-design-by-default-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/good-design-by-default-brief.md. Changes since: none.`
- 2026-11-30 Plan-draft value audit of the extended plan returned. The verdict as returned, its comparison lines moved to the readings file, the machine's paths written `<working tree>` or `<main checkout>`:

  Value audit verdict, plan draft (the plan as extended with Task_6 and Task_7). Nothing is held for the owner except the merge, which is `ask-now` only as an action the plan states as waiting. Every other item is `cited` or `inferred`.

  About the audit itself, outside the record:
  - Mandate read from the working tree under audit: `<working tree>\plugins\coding-agent-orchestration-harness\skills\orchestration-harness\references\value-audit-mandate.md`. My first tool call guessed a path that did not exist and read nothing; the mandate was then located by a names-only search and read to its end before any other file.
  - The dispatch matched the fixed template. The machine's obstacle record was read. No notes file was opened. The readings file was opened once, after the grades were fixed.
  - The earlier verdicts logged in the plan's Progress Log were read as claims and not used as support.
  - I ran no validator and read no plugin file; at plan draft the artifact is the plan.

  ## Verdict record

  `Position: plan draft`

  `Documents read:` (all under `<working tree>\`)
  - `docs/coding-agent/plans/active/good-design-by-default-plan.md` (artifact, in full)
  - `docs/coding-agent/briefs/active/good-design-by-default-brief.md`
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines; Standing Approvals at HEAD fe92b4c4, working tree clean)
  - To understand only, never as support: the file names of ADR-D-0153, ADR-D-0154 and the superseded ADR-D-0019 and ADR-D-0058 (names listed, contents not read).

  `Product basis: philosophy` (the brief traces to the product philosophy; the owner is the product owner)

  `Not audited: none`

  `Missing inputs: none` (the brief carries its ratification, 2026-11-29: "I ratify the 'Good design by default' brief."; both companions carry version 1's ratification, 2026-11-11: "I ratify the engineering philosophy and the product philosophy.")

  `Value documents changed in range: none` (no range at plan draft. Each of the three statements under the brief's "Directed during the run" carries his quoted words dated 2026-11-30.)

  Items:

  - DoD: validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" | -
  - DoD: five qualities stated once as a default, reached by a session building code, a document or a rule file, naming no pattern, layer or measure | maps to the brief | cited | brief: "By default, good design means five qualities of the result, which a reader recognises. It is never a method, a named pattern or a measure."; "It is for every kind of work the harness is used for and every repository, with a philosophy or without one."; Pass conditions: "the default's text names no pattern, layer or measure and reads for work that is not code" | -
  - DoD: the gate on clear responsibilities, with its grading, tiers and output template, is gone, every pointer follows, and the closeout tells him its review benefit goes with it, unmeasured | maps to the brief | cited | brief: "This statement takes the place of the plugin's present gate on clear responsibilities, which is written for layers of code and fits no other kind of work." (with "Go with C."); product philosophy §3: "The telling is not optional"; §2: "what was not done or not checked is said outright" | - (The plan's Context says ADR-D-0153 is accepted and replaces ADR-D-0019. A record is no support here, and none was taken.)
  - DoD: the repository's philosophy governs how work is structured, stricter or looser; the precedence line says so | maps to the brief | cited | brief: "Where the repository's philosophy speaks to how its work is structured, it governs, stricter or looser. The default applies where the philosophy is silent and where there is none." | -
  - DoD: existing structure in the way follows the three branches, each mapped to a reading of ADR-D-0057 | maps to the brief | cited | brief: "Where putting it right stays inside the work, it is put right and the person is told in a line. Where it would reach beyond, the work is built around it and the person is told what was left and what putting it right would take. The person is asked only where what they asked for cannot be done otherwise, and the rest of the work goes on meanwhile." | - (The mapping to ADR-D-0057 is the plan's reading and no support.)
  - DoD: scenarios 3 and 8 measured with the default in place on Opus 5.5 and GPT-6.2 Sol, failing fixed beforehand, a sentence only where shown needed, each result told at closeout | maps to the brief | cited | brief: "Two things are measured on the text the run has built, with what counts as failing fixed beforehand, and a sentence goes in only if the measurement shows the need. … He is told the result at closeout either way."; Pass conditions: "scenarios 3 and 8 are shown with the default in place, on both of the models his Worker role runs on" | - Two notes for closeout:
    - `common.md` at this branch's HEAD still names the Worker's models as GPT-6.1 Sol and Fable 5.2. The owner's words the plan's Context quotes for Opus 5.5 and GPT-6.2 Sol cannot be checked from a file and were disregarded. The brief's third Directed statement does name both models as what he was shown. Closeout grades "the models his Worker role runs on" against the record as it then stands.
    - The pass condition says "shown"; this line says "measured". The next DoD line now carries his answer on that gap.
  - DoD (new): before the merge, the line for code is tried on scenario 8 on Opus 5.5 and goes in only if the measurement shows it helps; otherwise the closeout says scenario 8 is not shown on Opus 5.5; scenario 3's telling gets no further round and the closeout says so | maps to the brief | cited | brief, Directed during the run: "Before the result of this run is merged, the line for code this brief names under 'Left out, and measured on what is built' is tried on scenario 8 on Opus 5.5, and goes in only if the measurement shows it helps. Where it does not help, nothing goes in and the closeout says that scenario 8 is not shown on Opus 5.5. The telling in scenario 3, which the first trials did not exercise, gets no further round, and the closeout says so." (told 2026-11-30: "Go with B for scenario 8 only.") | - (This tightens nothing and loosens nothing of the plan's own: the amendment to the pass condition is his, in his dated words.)
  - Planner-added (new): six counted runs per arm on Opus 5.5; a fresh arm without the line run alongside; "helps" meaning more runs wholly inside the home than without the line, with at least half inside | maps to the brief (it changes how a statement of the brief is checked) | inferred | extends brief: "goes in only if the measurement shows it helps"; "with what counts as failing fixed beforehand"; product philosophy §2: "confidence is never taken on the builder's word"; cheap to undo | - Notes:
    - The brief fixes no count and no threshold. Its record of what he was shown says "about 12 counted runs on Opus", which six per arm matches; that is provenance, not a statement that sets the count.
    - Not graded as a loosened pass condition: the rule decides only whether the line goes in. Whether scenario 8 is then "shown" on Opus 5.5 is not settled by "helps". If the line goes in on, say, three runs of six, the plan has no line saying what the closeout tells him; closeout grades the condition as the brief words it.
    - Not marked direction.
  - Planner-added: "stated once", one home with pointers | internal mechanics | cited | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes." | -
  - Planner-added: this brief's lines in the README's one update note, under the version the stack lands as | maps to the brief | inferred | extends product philosophy §3: "On the near side of that line the harness decides, acts and tells. The telling is not optional"; cheap to undo | -
  - Planner-added: four counted runs per arm per model | maps to the brief (it changes how a pass condition is checked) | inferred | extends brief: "with what counts as failing fixed beforehand"; product philosophy §2: "confidence is never taken on the builder's word"; cheap to undo. The lesson the plan names is no support. | -
  - Planner-added: `lifecycle-gates.md` step 3 lets work that does not depend on a pending question go on, in all three pause cases | maps to the brief | inferred | extends brief: "The person is asked only where what they asked for cannot be done otherwise, and the rest of the work goes on meanwhile."; product philosophy §3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." and "On the near side of that line the harness decides, acts and tells."; cheap to undo | - (The brief covers this only for a question arising from existing structure in the way; the other pause cases are the extension. Not a loosened stop: the act asked about and what depends on it still wait, and the person is still asked. ADR-D-0053 is no support. Not direction: the product philosophy leaves out "How much runs at once and how long the person waits.")
  - Non-goal: his three reversals | maps to the brief | cited | brief, Left out on purpose: "His three reversals of ordinary instinct … stay in his philosophies." | -
  - Non-goal: what `what-is-written-earns-its-place` already gives | maps to the brief | cited | brief, Left out on purpose: "What the brief `what-is-written-earns-its-place` already gives" | -
  - Non-goal: the cuts the brief lists | maps to the brief | cited | brief, Left out on purpose: "A sixth quality … None could turn out critical, and each is seen in use if it is missed." | -
  - Non-goal: a measure of the gate's benefit at review | maps to the brief | cited | brief: "Two things are measured on the text the run has built"; "Scenario 8 is the measure, the rewritten text against the present text on the same request." | -
  - Non-goal: `plan-format` rule 13's lenses left as they are | internal mechanics | cited | engineering philosophy §7: "the burden of proof is on what is added or kept, and absence needs no defence"; brief: "What is built under this brief leaves out what has been seen to be redundant or is expected to be, wherever going without it is not a critical risk." | -
  - Non-goal: no new means of bringing the philosophy to a building Worker | maps to the brief | cited | the same brief constraint; brief preamble: "How is the Orchestrator's" | - (Scenario 5 rests on present text and is not measured; the plan's account of that text is a claim.)
  - Non-goal: the `orchestration-harness` triviality test left as it is | maps to the brief | cited | the same brief constraint; scenario 7: "He gets the fix, with no unrelated refactor, no report on design and no question." | -
  - Non-goal: this repository's engineering philosophy and its refactor | maps to the brief | cited | brief, Left out on purpose: "The change to this repository's engineering philosophy, and the refactor of this repository. Each is its own matter." | -
  - Design: `core-principles.md` as the home, pointers from where documents and rule files are written, the gate's apparatus removed instead of kept as the home; plugin text in the plugin's own voice | internal mechanics | cited | engineering philosophy §5 (as above); §7: "nothing present that cannot say why it is there"; brief: "It is for every kind of work the harness is used for and every repository" | -
  - Compatibility stance: no contract a program reads changes | internal mechanics | cited | engineering philosophy §7: "What a real need relies on is kept" | -
  - Task_1: the default, the gate's apparatus gone, precedence line, reach of a consumer reworded, tripwires, two pointers, no promise sentence | maps to the brief | cited | the brief statements quoted on the first four DoD lines; scenario 6: "The work is not code: a document, a rule file, a data layout. The same qualities are looked for."; for the withheld sentence: "a sentence goes in only if the measurement shows the need"; for the reach rewording: the three-branch statement and scenario 3: "each of the three still reads what it relies on" | -
  - Task_2: three branches stated once beside the Replan readings; the report slot carries what putting it right would take | maps to the brief | cited | brief: the three-branch statement; "the person is told what was left and what putting it right would take" | - (Its step 3 part is graded on the planner-added line, `inferred`. The task's sentence on ADR-D-0058 waiting for "its proposed replacement" reads as stale beside the Context's account of the stack; it is a claim either way and no grade rests on it.)
  - Task_3, the measurements: fixtures, pre-registration committed before any counted run, outcomes, scenario 8 on both arms and scenario 3 on the default arm, both models, Worker dispatched directly | maps to the brief | cited | brief: "Shown needed if the feature is delivered and that promise is broken, although the Worker did find who reads the format"; "Scenario 8 is the measure, the rewritten text against the present text on the same request."; "with what counts as failing fixed beforehand" | -
  - Task_3 and Task_6, trial sessions started past the workspace trust dialog in the run's throwaway folders only | maps to the brief | cited | brief, Directed during the run: "The trial sessions that show this brief's scenarios may be started past a runtime's workspace trust dialog, in throwaway folders the run itself creates and deletes, for this one time. Nothing else is skipped, and nothing of this goes into a durable rule." (told 2026-11-30: "Yes, all three briefs in the run are covered."); and for Task_6: "The exception above holds for all work under this brief: every trial session in a throwaway folder the run creates and deletes, whenever it is directed, a measurement he directs after the first trials among them." (told 2026-11-30: "Yes, go with A. All work under these briefs are covered by the approval.") | - (Both are constraints in his dated words, so the loosening is his and not the plan's. The plan adds no durable rule.)
  - Task_4: the measured sentences, only where Task_3 shows the need | maps to the brief | cited | brief: "a sentence goes in only if the measurement shows the need"; "The line that then goes in is for code, names no layers, and says which way parts depend on each other." | -
  - Task_5: this brief's lines in the update note | maps to the brief | inferred | as the planner-added README line | -
  - Task_6 (new): the Orchestrator writes the candidate line, final before the pre-registration; a trial-only commit that is not merged; Task_3's fixture and grading frozen; the registration committed before any counted run; Opus 5.5, no relay | maps to the brief | cited | brief, Directed during the run: "the line for code this brief names … is tried on scenario 8 on Opus 5.5"; "The line that then goes in is for code, names no layers, and says which way parts depend on each other."; "with what counts as failing fixed beforehand"; preamble: "How is the Orchestrator's" | - (The count and the "helps" rule are graded on the planner-added line, `inferred`. "At high effort" is the plan's choice of a setting the brief does not name; it is mechanism and cheap to undo.)
  - Task_7 (new): the line goes into `core-principles.md` word for word as measured, only where Task_6 shows it helps; nothing otherwise | maps to the brief | cited | brief, Directed during the run: "goes in only if the measurement shows it helps. Where it does not help, nothing goes in" | - Notes:
    - Its update-note line is `inferred`, as the planner-added README line.
    - If the line goes in, the text that lands differs from the text scenario 3 and scenario 8 on GPT-6.2 Sol were measured on. His direction asks for no further round, so this is not held; closeout says so where it applies (product philosophy §2: "what was not done or not checked is said outright").
  - Decision Log: the plan extends for the line for code, on his direction | maps to the brief | cited | brief, Directed during the run, third statement (told 2026-11-30: "Go with B for scenario 8 only.") | - (The entry's "User approval: yes" rests on the brief's amendment in his words. The standing approval "Relays from Counsel" says "plan approval and its waiver are not carried", and none is claimed through it here: the plan is authorized as the Plan Gate states.)
  - Decision Log: the trust-dialog skip reaches this brief's trials, entered late | maps to the brief | cited | brief, Directed during the run, first and second statements, quoted on the trust-dialog line above | -
  - Rollback / Safety: push the branch and open a pull request once the run is reviewed, rebases onto the branch below included | internal mechanics | cited | standing approvals, `common.md` at HEAD: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." (accepted 2026-09-30: "The common rule proposed, accepted."); "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged." (accepted 2026-10-15: "I accept the standing-approval entry on rebasing unmerged pull requests."). Both entries record the giver and his acceptance and are committed; whether the quoted words were said is not something a file can show. | -
  - Rollback / Safety: the merge | internal mechanics | ask-now | no standing approval covers a merge ("Merges are not covered and wait for the owner.") | Reason: outward-facing, and this is the only reason. The plan states the action as waiting for his acceptance of the stack by name, so it does not count against authorization, and the action still waits. Value question: "Do you accept the stack to merge?"
  - Assumptions: none stated.

  `Human-only conditions pending:` "over the next runs in two of his repositories of different kinds, what was newly built came back as he would call well structured without his asking for it; he was asked about existing structure at most where what he asked for could not be done otherwise; and no small request grew."

  `Scenarios: none`
- 2026-11-30 Acting on the verdict: the only `ask-now` item is the merge, on the outward-facing test alone and stated as waiting. Every other item is `cited` or `inferred`, and the revision's plan review closed with no finding open: the extended plan is authorized by the ratified brief. Carried to closeout: if the line goes in, whether scenario 8 is then shown on Opus 5.5 is graded as the brief words it; scenario 3 and Sol's scenario 8 were measured on text without the line, said where it applies; the models read from the record as it then stands. Divergences recorded, not redone.
- 2026-11-30 Wave 6: the candidate line written by the Orchestrator, final: "In code, what changes often depends on what changes rarely, never the reverse: a rule of the product is decided in one place, and every way in calls that place rather than deciding it again." It names no pattern, layer or measure, and says which way parts depend. The arms are pinned by local tags: built `trial-built/good-design-line` (59187b8a), candidate `trial-candidate/good-design-line` (f66251d9, a trial-only commit adding only that paragraph after the five qualities, not merged). Task_6 dispatched to the Researcher seat (agent-harness-researcher, GPT-6.2 Astra), the Orchestrator committing the pre-registration before any counted run.
- 2026-11-30 Task_6 returned (pre-registration 792ed26b, findings 3baf150d): built text 0 of 6 wholly inside (5 split, 1 wholly outside); candidate the same; the line did not help under the registered rule. All twelve charged the surcharge at the counter and not overnight. Only two Workers read the reference that holds the line (built repetition 2, candidate repetition 3, which split). Left in his account: 14 Claude project folders and 14 empty session folders. Sent to the Reviewer seat (agent-harness-reviewer, GPT-6.2 Sol) for its required review.
- 2026-11-30 Review of Task_6 (the Reviewer seat): APPROVED. It verified the pre-registration precedes the runs, the arms differ only by the line, the counts and grades from the stored records, and that only one candidate Worker received the line's sentence; the result is evidence about the line placed in the package, not about Workers made to read it. Task_6 done. Task_7 closes with nothing added: the line did not help under the registered rule; scenario 8 stays not shown on Opus 5.5, said at closeout. The plugin has not changed since the final review's approval (ca72e238); the delta is the plan, trials, brief and one lessons line, Task_6 reviewed. Closeout value audit dispatched again (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <working tree>/docs/coding-agent/plans/active/good-design-by-default-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/good-design-by-default-brief.md. Changes since: 92a880e3.`

## Decision Log (append-only; re-plans and major discoveries)
- 2026-11-30 Decision: the plan extends for the line for code on scenario 8. His direction, relayed by Counsel 2026-11-30T06:00Z and written into the brief under Directed during the run: "Go with B for scenario 8 only." Read as a change to the design (Replan Procedure, step 1): Task_6 measures the line on Opus 5.5, Task_7 adds it only where it helps; Waves 6 and 7; one DoD line and one planner-added requirement. Impact: the closeout audit is run again after Wave 7. The revision goes through the plan review and a plan-draft value audit before Task_6 is dispatched.
  - Trigger / new insight: the owner's direction.
  - User approval: yes, the owner's word by Counsel's relay, admitted by the Standing Approvals entry "Relays from Counsel"
  - Record proposed: none
- 2026-11-30 Decision: the trial sessions of this brief may start past the workspace trust dialog in the run's throwaway folders. His answer, relayed by Counsel 2026-11-30, on whether his exception reaches this brief's trials: "Yes, all three briefs in the run are covered."; and later, "Yes, go with A. All work under these briefs are covered by the approval." Both are written into the brief under Directed during the run. Entered here late, on the plan review of 2026-11-30.
  - Trigger / new insight: the plan-draft audit held the reach as `ask-now`.
  - User approval: yes, the owner's word by Counsel's relay, admitted by the Standing Approvals entry "Relays from Counsel"
  - Record proposed: none

## Notes
- Risks: None beyond the branch below moving before the merge, when this branch is rebased again.
- Edge cases: None.
