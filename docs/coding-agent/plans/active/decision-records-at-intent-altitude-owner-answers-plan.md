# Plan: Decision records at intent altitude: the owner's three answers of 2026-12-15 written into the final set

- status: active
- generated: 2026-12-15
- last_updated: 2026-12-15
- work_type: docs

## Goal
- The proposed records ADR-D-0129, 0131, 0132, 0133, 0136 and 0145 of pull request 122 say what the owner ratified on 2026-12-15 (brief, "Three questions raised on pull request 122, 2026-12-15"), each change named in its record as changed from the old record on his word. The set, 32 proposed records, comes back to him for acceptance by name; ADR-D-0097 and the delivery through Counsel wait for his answer (Non-goals, held).

## Definition of Done
- Each of the three ratified answers is written into the records it names, and nothing beyond it changes any decision's outcome; a further difference of outcome found on the way is reported and not made.
- Each record whose outcome changes says so in More Information: changed from which old record, in which case, on the owner's word of 2026-12-15.
- A Gemini 4 Neon consultation on how the answers are represented is held and recorded: the initial drafts, what Neon proposed, and what was taken or kept and why.
- The package validator and the smoke tests pass; `git diff --check` is clean; every record name a changed line cites resolves.

## Planner-added requirements
- Each Worker report gives each line before and after, the case in which the outcome changes and the brief line that ratifies it  and any line of the plugin's text that now contradicts the record. Needed because: the brief allows only these three changes of outcome, and the plugin's text carries the same rules.
- A pointer to another record is checked against that record's Decision and Not covered. Needed because: reviews of this run found pointers to records that do not hold the clause.

