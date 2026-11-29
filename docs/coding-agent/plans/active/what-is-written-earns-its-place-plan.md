# Plan: What is written earns its place: the agent definitions, where each statement is read, and what is kept

- status: draft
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
- Chosen: each statement goes where the session acting on it already reads, and the definitions point there. Guards: `engineering-quality-baselines/references/core-principles.md`, which already has locatable consumers and a guard stating its purpose. What is present: the review rubric and the review snippets. A noticed limitation: the report contracts and the Worker's definition. Binding text: `durable-docs-authoring`, a home no role owns, whose description covers a document meant to stay accurate over time and which Counsel already names for records; `plan-format` gains a pointer to it for a plan's requirements. What is kept: the record replacing ADR-D-0019, a maintainer's decision about the harness's own lines (`common.md` line 39: decisions live in the decisions directory).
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
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/final-response-contract.md
  - tests/coding-agent-orchestration-harness/fixtures/**
  - docs/coding-agent-orchestration-harness/decisions/ (two new files, named by subject)
  - docs/coding-agent/lessons.md
- depends_on: []
- description: |
  `durable-docs-authoring` carries the brief's "How text that binds is written" for every binding text it covers, and `plan-format` points to it for a plan's requirements. The plan template keeps its sections, each empty one said in a word, and loses Open Questions (none in 20 of 20); its Notes keep their "Risks:" and "Edge cases:" lines, each written as none in a word when there is none (the brief's scenario 11); the E2E spec stays conditional. The final-response contract and the Worker report contract carry the slot where a limitation a quick check could not settle is reported, pointing to `core-principles.md` for the rule (Task_4), and ask for caveats on no report; the report contract's design alerts ("act only after the Orchestrator rules") are brought in line with the amendment's Worker line, a design alert being what reaches beyond the work; "omit when none" becomes a word saying none; no report or final-response section is removed. Propose two records, each named by its subject with no number (adr.md: the number is taken at merge): one replacing ADR-D-0019 on the brief's "What is kept", one replacing ADR-D-0058 on the amendment's Worker line; ADR-D-0019, ADR-D-0058 and every accepted record untouched. If the admission test fails for the first, the brief still has ADR-D-0019 retired, with an acceptance ask. Remove the lesson of 2026-11-24 on rulings from `docs/coding-agent/lessons.md`.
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
  Before any run, the findings file states and a commit records: the fixture for each scenario; what counts as better for each, and the counting rule; the left-outs' failing conditions as the brief writes them; runs per cell (four per arm per model, as the amendment's trials); the models: scenarios 13 to 15 on Opus 5.5 and on GPT-6.2 Sol, the other scenarios and the left-outs on Opus 5.5, each with the Orchestrator, where one runs, on Opus 5.5 at high effort as the record gives it; and what shows the loaded definition (for scenarios run in the main session, the session's agent setting; for a dispatched role, the child session's id and the arm's definition bytes). Both arms run with every other plugin, hook and user memory off, or identical and recorded, and the baseline is checked to be clean before the first counted run (on this machine a hook injects a minimal-code mode into every subagent). Where the Orchestrator does not dispatch, scenarios 13 and 14 may be run by dispatching the Worker directly; scenario 15 needs the Orchestrator, and a run without its dispatch does not count. The dispatch grants the findings file and throwaway folders under `%TEMP%`; trial sessions may skip the workspace trust dialog there only.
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

## Notes
- None.
