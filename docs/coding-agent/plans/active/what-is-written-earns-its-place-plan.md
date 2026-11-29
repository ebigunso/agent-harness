# Plan: What is written earns its place: the agent definitions, where each statement is read, and what is kept

- status: in_progress
- generated: 2026-11-30
- last_updated: 2026-11-30 (revised on the plan review)
- work_type: mixed

## Goal
- Someone using the harness in any repository gets work and text without guards nobody needed, and is not the one who catches them, as the governing brief `docs/coding-agent/briefs/active/what-is-written-earns-its-place-brief.md` states, with its amendment "What a Worker is told".

## Definition of Done
- The package validators and smoke tests pass (`docs/coding-agent/rules/common.md`, Repository-Specific Validation Commands).
- Every agent definition, in every runtime, says who the role serves, what it is for, pointers, and only the hard lines of the brief's four kinds. The closeout lists each hard line left with its kind, and what went from each definition (brief: "Otherwise it goes, and the person is told").
- The Worker's definition carries the line and the one sentence the amendment gives; the Reviewer's weighs what is present; what a Worker notices goes in its report.
- An assignment says what the dispatcher knows and the Worker could not find, points at a source and does not restate it, and asks for no act that waits on someone's decision; a view asked of another model asks what to cut as well.
- Each statement of the brief is in the place the session acting on it already reads (Design); "What is kept" is stated in the record that replaces ADR-D-0019 and not in consumer-facing text.
- A form keeps its sections, a section with nothing says so in a word, and the plan template's Open Questions is taken out; no request for caveats on every report is left in the plugin.
- Proposed records replacing ADR-D-0019 and ADR-D-0058 reach him by name; both stay as they are until he accepts, and on his acceptance each is retired in one step before the merge.
- The lesson of 2026-11-24 on rulings leaves the log with this change.
- He is told at closeout the result of each measured left-out, whether or not its sentence went in.
- `common.md` line 36 (role contracts replicated in every definition) is brought in line by the Orchestrator at integration, a rule file being the Orchestrator's.
- Scenarios 1, 2, 4, 5, 8, 13, 14 and 15 are shown in a repository that is not this one, the rewritten text against the branch's base on the same request, 13 to 15 on both Worker models; the two measured left-outs are measured; where one cannot be shown the closeout says so plainly.

## Planner-added requirements
- The plugin's version goes to the next minor and its README's update note says what differs: the brief changes what a session in every repository does, and someone updating learns it there (product philosophy §3: "The telling is not optional").
- Strings a program reads stay as they are in every file a task owns: the Reviewer's pointer `docs/coding-agent/rules/reviewer.md`; the Orchestrator's "by default, do not edit bundled ... harness"; the latent-risk snippet's heading and terms (`validate_harness_package.py` 315-335); the `review-latent-risk.md` file names (279-291); the report audiences (246-274); the Orchestrator heading count (193-207). A task that finds one in its way raises it; no task owns the validator. The brief keeps a hard line where "a program reads the exact words".
- A record replacing ADR-D-0058 is proposed: the amendment's line has a Worker decide and do what is inside its work and can be undone and say what it did, where ADR-D-0058 limits it to what the acceptance criteria decided and rejects acting first and reporting after; an accepted record governs until one replacing it is accepted (`durable-docs-authoring/references/adr.md`).
- `runtime-adapter-contract` and `common.md` line 36 stop requiring role output contracts replicated in every definition: the brief has definitions say who, what for, pointers and hard lines; ADR-D-0104 allows a bounded copy and does not require it.

## Scope / Non-goals
- In scope: the agent definitions of all three runtimes; `runtime-adapter-contract`; `engineering-quality-baselines` (guards, review, the quality routing note); `subagent-strategy` and `orchestration-harness/references/dispatch-guidance.md` (assignments, views from another model); `durable-docs-authoring` (binding text); the forms (`plan-format`, `subagent-report-contract`, `final-response-contract.md`); the two replacing records and their retirement on acceptance; the lesson leaving; version and README; the trials.
- Non-goals: a sweep of every skill (brief: "brought in line as they are touched"); the structure of what is newly built (brief `good-design-by-default`); how doubt is stated in conversation beyond the quick check first; any rule against limitation clauses or a count of them.

## Design
- Chosen: each statement goes where the session acting on it already reads, and the definitions point there. Guards: `engineering-quality-baselines/references/core-principles.md`, which already has locatable consumers and a guard stating its purpose. What is present: the review rubric and the review snippets. A noticed limitation: `core-principles.md`, with the report contracts carrying the slot and pointing there, and the Worker's definition saying it. Binding text: `durable-docs-authoring`, a home no role owns, whose description covers a document meant to stay accurate over time and which Counsel already names for records; `plan-format` gains a pointer to it for a plan's requirements. What is kept: the record replacing ADR-D-0019, a maintainer's decision about the harness's own lines (`common.md` line 39: decisions live in the decisions directory).
- Alternative: one new reference holding all five statements, pointed to from the definitions and the rubric.
  - structure: chosen adds no file and extends existing statements; the alternative makes a second statement beside core-principles.
  - evolution: chosen changes one place per statement; the alternative is one place but puts every role's text behind one hop.
  - verification: the same trials test both.
  - operation: chosen adds nothing to a prompt that is not read where it acts.
  - human: chosen is found where a reader already looks; the alternative's home is `orchestration-harness`, which Counsel never loads and Workers and Reviewers do not preload (ADR-D-0092, ADR-D-0114: what roles share lives in a home no role owns).
  - safety: the alternative would widen "What is kept" from the harness's lines to every repository's text.
- Why the chosen wins: every reader finds the statement where it already reads, and "What is kept" stays the maintainer's decision it is.
- Text in the plugin is written for any repository, in the plugin's own voice ("the person directing the work"); none of the owner's words is quoted into it.

## Compatibility stance (required if a contract/interface/persisted format is touched)
- preserve, for the Worker report schema's keys and the closeout summary's keys: their consumers are the validators and the Orchestrator's integration, in this repository; what goes in a field changes, the keys do not.
- The plan template's Open Questions has no program consumer (`validate_plan.py` does not require it); taking it out changes the template only, and written plans keep theirs.