## Scope / Non-goals
- Scope: ADR-D-0129, 0131, 0132, 0133, 0136, 0145; `plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/value-level-operation.md` and `plugins/coding-agent-orchestration-harness/skills/counsel/SKILL.md` only so that their owner-experience test does not reject a design finding (how Counsel handles it once received is held, Non-goals); any other plugin reference only where it contradicts a record as ratified, named in the Decision Log before it is changed.
- Non-goals:
  - The corrections plan's held Task_6, which this plan's Task_1 replaces.
  - Held, not built, for the owner's answer (`ask-now` at the plan-draft audit): the third answer's delivery through Counsel, as drafted for a former Task_6: The brief's inference of 2026-12-15 under the third answer: a design finding about customers alone is not stopped at the handoff to Counsel by ADR-D-0097, nor answered by Counsel on its own; ordinary task questions and Counsel's authority on other matters stay as they were. A new proposed record, ADR-D-0148, replaces ADR-D-0097 in full: every clause carried, its line 26 scoped so that a finding the Orchestrator escalates as bearing on the design (ADR-D-0132) reaches Counsel whatever the person directing the work personally uses, and its readings (lines 23-25) not a way to settle such a finding: Counsel brings it to that person unless a statement of that person's explicitly covers it, quoted as a relay; its Validation (line 46) scoped the same way, so that ordinary calls keep their test and a valid quoted relay is told apart from Counsel's own reading (ADR-D-0100, ADR-D-0112). Counsel may ask the Orchestrator to clarify an escalated finding and send it on, but never releases its hold, returns it as trivial or vetoes it: the hold ends only on the owner's answer or when the audit names the finding trivial, as ADR-D-0132 states. More Information names the change from ADR-D-0097 and the case, citing Counsel's inference in the brief under the third answer, and says the record is proposed for his acceptance by name. The plugin follows: `counsel/SKILL.md`:79 (the three ways, for such a finding: an explicitly covering statement or bringing it to the owner; Counsel's own reading does not settle it), :80 and :84 (the level limit does not send such a finding back), `value-level-operation.md`:81 (the same); with no path for Counsel to return such a finding. It returns only by a revision of this plan on his answer.
  - Whether an unbriefed goal envelope starts on a waiver or a relay (ADR-D-0134, ADR-D-0137): raised, unchanged.
  - Acceptance, retirement of the old records, the plugin version, the merge: they follow his word.

## Design
- Chosen: three parallel writing tasks, one per answer; then one advisory Neon session challenges the three drafts as a set for complexity and representation. The Orchestrator integrates what is editorial; a proposal that trades something off against the owner's objectives goes to Counsel even where no outcome changes (`docs/coding-agent/rules/common.md`, Researcher: "Whether what a Neon proposal gives up is worth it against the owner's objectives is Counsel's call"); one that would change an outcome beyond the answers goes to the owner through Counsel and is not made. No alternative required beyond that consultation, which is the owner's request.

## Context (workspace)
- Governing brief: `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md`, amended by Counsel with the owner's answers of 2026-12-15 (b7fd6de0): "Go ahead with those three, then bring me back the final set. Try out the Neon consultation idea in this work where applicable, so we can also test if that helps."
- Branch `feature/2026-12-08/decision-records-final-set` in `<working tree>`, after c30e5e40.
- Run record: `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md`. Readings file: `docs/coding-agent/plans/active/decision-records-at-intent-altitude-readings.md`.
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
  The brief's first answer: a unit can plan for an action that will need permission later; the action waits for that permission; the work undertaken must still be justified by what was agreed; a plan to ask before the action settles when to ask, and leaves any other question on it, such as a conflict between statements, unanswered; work that relies on the answer waits for it; the Orchestrator decides how to arrange the rest. Write it into ADR-D-0145 (Decision, Why, Validation) and ADR-D-0136 (lines 26, 31, 35, 46, 53 as each needs), so that stating the action as waiting answers only its timing. The second answer meets this one at ADR-D-0136:26: an action an accepted standing approval in effect covers is supported, for its authority, by that grant as far as the grant settles it (ADR-D-0129, ADR-D-0131, `value-audit-mandate.md`:57-58,68), while the work around it keeps the support test it has today (a statement or a named cheap extension on each side that has a value document; a side with none is not graded and does not stand in the way), the test for an irreversible or outward-facing action runs on both sides, and separate holds, acceptance and merge stay. More Information of each names the change from ADR-D-0065:26 and :32 and the cases (an action stated as waiting that is also held for another reason; an action covered only by an accepted standing approval), on the owner's word of 2026-12-15.
- acceptance:
  - The records say the answer and nothing beyond it; the change is named.
  - Checked: an action held only because it waits for its moment does not count against the unit; one also held for another reason does, and work relying on that answer waits; an action covered only by an accepted standing approval for what that approval was given for counts as supported for its authority and for nothing else; the action waits in every case where no standing approval covers it.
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
  The brief's second answer: an accepted standing approval is evidence of what its giver has already decided; the general decision states whose authority it carries and what makes it trustworthy; what each approval settles depends on what it was given for, which the entry states; acceptance and merge that keep their own decision still wait. Write it into ADR-D-0131 (Decision, Why, Not covered, Validation) and ADR-D-0129's line on what a standing approval supports, coordinated with Task_1 at ADR-D-0136:26. More Information names any case decided differently from ADR-D-0052, on the owner's word of 2026-12-15.
- acceptance:
  - The records say the answer and nothing beyond it; the change is named.
  - Checked: a grant counts for the decision it was given for and for no unrelated one; it never discharges acceptance of a decision record, a change to a philosophy, plan approval or acceptance of another standing approval; a grant to publish reviewed work gives no merge; a merge grant counts only where the repository's rules allow it and its product owner gave it; a goal branch still merges only on a person's decision on the verified completion report (ADR-D-0075).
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
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/value-level-operation.md
  - plugins/coding-agent-orchestration-harness/skills/counsel/SKILL.md
- depends_on: []
- description: |
  The brief's third answer: a departure from a means in the brief uses the same test as other design findings; a change to what people experience from the feature reaches the person directing the work, even if that person never uses it; the cost of the improvement has no bearing; the run settles changes to its own mechanics, such as how it counts progress. Write it into ADR-D-0133 (lines 27, 55-56, and the reasons and revisit lines at 33, 39-40 and 62 where they say the person's own experience, keeping their unrelated triggers) and check ADR-D-0132:23-27 says the same. The plugin's delivery: `value-level-operation.md`:63-64 already detects such a finding, but :95 and `counsel/SKILL.md`:79 can send it back to the Orchestrator because its options do not differ in what the owner would experience; for this class of finding only, that test does not reject a design finding, whatever the owner personally uses; other judgement calls keep their test, and how Counsel handles such a finding once received is left as it is, pending the owner's answer (Non-goals). ADR-D-0097:26 (accepted) reads the same test; it is reported for Counsel and not rewritten. More Information names the change from ADR-D-0054:28 and the case (a change only a customer experiences, in a part the person directing the work never uses), on the owner's word of 2026-12-15.
- acceptance:
  - The records say the answer and nothing beyond it; the change is named; the plugin's owner-experience filter does not reject a design finding, and nothing else in the plugin changes.
  - Checked: in ADR-D-0132 and ADR-D-0133, a change only a customer experiences, in a part the person directing the work never uses, reaches that person; a change to the run's own mechanics (how it counts progress) does not; cost is not the measure.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_4: Neon consultation and dispositions
- type: docs
- owns:
  - docs/coding-agent/plans/active/decision-records-at-intent-altitude-owner-answers-plan.md
- depends_on: [Task_1, Task_2, Task_3]
- description: |
  A Gemini 4 Neon session at high reasoning effort, started through Orca, reads the three answers in the brief and the drafts pinned by a commit, and challenges how they are represented: accumulated complexity, constraints taken as given, what can be removed, bolder alternatives. The Orchestrator records the drafts' approach, each proposal, and what is taken or kept and why. A proposal that trades something off against the owner's objectives goes to Counsel even where no outcome changes; one that would change an outcome beyond the answers goes to the owner through Counsel and is not made. No record is edited in this task.
- acceptance:
  - The drafts Neon read are pinned by a commit named in the Decision Log, with the drafts' approach.
  - Each proposal has a disposition (taken, taken in part, kept, not taken), its reason, and who decides it: the Orchestrator for what is editorial, Counsel for a trade-off against the owner's objectives, the owner through Counsel for a change of outcome.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "The dispositions against the drafts and the brief"

