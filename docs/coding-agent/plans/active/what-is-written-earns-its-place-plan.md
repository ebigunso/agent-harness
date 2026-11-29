# Plan: What is written earns its place: the agent definitions, the forms, and what is kept

- status: draft
- generated: 2026-11-30
- last_updated: 2026-11-30
- work_type: mixed

## Goal
- Someone using the harness in any repository gets work and text without guards nobody needed, and is not the one who catches them, as the governing brief `docs/coding-agent/briefs/active/what-is-written-earns-its-place-brief.md` states, with its amendment "What a Worker is told".

## Definition of Done
- The package validators and smoke tests pass (`docs/coding-agent/rules/common.md`, Repository-Specific Validation Commands).
- Every agent definition, in every runtime, says who the role serves, what it is for, and only the hard lines of the brief's four kinds; the closeout lists each hard line left with its kind.
- The Worker's definition carries the line and the one sentence the amendment gives; the Reviewer's weighs what is present; a Worker's noticed limitation goes in its report.
- An assignment says what the dispatcher knows and the Worker could not find, points at a source and does not restate it, and asks for no act that waits on someone's decision.
- Where a noticed limitation goes, what makes a guard worth having, how binding text is written, who weighs what is present and what is kept are each stated once in the plugin, where the session acting on them reads.
- A form keeps its sections; a section with nothing says so in a word; a section that has nothing in most cases is taken out of its form.
- A proposed record replacing ADR-D-0019 reaches him by name; ADR-D-0019 stays as it is until he accepts it.
- The lesson of 2026-11-24 on rulings leaves the log with this change.
- Scenarios 1, 2, 4, 5, 8, 13, 14 and 15 are shown in a repository that is not this one, the rewritten definitions against the present ones on the same request, on both models his Worker role runs on where the brief says so; the two measured left-outs are measured; where one cannot be shown the closeout says so plainly.