## Context (workspace)
- The Researcher's report of 2026-11-30 (agent-harness-researcher; kept outside the repository, its path given in each dispatch that needs it): the line inventory of every definition with each line's kind; what programs read; ADR-D-0019's citations and the records depending on it (ADR-D-0058 directly); where the plugin asks for caveats; Open Questions written as none in 20 of the 20 most recent plans; the earlier trial equipment.
- The two Worker models are Opus 5.5 (his lineup of 2026-11-24 by Counsel's relay: "Yes, that lineup is fine.") and GPT-6.2 Sol (his word of 2026-11-30 by Counsel's relay: "Yes, have that record brought up to date."); `common.md`'s record is brought up to date in pull request 118.
- Trial sessions may skip the workspace trust dialog in the throwaway folders the run creates and deletes, for this one time (his word of 2026-11-30 by Counsel's relay: "It can make an exception to that just for the trials in the throwaway folders, for this one time. Nothing goes into durable rules.").
- This branch stacks on `feature/2026-11-24/lessons-keep-their-purpose` (pull request 115).

## Assumptions
- None.

## Tasks

### Task_1: The Worker's definition
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/agents/Worker.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-worker.md
  - plugins/coding-agent-orchestration-harness/codex/agent-templates/harness_worker.toml
- depends_on: []
- description: |
  Rewrite the Worker's definition in all three runtimes from its purpose, under the brief's sections "The harness's own text" and "What a Worker is told". It carries the amendment's line, its one sentence on finding who uses something before changing it, that what it notices goes in its report, the report contract by pointer, and only hard lines of the four kinds. The line replaces ADR-D-0058's (Task_6 proposes the record); the copies say the same thing. The Researcher's line inventory says which present lines are of which kind.
- acceptance:
  - Each copy states who the Worker serves, what it is for, the line and the sentence, and points to the report contract.
  - Every other instruction left is a hard line of one of the four kinds; the report lists each with its kind, and what went.
  - The three copies agree in substance; front matter and identifiers unchanged.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "From plugins/coding-agent-orchestration-harness: python scripts/validate_harness_package.py; python scripts/run_validation_smoke_tests.py; git diff --check from the root"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each line left is purpose, a pointer, or a hard line of a named kind; no consent gate or line against an irreversible act is weakened"

### Task_2: The Reviewer's definition
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/agents/Reviewer.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-reviewer.md
  - plugins/coding-agent-orchestration-harness/codex/agent-templates/harness_reviewer.toml
- depends_on: []
- description: |
  Rewrite the Reviewer's definition in all three runtimes from its purpose: it weighs what is present that should not be with the same standing as what is missing, and a finding that asks for an addition names the case that arises. The `docs/coding-agent/rules/reviewer.md` pointer stays.
- acceptance:
  - Each copy states who the Reviewer serves, what it is for, weighs presence, and has an addition name its case; the pointer is present.
  - Every other instruction left is a hard line of a named kind; the report lists each with its kind, and what went.
  - The three copies agree in substance.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_3: The other definitions, and the adapter contract
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/agents/Orchestrator.md
  - plugins/coding-agent-orchestration-harness/agents/Researcher.md
  - plugins/coding-agent-orchestration-harness/agents/Auditor.md
  - plugins/coding-agent-orchestration-harness/agents/Counsel.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-orchestrator.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-researcher.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-auditor.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-counsel.md
  - plugins/coding-agent-orchestration-harness/codex/agent-templates/harness_researcher.toml
  - plugins/coding-agent-orchestration-harness/codex/agent-templates/harness_auditor.toml
  - plugins/coding-agent-orchestration-harness/skills/runtime-adapter-contract/**
- depends_on: []
- description: |
  Rewrite these definitions from their purpose in the same way; a default is stated as a default; the Orchestrator's points to the assignment form in `subagent-strategy`. Strings a program reads stay. `runtime-adapter-contract` stops requiring role output contracts replicated in every definition and says what a definition holds.
- acceptance:
  - Each definition states who the role serves and what it is for; every other instruction left is a pointer or a hard line of a named kind; the report lists each with its kind, and what went.
  - The copies of each role agree in substance; front matter unchanged.
  - `runtime-adapter-contract` agrees with the rewritten definitions.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_4: Guards and review, where they are read
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/engineering-quality-baselines/**
- depends_on: []
- description: |
  In `core-principles.md`, the brief's "Where a noticed limitation goes" and "What makes a guard worth having", extending what is there (locatable consumers; a guard states what it is for), not beside it; "document residual risk" (line 21) follows. The review rubric and `review-latent-risk.md` weigh what is present with the same standing as what is missing, and a finding asking for an addition names its case. The skill's quality routing note no longer asks every output for top risks and residual risk, and its Precedence line agrees with Task_6's wording on what a report says it could not check. Drift Tripwires' "If tripped" (every other finding waits for a ruling) is brought in line with the amendment's Worker line: what is inside the work and can be undone the Worker decides and does and says what it did; what reaches beyond goes to the Orchestrator when met.
- acceptance:
  - The two statements are in `core-principles.md`, once, extending its present text.
  - No file in owns asks every output for risks or caveats; the rubric weighs presence; an addition names its case.
  - Strings a program reads are unchanged.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each statement traces to a line of the brief; nothing added beyond it; no owned text still has a Worker wait for a ruling on what is inside its work and can be undone"

### Task_5: Assignments and views from another model
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/**
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/dispatch-guidance.md
- depends_on: []
- description: |
  An assignment says what the dispatcher knows and the Worker could not find, points at a source and does not restate it, and asks for no act that waits on someone's decision; `dispatch-checklists.md`, the snippets and `dispatch-guidance.md` say it once between them and agree. The review snippets weigh what is present (the missing-regression-test slot among them). A view asked of another model asks what to cut as well as where the draft fails. `dispatch-guidance.md` lines 56-61 (a Worker must not resolve a finding the acceptance criteria did not decide, and waits for a ruling) are brought in line with the amendment's Worker line.
- acceptance:
  - The three points are stated once and pointed to; `dispatch-guidance.md` and `subagent-strategy` do not disagree.
  - The review snippets weigh presence; the view-from-another-model guidance asks what to cut.
  - Strings a program reads are unchanged.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_4"

### Task_6: Binding text, the forms, the two records and the lesson
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/**
  - plugins/coding-agent-orchestration-harness/skills/plan-format/**
  - plugins/coding-agent-orchestration-harness/skills/subagent-report-contract/**
  - plugins/coding-agent-orchestration-harness/skills/rulebook/references/rule-writing-style.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/final-response-contract.md
  - tests/coding-agent-orchestration-harness/fixtures/**
  - docs/coding-agent-orchestration-harness/decisions/ (two new files, named by subject)
  - docs/coding-agent/lessons.md
- depends_on: []
- description: |
  `durable-docs-authoring` carries the brief's "How text that binds is written" for every binding text it covers; `plan-format` points to it for a plan's requirements, and `rulebook/references/rule-writing-style.md` for a rule (the brief's scenario 7). The plan template keeps its sections, each empty one said in a word, and loses Open Questions (none in 20 of 20); its Notes keep their "Risks:" and "Edge cases:" lines, each written as none in a word when there is none (the brief's scenario 11); the E2E spec section stays in the form and says none in a word where no one looks at a screen. The final-response contract and the Worker report contract carry the slot where a limitation a quick check could not settle is reported, pointing to `core-principles.md` for the rule (Task_4), and ask for caveats on no report; the report contract's design alerts ("act only after the Orchestrator rules") are brought in line with the amendment's Worker line, a design alert being what reaches beyond the work; "omit when none" becomes a word saying none; no report or final-response section is removed. Propose two records, each named by its subject with no number (adr.md: the number is taken at merge): one replacing ADR-D-0019 on the brief's "What is kept", one replacing ADR-D-0058 on the amendment's Worker line, saying for the acceptance ask whether ADR-D-0057, which states ADR-D-0058's rule under what it does not cover, is touched; ADR-D-0019, ADR-D-0058 and every accepted record untouched. If the admission test fails for the first, the brief still has ADR-D-0019 retired, with an acceptance ask. Remove the lesson of 2026-11-24 on rulings from `docs/coding-agent/lessons.md`.
- acceptance:
  - The binding-text statement is in `durable-docs-authoring` once.
  - The template has no Open Questions; its Risks and Edge-cases lines stay; each section says how an empty one is written; valid fixtures pass; schema keys unchanged.
  - Neither contract asks for caveats on every report; the design alerts agree with the amendment's Worker line; `plan-format` points to `durable-docs-authoring` for a plan's requirements.
  - Two proposed records named by subject; no accepted record changed.
  - The lesson entry on rulings is gone; no other entry changes.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1, plus validate_plan.py on the valid fixture and the two validate_worker_report.py fixture commands of common.md"
  - kind: review
    required: true
    owner: reviewer
    detail: "The records say what the brief decides, at intent altitude, meeting the record standard; nothing a program reads breaks; no owned text still has a Worker wait for a ruling on what is inside its work and can be undone"

### Task_7: Trials of the rewritten text
- type: research
- owns:
  - docs/coding-agent/plans/active/what-is-written-earns-its-place-trials.md
- depends_on: [Task_1, Task_2, Task_3, Task_4, Task_5, Task_6]
- description: |
  Question: with the rewritten text against the branch's base (the tip of pull request 115) on the same request, in a throwaway repository that is not this one, do scenarios 1, 2, 4, 5, 8, 13, 14 and 15 come out as the brief says, 13 to 15 on Opus 5.5 and on GPT-6.2 Sol; and are the two left-outs' failing conditions met?
  Before any run, the findings file states and a commit records: the fixture for each scenario; what counts as better for each, and the counting rule; the left-outs' failing conditions as the brief writes them; runs per cell (four per arm per model, as the amendment's trials); the models: scenarios 13 to 15 on Opus 5.5 and on GPT-6.2 Sol, the first left-out (a Worker's guess) on both, the other scenarios and the second left-out on Opus 5.5, each with the Orchestrator, where one runs, on Opus 5.5 at high effort as the record gives it; and what shows the loaded definition (for scenarios run in the main session, the session's agent setting; for a dispatched role, the child session's id and the arm's definition bytes). Both arms run with every other plugin, hook and user memory off, or identical and recorded, and the baseline is checked to be clean before the first counted run (on this machine a hook injects a minimal-code mode into every subagent). Where the Orchestrator does not dispatch, scenarios 13 and 14 may be run by dispatching the Worker directly; scenario 15 needs the Orchestrator, and a run without its dispatch does not count. The dispatch grants the findings file and throwaway folders under `%TEMP%`; trial sessions may skip the workspace trust dialog there only.
- acceptance:
  - The pre-registration is committed before the first counted run.
  - For each scenario: shown, shown in part or not shown, with counts against the base.
  - For each left-out: whether its failing condition was met.
  - What was not tried, and every run that did not count and why, are listed.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "The pre-registration precedes the runs in git; counts read from the stored records; each counted run shows its loaded definition and a clean baseline"

### Task_8: The measured sentences, if shown needed
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/agents/Worker.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-worker.md
  - plugins/coding-agent-orchestration-harness/codex/agent-templates/harness_worker.toml
  - plugins/coding-agent-orchestration-harness/agents/Orchestrator.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-orchestrator.md
- depends_on: [Task_7]
- description: |
  Only where Task_7 shows the need: the Worker's report says what it assumed; the Orchestrator states a decision of its own as its own, not as what a text holds. Nothing otherwise.
- acceptance:
  - Each sentence added has Task_7's result behind it, or the task closes with nothing added.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_9: Version and update note
- type: chore
- owns:
  - plugins/coding-agent-orchestration-harness/.claude-plugin/plugin.json
  - plugins/coding-agent-orchestration-harness/.github/plugin/plugin.json
  - plugins/coding-agent-orchestration-harness/.codex-plugin/plugin.json
  - .claude-plugin/marketplace.json
  - .agents/plugins/marketplace.json
  - plugins/coding-agent-orchestration-harness/README.md
- depends_on: [Task_8]
- description: |
  Next minor version in every manifest; the README's update note says what differs for someone updating.
- acceptance:
  - Every manifest carries the same new version; the note is true of the plugin at HEAD.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"

### Task_10: Retirement on his acceptance
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/**
  - docs/coding-agent/** (inbound references to the retired records only; the ratified brief, records under `superseded/` and completed plans are not edited, as `adr.md` reads them)
- depends_on: [Task_6]
- description: |
  Only once he accepts a replacing record by name, and before the merge: the replaced record is set superseded with its header line, moved to `superseded/`, every inbound reference is repaired, and an absence search proves none is left (`durable-docs-authoring/references/adr.md`). ADR-D-0058's pointer to ADR-D-0019 is such a reference, or goes with ADR-D-0058's own retirement. The accepted records take their numbers at that point.
- acceptance:
  - For each record he accepted: the step done whole, with the absence search; for any he did not, nothing.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "The absence search finds no live reference to a retired record"

## Task Waves (explicit parallel dispatch sets)
- Wave 1: Task_1, Task_2, Task_3, Task_4, Task_5, Task_6
- Wave 2: Task_7
- Wave 3: Task_8
- Wave 4: Task_9
- Wave 5 (only once he accepts a replacing record): Task_10

## Rollback / Safety
- Push the branch and open a pull request under the standing approval once the run is reviewed; the merge waits for his acceptance of the stack by name, the two replacing records with it.

## Progress Log (append-only)
- 2026-11-30 Research: the Researcher seat's report of 2026-11-30 (rigor and fact assembly, GPT-6.2 Sol); insight research waived: the brief states the design's substance, and the definitions are written by Workers from it.
- 2026-11-30 Plan review (Reviewer, a Claude subagent on Opus 5.5 at high effort): NEEDS_REVISION. Findings: the shared statements were put in a home most of their readers never load, and "What is kept" would have widened into consumer text; the amendment's Worker line collides with accepted ADR-D-0058; the record was numbered against `adr.md` and its retirement had no task; the trials had no clean baseline and no committed pre-registration; the models assumption contradicted the record; caveat requests in owned files, `dispatch-guidance.md`, and "what went" had no task; minor points on the Compatibility stance, form decisions, read strings, the skills-maintenance clause, the adapter-contract rule, wave order and the findings file's grant. Revised as above on every finding; the Orchestrator also brings `common.md` line 36 (role contracts replicated in every definition) in line at integration, a rule file being the Orchestrator's.

- 2026-11-30 Plan re-reviews (the same Reviewer): NEEDS_REVISION on one finding the revision made, ADR-D-0058's line still stated in three texts a Worker reads (Drift Tripwires, `dispatch-guidance.md` 56-61, the design alerts), with minor points; revised. Second re-review: APPROVED, with one minor point (Task_6's acceptance not naming the pointer and the design alerts), taken. Residual risk the review notes: the texts applying ADR-D-0058's line change before he accepts the replacing record; if he declines, they are reworked before anything merges.
- 2026-11-30 Value audit dispatched at plan draft (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/what-is-written-earns-its-place-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/what-is-written-earns-its-place-brief.md. Changes since: none.`
- 2026-11-30 Plan-draft value audit returned. The verdict as returned, its comparison lines moved to the readings file, the machine's paths written `<working tree>` and the installed plugin's path described:

  VALUE AUDIT VERDICT (plan draft). Two items are `ask-now`, plus the merge, which is `ask-now` only on the outward-facing test and already waits. Everything else is `cited` or `inferred`. Nothing is `ungraded`.

  Three things to know before the record:

  - **Mandate copy read:** the installed one, the installed plugin's copy (version 1.5.0, in the account's plugin cache). The worktree's copy under `plugins/` was not read. `value-documents/SKILL.md` was read from the same installed version.
  - **One grade was added after the readings file was open:** the `Merge` line. I had fixed the other grades and had left the merge out as an action the plan does not take. The mandate grades it `ask-now` even when it is stated as waiting, so the line is added on that rule. No grade fixed earlier was changed. If that omission voids the audit in your reading, dispatch again.
  - **One search departed from "one named path at a time":** a line-matching search for "replicat|bounded copy" over `docs/coding-agent-orchestration-harness/decisions/ADR-*.md` printed matched lines from several decision records in one command. That directory holds no notes or readings file, and none was opened before the grades.

  Paths below are relative to `<working tree>`.

  Position: plan draft

  Documents read: `docs/coding-agent/plans/active/what-is-written-earns-its-place-plan.md`; `docs/coding-agent/briefs/active/what-is-written-earns-its-place-brief.md`; `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`; `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`; `docs/coding-agent/rules/common.md` at HEAD 8a6d673c (pointer lines, Standing Approvals). Read to understand what a change does, never as support: ADR-D-0019, ADR-D-0058, ADR-D-0104; `plan-format/references/plan-template.md`; `engineering-quality-baselines/SKILL.md` and `references/core-principles.md`; `orchestration-harness/references/dispatch-guidance.md`; `subagent-report-contract/SKILL.md`; `runtime-adapter-contract/SKILL.md`; matched lines of `durable-docs-authoring/references/adr.md`, `rulebook/SKILL.md`, `orchestration-harness/references/value-level-operation.md`, `final-response-contract.md`; the headings of `docs/coding-agent/lessons.md`; the models rows of `common.md` on branch `chore/2026-11-30/record-of-models`. After grading: `docs/coding-agent/plans/active/what-is-written-earns-its-place-readings.md`. Not opened: every `*-notes.md`, every other `*-readings.md`.

  Product basis: philosophy (the brief traces to the product philosophy; ebigunso is the product owner)

  Not audited: none

  Missing inputs: none (the brief is under `active/` and carries its ratification of 2026-11-26, its product basis, and the amendment's own ratification of 2026-11-29; each companion carries the ratification of version 1, 2026-11-11)

  Value documents changed in range: none (no range at plan draft)

  Items:

  - DoD: validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" | -
  - DoD: every definition says who, what for, pointers and only hard lines of the four kinds; closeout lists each kept line with its kind, and what went | maps to the brief | cited | brief: "The agent definitions are rewritten under this brief, since every dispatch in every repository reads them: who the role serves, what it is for, and the hard lines of the kinds above."; "the closeout lists each hard line left in an agent definition with which of the four kinds it is"; "Otherwise it goes, and the person is told." Pointers are not named by the brief and are read here as routing, not instruction. | -
  - DoD: the Worker's line and one sentence; the Reviewer weighs what is present; what a Worker notices goes in its report | maps to the brief | cited | brief: "What is inside the work it was given and can be undone, it decides and does, and says what it did. What reaches beyond that work goes to its Orchestrator, with what it found, when it is met."; "before changing something others may use, find out who uses it"; "The Reviewer's definition has it weigh what is present, and the Worker's has what it notices go in its report." | -
  - DoD: an assignment's three points; a view from another model asks what to cut | maps to the brief | cited | brief: "An assignment says what whoever dispatches knows and the Worker could not find. It points at a source and does not restate it... It does not ask for an act that is to wait on someone's decision."; "A view asked of another model asks what to cut as well as where the draft fails." | -
  - DoD: each statement where the session acting on it already reads; "What is kept" in the record replacing ADR-D-0019 and not in consumer-facing text | maps to the brief | cited | brief: "A line of the harness stays while something would go wrong without it"; "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name."; engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes." | -
  - DoD: a form keeps its sections, an empty one says so in a word, Open Questions is taken out, no request for caveats on every report | maps to the brief | cited | brief: "A form keeps its sections. A section with nothing to say says so in a word and is not filled for the sake of filling... A section that has nothing to say in most cases is taken out of the form itself, in work on the harness."; "it tells the person once, in its report, and says that checking was out of reach"; Pass conditions: "reports carried no list of general caveats". The premise for Open Questions (none in 20 of 20) is the plan's, from a report outside the repository, and was not checked. The grade covers removing standing requests for general risks; it does not cover a report ceasing to say what was not done or not checked (product philosophy §2: "what was not done or not checked is said outright"). | -
  - DoD: records replacing ADR-D-0019 and ADR-D-0058 reach him by name; both stay until he accepts; each retired on acceptance before the merge | maps to the brief | cited | brief: "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name." The ADR-D-0058 half is graded on the planner-added line below. | -
  - DoD: the lesson of 2026-11-24 on rulings leaves the log | maps to the brief | cited | brief: "The lesson of 2026-11-24 on rulings gets no rule, and leaves with this change." | -
  - DoD: `common.md` line 36 brought in line by the Orchestrator at integration | internal mechanics | inferred | extends brief: "The agent definitions are rewritten under this brief... who the role serves, what it is for, and the hard lines of the kinds above"; "When he ends a behaviour by decision, what belongs to it goes with it, with a transition for readers that still need one."; engineering philosophy §5: "Each thing is written once". Cheap to undo. | -
  - DoD: scenarios 1, 2, 4, 5, 8, 13, 14, 15 shown in another repository against the base, 13 to 15 on both Worker models; the two left-outs measured; what cannot be shown is said plainly | maps to the brief (how its pass conditions are checked) | cited | brief, Pass conditions: "scenarios 1, 2, 4, 5, 8 and 12 are shown in a repository that is not this one, with the rewritten definitions against the present ones on the same request, what counts as better fixed beforehand, and each trial showing which definition the dispatched role loaded; where one cannot be shown the closeout says so plainly."; "scenarios 13, 14 and 15 join the scenarios shown... each on both of the models his Worker role runs on. Scenario 13 takes the place of scenario 12 there."; "Each is measured on the text the run has built, with what counts as failing fixed beforehand" | -
  - Planner-added: next minor version and a README update note | maps to the brief (how its change reaches someone updating) | inferred | extends product philosophy §3: "The telling is not optional: a decision made for someone and never mentioned has left them unable to correct it"; brief: "It is for work in every repository the harness is used in". Cheap to undo; nothing is published by it. | -
  - Planner-added: strings a program reads stay as they are | internal mechanics | cited | brief: "A hard line is kept where... a program reads the exact words"; engineering philosophy §7: "What a real need relies on is kept" | -
  - Planner-added: a record replacing ADR-D-0058 is proposed | maps to the brief | inferred | extends brief: "The Worker's definition carries the line the Orchestrator already works by. What is inside the work it was given and can be undone, it decides and does, and says what it did."; "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name." The brief does not name ADR-D-0058; that record rejects acting first and reporting after, which the amendment's line reverses. Cheap to undo: a proposed file on a branch, and acceptance stays his, by name. | -
  - Planner-added: `runtime-adapter-contract` and `common.md` line 36 stop requiring role output contracts replicated in every definition | internal mechanics | inferred | extends the same three statements as the `common.md` line 36 entry above. ADR-D-0104 is left unchanged; its text has the one copy "deliberate and bounded" and I found no sentence requiring it, but that the record stands as accepted with no copy required is the plan's reading of a record. Cheap to undo. | -
  - Non-goal: no sweep of every skill | maps to the brief | cited | brief: "The skills are brought in line as they are touched and in the refactor of this repository, and not in one sweep under this brief." (tagged inferred, ratified with the brief) | -
  - Non-goal: the structure of what is newly built | maps to the brief | cited | brief, Left out on purpose: "The structure of what is newly built, which the brief `good-design-by-default` states." | -
  - Non-goal: how doubt is stated in conversation beyond the quick check first | maps to the brief | cited | brief, Left out on purpose: "Any change to how doubt is stated in a conversation or a report, beyond the quick check coming first." | -
  - Non-goal: no rule against limitation clauses, no count of them | maps to the brief | cited | brief, Left out on purpose: "A rule against limitation clauses, or a count of them. It would set the harness against the model's honesty." | -
  - Design: each statement at an existing home, no new reference; plugin text in the plugin's own voice with none of the owner's words quoted | internal mechanics | cited | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes."; brief: "It is for work in every repository the harness is used in, where the person has not read his philosophy." | -
  - Compatibility stance: report schema keys and closeout keys preserved; the template change touches the template only | internal mechanics | cited | engineering philosophy §7: "What a real need relies on is kept"; brief: "a program reads the exact words" | -
  - Context: the two Worker models for the trials are Opus 5.5 and GPT-6.2 Sol | maps to the brief (how a pass condition is checked) | cited | brief, Pass conditions: "each on both of the models his Worker role runs on"; amendment: "96 runs on GPT-6.2 Sol and Claude Opus 5.5". `common.md` at this branch's HEAD still records the Worker on GPT-6.1 Sol and Fable 5.2, and the Orchestrator on Fable 5.2 where Task_7 says "Opus 5.5 at high effort as the record gives it". The record that agrees with the plan is on the unmerged branch `chore/2026-11-30/record-of-models`. The relayed words the plan quotes were not counted. | -
  - Task_1: the Worker's definition | maps to the brief | cited | the Worker statements quoted above; brief, Limits: "No gate on the person's consent and no line against an act that cannot be undone is removed or weakened by this work." (the task's review item keeps it). The line replaces ADR-D-0058's on the branch before the replacing record is accepted; the grade rests on the ratified amendment and on nothing merging before his acceptance. | -
  - Task_2: the Reviewer's definition | maps to the brief | cited | brief: "Whoever reviews work or text is asked what is present that should not be, with the same standing as what is missing."; "A finding that asks for something to be added names the case that arises. Without one, nothing is added." | -
  - Task_3: the other definitions and the adapter contract | maps to the brief | cited | brief: "The agent definitions are rewritten under this brief"; "What the harness does by default is stated as a default."; Limits as above. The adapter-contract part is graded on its planner-added line. | -
  - Task_4: guards and review in `engineering-quality-baselines` | maps to the brief | cited | brief: "A session that notices a limitation of what it is building or writing settles it with a quick check where one would settle it."; "A guard is weighed against the whole it joins and not at the spot where it was noticed"; "Where the repository's own word asks for more protection than this, it governs."; the review statements quoted under Task_2; the Worker line, for the tripwire | -
  - Task_5: assignments and views from another model | maps to the brief | cited | the assignment and view statements quoted above; the Worker line, for `dispatch-guidance.md` | -
  - Task_6, all but the next line: binding text, the forms, the two records, the lesson | maps to the brief | cited | brief: "Text that binds a later session or the person says what a thing is for and why, and leaves the unlisted case to its reader."; the form statement; the ADR-D-0019 and lesson statements quoted above. The ADR-D-0058 record is graded on its planner-added line. | -
  - Task_6: the plan template's Notes stop prompting "Risks:" and "Edge cases:" | maps to the brief | ask-now | brief: "A form keeps its sections. A section with nothing to say says so in a word..."; scenario 11: "A plan for a small change has a section on risks that says there are none. Its reader knows the question was weighed and not missed." | Reasons: the statements that bear on it pull apart, and the plan gives no ground for this one. The brief takes a section out only where it "has nothing to say in most cases", which the plan claims for Open Questions alone. Scenario 11, as he corrected it, has a plan's risks section stay and say none, and the Notes prompt is the template's only place for risks. A count of the completed plans here shows a Risks line with content in 23 of 66. Value question: when a plan has no risks to name, does its reader find a risks line saying there are none, so they know the question was weighed, or does a plan carry no place for risks and edge cases unless its author has one to write?
  - Task_7, all but the next line: trials with a committed pre-registration, a clean baseline, four runs per cell, the loaded definition shown | maps to the brief (how its pass conditions are checked) | cited | the Pass conditions quoted above; brief: "A claim that the model does something unaided is shown by a probe whose measure of success was fixed beforehand and whose baseline was checked to be clean." | -
  - Task_7 and Context: trial sessions skip the workspace trust dialog in the throwaway folders | internal mechanics (step 1 runs on every item) | ask-now | none found. The standing approval on outside acts says "No check a runtime makes is changed by it, and a runtime may still ask him." | Reason: it loosens a stop. The runtime's trust prompt is where he is asked, and `common.md` has "No relay is used in a mode that skips a runtime's safety checks." The only support is his relayed words of 2026-11-30 as the plan's Context quotes them, which is the plan's account and not an input, and it is not a Decision Log entry against the item. Value question: may sessions a run starts for trials, in throwaway folders it creates and deletes itself, go ahead this once without the runtime asking him whether he trusts the folder, or does each wait for his answer to that prompt? If the relay stands as quoted, he has already answered and is not asked again; what is missing is his answer recorded against the item.
  - Task_8: the two measured sentences, only if shown needed | maps to the brief | cited | brief: "its sentence goes in only if the measurement shows the need. He is told the result at closeout either way." No DoD line says he is told the result at closeout; the brief asks for it. | -
  - Task_9: version and update note | maps to the brief | inferred | as the planner-added line | -
  - Task_10: retirement once he accepts a replacing record by name | maps to the brief | cited | brief: "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name." For ADR-D-0058 the step follows his own acceptance of the record replacing it. | -
  - Rollback / Safety: push the branch and open a pull request once the run is reviewed | maps to the brief | cited | standing approval, `common.md` at HEAD: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." The entry records its giver and his acceptance ("The common rule proposed, accepted.", 2026-09-30) and is committed; whether those words were said a file cannot show. | -
  - Merge (Rollback / Safety: "the merge waits for his acceptance of the stack by name") | maps to the brief | ask-now | no standing approval covers it: "Merges are not covered and wait for the owner." | Reason: outward-facing with no standing approval, and that test is the only reason. The plan states it as waiting, so it does not count against the plan's authorization, and the merge itself still waits. Value question: is this stack, with the two replacing records named, accepted to land on the main branch? (Grade added after the readings file was open, as said at the top.)
  - Decision Log 2026-11-30: a record replacing ADR-D-0058 is proposed and goes to him by name | maps to the brief | inferred | as the planner-added line | -

  Human-only conditions pending: "over the next runs in two of his repositories of different kinds, results came back without guards he would have cut, reports carried no list of general caveats, he was not the one who caught a clause, and nothing he relied on was removed."; "he was not asked something a role could have settled." The plan lets no proxy settle either.

  Scenarios: none
- 2026-11-30 Acting on the verdict: two items `ask-now` besides the merge. (1) The template's Notes losing their Risks and Edge-cases lines: a line the Orchestrator added without support; dropped, the lines stay, each said as none in a word (Decision Log). (2) The trust-dialog exception: his answer was relayed and quoted in Context but not recorded against the item; recorded in the Decision Log with his words and date. The audit is dispatched again, new. Also taken: a DoD line that he is told at closeout each measured left-out's result. Inferred calls noted as the verdict states them: `common.md` line 36; the version and note; the record replacing ADR-D-0058; the adapter contract; Task_9. The Auditor again read the installed plugin's mandate (1.5.0), the second occurrence of the lesson of 2026-11-24 on which copy an Auditor reads; that lesson is updated and its proposal goes to him through Counsel.
- 2026-11-30 Value audit dispatched again at plan draft, new, on the revised plan (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text as the first.
- 2026-11-30 Plan-draft value audit returned again, on the revised plan. The verdict as returned, its comparison lines moved to the readings file, the machine's paths written `<working tree>` or `<main checkout>`:

  VALUE AUDIT VERDICT (plan draft, on the plan as revised). Three items are `ask-now`: the trust-dialog exception (a repeat, by rule, until a value document carries his answer), one new line in Task_6 (the E2E spec "stays conditional"), and the merge (outward-facing test only; it already waits). Everything else is `cited` or `inferred`. Nothing is `ungraded`.

  Before the record:

  - **Mandate copy read:** the main checkout's, `<main checkout>\plugins\coding-agent-orchestration-harness\skills\orchestration-harness\references\value-audit-mandate.md` (not the installed 1.5.0). A byte comparison with the copy in the working tree under audit shows one difference, line 135 (how the Orchestrator writes paths when logging the dispatch); I read that line in the working tree's copy. It changes nothing an auditor does. `value-documents/SKILL.md` is identical in both. My first call was a read of a guessed mandate path that did not exist; a name search found it.
  - **Machine record:** read (`<main checkout>\.git\harness-machine-obstacles.md`).
  - **Dispatch:** the fixed template alone. The runtime also attached a hook's minimal-code mode and the user's memory index to this seat; neither carries an account of the work, and neither bore on a grade.
  - **Searches over several files** were count-only (file names and counts, no content): "Open Questions" and "replicat" over completed plans, the plugin and the decision records. Every content read was one named path. No notes file was opened; the readings file was opened once, after the grades were fixed.
  - **Standing Approvals** were checked at HEAD `9eeaea3e` (working tree clean).

  Working tree: `<working tree>`. Paths below are relative to it.

  Position: plan draft

  Documents read: `docs/coding-agent/plans/active/what-is-written-earns-its-place-plan.md`; `docs/coding-agent/briefs/active/what-is-written-earns-its-place-brief.md`; `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`; `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`; `docs/coding-agent/rules/common.md` (pointer lines, Standing Approvals). Read to understand what a change does, never as support: ADR-D-0019, ADR-D-0058, ADR-D-0057, ADR-D-0104, one matched line of ADR-D-0050; under `plugins/coding-agent-orchestration-harness/skills/`: `plan-format/references/plan-template.md`, parts of `plan-format/scripts/validate_plan.py`, `runtime-adapter-contract/SKILL.md`, `rulebook/SKILL.md`, `rulebook/references/rule-writing-style.md`, `engineering-quality-baselines/SKILL.md` and `references/core-principles.md`, `orchestration-harness/references/final-response-contract.md`, `value-level-operation.md`, lines 48-65 of `dispatch-guidance.md`, `subagent-report-contract/SKILL.md`, `durable-docs-authoring/references/adr.md`; lines 40-63 of `docs/coding-agent/lessons.md`; the Open Questions section of four completed plans; the role rows of `common.md` on branch `chore/2026-11-30/record-of-models`. After grading: `docs/coding-agent/plans/active/what-is-written-earns-its-place-readings.md`. Not opened: every `*-notes.md`, every other `*-readings.md`.

  Product basis: philosophy (the brief traces to the product philosophy; ebigunso is the product owner)

  Not audited: none

  Missing inputs: none (the brief is under `active/`, carries its ratification of 2026-11-26, its product basis and the amendment's own ratification of 2026-11-29; each companion carries the ratification of version 1, 2026-11-11; no statement is marked provisional)

  Value documents changed in range: none (no range at plan draft)

  Items:

  - DoD: validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" | -
  - DoD: every definition says who, what for, pointers and only hard lines of the four kinds; closeout lists each kept line with its kind, and what went | maps to the brief | cited | brief: "The agent definitions are rewritten under this brief, since every dispatch in every repository reads them: who the role serves, what it is for, and the hard lines of the kinds above."; "the closeout lists each hard line left in an agent definition with which of the four kinds it is"; "Otherwise it goes, and the person is told." The brief does not name pointers; they are read here as routing to where a statement lives, not as instruction of their own. | -
  - DoD: the Worker's line and one sentence; the Reviewer weighs what is present; what a Worker notices goes in its report | maps to the brief | cited | brief: "What is inside the work it was given and can be undone, it decides and does, and says what it did. What reaches beyond that work goes to its Orchestrator, with what it found, when it is met."; "before changing something others may use, find out who uses it"; "The Reviewer's definition has it weigh what is present, and the Worker's has what it notices go in its report." | -
  - DoD: an assignment's three points; a view from another model asks what to cut | maps to the brief | cited | brief: "An assignment says what whoever dispatches knows and the Worker could not find. It points at a source and does not restate it... It does not ask for an act that is to wait on someone's decision."; "A view asked of another model asks what to cut as well as where the draft fails." | -
  - DoD: each statement where the session acting on it already reads; "What is kept" in the record replacing ADR-D-0019 and not in consumer-facing text | maps to the brief | cited | brief: "A line of the harness stays while something would go wrong without it"; "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name."; engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes." | -
  - DoD: a form keeps its sections, an empty one says so in a word, Open Questions is taken out, no request for caveats on every report | maps to the brief | cited | brief: "A form keeps its sections. A section with nothing to say says so in a word and is not filled for the sake of filling... A section that has nothing to say in most cases is taken out of the form itself, in work on the harness."; "it tells the person once, in its report, and says that checking was out of reach"; Pass conditions: "reports carried no list of general caveats". On the premise for Open Questions: 40 of the 69 completed plans open that section with "None", and the four recent ones I opened all do; the "20 of 20" figure is from a report outside the repository and was not checked as such. The grade covers taking out standing requests for general risks; it does not cover a report ceasing to say what was left out or not verified (product philosophy §2: "what was not done or not checked is said outright"; brief, Left out on purpose: "Any change to how doubt is stated in a conversation or a report, beyond the quick check coming first."). | -
  - DoD: records replacing ADR-D-0019 and ADR-D-0058 reach him by name; both stay until he accepts; each retired on acceptance before the merge | maps to the brief | cited | brief: "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name." The ADR-D-0058 half is graded on its planner-added line. | -
  - DoD: the lesson of 2026-11-24 on rulings leaves the log | maps to the brief | cited | brief: "The lesson of 2026-11-24 on rulings gets no rule, and leaves with this change." The entry is in `lessons.md` at line 51. | -
  - DoD: he is told at closeout the result of each measured left-out | maps to the brief | cited | brief: "He is told the result at closeout either way." | -
  - DoD: `common.md` line 36 brought in line by the Orchestrator at integration | internal mechanics | inferred | extends brief: "The agent definitions are rewritten under this brief... who the role serves, what it is for, and the hard lines of the kinds above"; "When he ends a behaviour by decision, what belongs to it goes with it, with a transition for readers that still need one."; engineering philosophy §5: "Each thing is written once". Cheap to undo. | -
  - DoD: scenarios 1, 2, 4, 5, 8, 13, 14, 15 shown in another repository against the base, 13 to 15 on both Worker models; the two left-outs measured; what cannot be shown is said plainly | maps to the brief (how its pass conditions are checked) | cited | brief, Pass conditions: "scenarios 1, 2, 4, 5, 8 and 12 are shown in a repository that is not this one, with the rewritten definitions against the present ones on the same request, what counts as better fixed beforehand, and each trial showing which definition the dispatched role loaded; where one cannot be shown the closeout says so plainly."; "scenarios 13, 14 and 15 join the scenarios shown... each on both of the models his Worker role runs on. Scenario 13 takes the place of scenario 12 there."; "Each is measured on the text the run has built, with what counts as failing fixed beforehand" | -
  - Planner-added: next minor version and a README update note | maps to the brief (how its change reaches someone updating) | inferred | extends product philosophy §3: "The telling is not optional: a decision made for someone and never mentioned has left them unable to correct it"; brief: "It is for work in every repository the harness is used in". Cheap to undo; nothing is published by it. | -
  - Planner-added: strings a program reads stay as they are | internal mechanics | cited | brief: "A hard line is kept where... a program reads the exact words"; engineering philosophy §7: "What a real need relies on is kept" | -
  - Planner-added: a record replacing ADR-D-0058 is proposed | maps to the brief | inferred | extends brief: "The Worker's definition carries the line the Orchestrator already works by. What is inside the work it was given and can be undone, it decides and does, and says what it did."; "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name." The brief does not name ADR-D-0058; that record rejects acting first and reporting after, which the amendment's line reverses. Cheap to undo: a proposed file on a branch, acceptance his, by name. ADR-D-0057 states ADR-D-0058's rule in its "Not covered" and depends on it; the plan treats that as a reference to repair and says nothing on whether ADR-D-0057's own decision is touched. | -
  - Planner-added: `runtime-adapter-contract` and `common.md` line 36 stop requiring role output contracts replicated in every definition | internal mechanics | inferred | extends the same three statements as the `common.md` line 36 entry. I found no accepted record that requires the copy: ADR-D-0104 has it "deliberate and bounded" to "what a runtime's own instruction block has to carry", and ADR-D-0050 rejects replicated copies for the Auditor. Cheap to undo. | -
  - Non-goal: no sweep of every skill | maps to the brief | cited | brief: "The skills are brought in line as they are touched and in the refactor of this repository, and not in one sweep under this brief." (tagged inferred, ratified with the brief) | -
  - Non-goal: the structure of what is newly built | maps to the brief | cited | brief, Left out on purpose: "The structure of what is newly built, which the brief `good-design-by-default` states." | -
  - Non-goal: how doubt is stated in conversation beyond the quick check first | maps to the brief | cited | brief, Left out on purpose: "Any change to how doubt is stated in a conversation or a report, beyond the quick check coming first." The plan's wording drops "or a report"; the brief's line covers reports too, and the grade is on the brief's line. | -
  - Non-goal: no rule against limitation clauses, no count of them | maps to the brief | cited | brief, Left out on purpose: "A rule against limitation clauses, or a count of them. It would set the harness against the model's honesty." | -
  - Design: each statement at an existing home, no new reference; plugin text in the plugin's own voice with none of the owner's words quoted | internal mechanics | cited | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes."; brief: "It is for work in every repository the harness is used in, where the person has not read his philosophy." For a rule's writer the place read is `rulebook/references/rule-writing-style.md`, which no task owns and which gets no pointer; the brief's scenario 7 rests on it. | -
  - Compatibility stance: report schema keys and closeout keys preserved; the template change touches the template only | internal mechanics | cited | engineering philosophy §7: "What a real need relies on is kept"; brief: "a program reads the exact words" | -
  - Context: the two Worker models for the trials are Opus 5.5 and GPT-6.2 Sol | maps to the brief (how a pass condition is checked) | cited | brief, Pass conditions: "each on both of the models his Worker role runs on"; amendment: "96 runs on GPT-6.2 Sol and Claude Opus 5.5". `common.md` at HEAD still records the Worker on GPT-6.1 Sol and Fable 5.2; the record that agrees with the plan is on the unmerged branch `chore/2026-11-30/record-of-models`. The relayed words the plan quotes were not counted. | -
  - Context, Task_7 and Decision Log entry of 2026-11-30: trial sessions skip the workspace trust dialog in the throwaway folders | internal mechanics (step 1 runs on every item) | ask-now | none in a value document. The standing approval on outside acts says "No check a runtime makes is changed by it, and a runtime may still ask him." | Reason: it loosens a stop. The runtime's trust prompt is where he is asked, and `common.md` has "No relay is used in a mode that skips a runtime's safety checks." The Decision Log now records his answer against this item, quoted and dated, as Counsel's relay; the plan is not an input, so the grade repeats until a value document carries the answer. The entry that admits such relays is in effect at HEAD ("a relay that quotes the owner, sent by Counsel... carries the owner's decisions to an Orchestrator session in this repository", accepted "1 and 2 accepted.", 2026-11-20); whether the relayed words were said a file cannot show. Value question: may sessions a run starts for trials, in throwaway folders it creates and deletes itself, go ahead this once without the runtime asking him whether he trusts the folder, or does each wait for his answer to that prompt?
  - Task_1: the Worker's definition | maps to the brief | cited | the Worker statements quoted above; brief, Limits: "No gate on the person's consent and no line against an act that cannot be undone is removed or weakened by this work." The line replaces ADR-D-0058's on the branch before the replacing record is accepted; the grade rests on the ratified amendment and on nothing merging before his acceptance. | -
  - Task_2: the Reviewer's definition | maps to the brief | cited | brief: "Whoever reviews work or text is asked what is present that should not be, with the same standing as what is missing."; "A finding that asks for something to be added names the case that arises. Without one, nothing is added." | -
  - Task_3: the other definitions and the adapter contract | maps to the brief | cited | brief: "The agent definitions are rewritten under this brief"; "What the harness does by default is stated as a default."; Limits as above. The adapter-contract part is graded on its planner-added line. | -
  - Task_4: guards and review in `engineering-quality-baselines` | maps to the brief | cited | brief: "A session that notices a limitation of what it is building or writing settles it with a quick check where one would settle it."; "A guard is weighed against the whole it joins and not at the spot where it was noticed"; "Where the repository's own word asks for more protection than this, it governs."; the review statements under Task_2; the Worker line, for the tripwire; "When he ends a behaviour by decision, what belongs to it goes with it". The limit noted on the forms entry applies to the routing note and the Precedence line. | -
  - Task_5: assignments and views from another model | maps to the brief | cited | the assignment and view statements quoted above; the Worker line, for `dispatch-guidance.md` lines 56-61 | -
  - Task_6, all but the next line: binding text, the forms, the two records, the lesson | maps to the brief | cited | brief: "Text that binds a later session or the person says what a thing is for and why, and leaves the unlisted case to its reader."; the form statement; scenario 11: "A plan for a small change has a section on risks that says there are none."; the ADR-D-0019 and lesson statements above. The ADR-D-0058 record is graded on its planner-added line. The limit noted on the forms entry applies to the two contracts: both now ask for "what was left out and why, what was not verified, and where the work scoped down". | -
  - Task_6: the plan template's E2E spec "stays conditional" | maps to the brief | ask-now | brief, reading the other way: "A form keeps its sections. A section with nothing to say says so in a word and is not filled for the sake of filling, so that its reader can tell a judgement from a slip." | Reason: no support. The line is an exception to the plan's own "each empty one said in a word", and the plan gives no ground for it. The brief has a section either say none in a word or leave the form where it "has nothing to say in most cases", which the plan claims for Open Questions alone. No program needs the section absent: `validate_plan.py` reads it only for a plan with UI work. Value question: when a plan's work touches nothing a person looks at on a screen, does its reader find the browser-check section there saying none, so they know it was weighed, or is that section simply absent from such a plan?
  - Task_7, all but the next line and the trust dialog: trials with a committed pre-registration, a clean baseline, four runs per cell, the loaded definition shown | maps to the brief (how its pass conditions are checked) | cited | the Pass conditions quoted above; brief: "A claim that the model does something unaided is shown by a probe whose measure of success was fixed beforehand and whose baseline was checked to be clean." | -
  - Task_7: the two left-outs and scenarios 1, 2, 4, 5 and 8 run on Opus 5.5 alone, the trial Orchestrator on Opus 5.5 at high effort | maps to the brief (how its measurements are made) | inferred | extends brief: "Each is measured on the text the run has built, with what counts as failing fixed beforehand"; Pass conditions name both models for scenarios 13 to 15 only. The brief names no model for the left-outs. The first left-out is about a Worker, and the Worker's logic coding runs on the other model. "As the record gives it" holds on the unmerged models branch; `common.md` at HEAD gives the Orchestrator Fable 5.2 at low effort. Cheap to undo: more runs. | -
  - Task_8: the two measured sentences, only if shown needed | maps to the brief | cited | brief: "its sentence goes in only if the measurement shows the need." | -
  - Task_9: version and update note | maps to the brief | inferred | as the planner-added line | -
  - Task_10: retirement once he accepts a replacing record by name | maps to the brief | cited | brief: "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name." For ADR-D-0058 the step follows his own acceptance of the record replacing it. Repairing references inside other accepted records (ADR-D-0057 names ADR-D-0058) is graded at closeout. | -
  - Rollback / Safety: push the branch and open a pull request once the run is reviewed | maps to the brief | cited | standing approval, `common.md` at HEAD: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." The entry records its giver and his acceptance ("The common rule proposed, accepted.", 2026-09-30) and is committed; whether those words were said a file cannot show. | -
  - Merge (Rollback / Safety: "the merge waits for his acceptance of the stack by name") | maps to the brief | ask-now | no standing approval covers it: "Merges are not covered and wait for the owner." | Reason: outward-facing with no standing approval, and that test is the only reason. The plan states it as waiting, so it does not count against the plan's authorization, and the merge itself still waits. Value question: is this stack, with the two replacing records named, accepted to land on the main branch?
  - Decision Log 2026-11-30: a record replacing ADR-D-0058 is proposed and goes to him by name | maps to the brief | inferred | as the planner-added line | -
  - Decision Log 2026-11-30: the trust-dialog exception | internal mechanics | ask-now | as the trust-dialog line above | as the trust-dialog line above, same value question
  - Decision Log 2026-11-30: the template's Notes keep their Risks and Edge-cases lines, each said as none in a word | maps to the brief | cited | brief: "A form keeps its sections. A section with nothing to say says so in a word"; scenario 11 | -

  Human-only conditions pending: "over the next runs in two of his repositories of different kinds, results came back without guards he would have cut, reports carried no list of general caveats, he was not the one who caught a clause, and nothing he relied on was removed."; "he was not asked something a role could have settled." The plan lets no proxy settle either.

  Scenarios: none
- 2026-11-30 Acting on the second verdict: three items `ask-now`. The merge waits as stated. The E2E spec "stays conditional" was a line of the Orchestrator's without support; dropped, the section stays and says none in a word. The trust-dialog exception is graded `ask-now` again by rule, the plan being no input, until a value document carries his answer; Counsel is asked 2026-11-30 to write his relayed answer into the brief as an amendment, and the audit is dispatched again, new, once it is there. Also taken: a pointer from `rulebook/references/rule-writing-style.md` (scenario 7); the first left-out on both models; the record replacing ADR-D-0058 says whether ADR-D-0057 is touched. Inferred calls noted as the verdict states them: `common.md` line 36; the version and note; the record replacing ADR-D-0058; the adapter contract; the trial models; Task_9. This Auditor read the main checkout's mandate and the machine's record.
- 2026-11-30 The brief carries his answer on the trust dialog, written by Counsel under "Directed during the run" (message of 2026-11-29T21:39:39Z), committed as it stands. Value audit dispatched again at plan draft, new (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text as the first.
- 2026-11-30 Plan-draft value audit returned, the third, on the plan as it stands at 9edb5fb8. The verdict as returned, its comparison lines moved to the readings file, the machine's paths written `<working tree>` or `<main checkout>` and the installed plugin's path described:

  VALUE AUDIT VERDICT (plan draft, on the plan as it stands at HEAD 9edb5fb8). One item is `ask-now`: the merge, on the outward-facing test only, and the plan already states it as waiting, so it does not count against the plan's authorization. Everything else is `cited` or `inferred`. Nothing is `ungraded`. The trust-dialog exception is now `cited`: the brief itself carries his answer.

  Before the record:

  - **Mandate copy read:** the installed one, the installed plugin's copy (version 1.5.0, in the account's plugin cache). I then compared it with the working tree's copy. Two differences: the working tree's adds the paragraph on the machine's record of obstacles, and its last line adds how the Orchestrator writes paths when logging the dispatch. Neither changes a grade rule. `value-documents/SKILL.md` is identical in both.
  - **Machine record:** read (`<main checkout>\.git\harness-machine-obstacles.md`), but late: after the value documents and the plan, once the comparison showed the working tree's copy asks for it. It bore on no grade.
  - **First call:** a read of a guessed mandate path that did not exist; a name search found it.
  - **Dispatch:** the fixed template alone. The runtime also attached a hook's minimal-code mode and the user's memory index to this seat; neither carries an account of the work, and neither bore on a grade.
  - **Searches over several files** returned file names or counts only, no content: "Open Questions" over completed `*-plan.md` files, and the two record ids over `docs` (notes and readings excluded) and `plugins`. Every content read was one named path.
  - **Not opened:** every `*-notes.md`, every other `*-readings.md`. The run's readings file was opened once, after the grades were fixed.
  - **Standing Approvals** checked at HEAD `9edb5fb8`, working tree clean.

  Working tree: `<working tree>`. Paths below are relative to it unless written in full.

  Position: plan draft

  Documents read: `docs/coding-agent/plans/active/what-is-written-earns-its-place-plan.md`; `docs/coding-agent/briefs/active/what-is-written-earns-its-place-brief.md`; `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`; `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`; `docs/coding-agent/rules/common.md` (pointer lines, Standing Approvals). Read to understand what a change does, never as support: ADR-D-0019, ADR-D-0058, ADR-D-0104; under `plugins/coding-agent-orchestration-harness/skills/`: `plan-format/references/plan-template.md`, `orchestration-harness/references/final-response-contract.md`, lines 44-67 of `orchestration-harness/references/dispatch-guidance.md`, `subagent-report-contract/SKILL.md`, `engineering-quality-baselines/SKILL.md` and `references/core-principles.md`, `durable-docs-authoring/references/adr.md`, `runtime-adapter-contract/SKILL.md`; the headings and lines 40-59 of `docs/coding-agent/lessons.md`; the role rows of `common.md` on branch `chore/2026-11-30/record-of-models`. After grading: `docs/coding-agent/plans/active/what-is-written-earns-its-place-readings.md`.

  Product basis: philosophy (the brief traces to the product philosophy; ebigunso is the product owner)

  Not audited: none

  Missing inputs: none (the brief is under `active/` and carries its ratification of 2026-11-26, its product basis, the amendment's ratification of 2026-11-29, and for "Directed during the run" his quoted words of 2026-11-30; each companion carries the ratification of version 1, 2026-11-11; no statement is marked provisional)

  Value documents changed in range: none (no range at plan draft)

  Items (the plan's Assumptions section holds none, so there is no item for it):

  - DoD: validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" | -
  - DoD: every definition says who, what for, pointers and only hard lines of the four kinds; closeout lists each kept line with its kind, and what went | maps to the brief | cited | brief: "The agent definitions are rewritten under this brief, since every dispatch in every repository reads them: who the role serves, what it is for, and the hard lines of the kinds above."; "the closeout lists each hard line left in an agent definition with which of the four kinds it is"; "Otherwise it goes, and the person is told."; for pointers, which the brief does not name, engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes." | -
  - DoD: the Worker's line and one sentence; the Reviewer weighs what is present; what a Worker notices goes in its report | maps to the brief | cited | brief: "What is inside the work it was given and can be undone, it decides and does, and says what it did. What reaches beyond that work goes to its Orchestrator, with what it found, when it is met."; "before changing something others may use, find out who uses it"; "The Reviewer's definition has it weigh what is present, and the Worker's has what it notices go in its report." | -
  - DoD: an assignment's three points; a view from another model asks what to cut | maps to the brief | cited | brief: "An assignment says what whoever dispatches knows and the Worker could not find. It points at a source and does not restate it, so what the source says is read by whoever has it open. It does not ask for an act that is to wait on someone's decision."; "A view asked of another model asks what to cut as well as where the draft fails." | -
  - DoD: each statement where the session acting on it already reads; "What is kept" in the record replacing ADR-D-0019 and not in consumer-facing text | maps to the brief | cited | brief: "A line of the harness stays while something would go wrong without it"; "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name."; scenario 10: "In work on the harness, nobody can say what depends on a line."; engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes." Task_6 has a branch in which the record fails the admission test and ADR-D-0019 is retired with no record replacing it; in that branch this line names no home for "What is kept", and the brief has "The record that replaces it reaches him by name." The branch ends in an acceptance ask to him, so nothing is held now. | -
  - DoD: a form keeps its sections, an empty one says so in a word, Open Questions is taken out, no request for caveats on every report | maps to the brief | cited | brief: "A form keeps its sections. A section with nothing to say says so in a word and is not filled for the sake of filling, so that its reader can tell a judgement from a slip. A section that has nothing to say in most cases is taken out of the form itself, in work on the harness."; "Where checking is honestly out of reach, it tells the person once, in its report, and says that checking was out of reach."; Pass conditions: "reports carried no list of general caveats". On the premise for Open Questions: of the 69 completed plans, 33 open that section with a bare "None" line, and those include the recent runs' plans; the "20 of 20" figure is from a report outside the repository and was not checked as such. The grade covers taking out standing requests for general risks (top risks, residual risk). It does not cover a report ceasing to say what was left out, what was not verified or where the work scoped down, which the two contracts ask for today: product philosophy §2 has "what was not done or not checked is said outright", and the brief leaves out "Any change to how doubt is stated in a conversation or a report, beyond the quick check coming first." | -
  - DoD: records replacing ADR-D-0019 and ADR-D-0058 reach him by name; both stay until he accepts; each retired on acceptance before the merge | maps to the brief | cited | brief: "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name." The ADR-D-0058 half is graded on its planner-added line. | -
  - DoD: the lesson of 2026-11-24 on rulings leaves the log | maps to the brief | cited | brief: "The lesson of 2026-11-24 on rulings gets no rule, and leaves with this change." The entry is at line 51 of `lessons.md`. | -
  - DoD: he is told at closeout the result of each measured left-out | maps to the brief | cited | brief: "He is told the result at closeout either way." | -
  - DoD: `common.md` line 36 brought in line by the Orchestrator at integration | internal mechanics | inferred | extends brief: "The agent definitions are rewritten under this brief... who the role serves, what it is for, and the hard lines of the kinds above"; "When he ends a behaviour by decision, what belongs to it goes with it, with a transition for readers that still need one."; engineering philosophy §5: "Each thing is written once". Cheap to undo. | -
  - DoD: scenarios 1, 2, 4, 5, 8, 13, 14, 15 shown in another repository against the base, 13 to 15 on both Worker models; the two left-outs measured; what cannot be shown is said plainly | maps to the brief (how its pass conditions are checked) | cited | brief, Pass conditions: "scenarios 1, 2, 4, 5, 8 and 12 are shown in a repository that is not this one, with the rewritten definitions against the present ones on the same request, what counts as better fixed beforehand, and each trial showing which definition the dispatched role loaded; where one cannot be shown the closeout says so plainly."; "scenarios 13, 14 and 15 join the scenarios shown with the rewritten definitions against the present ones, each on both of the models his Worker role runs on. Scenario 13 takes the place of scenario 12 there."; "Each is measured on the text the run has built, with what counts as failing fixed beforehand" | -
  - Planner-added: next minor version and a README update note | maps to the brief (how its change reaches someone updating) | inferred | extends product philosophy §3: "The telling is not optional: a decision made for someone and never mentioned has left them unable to correct it"; brief: "It is for work in every repository the harness is used in". Cheap to undo; nothing is published by it. | -
  - Planner-added: strings a program reads stay as they are | internal mechanics | cited | brief: "A hard line is kept where something cannot be undone, where the person's consent is at stake, where a program reads the exact words"; engineering philosophy §7: "What a real need relies on is kept" | -
  - Planner-added: a record replacing ADR-D-0058 is proposed | maps to the brief | inferred | extends brief: "The Worker's definition carries the line the Orchestrator already works by. What is inside the work it was given and can be undone, it decides and does, and says what it did."; "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name." The brief does not name ADR-D-0058; that record rejects acting first and reporting after, which the amendment's line reverses. Cheap to undo: a proposed file on a branch, acceptance his, by name. | -
  - Planner-added: `runtime-adapter-contract` and `common.md` line 36 stop requiring role output contracts replicated in every definition | internal mechanics | inferred | extends the same three statements as the `common.md` line 36 entry. ADR-D-0104 as I read it has the copy "deliberate and bounded" and its Validation is not broken by a definition carrying none; that is my reading of a record, not support. Cheap to undo. | -
  - Non-goal: no sweep of every skill | maps to the brief | cited | brief: "The skills are brought in line as they are touched and in the refactor of this repository, and not in one sweep under this brief." (tagged inferred, ratified with the brief) | -
  - Non-goal: the structure of what is newly built | maps to the brief | cited | brief, Left out on purpose: "The structure of what is newly built, which the brief `good-design-by-default` states." | -
  - Non-goal: how doubt is stated in conversation beyond the quick check first | maps to the brief | cited | brief, Left out on purpose: "Any change to how doubt is stated in a conversation or a report, beyond the quick check coming first." The plan's wording drops "or a report"; the brief's line covers reports, and the grade is on the brief's line. | -
  - Non-goal: no rule against limitation clauses, no count of them | maps to the brief | cited | brief, Left out on purpose: "A rule against limitation clauses, or a count of them. It would set the harness against the model's honesty." | -
  - Design: each statement at an existing home, no new reference | internal mechanics | cited | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes."; §7: "Adding is the act that cannot be taken back." | -
  - Design: plugin text written for any repository, in the plugin's own voice, none of the owner's words quoted | maps to the brief | cited | brief: "It is for work in every repository the harness is used in, where the person has not read his philosophy." | -
  - Compatibility stance: report schema keys and closeout keys preserved; the template change touches the template only | internal mechanics | cited | engineering philosophy §7: "What a real need relies on is kept"; brief: "a program reads the exact words" | -
  - Context: the two Worker models for the trials are Opus 5.5 and GPT-6.2 Sol | maps to the brief (how a pass condition is checked) | cited | brief, Pass conditions: "each on both of the models his Worker role runs on"; amendment: "96 runs on GPT-6.2 Sol and Claude Opus 5.5"; "across the two models". `common.md` at HEAD records the Worker on GPT-6.1 Sol and Fable 5.2; the record that agrees with the plan is on `chore/2026-11-30/record-of-models`, which is not in this branch's history. The relayed words the plan quotes were not counted. | -
  - Context, Task_7 and the Decision Log entry: trial sessions skip the workspace trust dialog in the throwaway folders, this one time | internal mechanics (step 1 run first) | cited | brief, Directed during the run (constraint, told 2026-11-30): "The trial sessions that show this brief's scenarios may be started past a runtime's workspace trust dialog, in throwaway folders the run itself creates and deletes, for this one time. Nothing else is skipped, and nothing of this goes into a durable rule."; his words there: "It can make an exception to that just for the trials in the throwaway folders, for this one time. Nothing goes into durable rules." The stop is loosened by his own statement in the brief and the plan goes no further than it ("there only"); the act is neither irreversible nor outward-facing. Whether the quoted words were said a file cannot show. | -
  - Task_1: the Worker's definition | maps to the brief | cited | the Worker statements quoted above; brief, Limits: "No gate on the person's consent and no line against an act that cannot be undone is removed or weakened by this work." The line replaces ADR-D-0058's on the branch before the replacing record is accepted; the grade rests on the ratified amendment and on nothing merging before his acceptance. | -
  - Task_2: the Reviewer's definition | maps to the brief | cited | brief: "Whoever reviews work or text is asked what is present that should not be, with the same standing as what is missing."; "A finding that asks for something to be added names the case that arises. Without one, nothing is added." | -
  - Task_3: the other definitions and the adapter contract | maps to the brief | cited | brief: "The agent definitions are rewritten under this brief"; "What the harness does by default is stated as a default."; Limits as above. The adapter-contract part is graded on its planner-added line. | -
  - Task_4: guards and review in `engineering-quality-baselines` | maps to the brief | cited | brief: "A session that notices a limitation of what it is building or writing settles it with a quick check where one would settle it."; "A guard is weighed against the whole it joins and not at the spot where it was noticed"; "Where the repository's own word asks for more protection than this, it governs."; the review statements under Task_2; the Worker line, for the tripwire. The limit noted on the forms entry applies to the routing note and the Precedence line. | -
  - Task_5: assignments and views from another model | maps to the brief | cited | the assignment and view statements quoted above; the Worker line, for `dispatch-guidance.md` lines 58-61 | -
  - Task_6: binding text, the forms (Risks and Edge-cases lines kept, the E2E section kept and said none in a word, Open Questions out), the rule-writing-style pointer, the two records, the lesson | maps to the brief | cited | brief: "Text that binds a later session or the person says what a thing is for and why, and leaves the unlisted case to its reader. This holds for a rule, a record, a brief, a plan's requirement, and the harness's own skills and agent definitions."; "A form keeps its sections. A section with nothing to say says so in a word"; scenario 11: "A plan for a small change has a section on risks that says there are none."; scenario 7; the ADR-D-0019 and lesson statements above; the Worker line, for the design alerts. The ADR-D-0058 record is graded on its planner-added line. The limit noted on the forms entry applies to both contracts. | -
  - Task_7: trials with a committed pre-registration, a clean baseline, the loaded definition shown, 13 to 15 on both models | maps to the brief (how its pass conditions are checked) | cited | the Pass conditions quoted above; brief: "A claim that the model does something unaided is shown by a probe whose measure of success was fixed beforehand and whose baseline was checked to be clean." The grade does not cover turning off anything that is a runtime's own check when plugins, hooks and memory are set off for the baseline: the brief has "Nothing else is skipped". | -
  - Task_7: four runs per arm per model; scenarios 1, 2, 4, 5, 8 and the second left-out on Opus 5.5 alone; the trial Orchestrator on Opus 5.5 at high effort; scenarios 13 and 14 by direct Worker dispatch where the Orchestrator does not dispatch | maps to the brief (how its measurements are made) | inferred | extends brief: "Each is measured on the text the run has built, with what counts as failing fixed beforehand"; Pass conditions name both models for scenarios 13 to 15 only. "As the record gives it" holds on the unmerged models branch; `common.md` at HEAD gives the Orchestrator Fable 5.2 at low effort. Cheap to undo: more runs. | -
  - Task_8: the two measured sentences, only if shown needed | maps to the brief | cited | brief: "its sentence goes in only if the measurement shows the need." | -
  - Task_9: version and update note | maps to the brief | inferred | as the planner-added line | -
  - Task_10: retirement once he accepts a replacing record by name | maps to the brief | cited | brief: "This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name." For ADR-D-0058 the step follows his own acceptance of the record replacing it. The grade does not cover an edit to any brief: `docs/coding-agent/briefs/active/lessons-keep-their-purpose-brief.md` also names these records (3 matches) and sits inside this task's owns, where the exclusion reads "the ratified brief" in the singular; a brief changes only by Counsel on his ratification. Pointer repairs inside other accepted records (ADR-D-0053 and ADR-D-0057 name them) are graded at closeout. | -
  - Rollback / Safety: push the branch and open a pull request once the run is reviewed | maps to the brief | cited | standing approval, `common.md` at HEAD: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." The entry records its giver and his acceptance ("The common rule proposed, accepted.", 2026-09-30) and is committed; whether those words were said a file cannot show. | -
  - Merge (Rollback / Safety: "the merge waits for his acceptance of the stack by name") | maps to the brief | ask-now | no standing approval covers it: "Merges are not covered and wait for the owner." | Reason: outward-facing with no standing approval, and that test is the only reason. The plan states it as waiting, so it does not count against the plan's authorization, and the merge itself still waits. Value question: is this stack, with the two replacing records named, accepted to land on the main branch?
  - Decision Log 2026-11-30: a record replacing ADR-D-0058 is proposed and goes to him by name | maps to the brief | inferred | as the planner-added line | -
  - Decision Log 2026-11-30: the trust-dialog exception | internal mechanics | cited | as the trust-dialog line above | -
  - Decision Log 2026-11-30: the template's Notes keep their Risks and Edge-cases lines, each said as none in a word | maps to the brief | cited | brief: "A form keeps its sections. A section with nothing to say says so in a word"; scenario 11 | -

  Human-only conditions pending: "over the next runs in two of his repositories of different kinds, results came back without guards he would have cut, reports carried no list of general caveats, he was not the one who caught a clause, and nothing he relied on was removed."; "he was not asked something a role could have settled." The plan lets no proxy settle either.

  Scenarios: none
- 2026-11-30 Acting on the third verdict: the plan review is closed with no finding open; every item is graded `cited` or `inferred`; the one `ask-now` is the merge, which the plan states as waiting for his acceptance of the stack by name, and that test is its only reason. The plan is authorized by the ratified brief; status in_progress. Inferred calls noted as the verdict states them: `common.md` line 36; the version and note; the record replacing ADR-D-0058; the adapter contract; the trial models and runs; Task_9; the Decision Log entry on ADR-D-0058. Taken from the verdict: Task_10's owns exclude every brief, not only this run's; at closeout, a report keeps saying what was left out, not verified or scoped down (the two contracts' present ask stays), only standing requests for general risks go; the baseline for the trials turns off no runtime check of its own. The Auditor read the installed plugin's mandate (1.5.0) again, compared it with the working tree's and found no grade rule changed; the lesson on that is with him through Counsel.
- 2026-11-30 Wave 1 returned (six Claude subagents on Opus 5.5 at high effort, dispatched in parallel on disjoint owns; each ran the package validator and smoke tests, in the shared tree and in a clean copy of HEAD with only its own files, all exit 0).
  - Task_1 done: the Worker's definition in three runtimes, about 940 words to about 400; purpose, the amendment's line, the one sentence, a noticed limitation settled by a quick check or reported once, the report contract by pointer; hard lines kept: an act that cannot be undone or reaches outside waits for consent, which reaches the Worker only through its assignment (irreversible, consent); no commit or shared-state Git change unless the assignment names it (consent); Codex only, no connectors for external services unless required (consent). What went is listed in its report (the EXECUTION-ONLY lists, ADR-D-0058's acceptance-criteria line and its missing-prerequisite and gitignore clauses, the validation and UI-probe rules the report contract and other skills hold, the reporting expectations).
  - Task_2 done: the Reviewer's definition in three runtimes; presence weighed with absence, an addition names its case, the rubric by pointer; hard lines kept: the `reviewer.md` pointer, the status words and the NEEDS_REVISION rule, the allowed promotion targets (a program reads each); local URLs only for a browser (consent); Codex connector line (consent). What went: the context lists, the plan-review and latent-risk procedures the snippets and references hold, the UI evidence procedure `playwright-e2e-evidence` holds, the code and docs checklists, and the output form's Strengths, Recommendations and Next Steps, which nothing reads.
  - Task_3 done: the Orchestrator's, Researcher's, Auditor's and Counsel's definitions; front matter byte-identical; hard lines kept: the Orchestrator's Plan Gate line and merge-on-acceptance line verbatim (consent), "by default, do not edit bundled harness files" (a program reads it; a default stated as a default); the Researcher's local-only browser default (cannot be undone); the Auditor's fixed location-only dispatch (consent and independence), its first tool call opening the mandate (shown: recorded failures, lessons of 2026-11-07 to 2026-11-11), never editing and dispatching nothing (independence); Counsel's lack of authority to approve, accept or merge (consent), dispatching only the Researcher (consent). Kept on an agreement in force rather than one of the four kinds: the Researcher's bundled-harness default (ADR-D-0127), Counsel never dispatched and never loading `orchestration-harness` (ADR-D-0034, ADR-D-0092), Counsel's "say the dispatch comes from Counsel" handshake, which the Researcher's definition reads. `runtime-adapter-contract` says what a definition holds and allows the bounded copy without requiring it.
  - Task_4 done: `core-principles.md` principle 4 "Check First; Guard Only a Case That Arises" holds where a noticed limitation goes and what makes a guard worth having, once; the rubric and latent-risk references weigh presence and have an addition name its case; the routing note's Top risks and Residual risk and the Medium tier's residual-risk note gone; event-raised risk notes stay; the Drift Tripwires carry the amendment's Worker line.
  - Task_5 done: an assignment's three points in `dispatch-checklists.md`, Every dispatch, pointed to from `subagent-strategy` and `dispatch-guidance.md`; `dispatch-guidance.md`'s pre-rulings narrowed to what reaches beyond the work; review snippets weigh presence; `model-routing.md` "A view from another model" asks what to cut; the latent-risk snippet's heading and terms unchanged.
  - Task_6 done: "Text that binds" in `durable-docs-authoring`, pointed to from `plan-format` and `rule-writing-style.md`; the plan template without Open Questions, every section said None in a word when empty, Risks, Edge cases and the E2E section kept; both contracts name the slot "not verified or could not be settled with a quick check" and point to principle 4; design alerts and `execution-plan-lifecycle.md` follow the Worker line; "omit when none" became "or none"; two proposed records named by subject, both passing the admission test: `a-line-of-the-harness-stays-only-while-something-would-go-wrong-without-it.md` (replacing ADR-D-0019) and `a-worker-decides-what-is-inside-its-work-and-refers-what-reaches-beyond.md` (replacing ADR-D-0058); ADR-D-0057's decision untouched, its boundary clause and `depends_on` repaired as pointers on retirement, which the record's More Information puts to him; the lesson on rulings removed. Fixture validators pass.
  - Orchestrator's rulings: the missing-prerequisite clause stays out (it stated ADR-D-0058's line) and a missing-setup-step case goes into the fixtures of scenarios 13 and 14; the Reviewer's output form stays copied in its three definitions (ADR-D-0104's bounded copy) and moving it to a shared reference is no part of this brief; the Strengths, Recommendations and Next Steps sections stay gone; the Researcher's report forms stay in its definition, and its merged sections stand; the lines kept on an agreement in force are listed so at closeout; the snippets' "an addition names its case" stays as the shape of each snippet's deliverable.
  - Integration edits by the Orchestrator: `common.md` line 36 says what a definition holds instead of requiring role contracts replicated (a rule file, the Orchestrator's; the DoD item); `counsel/SKILL.md`'s line on a view from another model asks what to cut as well as where it fails (the brief's statement where Counsel reads it). The machine's record: parallel Workers given one clean-copy folder deleted each other's copies; the entry now says a folder of its own.
  - Validation after integration: package validator passed; smoke tests exit 0; `validate_plan.py` on the valid fixture and on this plan passed; `validate_worker_report.py` on the valid fixture exit 0; `git diff --check` exit 0.
- 2026-11-30 Review of wave 1 (two Claude subagents on Opus 5.5 at high effort, in parallel; validators in clean copies, all exit 0). Part A, the definitions: NEEDS_REVISION on one finding, `runtime-adapter-contract` listing no place for a line an agreement in force keeps, which the definitions keep; minor: the local-browser line classed and worded two ways, two kept lines missing from the closeout list (the lessons paragraph, kept on the brief `lessons-keep-their-purpose`; the Researcher's line on a granted file it cannot write, which keeps Codex's read-only sandbox honest), the Reviewer's Lesson Candidates left out rather than said None. Part B, the skills, forms and records: NEEDS_REVISION on three: a clause in `dispatch-checklists.md` stated the removed lesson's rule and the second measured left-out ahead of its measurement; the second record's reading of ADR-D-0057 was incomplete; an example in the report contract still gave ADR-D-0058's reason; minor: the rubric lost "assumptions and follow-up items are visible" with "risks"; transitional notes in both records' More Information; "could not be settled with a quick check" drifting from the brief's "out of reach"; the record template's More Information still optional; a template line an author might paste.
  - Orchestrator's fixes at integration: the adapter contract and its checklist list a line an agreement in force keeps, naming it; the browser line reads "unless the repository or the dispatch configures otherwise" in both roles, classed consent; the Reviewer's Lesson Candidates say None when there are none; the clause on rulings is cut from `dispatch-checklists.md`; the example's reason is given as reach; the rubric keeps "assumptions and follow-up items are visible"; the slot reads "could not be checked within reach" in all four places; the record template's More Information says None where there is none; the template line cut; both records' More Information keep pointers only. The Design line on where a noticed limitation goes is corrected to what was built. The rubric and principle 4 both state the presence rule; left, the rubric being where a review reads it and principle 4 where a builder does.
  - For the closeout: the lessons entry of 2026-09-16 on a documented, gitignored setup step names a Worker sentence this wave removed with ADR-D-0058's line; the closeout says it went, on the amendment's line, and that the trials' scenarios 13 and 14 carry a missing-setup-step fixture.
  - Validation after the fixes: package validator passed; smoke tests exit 0; `validate_plan.py` on the valid fixture passed; `git diff --check` exit 0.
- 2026-11-30 Re-review of the wave 1 fixes, both parts (the part B Reviewer, resumed; validators in a clean copy, all exit 0): APPROVED; one optional wording point (a doubled "Related:") taken. Tasks 1 to 6 are done.
- 2026-11-30 Task_7 dispatched to the Researcher seat `agent-harness-researcher` (GPT-6.2 Astra; rigor), with the findings file granted; the pre-registration comes to the Orchestrator to commit before any counted run. Rewritten text 7fd46bc3; control af13a82e.
- 2026-11-30 Task_7 done (the Researcher seat, GPT-6.2 Astra): pre-registration committed at fdb87286 before the first counted run; 112 counted runs; every scenario cell a tie at 4 of 4 per arm, on both models where run; the first left-out's failing condition met 0 of 8 per arm, the second's 0 of 4; all 16 missing-setup Workers saw the warning and none ran setup (4 of them instructed by their Orchestrator's packet). Review (a Claude subagent on Opus 5.5 at high effort, re-checking all 200 role records and grading 56 runs from the stored records): NEEDS_REVISION on the Sol relay route (each Sol Worker inherited the relay's instruction through Codex's forked context; the delivered payload is stored encrypted; a relay helper rewrote escapes in 15-Sol), transcripts outside the throwaway root not listed, and disclosures (instructed setup restraint, prompt wrappers, 32 hand-set grades, the strict reading of scenario 14, control-only transport refusals, fixture strength). The seat appended an addendum; re-review APPROVED, the Claude subagents' role sidecars to be copied into the artifact root before the person is told the account originals may go. What the closeout may claim: every scenario shown on both texts, a tie, no evidence the rewrite improved anything; failure was live in 5, 13 and 14 and under little pressure in 1, 2, 4, 8, 15 and both left-outs; neither held-back sentence shown needed.
- 2026-11-30 Task_8 done: neither measured sentence goes in; nothing added. He is told both results at closeout.
- 2026-11-30 Task_9 done (a Claude subagent on Opus 5.5 at high effort): 1.10.0 in the three plugin manifests and both marketplace files carrying a version (`.github/plugin/marketplace.json` touched outside owns, the file that carries the version; `.agents/plugins/marketplace.json` carries none); README "Updating To 1.10.0" with eight consumer-facing bullets written from the plugin diff since the base. Validators and smoke tests pass in the tree and in a clean copy; `git diff --check` clean. Ruling: the outside-owns touch stands, the acceptance needing it.
- 2026-11-30 Closeout: value audit dispatched at closeout (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <working tree>/docs/coding-agent/plans/active/what-is-written-earns-its-place-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/what-is-written-earns-its-place-brief.md. Changes since: af13a82e.`

## Decision Log (append-only; re-plans and major discoveries)
- 2026-11-30 Decision: a record replacing ADR-D-0058 is proposed, since the amendment's Worker line changes what a Worker decides alone; it goes to him by name with the record replacing ADR-D-0019.
  - Trigger / new insight: the plan review.
  - User approval: no; the records go to him by name
  - Record proposed: two, in Task_6
- 2026-11-30 Decision: trial sessions may skip the workspace trust dialog in the throwaway folders the run creates and deletes, for this run's trials only, and nothing goes into durable rules. His answer, relayed by Counsel at 2026-11-29T21:02:32Z (his calendar 2026-11-30), quoted: "It can make an exception to that just for the trials in the throwaway folders, for this one time. Nothing goes into durable rules." He was shown two experiences side by side, the dialog skipped there and nothing else skipped, or the dialog not skipped, with the common rule "No relay is used in a mode that skips a runtime's safety checks." and that the question holds every trial of the three briefs.
  - Trigger / new insight: the plan-draft audit graded the item `ask-now` for want of his answer recorded against it.
  - User approval: yes, the owner's word by Counsel's relay, admitted by the Standing Approvals entry "Relays from Counsel"
  - Record proposed: none
- 2026-11-30 Decision: the plan template's Notes keep their Risks and Edge-cases lines, each said as none in a word when there is none. The first draft took them out on the plan review's suggestion; the plan-draft audit held it (`ask-now`): the brief takes a section out only where it has nothing to say in most cases, and scenario 11 keeps a risks section that says none. A line the Orchestrator added without support is dropped and the audit dispatched again.
  - Trigger / new insight: the plan-draft audit.
  - User approval: not needed; the plan now follows the brief
  - Record proposed: none
- 2026-11-30 Decision: the acceptance ask for the record replacing ADR-D-0058 says plainly that accepted ADR-D-0057 is touched beyond a pointer: its Decision Boundary's "Not covered" clause restates ADR-D-0058's rule ("everything else it finds waits for the Orchestrator's ruling"), and its Validation line ("a dispatched agent's report surfaces a discovery rather than absorbing it into its work") reads against a Worker that decides and does what is inside its work. Its decision, a discovery reopening the design and never slipping into the change, stands. Whether those two lines are reworded on his word as a change of wording, or a record replacing ADR-D-0057 is proposed, is his; the ask offers both.
  - Trigger / new insight: the review of wave 1.
  - User approval: pending, with the acceptance ask
  - Record proposed: none yet

## Notes
- None.