### Task_5: Neon's proposals as disposed
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0129-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0131-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0132-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0133-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0136-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0145-*.md
- depends_on: [Task_4]
- description: |
  Each Worker that drafted the record writes the record edits the Decision Log marks taken, and nothing it marks kept or not taken. No plugin file is edited here. Each affected record's `consulted` keeps its prior entries and adds the models that discussed or wrote this change, Gemini 4 Neon on every record it was consulted on, whether or not its proposal was taken.
- acceptance:
  - Each taken part is written; each kept part is unchanged against 3969ee40; no case is decided differently from 3969ee40.
  - Checked against 3969ee40: ADR-D-0133 still has a departure that bears on the design reach the person directing the work as a question about the better way, never as a breach (its lines 27 and 55 as drafted); ADR-D-0145 still settles only when permission is asked for, the action waits in every case, and work that relies on any other hold's answer waits for it while the Orchestrator arranges the rest (its lines 23-26 as drafted); ADR-D-0131 rejects inferring scope or product intent from a grant while a grant alone establishes the authority it was given for.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

## Task Waves (explicit parallel dispatch sets)

- Wave 1 (parallel): [Task_1, Task_2, Task_3]
- Wave 2: [Task_4]
- Wave 3: [Task_5]
- After Wave 3: one integrated review of the six records and both plugin files against 3969ee40 and the brief, then the closing audit. The delivery through Counsel is held for the owner's answer (Non-goals).

## Rollback / Safety
- Edits to six proposed records and two plugin files on an unmerged branch; reverting the commits undoes them; ADR-D-0097 is not touched. Nothing is accepted, retired or merged. The push goes under the standing approval for a reviewed change whose closing audit holds nothing.

