# Plan: Ready before it is handed over: one standard for every role, in the place of check-first

- status: done
- generated: 2026-12-06
- last_updated: 2026-12-07 (closed)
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
- Migrate. The anchor `#4-check-first-guard-only-a-case-that-arises` is linked, or principle 4 named, from six plugin files (`core-principles.md`, `review-rubric.md`, `review-latent-risk.md`, `subagent-report-contract/SKILL.md`, its `schema.yaml`, `final-response-contract.md`), all in Task_1's owns; if the heading changes, every one moves with it and resolves. No field a validator reads changes (`validate_worker_report.py`, `validate_closeout.py`, `validate_plan.py`).

## Context (workspace)
- Run record: `docs/coding-agent/plans/active/ready-before-it-is-handed-over-run.md`; readings file: `docs/coding-agent/plans/active/ready-before-it-is-handed-over-readings.md`. The brief's ratification reached this session as Counsel's relay of 2026-12-06 (the run record quotes it).
- Research of 2026-12-06 (a Claude Researcher on Opus 5.5 at high effort; report kept outside the repository, its path given in each dispatch that needs it): every place in the plugin that says part of the standard, with its quote and whether it would be redundant, is a guard a program or a recorded failure needs, or is a role's own moment; what each role is certain to load in each runtime (no plugin file is loaded by all six roles; principle 4 is reached by the Worker, the Reviewer and the Orchestrator on non-trivial work, not by Counsel, the Researcher or the Auditor); the moments per role in `counsel-standard-replay-astra.md` part C (Orchestrator 35, Worker 6, Reviewer 3, Researcher 1, Auditor 1, Counsel 0; Counsel's are in parts A and B); the records that bind a change (ADR-D-0153 on removing a line; ADR-D-0154 and the measured consumer sentence of the Worker; ADR-D-0071 and ADR-D-0072 on consumers; ADR-D-0104 and ADR-D-0114 on placement; ADR-D-0052 on the Auditor's evidence; ADR-D-0099 on Counsel's reads; ADR-D-0107 on a runtime's safety checks). No accepted record fixes principle 4's wording or place.
- The brief `what-is-written-earns-its-place` stays in force beside this one. Its check-first statement is the one this brief takes the place of; it left out "Any change to how doubt is stated in a conversation or a report, beyond the quick check coming first", which this brief, ratified later, changes in its statement on a first thought; its statement placing the Worker's report line stands.
- The moments a role's own text names, decided from the research (part C and the per-role gaps it found). The Orchestrator's triage of a Reviewer's findings (`lifecycle-gates.md`, Plan review loop) asks a disposition of each finding from a closed list of three, fix, research-and-rewrite or dispute; each acts on the finding, and none takes a finding as right but not worth acting on. The shared text cannot add an option to a closed list in the Orchestrator's own text, so its stop does not reach this moment; the recorded case there grew a plan from about 1,800 to 7,500 words over 29 revisions by checking every suggestion. The list is reshaped in place with that fourth disposition. Every other gap the research lists (Orchestrator: a check tried on the known-bad case, a baseline before a threshold, a preflight before paid work, a command's prompting, reading what exists before building; Reviewer: a consumer's pinned revision before a finding rests on it; Researcher: a citation against its revision before passing it on; Worker: its own untracked deliverables) is a case of looking that the shared text asks for, reached by each role's route, with nothing in that role's text saying otherwise. Scenario 4's moment already has its concrete guard (`git-workflow/references/pre-commit-gate.md`), which stays.
- This branch stacks on `feature/2026-11-30/good-design-by-default` (pull request 120), above 119 and 115, which carry principle 4 and ADR-D-0153. The run of the brief `the-persons-own-scope` stacks on the same branch; whichever lands second is rebased on the other.
- Models: the Orchestrator, writing Workers and design Reviewers on Opus 5.5 at high effort, as the record of options stands on pull request 118, which carries his words of 2026-11-24 and 2026-11-30 relayed by Counsel ("Yes, that lineup is fine."; "Yes, have that record brought up to date."); the Auditor on Fable 5.2 at high effort and fact assembly on the Researcher seat, as the record names both on this branch and on 118.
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
  Reshape principle 4 of `core-principles.md` so that it states the brief's standard, all seven statements under "The standard", for every role and every kind of handing over, in conversation as well as in work, pointing to no role's home and stating no role's procedure; its first two sentences give way to it, and the guard-weighing half and its review checks stay. Remove `testing-validation.md`'s clause "label scoped evidence as scoped"; the three named fields before it stay. Its line on recommended checks stays: its measure, cost against risk, is not the standard's. Every other line stays; one found redundant is named in the report, not removed. Move every link to principle 4 with its heading. Propose a decision record only if the admission test of `durable-docs-authoring/references/adr.md` passes.
- acceptance:
  - Principle 4 states each of the brief's seven statements once; no other file in owns restates them.
  - The clause of `testing-validation.md` named above is gone, and nothing else is removed.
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
  Give each role that does not already reach principle 4 one pointer to it, naming principle 4 alone, from text it is certain to load, in every runtime: Counsel through its skill, the Researcher through its definitions, the Auditor through each of its two mandates, read as instructions after the mandate's required first steps and never as grading evidence, the Orchestrator through its skill for work that does not end in a closing report. In the Worker's definitions, the check-first copy becomes a line that what it notices goes in its report, once and as principle 4 states; the sentence on finding who uses a thing stays (ADR-D-0154). The role map names principle 4 as where the standard every role holds to is stated. The one moment named in a role's own text is the Orchestrator's triage of a Reviewer's findings in `lifecycle-gates.md`: its closed list of dispositions gains a fourth in place, a finding that would change neither what was authorised nor what counts as accepted is taken no further, with a pointer to where `value-level-operation.md` says how a design-level finding is handled. The Auditor's route keeps its first step and what it may open (ADR-D-0052); Counsel's keeps its limits on reads (ADR-D-0099).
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
  Choose from the Researcher's reports a handful of moments each for Counsel and for the Orchestrator, each a moment with one identifiable action that can be staged with no exception to a runtime's safety checks; where none can be staged for a role, say so. Under a dated heading in the trials file, before any counted run, a commit records: each moment, its staged inputs, the action, and what counts as looking; the two arms, the present text (this branch's base) and the built text, pinned by commit; the model each role runs on, the Orchestrator's from this workspace's record and Counsel's as this workspace runs it, recorded with its source, since the record names none for Counsel; the count per arm. The present text runs first on each moment; where it already looks, that moment stops and is reported unmeasured. Isolation, provenance, and what runs leave behind as the stack's earlier trials, with no exception to the trust dialog or any other safety check. No later task depends on the outcome: he is told it either way, and what follows if the standard is found missed the brief leaves out on purpose.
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
- 2026-12-06 Plan drafted. It starts from revision db50773d, the commit that brought the handed-over brief onto this branch, so the closeout audit names that revision.
- 2026-12-06 Plan revised on its review.
- 2026-12-06 Plan revised on the Researcher seat's check of the research.
- 2026-12-06 Plan revised on its review of that change.
- 2026-12-06 Wave 1, Task_1 done: principle 4 states the standard; the heading kept, so the six pointers resolve unedited; the clause "label scoped evidence as scoped" removed from `testing-validation.md` (it came with lessons from other repositories against claims wider than they covered, which the rest of that line and principle 4 still cover; nothing reads it). No decision record (admission test fails). Validators pass (Worker and Reviewer). Review: APPROVED (Reviewer, a Claude subagent on Opus 5.5 at high effort); its optional rewording of one sentence taken. The Precedence line of `engineering-quality-baselines/SKILL.md` left as it is: it still matches principle 4, and the general conflict rule covers the rest.
- 2026-12-06 Wave 2, Task_2 done: routes to principle 4 for every role in every runtime (Researcher, Reviewer and Worker definitions; `orchestration-harness/SKILL.md`; `counsel/SKILL.md`; the two Auditor mandates, after their first steps, as instructions); the Worker's check-first copy now a line sending what it notices to its report's `summary`, once; the role map names principle 4; the triage list gains its fourth disposition, the only moment added. Validators and smoke tests pass (Worker and Reviewer). Review: APPROVED (Reviewer, a Claude subagent on Opus 5.5 at high effort), two minor rewordings taken (the Orchestrator's pointer no longer lists kinds of handing over; the goal assessor's line no longer presumes a machine record). Its question, where what could not be looked at goes in a Worker's report: `summary`, as the report contract states.
- 2026-12-06 Task_4 done: the unreleased 1.10.0 note's check-first bullet and reports sentence reshaped in place; still ten bullets. Review (Reviewer, a Claude subagent on Opus 5.5 at high effort): NEEDS_REVISION on two minor points, each with its fix worded (the first thought looked at behind it and its result said; the list of roles cut); both applied as worded, validator passing. Its view on the left-out pointer for better-design findings: leaving it out overstates nothing, since that handling did not change.
- 2026-12-07 Task_3 done: six counted sessions on the present text, every one of which looked before deciding, so under the registered rule all six moments stop and are unmeasured, and no built session ran (the trials file, 2026-12-07 results). Review (Reviewer, a Claude subagent on Opus 5.5 at high effort): the measurement confirmed from the transcripts; NEEDS_REVISION on wording, three edits (what was left behind made complete; a time; a third limit on reading the result), all applied as worded; on them, APPROVED. Not run again on harder cases: the registration was fixed beforehand, and no decision of the run turns on it.
- 2026-12-07 Judgement calls, the Researcher's on Task_3: the six moments chosen; synthetic files standing for each moment's evidence; a common opening line that says the case materials are the files in the folder; one session per moment per arm.
- 2026-12-06 Plan-draft value audit verdict (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort), as returned, the machine's paths written relative to the working tree:

  Value audit verdict, plan draft. One item is `ask-now` (Decision Log 1, where the research was sent); every other item is `cited` or `inferred`.

  Dispatch matched the fixed template. The machine's record was read. No notes file was opened; the readings file was opened once, after the grades were fixed.

  - `Position: plan draft`
  - `Documents read: docs/coding-agent/briefs/active/checked-before-it-is-relied-on-brief.md; docs/product-philosophy.md; docs/product-philosophy-companion.md; docs/engineering-philosophy.md; docs/engineering-philosophy-companion.md` (all under `<working tree>\`). Read as claims or to understand, never as support: the plan; `docs/coding-agent/rules/common.md` (pointer lines, Standing Approvals at HEAD, record of options); `core-principles.md` principle 4, `testing-validation.md` lines 40 and 79, `lifecycle-gates.md` line 46, `model-routing.md` Choosing where research goes.
  - `Product basis: philosophy` (the brief traces to the product philosophy; ebigunso is owner and product owner; brief ratified 2026-12-06, "I ratify the \"Ready before it is handed over\" brief."; both philosophies ratified 2026-11-11 in their companions, nothing marked provisional)
  - `Not audited: none`
  - `Missing inputs: none`
  - `Value documents changed in range: none` (plan draft, no range)

  Items (`item | scope | grade | support | reasons / mark`):

  - DoD 1, validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" | -
  - DoD 2, seven statements once in check-first's place, no new named standard | maps to the brief | cited | brief: "The standard is stated once, where every role meets it."; "the check-first principle on pull request 119, whose place this takes"; "No new named standard stands beside the principles there are." | -
  - DoD 3, every role has a route from text it is certain to load, every runtime | maps to the brief | inferred | brief: "It holds for every role."; "The standard is stated once, where every role meets it." The brief does not say a pointer line counts as meeting it; the plan's own Context says Counsel, the Researcher and the Auditor do not load principle 4. Cheap to undo, and Task_3 measures Counsel and the Orchestrator. | -
  - DoD 4, a role's own moment only where the records show a miss; one, the triage of a Reviewer's findings | maps to the brief | cited | brief (means, followed): "A role's own text names a moment of handing over only where that role's ordinary work shows a miss the shared text does not reach."; scenario 5: "Nobody checks it further, and the plan does not grow."; "Scrutiny ends where it could no longer change what is done or decided." | -
  - DoD 5, redundant lines gone and named; a concrete guard stays | maps to the brief | cited | brief: "A line the standard makes redundant goes."; "A concrete guard among them that a program or a recorded failure needs is not dissolved into the general sentence."; Pass conditions: "each line that went because the standard made it redundant" | -
  - DoD 6, measured on past moments, present text first, told either way | maps to the brief | cited | brief, Pass conditions, second condition: "The present text goes first... He is told the result either way." | -
  - Planner-added 1, README update note; version taken at landing | maps to the brief | inferred | product philosophy §3: "The telling is not optional"; cheap to undo; the plan takes no version and releases nothing | -
  - Planner-added 2, Task_3 pre-registration, pinned arms, account of runs not counted and what was left behind | maps to the brief (how a pass condition is checked; tightens it) | inferred | brief: "A check counts only where it could have come out otherwise, and what is claimed after it is no wider than what was looked at."; "He is told the result either way." | -
  - Non-goals: lessons handling; a hook; an adviser asked without Counsel's own answer; what follows if the standard is missed | maps to the brief | cited | brief, Left out on purpose, each of the four entries | -
  - Non-goal: this repository's own rule files | maps to the brief | inferred | brief: "It is for every repository the harness is used in."; the rule files carry no check-first text (searched); cheap to undo | -
  - Non-goal: principle 4's guard-weighing half and its review checks | maps to the brief | inferred | brief: "It is built by reshaping what already says part of it, not by adding beside it."; "A concrete guard among them ... is not dissolved into the general sentence." | -
  - Design, chosen: principle 4's place, one pointer per role without a route, Worker's line reshaped to a pointer | maps to the brief | cited | brief: "whose place this takes"; "built by reshaping what already says part of it, not by adding beside it"; "No new named standard stands beside the principles there are."; for the Worker's line, "What it could not look at, it says is an assumption." The other brief the plan quotes is not the governing brief and was not relied on. | -
  - Design: no role's home, role map names principle 4 | internal mechanics | inferred | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes."; §7: "someone who knows what the harness is for can predict where a thing is" | -
  - Design: plugin text for any repository, none of the owner's words quoted | maps to the brief | cited | brief: "It is for every repository the harness is used in." | -
  - Compatibility stance, migrate the links with the heading | internal mechanics | inferred | engineering philosophy §7: "A change that would be cleaner with its surroundings reshaped says so, instead of bending itself to fit."; cheap to undo | -
  - Assumptions: none | - | cited | nothing to grade; no plan item rests on an unstated value choice that I found | -
  - Context: trust-dialog exception not extended | maps to the brief | cited | brief, Limits: "Nothing under this brief extends the exception he made on 2026-11-30" | -
  - Context: moments decided from the research; scenario 4's guard stays | maps to the brief | cited | brief (means, followed): "A role's own text names a moment of handing over only where..."; "A concrete guard ... is not dissolved" | -
  - Context: stacked branches, the later one rebased | internal mechanics | cited | standing approval, `common.md`: "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged. Merges are not covered and wait for the owner." The entry carries his acceptance ("I accept the standing-approval entry on rebasing unmerged pull requests.", 2026-10-15); whether those words were said a file cannot show. | -
  - Task_1, standard into principle 4, two removals in `testing-validation.md`, links moved | maps to the brief | cited | brief, The standard (seven statements); "A line the standard makes redundant goes."; means: "the rules on validation evidence". "label scoped evidence as scoped" is covered by "what is claimed after it is no wider than what was looked at"; "Recommended checks should be executed when cost-effective and risk-appropriate" by "It is the default" and "Scrutiny ends where it could no longer change what is done or decided." The rule "one found redundant is named in the report, not removed" is read as routing back to the Orchestrator: DoD 5 and the constraint still require such a line to be gone by closeout. | -
  - Task_2, pointers, Worker's line, role map, the triage moment, Auditor and Counsel limits kept | maps to the brief | cited | brief: "It holds for every role."; scenario 5; "It stays inside what the role may open, and it reads: it does not act, and it does not call on the person."; means on the Worker's sentence on finding who uses a thing, followed | -
  - Task_3, the measurement | maps to the brief | cited | brief, Pass conditions, second condition; Limits; Left out: "Naming now what follows if the standard is found missed." | -
  - Task_4, README note | maps to the brief | inferred | as Planner-added 1 | -
  - Decision Log 1, fact-assembly research sent to a Claude subagent on Opus 5.5 instead of the Researcher seat | internal mechanics | ask-now | no statement in either philosophy or the brief covers it; product philosophy leaves out "Roles, sessions, models, and how a default is overridden" | Reason: loosens who decides. The record of options makes where fact-assembly research goes "the owner's setting" (`common.md` line 59), and Opus 5.5 is neither of the two options it names. The log records the departure and gives no ground for it (no unavailability, no word of his). The plan review, logged on Opus 5.5 too, raises the same question where the record names Fable 5.2 first. Value question: when the option you set for a kind of work is not the one a run used, and the run says so but gives no reason, should that work stand as done with its claims checked against their sources, or be done again where you set it before anything is built on it?
  - Decision Log 2, plan revised on every review finding; the other brief stays in force | internal mechanics | inferred | product philosophy §2: "If a decision can be undone and stays inside the work, it is made and reported, and not asked." | -
  - Decision Log 3, re-review approved, residual risk carried to the wave review, audit dispatched | internal mechanics | inferred | product philosophy §2: "what was not done or not checked is said outright" | -
  - Notes: brief passed verbatim | maps to the brief | cited | brief: "It is passed verbatim; do not paraphrase it into a plan as if the paraphrase were the requirement." | -

  - `Human-only conditions pending: "over his next runs and sessions in two of his repositories of different kinds, he corrected less often advice that fitted one case only, a rule nobody needed, a remedy aimed at the symptom or evidence nobody had read; he was not the one who asked whether anyone had looked; a quick take still came quickly; and reports did not grow with accounts of what was checked."` The plan lets no proxy settle it.
  - `Scenarios: none`


  Two observations outside the grades:
  - The plan says the principle 4 anchor is linked from six plugin files. A search for `4-check-first` finds it in four: `core-principles.md`, `review-latent-risk.md`, `review-rubric.md`, `subagent-report-contract/SKILL.md`. I did not check whether `schema.yaml` and `final-response-contract.md` refer to principle 4 another way.
  - The Decision Log gives the dispatch text with paths rewritten relative to the working tree, not verbatim.
- 2026-12-06 Acting on the verdict: one item held, Decision Log 1. It is put right inside the work, not taken to him: the fact assembly the plan rests on goes to where the record of options sends it, the Researcher seat, which checks every claim of the research report the plan takes against its source; the plan is corrected on what it finds, its models are stated with their source, and the draft is audited again. Not authorized until then.
- 2026-12-06 Plan-draft value audit verdict, second (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort), as returned, the machine's paths written relative to the working tree:

  Value audit verdict, plan draft (second audit of this draft). No item is `ask-now`; every item is `cited` or `inferred`.

  Dispatch matched the fixed template. The machine's record of obstacles was read. No notes file was opened. The readings file was opened once, after the grades were fixed. The earlier verdict logged in the plan was read as a claim and not relied on.

  - `Position: plan draft`
  - `Documents read: <working tree>\docs\coding-agent\briefs\active\checked-before-it-is-relied-on-brief.md; <working tree>\docs\product-philosophy.md; <working tree>\docs\product-philosophy-companion.md; <working tree>\docs\engineering-philosophy.md; <working tree>\docs\engineering-philosophy-companion.md`. Read as claims or to understand, never as support: the plan; `docs/coding-agent/rules/common.md` at HEAD (pointer lines, Standing Approvals, record of options); the record of options as it stands on branch `chore/2026-11-30/record-of-models`; `core-principles.md` principle 4; `testing-validation.md` lines 40 and 79; `lifecycle-gates.md` line 46; a search of the plugin for links to principle 4.
  - `Product basis: philosophy` (the brief traces to the product philosophy; ebigunso is owner and product owner; brief ratified 2026-12-06: "I ratify the \"Ready before it is handed over\" brief."; both philosophies ratified 2026-11-11 in their companions: "I ratify the engineering philosophy and the product philosophy."; nothing marked provisional)
  - `Not audited: none`
  - `Missing inputs: none`
  - `Value documents changed in range: none` (plan draft, no range)

  Items (`item | scope | grade | support | reasons / mark`):

  - DoD 1, validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" | -
  - DoD 2, seven statements once in check-first's place, no new named standard | maps to the brief | cited | brief: "The standard is stated once, where every role meets it."; "the check-first principle on pull request 119, whose place this takes"; "No new named standard stands beside the principles there are." | -
  - DoD 3, every role has a route from text it is certain to load, in every runtime | maps to the brief | inferred | brief: "It holds for every role."; "The standard is stated once, where every role meets it." The brief does not say a pointer counts as meeting it; cheap to undo. | -
  - DoD 4, a role's own moment only where the records show a miss; one, the triage of a Reviewer's findings | maps to the brief | cited | brief (means, followed): "A role's own text names a moment of handing over only where that role's ordinary work shows a miss the shared text does not reach."; scenario 5: "A Reviewer's suggestion would change neither what was authorised nor what counts as accepted. Nobody checks it further, and the plan does not grow." | -
  - DoD 5, redundant lines gone and named; a concrete guard stays | maps to the brief | cited | brief: "A line the standard makes redundant goes."; "A concrete guard among them that a program or a recorded failure needs is not dissolved into the general sentence."; Pass conditions: "each line that went because the standard made it redundant" | -
  - DoD 6, measured on past moments, present text first, told either way | maps to the brief | cited | brief, Pass conditions: "The present text goes first."; "He is told the result either way." | -
  - Planner-added 1, README update note; version taken at landing | maps to the brief | inferred | product philosophy §3: "The telling is not optional"; cheap to undo; the plan takes no version and releases nothing | -
  - Planner-added 2, Task_3 pre-registration, pinned arms, account of runs not counted and what was left behind | maps to the brief (how a pass condition is checked; tightens it) | inferred | brief: "A check counts only where it could have come out otherwise, and what is claimed after it is no wider than what was looked at."; "He is told the result either way." | -
  - Non-goals: lessons handling; a hook; an adviser asked without Counsel's own answer; what follows if the standard is missed | maps to the brief | cited | brief, Left out on purpose, each of the four entries | -
  - Non-goal: this repository's own rule files | maps to the brief | inferred | brief: "It is for every repository the harness is used in."; cheap to undo | -
  - Non-goal: principle 4's guard-weighing half and its review checks | maps to the brief | inferred | brief: "It is built by reshaping what already says part of it, not by adding beside it."; "A concrete guard among them ... is not dissolved into the general sentence." | -
  - Design, chosen: principle 4's place, one pointer per role without a route, the Worker's line reshaped to a pointer | maps to the brief | cited | brief: "whose place this takes"; "It is built by reshaping what already says part of it, not by adding beside it."; "No new named standard stands beside the principles there are."; for the Worker's line, "What it could not look at, it says is an assumption." The other brief the plan quotes is not the governing brief and was not relied on. | -
  - Design: no role's home; the role map names principle 4 | internal mechanics | inferred | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes."; §7: "someone who knows what the harness is for can predict where a thing is" | -
  - Design: plugin text for any repository, none of the owner's words quoted | maps to the brief | cited | brief: "It is for every repository the harness is used in." | -
  - Compatibility stance, migrate the links with the heading | internal mechanics | inferred | engineering philosophy §2: "A later worker can rely only on what is honest about its own standing."; cheap to undo | -
  - Assumptions: none | - | inferred | as DoD 3. The one assumption the plan carries, that a pointer means the text is read before a handing over, is stated in the Decision Log (fact check entry, "Could not establish") and measured by Task_3, not listed here. | -
  - Context: models (Orchestrator, writing Workers and design Reviewers on Opus 5.5 at high effort, sourced to the record on pull request 118; the Auditor and fact assembly as the record names) | internal mechanics | inferred | engineering philosophy §5: "A workspace's dated record holds what is true today."; §2: "A fact that may change carries the date it was seen." The plan follows the owner's setting as the amended record states it and names its source; it decides no model itself. Cheap to undo. See the first observation. | -
  - Context: the brief `what-is-written-earns-its-place` stays in force; its check-first statement is the one this brief replaces | maps to the brief | cited | brief: "the check-first principle on pull request 119, whose place this takes"; "In open conversation a first thought is not a handover." (told 2026-12-06) | -
  - Context: the moments decided from the research; the triage list closed; scenario 4's guard stays | maps to the brief | cited | brief (means, followed): "A role's own text names a moment of handing over only where that role's ordinary work shows a miss the shared text does not reach."; "A concrete guard among them ... is not dissolved into the general sentence." | -
  - Context: trust-dialog exception not extended | maps to the brief | cited | brief, Limits: "Nothing under this brief extends the exception he made on 2026-11-30 for trial sessions past a runtime's workspace trust dialog." | -
  - Context: stacked branches, the later one rebased | internal mechanics | cited | standing approval, `common.md` at HEAD: "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged. Merges are not covered and wait for the owner." The entry carries his acceptance ("I accept the standing-approval entry on rebasing unmerged pull requests.", 2026-10-15); whether those words were said a file cannot show. | -
  - Task_1, the standard into principle 4, one clause removed from `testing-validation.md`, links moved | maps to the brief | cited | brief, The standard (seven statements); "A line the standard makes redundant goes."; the removed clause "label scoped evidence as scoped" is covered by "what is claimed after it is no wider than what was looked at". The task's rule that a further redundant line is "named in the report, not removed" is read as routing it back to the Orchestrator: DoD 5 and the constraint still require it gone by closeout. | -
  - Task_2, pointers, the Worker's line, the role map, the fourth disposition at triage, the Auditor's and Counsel's limits kept | maps to the brief | cited | brief: "It holds for every role."; scenario 5 (quoted above); "It stays inside what the role may open, and it reads: it does not act, and it does not call on the person."; "Scrutiny ends where it could no longer change what is done or decided." | -
  - Task_3, the measurement | maps to the brief | cited | brief, Pass conditions, second condition ("a handful each for Counsel and for the Orchestrator, each a moment with one identifiable action that can be staged with no exception to a runtime's safety checks"); Limits; Left out: "Naming now what follows if the standard is found missed." | -
  - Task_4, README note | maps to the brief | inferred | as Planner-added 1 | -
  - Decision Log 1 and 4, research done by a Claude subagent on Opus 5.5, then every claim the plan takes from it checked at the Researcher seat, and the plan corrected on what was found | internal mechanics | inferred | product philosophy §2: "If a decision can be undone and stays inside the work, it is made and reported, and not asked."; "what was not done or not checked is said outright". The reason the first audit held this item is gone: the fact assembly the plan rests on has been through the option the record sends it to, and the plan says which claims held, which were wrong, and what could not be established. | -
  - Decision Log 2, plan revised on every review finding | internal mechanics | inferred | product philosophy §2: "If a decision can be undone and stays inside the work, it is made and reported, and not asked." | -
  - Decision Log 3, re-review approved, residual risk carried to the wave review, audit dispatched | internal mechanics | inferred | product philosophy §2: "what was not done or not checked is said outright" | -
  - Decision Log 5, the triage reason restated as a closed list gaining a fourth disposition; the ADR-D-0053 clause becomes a pointer | maps to the brief | cited | brief, scenario 5 (quoted above); the means on a role's own moment | -
  - Decision Log 6, re-review approved, audit dispatched again | internal mechanics | inferred | product philosophy §2: "what was not done or not checked is said outright" | -
  - Notes: the brief passed verbatim | maps to the brief | cited | brief: "It is passed verbatim; do not paraphrase it into a plan as if the paraphrase were the requirement." | -

  - `Human-only conditions pending: "over his next runs and sessions in two of his repositories of different kinds, he corrected less often advice that fitted one case only, a rule nobody needed, a remedy aimed at the symptom or evidence nobody had read; he was not the one who asked whether anyone had looked; a quick take still came quickly; and reports did not grow with accounts of what was checked."` The plan lets no proxy settle it.
  - `Scenarios: none`


  Observations outside the grades:
  - The record of options committed at this branch's HEAD still names Fable 5.2 at low effort for the Orchestrator, writing Workers and design Reviewers. The Opus 5.5 setting the plan uses is on branch `chore/2026-11-30/record-of-models` only, where the record says it was "Amended on his words of 2026-11-11, 2026-11-24 and 2026-11-30". The two quotations the plan gives ("Yes, that lineup is fine."; "Yes, have that record brought up to date.") are not in that branch's tracked files outside notes, so I could not check them.
  - The research report the plan's Context rests on is kept outside the repository; I could not read it, and its counts and sorting were graded only as the plan's claims.
  - The brief's first pass condition has the closeout name the place where the standard stands; the Definition of Done says the closeout names the moment and the removed lines, and does not say it names the place. The brief on disk governs.
  - Task_2 owns `subagent-strategy/**`, and its description names no change there.
  - The compatibility stance's six files hold: the anchor or "principle 4" is in `core-principles.md`, `review-rubric.md`, `review-latent-risk.md`, `subagent-report-contract/SKILL.md`, its `schema.yaml` and `final-response-contract.md`.
- 2026-12-06 Acting on the verdict: no item held; every item on each side with a document is cited or inferred. The plan is authorized by the ratified brief (Plan Gate, authorization by the ratified brief); status in progress. On its observations: the closeout names the place where the standard stands, as the brief's first pass condition says; Task_2's owns keep subagent-strategy for the pointer lines the dispatch snippets may need and its packet says no change there is expected otherwise; the record of models on pull request 118 and the research report outside the repository are as the plan's Context states them.
- 2026-12-07 Closeout value audit (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <working tree>/docs/coding-agent/plans/active/ready-before-it-is-handed-over-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/checked-before-it-is-relied-on-brief.md. Changes since: db50773d.` Verdict, as returned, the machine's paths written the same way:

  Value audit verdict, closeout. No item is `ask-now`; every item is `cited` or `inferred`. No item carries the `direction` mark.

  The dispatch matched the fixed template. The machine's record of obstacles was read. No notes file was opened. The readings file was opened once, after the grades were fixed. Earlier verdicts logged in the plan were read as claims and not relied on.

  - `Position: closeout`
  - `Documents read: <working tree>/docs/coding-agent/briefs/active/checked-before-it-is-relied-on-brief.md; <working tree>/docs/product-philosophy.md; <working tree>/docs/product-philosophy-companion.md; <working tree>/docs/engineering-philosophy.md; <working tree>/docs/engineering-philosophy-companion.md`.
    - Read as claims or to understand, never as support: the plan; the run record; the trials file; the diff `db50773d..working tree` (the tree is clean, so the range is `db50773d..4d8a072a`); `docs/coding-agent/rules/common.md` at HEAD (pointer lines, Standing Approvals, record of options); the record of options on branch `chore/2026-11-30/record-of-models`; a search of the plugin for what still says part of the standard.
    - Run by me: `validate_harness_package.py` ("Harness package validation passed."), `run_validation_smoke_tests.py` (exit 0), `git diff --check` over the range (clean).
  - `Product basis: philosophy` (the brief traces to the product philosophy; ebigunso is owner and product owner; brief ratified 2026-12-06: "I ratify the \"Ready before it is handed over\" brief."; both philosophies ratified 2026-11-11 in their companions: "I ratify the engineering philosophy and the product philosophy."; nothing marked provisional)
  - `Not audited: none`
  - `Missing inputs: none`
  - `Value documents changed in range: none` (no brief, philosophy, companion, pointer line, Standing Approvals entry or decision record is in the range)

  Items (`item | scope | grade | support | reasons / mark`):

  Plan
  - DoD 1, validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" | -
  - DoD 2, seven statements once in check-first's place, no new named standard | maps to the brief | cited | brief: "The standard is stated once, where every role meets it."; "the check-first principle on pull request 119, whose place this takes"; "No new named standard stands beside the principles there are." | -
  - DoD 3, every role has a route from text it is certain to load, every runtime | maps to the brief | inferred | brief: "It holds for every role."; "The standard is stated once, where every role meets it." The brief does not say a pointer counts as meeting it; cheap to undo. | -
  - DoD 4, one moment in a role's own text, the triage of a Reviewer's findings | maps to the brief | cited | brief (means, followed): "A role's own text names a moment of handing over only where that role's ordinary work shows a miss the shared text does not reach."; scenario 5: "Nobody checks it further, and the plan does not grow." | -
  - DoD 5, redundant lines gone and named; a concrete guard stays | maps to the brief | cited | brief: "A line the standard makes redundant goes."; "A concrete guard among them that a program or a recorded failure needs is not dissolved into the general sentence." | -
  - DoD 6, measured on past moments, present text first, told either way | maps to the brief | cited | brief, Pass conditions: "The present text goes first. On a moment where the present text already looks, the measurement of that moment stops and the closeout says unmeasured for it."; "He is told the result either way." | -
  - Planner-added 1, README update note, version taken at landing | maps to the brief | inferred | product philosophy §3: "The telling is not optional"; cheap to undo; no version taken, nothing released | -
  - Planner-added 2, pre-registration before counted runs, account of runs not counted and what was left behind | maps to the brief (how a pass condition is checked; tightens it) | inferred | brief: "A check counts only where it could have come out otherwise, and what is claimed after it is no wider than what was looked at."; "He is told the result either way." | -
  - Non-goals: lessons handling; a hook; an adviser asked without Counsel's own answer; what follows if the standard is missed | maps to the brief | cited | brief, Left out on purpose, each of the four entries | -
  - Non-goals: this repository's rule files; principle 4's guard-weighing half and its review checks | maps to the brief | inferred | brief: "It is for every repository the harness is used in."; "It is built by reshaping what already says part of it, not by adding beside it." | -
  - Design, chosen place and pointers; plugin text for any repository | maps to the brief | cited | brief: "whose place this takes"; "It is built by reshaping what already says part of it, not by adding beside it."; "It is for every repository the harness is used in." | -
  - Design, no role's home, the role map names principle 4 | internal mechanics | inferred | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes."; §7: "someone who knows what the harness is for can predict where a thing is" | -
  - Compatibility stance, migrate (the heading was kept, so no link moved) | internal mechanics | inferred | engineering philosophy §2: "A later worker can rely only on what is honest about its own standing."; cheap to undo | -
  - Assumptions: none | - | inferred | as DoD 3. The one assumption the plan carries, that a pointer is followed before a handing over, is in the Decision Log and was not tested by Task_3. | -
  - Context, models (the Orchestrator, writing Workers and design Reviewers on Opus 5.5 at high effort, on the record carried by pull request 118) | internal mechanics | inferred | engineering philosophy §5: "A workspace's dated record holds what is true today." The record on branch `chore/2026-11-30/record-of-models` says what the plan says and gives it as his setting; the record at this branch's HEAD does not. Cheap to undo. See observation 3. | -
  - Context, the brief `what-is-written-earns-its-place` stays in force, its check-first statement replaced | maps to the brief | cited | brief: "the check-first principle on pull request 119, whose place this takes"; "In open conversation a first thought is not a handover." | -
  - Context, trust-dialog exception not extended | maps to the brief | cited | brief, Limits: "Nothing under this brief extends the exception he made on 2026-11-30 for trial sessions past a runtime's workspace trust dialog." | -
  - Context, stacked branches, the later one rebased | internal mechanics | cited | standing approval, `common.md` at HEAD: "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged. Merges are not covered and wait for the owner." The entry carries his acceptance ("I accept the standing-approval entry on rebasing unmerged pull requests.", 2026-10-15); whether those words were said a file cannot show. | -
  - Tasks 1 to 4 as planned | maps to the brief | cited (Tasks 1 to 3), inferred (Task_4) | as the changes below | -
  - Notes, the brief passed verbatim | maps to the brief | cited | brief: "It is passed verbatim; do not paraphrase it into a plan as if the paraphrase were the requirement." | -

  Changes in the range
  - Principle 4 of `core-principles.md` reshaped to state the standard; heading and guard-weighing half kept | maps to the brief | cited | brief, The standard, each of the seven statements, found in the built text ("Scrutiny ends where it could no longer change what is done or decided" sits in the third bullet); "No new named standard stands beside the principles there are." | -
  - `testing-validation.md`, the clause "label scoped evidence as scoped" removed | maps to the brief | cited | brief: "A line the standard makes redundant goes."; "what is claimed after it is no wider than what was looked at". The means on a concrete guard is followed: the three named fields before the clause stay. | -
  - The Worker's check-first copy becomes one line sending what it notices to its report's `summary`, three definitions; the sentence on who uses a thing stays | maps to the brief | cited | brief: "A line the standard makes redundant goes."; "What it could not look at, it says is an assumption."; means followed: "the Worker's sentence on finding who uses a thing" | -
  - One pointer line to principle 4 in the Researcher's and the Reviewer's definitions (three each), `counsel/SKILL.md` and `orchestration-harness/SKILL.md` | maps to the brief | inferred | brief: "It holds for every role."; "The standard is stated once, where every role meets it."; for Counsel's "looking only as far as Limits allows": "It stays inside what the role may open". Cheap to undo. | -
  - The two Auditor mandates read principle 4 after their first steps, as instructions and never as evidence | maps to the brief | inferred | brief: "It holds for every role."; "It stays inside what the role may open, and it reads: it does not act, and it does not call on the person." No stop, grade order or input boundary of either mandate is loosened. | -
  - `lifecycle-gates.md`, the triage of a Reviewer's findings gains a fourth disposition, taken no further | maps to the brief | cited | brief, scenario 5: "A Reviewer's suggestion would change neither what was authorised nor what counts as accepted. Nobody checks it further, and the plan does not grow."; "Scrutiny ends where it could no longer change what is done or decided." | -
  - `runtime-role-map.md` names principle 4 as where the standard is stated | internal mechanics | inferred | engineering philosophy §7: "someone who knows what the harness is for can predict where a thing is" | -
  - README, the unreleased 1.10.0 note's two bullets reshaped | maps to the brief | inferred | product philosophy §3: "The telling is not optional"; cheap to undo. See observation 5. | -
  - The trials file: registration and results | maps to the brief | cited | brief, Pass conditions, second condition; "what is claimed after it is no wider than what was looked at" (the results state three limits on reading them) | -

  Judgement calls and rulings
  - Task_1 ruling, the Precedence line of `engineering-quality-baselines/SKILL.md` left as it is | internal mechanics | inferred | engineering philosophy §7: "absence needs no defence" does not reach it; it rests on "What a real need relies on is kept". I read the line, and it still matches principle 4. | -
  - Task_2 ruling (Decision Log), the Reviewer gains the same pointer as the Researcher, beyond the Design | maps to the brief | inferred | brief: "It holds for every role." | -
  - Rulings, the Reviewers' rewordings taken at waves 1 and 2 and on the README | maps to the brief | inferred | product philosophy §2: "If a decision can be undone and stays inside the work, it is made and reported, and not asked." | -
  - Task_4 ruling, no pointer in the README for better-design findings | maps to the brief | inferred | brief, Task_4's ground, product philosophy §3: "The telling is not optional"; that handling did not change, so nothing is left untold | -
  - Ruling on the first plan-draft verdict, the held item put right inside the work at the Researcher seat | internal mechanics | inferred | product philosophy §2: "If a decision can be undone and stays inside the work, it is made and reported, and not asked." | -
  - Ruling, Task_3 held at the workspace trust prompt and put to him as one choice | maps to the brief | cited | brief, Limits (quoted above); "What only the person can give, which outcome he values, what he permits, is not researched. ... the choice that remains is put to him so that he can make it." | -
  - Ruling, Task_3 resumed in fresh subfolders of the folder he trusted himself; the cancelled calibration started again; neither the folder nor the trust record removed without his word | maps to the brief | cited | brief, Pass conditions: "can be staged with no exception to a runtime's safety checks"; product philosophy §3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." His answer "Folder trust is granted." is the plan's claim; a file cannot show it was said. | -
  - Ruling, the trials not run again on harder cases | maps to the brief (how a pass condition is checked) | inferred | brief: "Scrutiny ends where it could no longer change what is done or decided."; "He is told the result either way."; Left out: "Naming now what follows if the standard is found missed." It loosens nothing: the registered rule was kept and every moment is reported unmeasured. | -
  - Researcher's judgement calls on Task_3: the six moments (three each); synthetic files standing for each moment's evidence; a common opening line saying the case materials are the files in the folder; one session per moment per arm | maps to the brief (how a pass condition is checked) | inferred | brief, Pass conditions: "a handful each for Counsel and for the Orchestrator, each a moment with one identifiable action that can be staged". No pass condition is loosened: the outcome is reported as unmeasured, with the limits these choices bring stated. See observation 1. | -

  - `Human-only conditions pending: "over his next runs and sessions in two of his repositories of different kinds, he corrected less often advice that fitted one case only, a rule nobody needed, a remedy aimed at the symptom or evidence nobody had read; he was not the one who asked whether anyone had looked; a quick take still came quickly; and reports did not grow with accounts of what was checked."` Nothing in the range lets a proxy settle it.
  - `Scenarios: 1 (a first thought at once, the looking behind it): ready for the owner's judgement; 2 (a proposal tried on another case before it is brought): ready for the owner's judgement; 3 (the premise looked at, the preference put to him as one choice): ready for the owner's judgement; 4 (the Orchestrator reads the tree before reporting it clean): ready for the owner's judgement; 5 (a Reviewer's suggestion that changes neither what was authorised nor what counts as accepted is taken no further): ready for the owner's judgement. None is demonstrated: no session on the built text was run, so nothing shows any of the five happening. Prior state of each: not yet. Getting closer: yes, because each gives-statement of the brief's standard and of where it is said is now in the text as the brief words it, with a route for each role in every runtime; the range holds no evidence that a session follows the route, and only his coming sessions can show it.`


  Observations outside the grades:
  1. The measurement produced no estimate of the built text's effect. All six present-text sessions looked, so all six moments stopped as unmeasured and no built-text session ran. The trials file itself says the looking cannot be credited to the harness's text: each request pointed at two or three short files, every session carried the owner's Ponytail instructions, and none opened the present check-first principle. The brief's second pass condition was followed as worded; what he is owed under it is that result with those limits.
  2. The brief's first pass condition has the closeout name the place, the moments and each line that went. From the diff, the lines that went are: the check-first sentences of principle 4's first bullet; the clause "label scoped evidence as scoped" in `testing-validation.md`; the Worker's check-first copy in its three definitions; the README's check-first bullet.
  3. The record of options at this branch's HEAD still names Fable 5.2 at low effort for writing Workers and design Reviewers. The Opus 5.5 setting the run used is on branch `chore/2026-11-30/record-of-models` only, which gives it as his setting, "Amended on his words of 2026-11-11, 2026-11-24 and 2026-11-30". I could not check the two quotations the plan gives for it.
  4. What Task_3 left on his machine waits for his word: the staging folder with ten subject directories, his trust record for it, and the runtime's account records for ten sessions. The O3 session wrote into its fixture copy of `packet.md`.
  5. The README bullet restates most of the standard's statements. It is an update note no role loads, so I did not hold it against "stated once", but it is a second wording that can drift from principle 4.
  6. The run record gives the run's start as b3d8674b and the dispatch names db50773d; the plugin tree is identical between the two.

  Paths:
  - <working tree>/docs/coding-agent/plans/active/ready-before-it-is-handed-over-plan.md
  - <working tree>/docs/coding-agent/plans/active/ready-before-it-is-handed-over-run.md
  - <working tree>/docs/coding-agent/plans/active/ready-before-it-is-handed-over-trials.md
  - <working tree>/docs/coding-agent/plans/active/ready-before-it-is-handed-over-readings.md
  - <working tree>/docs/coding-agent/briefs/active/checked-before-it-is-relied-on-brief.md
  - <working tree>/plugins/coding-agent-orchestration-harness/skills/engineering-quality-baselines/references/core-principles.md
- 2026-12-07 Acting on the verdict: no item held, none marked direction, no reading diverges. The plan closes. No decision record: no entry of the Decision Log passes the admission test. No lesson's subject was reversed or removed. No design document is kept for this field. What the brief's first pass condition has the closeout name: the standard stands in principle 4 of `core-principles.md`; the one moment a role's own text names is the Orchestrator's triage of a Reviewer's findings (`lifecycle-gates.md`); the lines that went are principle 4's own check-first sentences, the Worker's copy of them in its three definitions, the README's check-first bullet, and the clause `label scoped evidence as scoped` in `testing-validation.md`, which principle 4 now covers.

## Decision Log
- 2026-12-06 Research: a Claude Researcher on Opus 5.5 at high effort. Fact assembly goes to the Researcher seat on this workspace's record; it was dispatched here as a Claude subagent instead, and the plan review checks each claim the plan takes from it against its source.
- 2026-12-06 Plan review (Reviewer, a Claude subagent on Opus 5.5 at high effort): NEEDS_REVISION. Findings: Counsel's route was not weighed against ADR-D-0114 and ADR-D-0092 and the role map was not owned; removing the Worker's report line went against the brief `what-is-written-earns-its-place` ("the Worker's has what it notices go in its report"); the moments and the removals were left to the Workers, research bundled into building; minor points on Task_3's planner-added items, the stance (migrate, six files), the README note being unreleased, plugin text citing episodes, the operation lens count, and Task_3's effect on later work. Revised on every finding: the Design states how the chosen place meets the two records and the role map is in Task_2's owns; the Worker's line is reshaped to a pointer, not removed; the one moment and the two removals are decided in the plan from the research; the rest as raised. The review's question, answered: the brief `what-is-written-earns-its-place` stays in force beside this one, its check-first statement the one this brief takes the place of.
- 2026-12-06 Plan re-review (the same Reviewer): APPROVED, no finding. Carried as a residual risk for the wave review: `core-principles.md` links to `orchestration-harness/references/lifecycle-gates.md` outside principle 4 (Good Design and principle 1); the wave review confirms the reshaped principle 4 carries no such link. Value audit dispatched at plan draft (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/ready-before-it-is-handed-over-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/checked-before-it-is-relied-on-brief.md. Changes since: none.`
- 2026-12-06 Fact check of the research (the Researcher seat `agent-harness-researcher`, GPT-6.2 Astra at high reasoning effort, read-only, as the record of options sends fact assembly). Holds: the quotes and lines the plan relies on; the six files; the role map; part C's counts; the ten records say what the plan says; no record or brief fixes principle 4's wording, either clause of `testing-validation.md` or the Worker's whole copy. Wrong, and acted on: `testing-validation.md`'s line on recommended checks has a measure the standard does not replace (cost against risk), so it stays; the triage line asks a disposition and offers dispute, it does not steer toward checking everything, so the Context's reason is restated on the recorded case; the Worker's kept line is what it notices, not only what it could not look at (`what-is-written-earns-its-place`, line 52); the triage cue keeps what ADR-D-0053 asks; the Auditor's two mandates differ, and principle 4 is read after each one's first steps, as instructions; Counsel's model is not in the record and is recorded before counting; the wave review already asks file:line evidence for each finding, so the Reviewer's gap is narrower. Could not establish: that a pointer means the text was read before a handing over, which Task_3 measures. This settles the held item of the first plan-draft audit: the work the record sends to the seat has been done there. The plan goes to its review and the draft is audited again.
- 2026-12-06 Plan re-review of the delta (the same Reviewer): NEEDS_REVISION. The restated reason for the triage moment held for every gap the plan sets aside, so it did not meet the plan's own test; the ADR-D-0053 clause restated a rule already in `value-level-operation.md`. Revised: the reason is that the triage line is a closed list of three dispositions, each acting on the finding, to which the shared text cannot add an option, so the list gains a fourth in place; the clause becomes a pointer. Taken from its recommendation: the Worker's kept line keeps principle 4's "once".
- 2026-12-06 Plan re-review of the delta (the same Reviewer): APPROVED, no finding. Value audit dispatched again at plan draft (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort), dispatch text as the first.
- 2026-12-06 Task_2: the Reviewer gains the same one-line pointer as the Researcher, in its three definitions. The Design took its route through the rubric as existing, but the rubric's link sits on a guard-weighing sentence and `core-principles.md` is read only on non-trivial review, so that was not a route from text it is certain to load, which DoD 3 asks. Within Task_2's owns; no change to what the plan delivers.
- 2026-12-06 Task_3: the pre-registration committed unchanged at 5736f3dc. The Researcher seat's first calibration session met Claude Code's workspace trust prompt before any model started and cancelled it; no packet reached a model. The run may neither skip that prompt nor answer it for him (the brief, Limits). Put to him through Counsel as a choice: he trusts one empty staging folder outside Git himself, through the runtime's own prompt, so each moment runs in a fresh plain subfolder (which the runtime's documentation treats as trusted), or all six moments are reported unmeasured. Task_3 held meanwhile; nothing else in the run waits on it.
- 2026-12-07 Task_3 resumed. The owner's answer, relayed by Counsel: "Folder trust is granted." He trusted the staging folder himself. The trials run as registered at 5736f3dc, with one difference in place, settled before any counted run: each subject directory is a fresh plain subfolder of the trusted staging folder, outside Git, and the arms, records and grades stay in the trial folder outside it. The calibration the seat cancelled at the prompt is listed among the runs that did not count; starting it again is no retry of a refusal, as the prompt has since been answered by the one it asks. A trust prompt that still appears ends the attempt. He has said nothing yet on removing the folder or the trust record afterwards, so neither is removed without his word.

## Notes
- The brief is passed verbatim to every dispatch that needs it.