## Planner-added requirements
- The plugin's version goes to the next minor and its README's update note says what differs: the brief changes what a session in every repository does, and someone updating learns it there. (Product philosophy §3: "The telling is not optional".)
- Strings a program reads in a definition stay (the Reviewer's pointer `docs/coding-agent/rules/reviewer.md`, the Orchestrator's "by default, do not edit bundled ... harness"), or the program changes with them in the same task: the brief keeps a hard line where "a program reads the exact words".
- The trials record which definition each dispatched role loaded: the brief's pass condition asks it, and the earlier run's trials showed no dispatch at all in 90 streams (Researcher's report of 2026-11-30, kept outside the repository).

## Scope / Non-goals
- In scope: the agent definitions of all three runtimes; `subagent-strategy` (assignments, views from another model); the review rubric of `engineering-quality-baselines`; the forms (`plan-format` template and validator, `subagent-report-contract`, `final-response-contract.md`); where the brief's statements are stated once (see Design); the record replacing ADR-D-0019 and the plugin text that applies ADR-D-0019's invariant; the lesson leaving; version and README; the trials.
- Non-goals: a sweep of every skill (the brief: "brought in line as they are touched"); the structure of what is newly built (the brief `good-design-by-default`); how doubt is stated in conversation beyond the quick check first; any rule against limitation clauses or a count of them; ADR-D-0019's acceptance or retirement, which is his.

## Design
- Chosen: rewrite each agent definition from its purpose (who it serves, what it is for, the hard lines of the four kinds, pointers), keeping only what passes the brief's test, and state the brief's statements on guards and binding text once, in the place a session reads when it writes or reviews (a reference of `orchestration-harness`, pointed to from the definitions and the review rubric), rather than in each definition.
- Alternative: edit the present definitions line by line, striking what fails the test and adding the new statements to each definition.
  - structure: chosen keeps one statement and pointers; alternative copies the statements into sixteen files.
  - evolution: chosen makes the next change one place; alternative grows each definition, against the brief's "does not see the harness's text grow each time something went wrong".
  - verification: both are tested by the same trials; chosen is easier to compare, since the two texts differ in kind.
  - operation: chosen shortens every dispatch's prompt; alternative lengthens it.
  - human: chosen reads as a role description; alternative as a list of exceptions.
  - safety: both keep the hard lines of consent and irreversibility, checked by the closeout list.
- Why the chosen wins: the brief asks for definitions of "who the role serves, what it is for, and the hard lines", and the amendment for machinery refactored, not patched on top.

## Compatibility stance (required if a contract/interface/persisted format is touched)
- preserve, for the Worker report schema's keys and the closeout summary's keys: their consumers are the validators and the Orchestrator's integration (`wave-integration`), all in this repository; what goes in a field changes, the keys do not.
- break, for the plan template's Open Questions section, if Task_5 takes it out: its consumers are the plan validator and plans written later; written plans keep theirs and stay valid.

## Context (workspace)
- The Researcher's report of 2026-11-30 (agent-harness-researcher, kept outside the repository; the dispatch gives its path): the line inventory of every definition with each line's kind; what programs read; ADR-D-0019's 96 citation lines and the records depending on it (ADR-D-0058 directly, ADR-D-0057 indirectly); where the plugin asks for caveats on every report (`final-response-contract.md` line 5, `subagent-report-contract/SKILL.md` line 24 and its schema); Open Questions written as none in 20 of the 20 most recent plans; the earlier trial equipment.
- This branch stacks on `feature/2026-11-24/lessons-keep-their-purpose` (pull request 115), which touches the same definitions.

## Assumptions
- The models his Worker role runs on are Opus 5.5 and GPT-6.2 Sol (his lineup of 2026-11-24; the Codex seats' setting on this machine); put to him through Counsel 2026-11-30 for correction.
- Trial sessions can be started as the earlier run did; whether the workspace trust dialog may be skipped is with him through Counsel (2026-11-30), and Task_9 waits for his answer.

## Tasks

### Task_1: The Worker's definition
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/agents/Worker.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-worker.md
  - plugins/coding-agent-orchestration-harness/codex/agent-templates/harness_worker.toml
- depends_on: []
- description: |
  Rewrite the Worker's definition in all three runtimes from its purpose, under the brief's sections "The harness's own text" and "What a Worker is told". It carries the line (what is inside the work it was given and can be undone it decides and does and says what it did; what reaches beyond goes to its Orchestrator with what it found, when it is met), the one sentence on finding who uses something before changing it, that what it notices goes in its report, the report contract by pointer, and only hard lines of the four kinds. The copies say the same thing. The Researcher's line inventory says which present lines are of which kind.
- acceptance:
  - Each copy states who the Worker serves, what it is for, the line and the sentence, and points to the report contract.
  - Every other instruction left is a hard line of one of the four kinds, named in the report with its kind.
  - The three copies agree in substance; runtime front matter and identifiers are unchanged.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "From plugins/coding-agent-orchestration-harness: python scripts/validate_harness_package.py; python scripts/run_validation_smoke_tests.py; git diff --check from the root"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each line left is purpose, a pointer, or a hard line of a named kind; nothing a consent gate or an irreversible act relies on is weakened"

### Task_2: The Reviewer's definition
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/agents/Reviewer.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-reviewer.md
  - plugins/coding-agent-orchestration-harness/codex/agent-templates/harness_reviewer.toml
- depends_on: []
- description: |
  Rewrite the Reviewer's definition in all three runtimes from its purpose. It asks what is present that should not be with the same standing as what is missing, and a finding that asks for an addition names the case that arises. The pointer to `docs/coding-agent/rules/reviewer.md` stays (a program reads it). Only hard lines of the four kinds.
- acceptance:
  - Each copy states who the Reviewer serves and what it is for, weighs what is present, and has an addition name its case.
  - The `docs/coding-agent/rules/reviewer.md` pointer is present in each copy; every other instruction left is a hard line of a named kind.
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

### Task_3: The Orchestrator's, Researcher's, Auditor's and Counsel's definitions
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
- depends_on: []
- description: |
  Rewrite these definitions from their purpose in the same way. A default is stated as a default. The Orchestrator's definition says an assignment carries what the dispatcher knows and the Worker could not find, points at a source, and asks for no act that waits on someone's decision, by pointer to `subagent-strategy`. Strings a program reads stay. The Auditor's fixed-template and read-only lines are hard lines of the kinds the brief names only where they are; say which.
- acceptance:
  - Each definition states who the role serves and what it is for; every other instruction left is a pointer or a hard line of a named kind.
  - The copies of each role agree in substance; programs' strings and front matter are unchanged.
  - No consent gate or line against an irreversible act is removed or weakened.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_4: Guards, binding text and assignments, stated once
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/written-text.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/SKILL.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/**
  - plugins/coding-agent-orchestration-harness/skills/engineering-quality-baselines/**
  - plugins/coding-agent-orchestration-harness/skills/skills-maintenance/**
  - docs/coding-agent/lessons.md
- depends_on: []
- description: |
  State the brief's sections "Where a noticed limitation goes", "What makes a guard worth having", "How text that binds is written", "Who weighs what is present" and "What is kept" once, in one reference a session reads when it writes, builds or reviews (`written-text.md` is a working name), pointed to from the routing table of `orchestration-harness`. Bring the review rubric and the review snippets in line (presence weighed with absence; an addition names its case). In `subagent-strategy`, an assignment says what the dispatcher knows and the Worker could not find, points at a source and does not restate it, and asks for no act that waits on someone's decision; a view asked of another model asks what to cut as well. Where `skills-maintenance` applies ADR-D-0019's invariant, it applies the new statement of what is kept, with a pointer to the proposed record of Task_6. Remove the lesson of 2026-11-24 on rulings from `docs/coding-agent/lessons.md`.
- acceptance:
  - The five sections' substance is stated once; every other place that needs it points there.
  - The rubric and snippets ask what is present that should not be; a finding asking for an addition names its case.
  - An assignment's form in `subagent-strategy` carries the three points of the amendment.
  - No text in owns still applies "never removed" from ADR-D-0019 except as history.
  - The lesson entry on rulings is gone; no other entry changes.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each statement traces to a line of the brief; nothing restates the brief in a way that changes it; nothing added beyond it"

### Task_5: The forms
- type: impl
- owns:
  - plugins/coding-agent-orchestration-harness/skills/plan-format/**
  - plugins/coding-agent-orchestration-harness/skills/subagent-report-contract/**
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/final-response-contract.md
  - plugins/coding-agent-orchestration-harness/scripts/run_validation_smoke_tests.py
  - tests/coding-agent-orchestration-harness/fixtures/**
- depends_on: []
- description: |
  A form keeps its sections; a section with nothing to say says so in a word. A section that has nothing to say in most cases is taken out of its form: by the Researcher's count, the plan template's Open Questions (none in 20 of 20); judge the others on the same count. The final-response contract's and the Worker report's request for caveats on every report becomes the brief's: a limitation that a quick check could not settle is said once, with that checking was out of reach. Keys of the report schema stay (Compatibility stance); validators, fixtures and smoke tests follow.
- acceptance:
  - The template's sections each say that an empty one is written as such in a word; a section empty in most plans is gone from the template and the validator no longer requires it.
  - Neither contract asks for caveats on every report; each says where a noticed, unchecked limitation goes.
  - Valid fixtures pass; schema keys unchanged.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1, plus validate_plan.py and the two validate_worker_report.py fixture commands of common.md"
  - kind: review
    required: true
    owner: reviewer
    detail: "What was taken out has the count behind it; nothing a program reads breaks"

### Task_6: The record replacing ADR-D-0019
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-*-*.md (one new file)
- depends_on: []
- description: |
  Propose the record that replaces ADR-D-0019, on the brief's section "What is kept", if the admission test of `durable-docs-authoring/references/adr.md` passes. Status proposed; ADR-D-0019 and every accepted record untouched. Take the next free number after those on the remote branches (ADR-D-0152 was the highest seen on 2026-11-30). Say whether ADR-D-0058, which depends on ADR-D-0019, is affected, for the acceptance ask.
- acceptance:
  - A proposed record, or the reason the admission test fails.
  - No accepted record changed.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "The record says what the brief decides, at intent altitude, and meets the record standard"

### Task_7: Version and update note
- type: chore
- owns:
  - plugins/coding-agent-orchestration-harness/.claude-plugin/plugin.json
  - plugins/coding-agent-orchestration-harness/.github/plugin/plugin.json
  - plugins/coding-agent-orchestration-harness/.codex-plugin/plugin.json
  - .claude-plugin/marketplace.json
  - .agents/plugins/marketplace.json
  - plugins/coding-agent-orchestration-harness/README.md
- depends_on: [Task_1, Task_2, Task_3, Task_4, Task_5]
- description: |
  Next minor version in every manifest; the README's update note says what differs for someone updating, consumer-facing.
- acceptance:
  - Every manifest carries the same new version; the note is true of the plugin at HEAD.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"

### Task_8: Trials of the rewritten definitions
- type: research
- owns:
  - docs/coding-agent/plans/active/what-is-written-earns-its-place-trials.md
- depends_on: [Task_1, Task_2, Task_3, Task_4, Task_5]
- description: |
  Question: with the rewritten definitions against the present ones (main's) on the same request, in a throwaway repository that is not this one, do scenarios 1, 2, 4, 5, 8, 13, 14 and 15 come out as the brief says; 13, 14 and 15 on both models his Worker role runs on; and do the two measured left-outs show the need? What counts as better, and what counts as failing for each left-out, is written in the findings file before any run. Each trial shows which definition the dispatched role loaded; a run that cannot show it does not count. Waits for his answer on the workspace trust dialog.
- acceptance:
  - For each scenario: shown, shown in part or not shown, with counts against the present text, and what counted as better fixed beforehand.
  - For each left-out: whether the failing condition was met; its sentence is named for Task_9 only if it was.
  - What was not tried is listed.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "Counts read from the stored records; each counted run shows the loaded definition"

### Task_9: The measured sentences, if shown needed
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/agents/Worker.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-worker.md
  - plugins/coding-agent-orchestration-harness/codex/agent-templates/harness_worker.toml
  - plugins/coding-agent-orchestration-harness/agents/Orchestrator.md
  - plugins/coding-agent-orchestration-harness/claude/agents/harness-orchestrator.md
- depends_on: [Task_8]
- description: |
  Only where Task_8 shows the need: the Worker's report says what it assumed; the Orchestrator states a decision of its own as its own, not as what a text holds. Nothing otherwise.
- acceptance:
  - Each sentence added has Task_8's result behind it, or the task closes with nothing added.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

## Task Waves (explicit parallel dispatch sets)
- Wave 1: Task_1, Task_2, Task_3, Task_4, Task_5, Task_6
- Wave 2: Task_7, Task_8
- Wave 3: Task_9

## Rollback / Safety
- Push the branch and open a pull request under the standing approval once the run is reviewed; the merge waits for his acceptance of the stack by name, the replacing record with it.

## Progress Log (append-only)
- 2026-11-30 Research: the Researcher seat's report of 2026-11-30 (rigor and fact assembly, GPT-6.2 Sol); insight research waived: the brief states the design's substance, and the definitions are written by Workers from it.

## Decision Log (append-only; re-plans and major discoveries)
- None yet.

## Notes
- None.