## Progress Log (append-only)
- 2026-12-15: Plan drafted after the brief's amendment (b7fd6de0).
- 2026-12-15: Plan review by the Codex session on GPT-6.3 Astra: six open, then three, all taken in; closed with nothing open at 1157a2e0. Reading written. Plan-draft audit dispatched, verbatim: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-owner-answers-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: none.`
- 2026-12-15: Plan-draft audit returned, nothing held: no item `ask-now`; the two plugin-text items `inferred` and marked `direction`. The verdict as returned, without its comparison lines, local paths as placeholders:

  > Value audit, plan draft. Verdict: no item is `ask-now`; two items are `inferred` and marked `direction` (the plugin-text changes). The dispatch matched the fixed template; the machine's record was read; no notes file was opened; the readings file was opened once, after the grades were fixed.
  >
  > All repository paths below are under `<working tree>\`.
  >
  > - `Position: plan draft`
  > - `Documents read: docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md; docs/product-philosophy.md; docs/product-philosophy-companion.md; docs/engineering-philosophy.md; docs/engineering-philosophy-companion.md; docs/coding-agent/rules/common.md (pointer lines and Standing Approvals only); artifact: docs/coding-agent/plans/active/decision-records-at-intent-altitude-owner-answers-plan.md. Read to understand, never as support: ADR-D-0131, ADR-D-0133, ADR-D-0136, ADR-D-0145 as proposed; value-level-operation.md lines 56-100; counsel/SKILL.md lines 72-83; the Task_6 lines of the corrections plan.`
  > - `Product basis: philosophy (docs/product-philosophy.md, ratified 2026-11-11, per the brief's basis line), with the brief in the product owner's own words`
  > - `Not audited: none`
  > - `Missing inputs: none`
  > - `Value documents changed in range: none (plan draft has no range)`
  >
  > Items:
  >
  > - Goal: the six proposed records say what was ratified on 2026-12-15, each change named, and the set returns for acceptance by name | maps to the brief | cited | brief, "Three questions raised on pull request 122, 2026-12-15": "Go ahead with those three, then bring me back the final set."; brief, Limits: "Acceptance is by name, as the standard says" | -
  > - Definition of Done 1: each answer written into the records it names, nothing beyond it changes an outcome, a further difference is reported and not made | maps to the brief | cited | the three gives-statements of that section; brief, What the work gives: "where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite" | -
  > - Definition of Done 2, with the More Information clauses of Tasks 1 to 3: each record whose outcome changes names the old record, the case and the owner's word | maps to the brief | inferred | extends brief: "The records rewritten for ADR-D-0016 and ADR-D-0020 state a decision other than the old record's wording, so they reach him by name"; product philosophy, 3: "The telling is not optional"; cheap to undo | -
  > - Definition of Done 3 and Task_4: the Neon consultation held, drafts pinned, proposals and dispositions recorded | maps to the brief | cited | brief: "Try out the Neon consultation idea in this work where applicable, so we can also test if that helps."; "For this work the owner also asked to try consulting Neon where applicable" (means, followed) | -
  > - Definition of Done 4, and the command validation of each task | internal mechanics | inferred | extends engineering philosophy, 2: "Contents that say what is so"; cheap to undo | -
  > - Planner-added requirement 1: what each Worker report gives | internal mechanics | inferred | extends engineering philosophy, 2: "A guess is not written as a finding"; serves brief: "where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel"; cheap to undo | -
  > - Planner-added requirement 2: a pointer to another record is checked against that record | maps to the brief | inferred | extends brief: "A clause of an old record's Decision that a rewrite does not carry must be held by a named accepted record"; cheap to undo | -
  > - Scope: ADR-D-0129, 0131, 0132, 0133, 0136, 0145 | maps to the brief | cited | the three headings of the brief's section name these six | -
  > - Scope and Task_3, plugin part: `value-level-operation.md` and `counsel/SKILL.md` changed so that a design finding reaches the owner whatever the owner personally uses | maps to the brief | inferred | extends brief: "A change to what people experience from the feature reaches the person directing the work, even if that person never uses it."; engineering philosophy, 5: "The harness's text holds how decisions are carried out." The section says the proposals were ratified "for the records at `c30e5e40`" and names no plugin text, so no statement covers it. It sends more to the owner and loosens nothing; cheap to undo on an unmerged branch | direction
  > - Scope: any other plugin reference changed where it contradicts a record as ratified, named in the Decision Log first | maps to the brief | inferred | the same two statements, with brief: "An accepted standing approval is evidence of what its giver has already decided." and "A run can plan for an action that will need permission later."; cheap to undo. Each such change is graded on the diff at closeout, where one that loosens a stop would be held | direction
  > - Non-goal and Decision Log entry 1: the corrections plan's held Task_6 replaced by Task_1 | maps to the brief | cited | brief, Planning and acting: "a plan to ask before publishing settles when to ask about publication. It leaves a conflict over what customer data to collect unanswered." The earlier hold is answered in the brief itself | -
  > - Non-goal: waiver or relay for an unbriefed goal envelope (ADR-D-0134, ADR-D-0137) raised, unchanged | maps to the brief | cited | brief: "where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite" | -
  > - Non-goal: acceptance, retirement, the plugin version and the merge follow his word | maps to the brief | cited | brief, Limits: "Acceptance is by name"; product philosophy, 3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." | -
  > - Design, Task Waves, the pinned commit, the models in Context | internal mechanics | inferred | extends engineering philosophy, 4: "The route. Steps, methods and the order of work are the reader's."; brief: "How is the Orchestrator's"; cheap to undo | -
  > - Design and Task_4: a Neon proposal that trades against the owner's objectives goes to Counsel; one that would change an outcome goes to the owner through Counsel and is not made | maps to the brief | inferred | extends the Neon means above and brief: "that is a value question for the owner through Counsel, not a rewrite". The line the plan quotes is in a rule file, which is no value document. It tightens who decides; cheap to undo | -
  > - Assumption: the answers' examples are not written into the records as their scope | maps to the brief | cited | brief: "a detail stays when the decision would not bind without it, or a first-time reader would not understand the decision without it"; engineering philosophy, 4: "A list of cases is incomplete the day a new one appears; a reason covers it." | -
  > - Task_1: the first answer in ADR-D-0145 and ADR-D-0136, with the standing-approval clause at ADR-D-0136:26 | maps to the brief | cited | brief: "A run can plan for an action that will need permission later. The action waits for that permission. The work undertaken must still be justified by what was agreed."; "Work that relies on an answer needs that conflict resolved first. The Orchestrator decides how to arrange the work."; for the clause: "An accepted standing approval is evidence of what its giver has already decided." Stating the action as waiting now answers only its timing, which tightens. Whether each line keeps to the answer is graded on the diff at closeout | -
  > - Task_2: the second answer in ADR-D-0131 and ADR-D-0129 | maps to the brief | cited | brief: "The general decision establishes whose authority it carries and what makes it trustworthy. What each approval settles depends on what that particular approval was given for."; "Accepting the result and merging still await the owner." | -
  > - Task_3, records part: the third answer in ADR-D-0133, checked against ADR-D-0132 | maps to the brief | cited | brief: "A departure from a means in the brief uses the same test as other design findings."; "The cost of the improvement has no bearing on that judgment. The run settles changes to its own mechanics, such as how it counts progress." | -
  > - Task_3: the accepted ADR-D-0097:26 reported for Counsel and not rewritten | maps to the brief | cited | brief: "that is a value question for the owner through Counsel, not a rewrite" | -
  > - Task_4: each affected record's `consulted` keeps its entries and adds the models of this change, Neon wherever consulted | maps to the brief | inferred | extends brief: "Each of the two records names, in its `consulted` field, the model he talked with about the decision and the model that wrote the record." (told for two records; its extension to later records is tagged inferred with no record of its own); cheap to undo | -
  > - Rollback / Safety: the push goes under the standing approval | maps to the brief | cited | standing approval, `common.md`, Standing Approvals, committed at HEAD: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." It records its giver and his acceptance ("The common rule proposed, accepted.", 2026-09-30); whether those words were said is not something a file can show | -
  > - Decision Log entry 2: the nine plan-review points taken in | maps to the brief | cited | as the tasks above; the plugin delivery and the `consulted` line carry their own grades | -
  >
  > - `Human-only conditions pending: none; the brief's two pass conditions carry no agent-checkable or human-only mark`
  > - `Scenarios: none`

- 2026-12-15: Wave 1: three Workers on Claude Opus 5.5 at high reasoning effort, all done, validator, smoke tests and `git diff --check` passing. Task_1: ADR-D-0136:10,26,31,35,46,53,64 and ADR-D-0145's Decision (one line split in three), Why, Validation, Not covered, More Information; two cases changed from ADR-D-0065, each named. Task_2: ADR-D-0131 (title, fork, a Decision line, Why, a rejected alternative, Not covered, Validation, More Information) and ADR-D-0129:24,46,53,64; one case changed from ADR-D-0052, named. Task_3: ADR-D-0133:27,33,39-40,55-56,62,68 and ADR-D-0132:23, `value-level-operation.md`:95, `counsel/SKILL.md`:79; one case changed from ADR-D-0054, named. These drafts are pinned for the Neon consultation at the next commit.

- 2026-12-15: The revision's plan review closed with nothing open at e9b63ef4, after six and then three findings. Reading written. Plan-draft audit dispatched, same template, `Changes since: none`.
- 2026-12-15: Plan-draft audit of the revision returned: ADR-D-0148 and Task_6's plugin part `ask-now`; three items marked `direction`. The verdict as returned, without its comparison lines, local paths as placeholders:

  > Value audit, plan draft (the plan as revised, graded whole). Verdict: one decision is `ask-now`, carried by two item lines: ADR-D-0148 replacing the accepted ADR-D-0097, and the plugin text that follows it (Task_6). Everything else is `cited` or `inferred`; three items are marked `direction`.
  >
  > The dispatch matched the fixed template. The machine's record was read. No notes file was opened. The readings file was opened only after the grades were fixed, in two reads of the same file (lines 950-967, then 933-949, because the section for this position defers to the earlier one); no grade changed afterwards.
  >
  > All repository paths below are under `<working tree>\`.
  >
  > - `Position: plan draft`
  > - `Documents read: docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md; docs/product-philosophy.md; docs/product-philosophy-companion.md; docs/engineering-philosophy.md; docs/engineering-philosophy-companion.md; docs/coding-agent/rules/common.md (pointer lines and Standing Approvals, committed at HEAD 0c69d1c9); artifact: docs/coding-agent/plans/active/decision-records-at-intent-altitude-owner-answers-plan.md. Read to understand, never as support: ADR-D-0097 (accepted) and ADR-D-0132 (proposed) under docs/coding-agent-orchestration-harness/decisions/.`
  > - `Product basis: philosophy (docs/product-philosophy.md, ratified 2026-11-11), with the brief in the product owner's own words`
  > - `Not audited: none`
  > - `Missing inputs: none`
  > - `Value documents changed in range: none (plan draft has no range). Noted outside any range: the brief's fourth bullet under "Three questions raised on pull request 122, 2026-12-15" is tagged "Counsel's inference from the third answer above, 2026-12-15. The owner has yet to accept any replacement record." and carries no ratification record of its own, so it is no support; the section's closing constraint ("Any further change of outcome remains a question for the owner.") is likewise tagged inferred with no record of its own and is not relied on below.`
  >
  > Items:
  >
  > - Goal, first sentence: the six proposed records say what was ratified on 2026-12-15, each change named, and the set returns for acceptance by name | maps to the brief | cited | brief, "Three questions raised on pull request 122, 2026-12-15": "Go ahead with those three, then bring me back the final set."; brief, Limits: "Acceptance is by name, as the standard says" | -
  > - ADR-D-0148 wherever the plan carries it: the Goal's second sentence and "33 proposed records", Definition of Done 2's clause "or for ADR-D-0148 on Counsel's inference", planner-added requirement 1's parenthesis, Scope, the record part of Task_6, Rollback's "a new proposed ADR-D-0148", and the Decision Log's re-plan entry and the last point of its revision-review entry | scope expansion | ask-now | none found. The only statement that names ADR-D-0097 or a replacement is the brief's fourth bullet, which is Counsel's inference with no ratification record. The ratified statements point the other way on route: brief, What the work gives: "The decisions themselves do not change. The work moves altitude, not outcome; where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite."; brief, Directed before the run was planned: "The records whose decision the check finds stale or contradicted reach him first, as value questions through Counsel, before the rest is rewritten"; brief, Left out on purpose: "Changing any decision's outcome." | Reasons: the item depends on a statement tagged inferred with no ratification record of its own; it changes the outcome of an accepted record that none of the three ratified answers names (under ADR-D-0097 Counsel may settle a question from its own reading and hears only questions the person would tell apart; under ADR-D-0148 neither holds for a design finding), which is beyond the three ratified changes; and the ratified route for a decision found contradicted is a question to him first, not a replacement record written first. It tightens who decides and loosens nothing; it is held for want of support, not for risk. Value question: "When the people doing the work notice a better design that only your customers would experience, in a part you never use yourself, must that always come to you to decide, or may Counsel settle it from its own reading of what you have said and tell you at the end? And do you want the rule that lets Counsel answer from its own reading replaced now, with the set you are about to accept, to say so?"
  > - Task_6, plugin part: `counsel/SKILL.md` and `value-level-operation.md` changed so that Counsel's own reading does not settle an escalated design finding and Counsel has no path to return, release or veto it | scope expansion | ask-now | none found for the part on Counsel's reading and return; same reasons as the line above, since it writes ADR-D-0148's changed outcome into the plugin's text while ADR-D-0097 is the record in force. The narrower part, that the level limit does not send such a finding back, would on its own extend brief: "A change to what people experience from the feature reaches the person directing the work, even if that person never uses it." as the Task_3 plugin item does | Reasons as above; the same value question answers it
  > - Definition of Done 1: each answer written into the records it names, nothing beyond it changes an outcome, a further difference reported and not made | maps to the brief | cited | the three gives-statements of that section; brief, What the work gives: "where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite" | -
  > - Definition of Done 2 (without its ADR-D-0148 clause), with the More Information clauses of Tasks 1 to 3: each record whose outcome changes names the old record, the case and the owner's word | maps to the brief | inferred | extends brief: "The records rewritten for ADR-D-0016 and ADR-D-0020 state a decision other than the old record's wording, so they reach him by name"; product philosophy, 3: "The telling is not optional"; cheap to undo | -
  > - Definition of Done 3 and Task_4: the Neon consultation held, drafts pinned by a commit, proposals and dispositions recorded, no record edited in the task | maps to the brief | cited | brief: "Try out the Neon consultation idea in this work where applicable, so we can also test if that helps."; "For this work the owner also asked to try consulting Neon where applicable to see whether it helps with design decisions." (means, followed) | -
  > - Definition of Done 4, and the command validation of each task, the file-name length check included | internal mechanics | inferred | extends engineering philosophy, 2: "Contents that say what is so"; cheap to undo | -
  > - Planner-added requirement 1 (without its ADR-D-0148 parenthesis): what each Worker report gives | internal mechanics | inferred | extends engineering philosophy, 2: "A guess is not written as a finding"; cheap to undo | -
  > - Planner-added requirement 2: a pointer to another record is checked against that record | maps to the brief | inferred | extends brief: "A clause of an old record's Decision that a rewrite does not carry must be held by a named accepted record; the plugin's text stating it is not enough."; cheap to undo | -
  > - Scope: ADR-D-0129, 0131, 0132, 0133, 0136, 0145 | maps to the brief | cited | the three headings of the brief's section name these six | -
  > - Scope and Task_3, plugin part: `value-level-operation.md` and `counsel/SKILL.md` changed so that the handoff's owner-experience test does not send a design finding back | maps to the brief | inferred | extends brief: "A change to what people experience from the feature reaches the person directing the work, even if that person never uses it."; engineering philosophy, 5: "The harness's text holds how decisions are carried out." No statement names plugin text. It sends more to the owner; cheap to undo on an unmerged branch. It leaves the plugin's text at odds with the literal ADR-D-0097:26 while that record is in force, which the question above also settles | direction
  > - Scope: any other plugin reference changed where it contradicts a record as ratified, named in the Decision Log first | maps to the brief | inferred | the same two statements, with brief: "An accepted standing approval is evidence of what its giver has already decided." and "A run can plan for an action that will need permission later."; cheap to undo. Each such change is graded on the diff at closeout | direction
  > - Non-goal and Decision Log entry 1: the corrections plan's held Task_6 replaced by Task_1 | maps to the brief | cited | brief: "a plan to ask before publishing settles when to ask about publication. It leaves a conflict over what customer data to collect unanswered." | -
  > - Non-goal: waiver or relay for an unbriefed goal envelope (ADR-D-0134, ADR-D-0137) raised, unchanged | maps to the brief | cited | brief: "where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite" | -
  > - Non-goal: acceptance, retirement, the plugin version and the merge follow his word | maps to the brief | cited | brief, Limits: "Acceptance is by name"; product philosophy, 3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." | -
  > - Design, Task Waves, the integrated review after Wave 4, the pinned commit, the models in Context | internal mechanics | inferred | extends engineering philosophy, 4: "The route. Steps, methods and the order of work are the reader's."; brief: "How is the Orchestrator's"; cheap to undo | -
  > - Design and Task_4: who decides each Neon proposal (the Orchestrator what is editorial, Counsel a trade-off against the owner's objectives, the owner through Counsel a change of outcome, which is not made) | maps to the brief | inferred | extends the Neon means above and brief: "that is a value question for the owner through Counsel, not a rewrite". The line the plan quotes is in a rule file, which is no value document. It tightens who decides; cheap to undo | -
  > - Assumption: the answers' examples are not written into the records as their scope | maps to the brief | cited | brief: "a detail stays when the decision would not bind without it, or a first-time reader would not understand the decision without it"; engineering philosophy, 4: "A list of cases is incomplete the day a new one appears; a reason covers it." | -
  > - Task_1: the first answer in ADR-D-0145 and ADR-D-0136, with the standing-approval clause at ADR-D-0136:26 | maps to the brief | cited | brief: "A run can plan for an action that will need permission later. The action waits for that permission. The work undertaken must still be justified by what was agreed."; "Work that relies on an answer needs that conflict resolved first. The Orchestrator decides how to arrange the work."; for the clause: "An accepted standing approval is evidence of what its giver has already decided." Whether each line keeps to the answer is graded on the diff at closeout | -
  > - Task_2: the second answer in ADR-D-0131 and ADR-D-0129 | maps to the brief | cited | brief: "The general decision establishes whose authority it carries and what makes it trustworthy. What each approval settles depends on what that particular approval was given for."; "Accepting the result and merging still await the owner." | -
  > - Task_3, records part: the third answer in ADR-D-0133, checked against ADR-D-0132 | maps to the brief | cited | brief: "A departure from a means in the brief uses the same test as other design findings."; "The cost of the improvement has no bearing on that judgment. The run settles changes to its own mechanics, such as how it counts progress." | -
  > - Task_3 and Task_6 acceptance: the accepted ADR-D-0097 itself reported for Counsel and left unchanged | maps to the brief | cited | brief: "that is a value question for the owner through Counsel, not a rewrite" | -
  > - Task_5: the record edits the Decision Log marks taken are written, nothing kept or not taken, no case decided differently from 3969ee40 | maps to the brief | inferred | extends the Neon means ("to see whether it helps with design decisions") and brief: "where detail is irrelevant to the decision and doesn't help with making it easier to understand, omitting it is generally the right choice"; engineering philosophy, 5: "Each thing is written once"; cheap to undo. Whether each edit keeps its outcome is graded on the diff at closeout | -
  > - Task_5: each affected record's `consulted` keeps its entries and adds the models of this change, Neon wherever consulted | maps to the brief | inferred | extends brief: "Each of the two records names, in its `consulted` field, the model he talked with about the decision and the model that wrote the record." (told for two records; its extension to later records is tagged inferred with no record of its own); cheap to undo | -
  > - Decision Log, Neon dispositions 2, 3 and 5 (ADR-D-0133 delegates the test to ADR-D-0132; ADR-D-0145 collapsed with its sentence on dependent work kept; plain permission wording, file name kept) | maps to the brief | inferred | extends the three gives-statements, with for the kept sentence brief: "Work that relies on an answer needs that conflict resolved first. The Orchestrator decides how to arrange the work."; cheap to undo | -
  > - Decision Log, Neon disposition 1: standing approvals given one home in ADR-D-0131, taken in part; ADR-D-0136's support sentence kept limited to the authority to take an irreversible or outward-facing action, the broadening named to Counsel and not made | maps to the brief | inferred | extends brief: "What each approval settles depends on what that particular approval was given for."; "where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite"; cheap to undo. The brief's sentence does not itself confine an approval's support to such actions, so how far the kept wording delivers the second answer is graded on the diff at closeout | direction
  > - Decision Log, Neon disposition 4: one test at both plugin handoffs not taken, nor a return by Counsel of an escalated finding as trivial | maps to the brief | cited | brief: "that is a value question for the owner through Counsel, not a rewrite" (ordinary judgement questions, on which no answer was ratified, are left as they are). Its closing reference to Task_6 follows the ask-now item | -
  > - Decision Log entry of the plugin text reported by the Workers and not changed (the mandate's lines; ADR-D-0097:26, `value-level-operation.md`:81, `counsel/SKILL.md`:84 for Counsel) | maps to the brief | cited | brief: "that is a value question for the owner through Counsel, not a rewrite" | -
  > - Decision Log entries of the two plan reviews' points taken in | maps to the brief | cited | as the tasks above; the plugin delivery, the `consulted` line and ADR-D-0148 carry their own grades | -
  > - Rollback / Safety: the push goes under the standing approval | maps to the brief | cited | standing approval, `docs/coding-agent/rules/common.md`, Standing Approvals, committed at HEAD: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." It records its giver and his acceptance ("The common rule proposed, accepted.", 2026-09-30); whether those words were said is not something a file can show | -
  >
  > - `Human-only conditions pending: none; the brief's two pass conditions carry no agent-checkable or human-only mark`
  > - `Scenarios: none`

- 2026-12-15: The reduced plan's review closed with nothing open at 051be8d3. Reading written. Plan-draft audit dispatched, same template, `Changes since: none`.

## Decision Log (append-only; re-plans and major discoveries)
- 2026-12-15: The corrections plan's Task_6 is replaced by Task_1 here, on the owner's answer.
- 2026-12-15: Plan review (GPT-6.3 Astra through Orca): six open, all taken in: the standing-approval interface at ADR-D-0136:26 given to Task_1 with Task_2; the plugin's delivery of a customer-only design finding (`value-level-operation.md`, `counsel/SKILL.md`) owned by Task_3, ADR-D-0097:26 flagged for Counsel; a Neon trade-off goes to Counsel; ADR-D-0133's reasons and revisit lines; the drafts pinned and `consulted` kept; Context and concrete acceptance checks. Re-review: three narrower points taken in (the support test kept as it is on audited sides; the four exclusions and the merge cases tested; Neon credited wherever consulted).

- 2026-12-15: Plugin text reported by the Workers, not changed: `value-audit-mandate.md`:45, :58, :68 (a standing approval's reach): step 1's other reasons (scope, conflict, loosening) are tested on their own before `cited`, and :45 concerns the outward-action test on a side with no document, so nothing contradicts ADR-D-0131 as ratified. For Counsel, not edited: ADR-D-0097:26 (accepted) reads the owner-experience test literally; `value-level-operation.md`:81 and `counsel/SKILL.md`:84 limit what reaches the owner to philosophy-level questions; the completed design-led-long-runs brief:55 says "only when it changes what you would experience".
- 2026-12-15: Neon consultation (Gemini 4 Neon at high reasoning effort, started through Orca, on the drafts pinned at 3969ee40). The drafts' approach: each answer written into every record it names, ADR-D-0136 carrying a standing-approval sentence inside its condition bullet, ADR-D-0133 restating the finding test in five sections, ADR-D-0145 splitting its Decision into four bullets, a design-finding carve-out added beside the owner-experience test at the two plugin handoffs. Neon's five proposals and their disposition:
  - 1, standing approvals given one home in ADR-D-0131: taken in part. Taken: ADR-D-0129's support clause becomes a pointer ("as evidence of what its giver has already decided (ADR-D-0131)") and its repeated qualifier goes; ADR-D-0136 loses its clause on acceptance and merge (merge authorization is its Not covered); ADR-D-0131's title is tightened, and of its rejected alternatives the one on scope (line 37) is restated as the realistic one: taking scope or product intent from a permission, while the grant alone still establishes the authority it was given for (line 36 kept). Kept: ADR-D-0136's support sentence stays limited to the authority to take an irreversible or outward-facing action, because broadening it to any item a standing approval was given for would decide a case differently from the drafts and from the plugin's audit (an approval supports a grade only by passing step 1's outward-action test); that broadening is named to Counsel as Neon's proposal and not made.
  - 2, ADR-D-0133 delegates the finding test to ADR-D-0132 and the run's-mechanics example moves to ADR-D-0132: taken; ADR-D-0133 keeps one motivating phrase and the named change in More Information. No case changes.
  - 3, ADR-D-0145 collapsed to three direct bullets, its self-contradiction removed, the clause on dependent work and the Orchestrator's arrangement dropped; ADR-D-0136's line naming ADR-D-0145's condition dropped: taken in part (amended on the plan review): the collapse and the self-contradiction are taken; the clause on dependent work stays as one short sentence, since ADR-D-0136's Not covered and More Information point to ADR-D-0145 for it and the unit gate does not decide how independent work is arranged. ADR-D-0136 keeps that line: ADR-D-0137 and ADR-D-0144 send a changed unit back to "the conditions of ADR-D-0136", and a review of 2026-12-14 required the condition to be named there.
  - 4, the two plugin handoffs use one test, "what someone would experience": not taken, because it would change ordinary judgement questions, on which he gave no direction. Its fallback (Counsel returns a mis-escalated finding as trivial) is not taken either, on the plan review: ADR-D-0132 holds the part until the owner answers or the audit reads it trivial, so a return by Counsel would strand the hold or let Counsel decide it; Counsel may ask for clarification and send it on (Task_6).
  - 5, plain permission wording in place of "its moment", ADR-D-0145's title shortened: taken; the file name is kept so that pointers stay valid.
- 2026-12-15: Counsel's inference recorded in the brief (the third answer reaches the person directing the work: a design finding about customers alone is not stopped at Counsel by ADR-D-0097 or answered by Counsel on its own; a correction to ADR-D-0097 is proposed for his acceptance by name; ordinary task questions and Counsel's authority on other matters stay as they were). Re-planned: Task_5 (Neon's dispositions) and Task_6 (the delivery and ADR-D-0097) added; the revision goes to plan review and a new plan-draft audit.
- 2026-12-15: Plan review of the revision (GPT-6.3 Astra): six open, all taken in: ADR-D-0145 keeps its sentence on dependent work; no path for Counsel to return an escalated finding; ADR-D-0131's line 37 only; ADR-D-0148's Validation scoped and a quoted relay told apart from a reading; Task_4 consultation only, Task_5 record edits with their own checks against 3969ee40, Task_6 delivery, an integrated review after Wave 4; ADR-D-0148 named as Counsel's inference and the 33rd proposed record, ADR-D-0097 unchanged.
- 2026-12-15: Task_6 held, not built: the plan-draft audit grades ADR-D-0148 and its plugin part `ask-now` (Counsel's inference carries no ratification of its own, and the change reaches an accepted record beyond the three answers; the ratified route is a question to him first). Its value question goes to the owner through Counsel. The plan without it returns to plan review of the delta and a new plan-draft audit; the set stays at 32.
- 2026-12-15: Review of the reduced plan: one open, taken in: Task_3's plugin part narrowed to the owner-experience filter not rejecting a design finding; delivery stays the records' requirement, Counsel's handling pending the owner's answer.
## Notes
- None.
