# Plan: Decision records at intent altitude: corrections to the final set before acceptance

- status: done
- generated: 2026-12-15
- last_updated: 2026-12-15
- work_type: docs

## Goal
- The 30 proposed records of pull request 122 (ADR-D-0119 to ADR-D-0145, ADR-I-0008 to ADR-I-0010) carry no discrepancy that the owner's direction of 2026-12-15 sends for correction: the findings on proposed records in Counsel's research note `docs/coding-agent/briefs/active/adr-intent-coverage-astra.md` (main checkout, untracked, Counsel's), the open review threads of pull request 122, and the plugin text those threads show at odds with a proposed record. Each correction keeps the ratified intent; one that would change what a decision decides is raised to the owner through Counsel and not made.

## Definition of Done
- Every finding the note makes on a proposed record (the P rows) has one disposition in the Decision Log: corrected (record and line), kept with the reason, or raised to Counsel as a possible change of decision.
- Every open review thread on pull request 122 is answered on its merits, fixed or standing for a stated reason; at the reviewed closeout, whether or not anything was split, the Orchestrator records each thread's fix or reason in the run record and the pull request description. No reply is posted on a thread and no thread is resolved on GitHub: no standing approval covers a message sent there, so that waits for the owner.
- No proposed record's decision changes. Where a correction would decide a case differently from the old record it replaces, it is reported and not made.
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
  - The second change Counsel's message of 2026-12-15 proposed, which the plan-draft audit held for the owner as changing an accepted decision: that an accepted standing approval counts as the authority for the act it covers and nothing more, settling no separate question of scope or value, standing in for neither merge authorization nor a person's judgement of a result, and never admitting an outward act to a goal run's autonomous execution (ADR-D-0129, ADR-D-0131, ADR-D-0136). Pending with Counsel, who puts it to the owner in terms of experience; built only on his answer, by a revision of this plan. The first change is no longer a Non-goal: checked against the original intent on the owner's word, it is Task_6.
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
  The note's section "Audit, permission and scope of a grant", rows naming P129, P131, P134, P136 and P145, in the parts that restate accepted records; the changes to ADR-D-0065 and ADR-D-0052 that Counsel proposed are not built here (Non-goals; the first, checked against the original intent, is Task_6). (2) ADR-D-0129:22-26: the Decision states what its own Validation (line 53) and ADR-D-0052:66 already have, that a grade may be supported by an accepted standing approval, which is its giver's word and not the Orchestrator's; ADR-D-0131 and ADR-D-0145 point to ADR-D-0075 and ADR-D-0085 for the limits those records already decide, a person's judgement of a goal run's result and no outward act in autonomous execution, without adding to them. (3) ADR-D-0136:35 (the shortcuts "only a verdict that grades every item" and "An item stated in no document but cheaply undone is let through"), with line 28 that refers to such extensions: limited to auditable items and extensions of statements the verdict names, as its own Decision line 26 has it. (4) ADR-D-0129:52: the Validation line tests who set or could change the binding grade, not that the Orchestrator formed its own reading (ADR-D-0130). (5) ADR-D-0134:31 ("once a judge has checked the unit" made timing-neutral) and 0134:53 (non-trivial work). ADR-D-0145's discount line (note row M65 → P136/145) is left to Task_6.
- acceptance:
  - Each line the description names is corrected or reported kept with the reason; nothing decides a case differently from ADR-D-0052, ADR-D-0064 or ADR-D-0065.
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
    detail: "Each changed line against the note's finding, the old record and the brief; no decision's outcome changes, and any difference is reported and not made"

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

### Task_6: The waiting action restated to its original intent
- type: docs
- owns:
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0136-*.md
  - docs/coding-agent-orchestration-harness/decisions/ADR-D-0145-*.md
- depends_on: [Task_5]
- description: |
  The owner's word of 2026-12-15, relayed by Counsel on the first of the two raised changes: "Can't just decide from that. Both could be going too far towards either extremes. I'd like it checked against the original intent and modified or trimmed accordingly." The history, stated plainly: the accepted words never had the qualifier (ADR-D-0041:34 at d73be9ea, "an action so stated does not count against the third condition", carried by ADR-D-0065:32); the plugin's text added it from its first implementation (d73be9ea `lifecycle-gates.md`:25, `value-audit-mandate.md`:38-45), and the value-level-operation plan logged that on 2026-10-02 as "narrower than ADR-D-0041's words, in the safe direction" (`docs/coding-agent/plans/completed/value-level-operation-plan.md`:1582-1584). The original intent: the source brief has the action stop because "a brief covers the intent, not the moment" (`docs/coding-agent/briefs/completed/value-level-operation-brief.md`:48); ADR-D-0065's Why (line 38) protects the unit's fit to the brief, and only its rejected alternative (line 46) rejects stopping every unit with a publish. The comparison is limited to items that otherwise qualify and carry an independent hold: an unsupported scope expansion already fails ADR-D-0065:26's coverage test on its own, so the only case where the accepted words alone could read otherwise is an action stated as waiting that one statement covers while another conflicts with it, held above the run for the conflict. ADR-D-0065 read as a whole decides that case as the restatement does: its Why (line 38) has the brief carry that person's authority "only as far as the unit actually fits it", which a held conflict leaves unestablished, and the discount answers only its rejected alternative (line 46), the stop owed to timing. Restate, distinguishing throughout an item the audit actually holds from one counted against the unit's authorization: the action is still graded and still held for its moment (ADR-D-0145:24); it does not count against the authorization, under either of ADR-D-0136:26's tests, when that waiting is the only reason it would be held; any other reason counts as for any item. Lines: ADR-D-0136:26, 31, 35, 46, 53 and ADR-D-0145:19, 23, 51 as each needs it. More Information of each states the history above in a sentence, names that case, and says why the record read as a whole decides it the same way. If the Worker cannot show that from ADR-D-0065's own text, the restatement is not made and the case is reported, to go to the owner through Counsel. Nothing else.
- acceptance:
  - The restatement decides no case differently from ADR-D-0065 read as a whole, nor from the plugin's text since d73be9ea; otherwise it is not made and the case is reported.
  - Planner-added requirements met.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each changed line against the original intent named in the description, ADR-D-0065 and the brief"

## Task Waves (explicit parallel dispatch sets)

- Wave 1 (parallel): [Task_1, Task_2, Task_3, Task_4]
- Wave 2: [Task_5]
- Wave 3: [Task_6]

## Rollback / Safety
- Edits to proposed records and three plugin references on an unmerged branch; reverting the commits undoes them. Nothing is accepted, retired or merged by this plan. The push goes under the standing approval for a reviewed change whose closing audit holds nothing; acceptance and merge wait for the owner.

## Progress Log (append-only)
- 2026-12-15: Plan drafted; main 32dad2f8 merged in.
- 2026-12-15: Plan review by a Codex session on GPT-6.3 Astra (high, standard speed) started through Orca: six open, then two, then one, each taken in; closed with nothing open at 66ddd505. The Orchestrator's reading written to the readings file before the plan-draft audit.
- 2026-12-15: Plan-draft audit dispatched to `coding-agent-orchestration-harness:harness-auditor`, Fable 5.2 at high reasoning effort, verbatim: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/completed/decision-records-at-intent-altitude-corrections-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: none.`
- 2026-12-15: Plan-draft audit returned, two items `ask-now`. The Auditor's account and the verdict record, as returned, without its comparison lines, local absolute paths written as placeholders:

  > Verdict: two items are `ask-now`; everything else is `cited` or `inferred`. The dispatch matched the fixed template. No notes file was opened, and the readings file was opened once, after the grades were fixed. The value documents and the Standing Approvals section match HEAD (bc2c4b66) in `<working tree>`.
  >
  > - Position: plan draft
  > - Documents read (all under `<working tree>\`):
  >   - `docs\coding-agent\plans\completed\decision-records-at-intent-altitude-corrections-plan.md`
  >   - `docs\coding-agent\briefs\active\decision-records-at-intent-altitude-brief.md`
  >   - `docs\product-philosophy.md` and `docs\product-philosophy-companion.md`
  >   - `docs\engineering-philosophy.md` and `docs\engineering-philosophy-companion.md`
  >   - `docs\coding-agent\rules\common.md` (pointer lines and Standing Approvals only)
  >   - For understanding only, never as support: ADR-D-0065, ADR-D-0136, ADR-D-0145, and `plugins\coding-agent-orchestration-harness\skills\orchestration-harness\references\lifecycle-gates.md` lines 56-79
  > - Product basis: philosophy (pointer line in `common.md`, ratified 2026-11-11 per its companion), and brief in the product owner's words
  > - Not audited: none
  > - Missing inputs: none. The brief carries its ratification record and product basis, and both companions carry a ratification record. The brief has no entry dated 2026-12-15, so the plan's quotation of the owner's words of that day and of "Counsel's message of 2026-12-15" was disregarded as a plan claim.
  > - Value documents changed in range: none (plan draft, no range)
  >
  > Items:
  >
  > - DoD 1, every P-row finding gets one disposition (corrected, kept, raised) | maps to the brief | cited | brief, Pass conditions: "The check's result for every record is recorded: meets, rewritten (to which), split (into which), retired (material where), or raised."; brief constraint: "The decisions themselves do not change. The work moves altitude, not outcome; where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite." | -
  > - DoD 2, every open review thread on pull request 122 fixed or answered on its merits (the fixing and the recorded reason) | maps to the brief | cited | brief: "Every accepted record ... is checked against the standard the plugin already carries"; the constraint quoted under DoD 1 | -
  > - DoD 2, posting replies on the review threads of pull request 122 on GitHub, to the extent "answered" means that | maps to the brief | ask-now | no standing approval covers it. The first entry covers "publish its branch and open pull requests" and names no message sent on a thread; the third needs "a yes of the owner's that Counsel relays in his words, naming the act", and the brief records none. | Reason: outward-facing (a message sent, a write to an external service), no standing approval covers it, and the plan does not state it as waiting. This test is the only reason for the grade. Value question: may a run post replies on the review threads of its own open pull request without asking first, as it may publish its branch and open the pull request, or does each such reply wait for your yes?
  > - DoD 3 exception and Task_1 parts (1) and (2), wherever they decide a case differently from ADR-D-0065, ADR-D-0052 or another accepted record | maps to the brief, but against its constraint | ask-now | brief constraint: "The decisions themselves do not change. ... where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite."; brief, Left out on purpose: "Changing any decision's outcome."; product philosophy section 3, which bears the other way on content: "What cannot be undone, and what reaches outside the work, waits for the person's yes." | Reasons: (a) the item changes accepted decisions by rewrite on Counsel's direction, which loosens who decides, since the brief keeps a changed decision for the owner. (b) The statements conflict: philosophy section 3 favours the tighter content and the brief's constraint forbids the change without his word. (c) The brief has no ratification record for a direction of 2026-12-15; the plan's quotation is not support, and as quoted it names neither change. Tightening is not the reason for the hold. ADR-D-0065 line 32 has "an action so stated does not count as an item held above the run" without condition, and the plan itself says these corrections are written "as changed from ADR-D-0065 or ADR-D-0052". Value question in two parts. First: when a unit of work contains an outward or irreversible act stated as waiting for its own yes, should that statement let the unit start only when the timing of the yes is the sole thing in the way, so that an act also out of scope or unsupported still holds the unit, where today so stating it is enough? Second: should an accepted standing approval count as the authority for the act it covers and nothing more, never settling a separate question of scope or value, never standing in for merge authorization or a person's judgement of a result, and never admitting an outward act to a goal run's autonomous execution? Both differ in some cases from records you accepted; are the changes yours, to go into the proposed records before you read them?
  > - DoD 3 otherwise, no proposed record's decision changes, and each change is stated in More Information and named to Counsel | maps to the brief | cited | the brief constraint quoted above | -
  > - DoD 4, validator and smoke tests pass, `git diff --check` clean, cited record file names resolve | internal mechanics | inferred | extends engineering philosophy section 2, "Contents that say what is so", and brief: "A clause of an old record's Decision that a rewrite does not carry must be held by a named accepted record" | -
  > - Planner-added 1, Worker reports give before and after per line and whether the decision alters | maps to the brief (tightens how its constraint is checked) | cited | brief constraint: "The decisions themselves do not change." | -
  > - Planner-added 2, an act stays an act, a limit a limit, a conditional keeps its condition, no added qualifier | maps to the brief | cited | the same brief constraint; engineering philosophy section 2: "A limit is written as a limit and not dressed as the behaviour that was wanted." | -
  > - Planner-added 3, a pointer is checked against the record's Decision and Not covered | maps to the brief | cited | brief: "A clause of an old record's Decision that a rewrite does not carry must be held by a named accepted record; the plugin's text stating it is not enough." | -
  > - Non-goal, the note's findings on accepted records outside the set | maps to the brief | inferred | extends brief: "The final set of the records rewritten in pull requests 113, 114, 116 and 117 reaches him as one pull request"; cheap to undo, since the run stays open | -
  > - Non-goal, marking accepted, retiring the 18 old records, the plugin version | maps to the brief | cited | brief Limits: "Acceptance is by name, as the standard says"; brief: "he accepts its records by name" | -
  > - Non-goal, the seven unchecked records of the last area | maps to the brief | inferred | extends the same 2026-12-08 gives-statement on the final set; the brief's line placing the seven after this set is tagged inferred with no ratification record of its own, so it is not relied on | -
  > - Non-goal, the unbriefed goal envelope question is raised to Counsel and not changed | maps to the brief | cited | brief constraint: "that is a value question for the owner through Counsel, not a rewrite" | -
  > - Design, four parallel writing tasks by cluster, no alternative weighed | internal mechanics | inferred | extends engineering philosophy section 7, "It does not come from parts added for cases nobody has asked for"; the product philosophy leaves out "How much runs at once" | -
  > - Scope and Notes, `last_updated` of `orchestrator.md` and `worker.md` set to the date of their edit | internal mechanics | inferred | extends engineering philosophy section 2: "A fact that may change carries the date it was seen." | -
  > - Assumption, the note's line references hold at e33d5c0f | internal mechanics | inferred | extends engineering philosophy section 2: "A guess is not written as a finding"; it is stated as an assumption and is cheap to undo | -
  > - Task_1 parts (3), (4), (5), and those parts of (1) and (2) that only restate an accepted record | maps to the brief | cited | the brief constraint; engineering philosophy section 5: "A decision record holds one decision at the level of intent" | -
  > - Task_1 acceptance, the records stay separate with no new split or join | maps to the brief | cited | brief, 2026-12-14: "The clause of ADR-D-0134 ... has a record of its own."; "The other four joins stay" | -
  > - Task_2, ADR-D-0144, ADR-D-0123 and ADR-D-0140 corrections | maps to the brief | cited | the brief constraint; brief on wording: "so that the statement holds when that other thing changes" | -
  > - Task_2, `lifecycle-gates.md` line 75 asks the person only where step 3 pauses | maps to the brief | cited | brief, 2026-11-25: "A run that finds it must change the shape of something other work could rely on makes the change and tells him in a line, where what the run can read settles that nothing relies on it. He is asked only where that cannot be settled." | -
  > - Task_3, ADR-D-0124, ADR-D-0127, ADR-D-0128, ADR-D-0132 (title included) and ADR-D-0133 corrections, with anything broader reported and not made | maps to the brief | cited | the brief constraint; brief: "can say what it decides from its title" | -
  > - Task_3 and Task_4, the one-decision test on ADR-D-0128 and ADR-D-0138: split under provisional ADR-D-0146 or ADR-D-0147 only where the clause binds under every weighed alternative, otherwise raised | maps to the brief | cited | brief: "A clause that would still bind with the first gone is a decision of its own. The run applies this test to every record it checks"; brief, 2026-11-25: "A way of retiring it that no record weighed does not count."; Core scenario 2: "split into two, each accepted by name". The one-way-or-every-way reading the owner left open is not decided by the plan. | -
  > - Task_4, ADR-D-0119, ADR-D-0120, ADR-D-0138 and ADR-I-0008 corrections | maps to the brief | cited | the brief constraint | -
  > - Task_4, sidecar trigger text in `bootstrap-lifecycle.md`, `rule-suite-fast-path.md` and `rule-suite-templates.md`, mirrored into `docs/coding-agent/rules/index.md`, with the ADR-D-0143 record unchanged | maps to the brief | cited | brief, 2026-11-25: "Agents open the file only when doing lifecycle work on the rules"; "never as a step of a task that is not about the rules. What shows the decision broken is a task that is not about the rules opening the file." | -
  > - Task_5, renumber any split, repair pointers, update the set named for acceptance in the run record | maps to the brief | cited | brief on held clauses (quoted under Planner-added 3); brief Limits: "Acceptance is by name" | -
  > - Task_5, update of pull request 122's description | maps to the brief | cited | standing approval, `common.md`: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." The description is part of the pull request the run opened. The entry carries its acceptance record ("The common rule proposed, accepted.", 2026-09-30); whether those words were said a file cannot show. | -
  > - Rollback / Safety, the push of the branch after review; acceptance and merge wait for the owner | maps to the brief | cited | the same standing approval, on the same terms. It covers the push only once the unit is reviewed. The merge is stated as waiting and is not counted. | -
  > - Decision Log 2026-12-15 (first), six plan-review findings taken into the tasks | maps to the brief | cited, except that its first clause, the sole-reason discount reaching ADR-D-0136's coverage and no-hold lines, falls under the ask-now on DoD 3 and Task_1 | as the tasks above | -
  > - Decision Log 2026-12-15 (second), rows kept with the note's verdict; the goal envelope question raised and not changed | maps to the brief | cited | brief Pass conditions on the recorded result; the brief constraint | -
  >
  > - Human-only conditions pending: none marked. The brief's two pass conditions carry no agent-checkable or human-only mark. Acceptance of the set by name stays the owner's (brief, Limits).
  > - Scenarios: none

- 2026-12-15: The revision reviewed by the same Codex session: two open, both taken in; closed with nothing open at 4d928b74. The reading for the revision is in the readings file. New plan-draft audit dispatched, same template, `Changes since: none`.
- 2026-12-15: Plan-draft audit of the revision returned, nothing held: no item `ask-now`, none marked direction. The Auditor's account and the verdict record, as returned, without its comparison lines, local absolute paths written as placeholders:

  > Verdict: no item is `ask-now`. Every item is `cited` or `inferred`, none marked `direction`. The dispatch matched the fixed template. No notes file was opened. The readings file was opened only after the grades were fixed. The working tree at `<working tree>` is clean at HEAD eae7bdaa, so the value documents and Standing Approvals read are those at HEAD.
  >
  > - Position: plan draft
  > - Documents read (all under `<working tree>\`):
  >   - `docs\coding-agent\plans\completed\decision-records-at-intent-altitude-corrections-plan.md`
  >   - `docs\coding-agent\briefs\active\decision-records-at-intent-altitude-brief.md`
  >   - `docs\product-philosophy.md` and `docs\product-philosophy-companion.md`
  >   - `docs\engineering-philosophy.md` and `docs\engineering-philosophy-companion.md`
  >   - `docs\coding-agent\rules\common.md` (pointer lines and Standing Approvals)
  >   - For understanding only, never as support: ADR-D-0129, ADR-D-0134, ADR-D-0136, ADR-D-0052, ADR-D-0064, ADR-D-0065; `plugins\coding-agent-orchestration-harness\skills\orchestration-harness\references\lifecycle-gates.md` lines 50-84; `plugins\coding-agent-orchestration-harness\skills\rulebook\references\bootstrap-lifecycle.md` lines 140-164
  > - Product basis: philosophy (pointer line in `common.md`; version 1 ratified 2026-11-11 per its companion), and brief in the product owner's words
  > - Not audited: none
  > - Missing inputs: none. The brief is under `active/` and carries its ratification record and product basis; both companions carry a ratification record. The brief has no entry dated 2026-12-15, so the plan's quotation of the owner's words of that day ("Send the discrepancies for correction, then bring back the final set") and its references to Counsel's message were disregarded as plan claims; no grade rests on them. The earlier verdict logged in the Progress Log was not used as support.
  > - Value documents changed in range: none (plan draft, no range)
  >
  > Items:
  >
  > - DoD 1, every P-row finding has one disposition: corrected, kept with the reason, or raised | maps to the brief | cited | brief constraint: "The decisions themselves do not change. The work moves altitude, not outcome; where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite."; brief pass condition: "The check's result for every record is recorded: meets, rewritten (to which), split (into which), retired (material where), or raised." | -
  > - DoD 2, every open review thread on pull request 122 fixed or standing for a stated reason, recorded in the run record | maps to the brief | cited | brief: "Every accepted record ... is checked against the standard the plugin already carries"; the constraint quoted under DoD 1 | -
  > - DoD 2 and Task_5, each thread's fix or reason and the set to be accepted written into pull request 122's description at the reviewed closeout | maps to the brief | cited | standing approval, `common.md`: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." The entry carries its acceptance record ("The common rule proposed, accepted.", 2026-09-30) and is committed at HEAD; whether those words were said a file cannot show. I read the description as part of the pull request the approval lets the run open; the entry does not name an edit to a description in so many words, and the grade rests on that reading. | -
  > - DoD 2, no reply posted on a thread and no thread resolved on GitHub; that waits for the owner | maps to the brief | cited | product philosophy section 3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." The plan takes no such action. | -
  > - DoD 3, no proposed record's decision changes; a correction that would decide a case differently from the old record is reported and not made | maps to the brief | cited | the brief constraint quoted under DoD 1; brief, Left out on purpose: "Changing any decision's outcome." | -
  > - DoD 4, validator and smoke tests pass, `git diff --check` clean, every cited record file name resolves | internal mechanics | inferred | extends engineering philosophy section 2, "Contents that say what is so"; cheap to undo | -
  > - Planner-added 1, Worker reports give each line before and after and say whether the decision alters in any case | maps to the brief (tightens how its constraint is checked) | inferred | extends the brief constraint "The decisions themselves do not change."; the brief says nothing on how a Worker reports; cheap to undo | -
  > - Planner-added 2, an act stays an act, a limit a limit, a conditional keeps its condition, no added qualifier | maps to the brief | cited | the same brief constraint; engineering philosophy section 2: "A limit is written as a limit and not dressed as the behaviour that was wanted." | -
  > - Planner-added 3, a pointer is checked against that record's Decision and Not covered | maps to the brief | cited | brief: "A clause of an old record's Decision that a rewrite does not carry must be held by a named accepted record; the plugin's text stating it is not enough." | -
  > - Non-goal, the note's findings on accepted records outside the set are left out | maps to the brief | inferred | extends brief, 2026-12-08: "The final set of the records rewritten in pull requests 113, 114, 116 and 117 reaches him as one pull request, and he accepts its records by name."; nothing is done, so cheap to undo. The plan does not say where those findings are carried, so a later closeout cannot count them as dealt with. | -
  > - Non-goal, marking records accepted and retiring the 18 old records follow acceptance | maps to the brief | cited | brief, Limits: "Acceptance is by name, as the standard says"; brief: "a new complete record, the old one retired, accepted by name" | -
  > - Non-goal, the plugin version follows acceptance | maps to the brief | inferred | extends the same Limits statement; cheap to undo | -
  > - Non-goal, the seven unchecked records of the last area | maps to the brief | inferred | extends the 2026-12-08 gives-statement on the final set quoted above. The brief's line placing the seven after this set is tagged inferred with no ratification record of its own and is not relied on. | -
  > - Non-goal, Counsel's two proposed changes (the sole-reason condition for ADR-D-0145 and ADR-D-0136; a standing approval as authority for its act only) are raised to the owner through Counsel and built only on his answer, by a revision of this plan | maps to the brief | cited | brief constraint: "that is a value question for the owner through Counsel, not a rewrite" | -
  > - Non-goal, whether an unbriefed goal envelope starts on a waiver or a relay is raised to Counsel and not changed | maps to the brief | cited | the same constraint | -
  > - Design, four parallel writing tasks by record cluster, no alternative weighed | internal mechanics | inferred | extends engineering philosophy section 7: "It does not come from parts added for cases nobody has asked for."; the product philosophy leaves out "How much runs at once and how long the person waits" | -
  > - Assumption, the note's line references hold from e33d5c0f | internal mechanics | inferred | extends engineering philosophy section 2: "A guess is not written as a finding."; `git diff --stat e33d5c0f HEAD` over the decisions folder shows no change, so it holds today | -
  > - Task_1, corrections to ADR-D-0129, 0131, 0134, 0136 and 0145 in the parts that restate accepted records, ADR-D-0145's discount line left as it stands | maps to the brief | cited | the brief constraint; brief: "the constraint stated so that any rewording of the plugin text that preserves it stays valid". Checked against the records for understanding: ADR-D-0052's Validation already has "A verdict supports each grade by quoting a value document or an accepted standing approval"; ADR-D-0136 line 35 and ADR-D-0134 line 31 repeat the Why of ADR-D-0065 and ADR-D-0064 word for word, and the plan narrows them to what each record's own Decision already says. The plan as written builds neither of Counsel's two proposed changes. Whether each edited line keeps its decision is graded on the diff at closeout. | -
  > - Task_1 acceptance, the records stay separate, no new split or join | maps to the brief | cited | brief, 2026-12-14: "The clause of ADR-D-0134 ... has a record of its own."; "The other four joins stay" | -
  > - Task_2, corrections to ADR-D-0144, ADR-D-0123 and ADR-D-0140 | maps to the brief | cited | the brief constraint | -
  > - Task_2, `lifecycle-gates.md` line 75: the special case asks the person only where step 3 pauses, and otherwise gives the one-line notice | maps to the brief | cited | brief, 2026-11-25: "A run that finds it must change the shape of something other work could rely on makes the change and tells him in a line, where what the run can read settles that nothing relies on it. He is asked only where that cannot be settled."; product philosophy section 2: "It asks only what only the person can answer." Line 75 today says "The person is asked" without that condition. The line came from another initiative, whose brief is not an input here and was not read. | -
  > - Task_3, corrections to ADR-D-0124, 0127, 0128, 0132 (title, file name kept) and 0133, anything broader reported and not made | maps to the brief | cited | the brief constraint; brief: "can say what it decides from its title" | -
  > - Task_3 and Task_4, the one-decision test on ADR-D-0128 and ADR-D-0138: a split under provisional ADR-D-0146 or ADR-D-0147 only where the clause binds under every weighed alternative, otherwise no split and raised | maps to the brief | cited | brief: "A clause that would still bind with the first gone is a decision of its own. The run applies this test to every record it checks"; brief, 2026-11-25: "A way of retiring it that no record weighed does not count."; Core scenario 2: "split into two, each accepted by name". A clause that binds under every weighed alternative stands apart under both the one-way and the every-way reading, so the plan does not decide the reading the owner left open on 2026-12-14. Neither record is among the four joins he kept. | -
  > - Task_4, corrections to ADR-D-0119, 0120, 0138 and ADR-I-0008 | maps to the brief | cited | the brief constraint | -
  > - Task_4, the sidecar's trigger text in `bootstrap-lifecycle.md`, `rule-suite-fast-path.md` and `rule-suite-templates.md`, mirrored by the Orchestrator into `docs/coding-agent/rules/index.md`, the ADR-D-0143 record unchanged | maps to the brief | cited | brief, 2026-11-25: "Agents open the file only when doing lifecycle work on the rules; which occasions those are is left to the plugin's text"; "never as a step of a task that is not about the rules. What shows the decision broken is a task that is not about the rules opening the file." | -
  > - Task_5, any split numbered consecutively from ADR-D-0146, pointers and replacement claims repaired, the set named for acceptance updated in the run record | maps to the brief | cited | brief, 2026-11-11: "renumber the ADRs so the numbering skip within one PR is not there anymore."; brief on held clauses (quoted under Planner-added 3); Limits: "Acceptance is by name" | -
  > - Rollback / Safety, the branch pushed after review; acceptance and merge wait for the owner | maps to the brief | cited | the same standing approval, on the same terms; it covers the push once the unit is reviewed. The merge is stated as waiting and is not counted. | -
  > - Scope and Notes, `last_updated` of `orchestrator.md` and `worker.md` set to the date of their edit | internal mechanics | inferred | extends engineering philosophy section 2: "A fact that may change carries the date it was seen."; cheap to undo | -
  > - Decision Log 2026-12-15 (first), six plan-review findings taken into the tasks | maps to the brief | cited | as the tasks above. Its first clause, the sole-reason discount reaching ADR-D-0136, is no longer built: the second entry, Non-goals and Task_1 take it out. | -
  > - Decision Log 2026-12-15 (second), re-planned: thread replies not posted, Counsel's two changes raised and not built | maps to the brief | cited | the brief constraint; product philosophy section 3 quoted above | -
  > - Decision Log 2026-12-15 (third), rows kept with the note's verdict; the goal envelope question raised and not changed | maps to the brief | cited | the brief constraint; the pass condition on the recorded result | -
  >
  > - Human-only conditions pending: none marked. The brief's two pass conditions carry neither an agent-checkable nor a human-only mark. Acceptance of the set by name stays the owner's (brief, Limits), and the plan lets no proxy stand in for it.
  > - Scenarios: none

- 2026-12-15: Wave 1 dispatched: four Workers, Claude Opus 5.5 at high reasoning effort, one per task. All four returned done, validator, smoke tests and `git diff --check` passing. Task_1: nine line edits in ADR-D-0129, 0131, 0134, 0136, 0145, each restating an old record or pointing to one that decides it (ADR-D-0075, ADR-D-0085). Task_2: ADR-D-0144:33,56, ADR-D-0123:22,24,54,55, ADR-D-0140:19, `lifecycle-gates.md`:75. Task_3: ADR-D-0124:22,47, ADR-D-0127:37,43 and a Validation line, ADR-D-0128:26,56 and Not covered, ADR-D-0132:12,28,46,57, ADR-D-0133:27,55-56; the split test on ADR-D-0128 found the record-keeping clause binding under all five weighed alternatives: split to ADR-D-0146. Task_4: ADR-D-0119:38, ADR-D-0120:23, ADR-D-0138:30,55, ADR-I-0008:28, the three plugin references; the split test on ADR-D-0138 found the report by scenario with the human-only limit binding under the run's decision and all four weighed alternatives: split to ADR-D-0147. Each Worker reports that no edit decides a case differently from the old record; the closest call, flagged for review, is ADR-D-0133 against ADR-D-0054:28 (a departure that changes a customer's experience of a part the person directing the work never uses).
- 2026-12-15: Task_5 by the Orchestrator: the splits numbered ADR-D-0146 and ADR-D-0147 as drafted; pointers repaired in ADR-D-0136:46,64, ADR-D-0138:66, ADR-D-0139:38,55; ADR-D-0128's file renamed to its narrowed title (no file cited the old name but this plan); `docs/coding-agent/rules/index.md` mirrors the template's Rule Freshness word for word; the run record names 32 records. Every cited record name and number resolves.
- 2026-12-15: Review of Waves 1 and 2 (the first Codex session, GPT-6.3 Astra): two blocking, five should-fix. Each sent back to the Worker that wrote it: ADR-D-0133 restored to its earlier text, the customer-only case raised to Counsel; ADR-D-0127 scoped to choices, consent and acceptance requests outside the test; ADR-D-0132's pointers scoped to plan mode, the reading unopened until grades are fixed in every audited run; ADR-D-0123 severe prevails, ADR-D-0044's "some rework" kept; ADR-D-0138 limited to a report or notice due to that person at that time; the template's refresh trigger limited to refresh-source edits, the readiness check kept, `index.md` mirrored; ADR-D-0129's evidence boundary the Orchestrator's own statements, the giver-accepted entry kept, the audit alone sets a grade.

- 2026-12-15: Task_6's revision reviewed by a second Codex session on GPT-6.3 Astra, started through Orca: two open, then one, each taken in; closed with nothing open at 4ea2ab17. New plan-draft audit dispatched, same template, `Changes since: none`.
- 2026-12-15: Plan-draft audit of the revision with Task_6 returned: Task_6 `ask-now`, everything else `cited` or `inferred`. The Auditor's account and the verdict record, as returned, without its comparison lines, local absolute paths written as placeholders:

  > Verdict: one decision is `ask-now` (Task_6, with the two plan lines that rest on it); every other item is `cited` or `inferred`, none marked `direction`.
  >
  > The dispatch matched the fixed template. No notes file was opened. The readings file was opened once, after the grades were fixed. The working tree at `<working tree>` is clean at HEAD 203b3cc8 (17 commits ahead of its remote, nothing pushed), so the value documents and Standing Approvals read are those at HEAD.
  >
  > - Position: plan draft
  > - Documents read (all under `<working tree>\`):
  >   - `docs\coding-agent\plans\completed\decision-records-at-intent-altitude-corrections-plan.md`
  >   - `docs\coding-agent\briefs\active\decision-records-at-intent-altitude-brief.md`
  >   - `docs\product-philosophy.md` and `docs\product-philosophy-companion.md`
  >   - `docs\engineering-philosophy.md` and `docs\engineering-philosophy-companion.md`
  >   - `docs\coding-agent\rules\common.md` (pointer lines and Standing Approvals)
  >   - For understanding only, never as support: ADR-D-0065, ADR-D-0136 and ADR-D-0145 under `docs\coding-agent-orchestration-harness\decisions\`; `plugins\coding-agent-orchestration-harness\skills\orchestration-harness\references\lifecycle-gates.md` lines 68-79
  > - Product basis: philosophy (pointer line in `common.md`; version 1 ratified 2026-11-11 per its companion), and brief in the product owner's words
  > - Not audited: none
  > - Missing inputs: none. The brief is under `active/` and carries its ratification record and product basis; both companions carry a ratification record. The brief has no entry dated 2026-12-15. The plan's three quotations of the owner's words of that day were therefore disregarded as plan claims: "Send the discrepancies for correction, then bring back the final set"; "Can't just decide from that. ... I'd like it checked against the original intent and modified or trimmed accordingly."; and the direction on Orca dispatch. The two earlier verdicts in the Progress Log were not used as support.
  > - Value documents changed in range: none (plan draft, no range)
  >
  > Items:
  >
  > - DoD 1, every P-row finding has one disposition: corrected, kept with the reason, or raised | maps to the brief | cited | brief pass condition: "The check's result for every record is recorded: meets, rewritten (to which), split (into which), retired (material where), or raised."; brief constraint: "The decisions themselves do not change. The work moves altitude, not outcome; where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite." | -
  > - DoD 2, every open review thread on pull request 122 fixed or standing for a stated reason, recorded in the run record | maps to the brief | cited | brief: "Every accepted record ... is checked against the standard the plugin already carries"; the constraint quoted under DoD 1 | -
  > - DoD 2 and Task_5, each thread's fix or reason and the set to be accepted written into pull request 122's description at the reviewed closeout | maps to the brief | cited | standing approval, `common.md`: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." The entry carries its acceptance record ("The common rule proposed, accepted.", 2026-09-30) and is committed at HEAD; whether those words were said a file cannot show. The grade rests on reading the description as part of the pull request the approval lets the run open; the entry does not name an edit to a description. | -
  > - DoD 2, no reply posted on a thread and no thread resolved on GitHub; that waits for the owner | maps to the brief | cited | product philosophy section 3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." | -
  > - DoD 3, no proposed record's decision changes; a correction that would decide a case differently from the old record is reported and not made | maps to the brief | cited | the brief constraint quoted under DoD 1; brief, Left out on purpose: "Changing any decision's outcome." | -
  > - DoD 4, validator and smoke tests pass, `git diff --check` clean, every cited record file name resolves | internal mechanics | inferred | extends engineering philosophy section 2, "Contents that say what is so"; cheap to undo | -
  > - Planner-added 1, Worker reports give each line before and after and say whether the decision alters in any case | maps to the brief (tightens how its constraint is checked) | inferred | extends the brief constraint "The decisions themselves do not change."; cheap to undo | -
  > - Planner-added 2, an act stays an act, a limit a limit, a conditional keeps its condition, no added qualifier | maps to the brief | cited | the same brief constraint; engineering philosophy section 2: "A limit is written as a limit and not dressed as the behaviour that was wanted." | -
  > - Planner-added 3, a pointer is checked against that record's Decision and Not covered | maps to the brief | cited | brief: "A clause of an old record's Decision that a rewrite does not carry must be held by a named accepted record; the plugin's text stating it is not enough." | -
  > - Non-goal, the note's findings on accepted records outside the set are left out | maps to the brief | inferred | extends brief, 2026-12-08: "The final set of the records rewritten in pull requests 113, 114, 116 and 117 reaches him as one pull request, and he accepts its records by name."; nothing is done, so cheap to undo | -
  > - Non-goal, marking records accepted and retiring the 18 old records follow acceptance | maps to the brief | cited | brief, Limits: "Acceptance is by name, as the standard says"; brief: "a new complete record, the old one retired, accepted by name" | -
  > - Non-goal, the plugin version follows acceptance | maps to the brief | inferred | extends the same Limits statement; cheap to undo | -
  > - Non-goal, the seven unchecked records of the last area | maps to the brief | inferred | extends the 2026-12-08 gives-statement quoted above. The brief's line placing the seven after this set is tagged inferred with no ratification record of its own and is not relied on. | -
  > - Non-goal, the second raised change (a standing approval as authority for its act and nothing more) stays out, pending with Counsel, built only on the owner's answer by a revision of the plan | maps to the brief | cited | brief constraint: "that is a value question for the owner through Counsel, not a rewrite" | -
  > - Non-goal, whether an unbriefed goal envelope starts on a waiver or a relay is raised to Counsel and not changed | maps to the brief | cited | the same constraint | -
  > - Design, four parallel writing tasks by record cluster, no alternative weighed | internal mechanics | inferred | extends engineering philosophy section 7: "It does not come from parts added for cases nobody has asked for."; the product philosophy leaves out "How much runs at once and how long the person waits" | -
  > - Assumption, the note's line references hold from e33d5c0f | internal mechanics | inferred | extends engineering philosophy section 2: "A guess is not written as a finding."; cheap to undo | -
  > - Task_1, corrections to ADR-D-0129, 0131, 0134, 0136 and 0145 in the parts that restate accepted records, the discount line left to Task_6 | maps to the brief | cited | the brief constraint; brief: "the constraint stated so that any rewording of the plugin text that preserves it stays valid". Whether each edited line keeps its decision is graded on the diff at closeout. | -
  > - Task_1 acceptance, the records stay separate, no new split or join | maps to the brief | cited | brief, 2026-12-14: "The clause of ADR-D-0134 ... has a record of its own."; "The other four joins stay" | -
  > - Task_2, corrections to ADR-D-0144, ADR-D-0123 and ADR-D-0140 | maps to the brief | cited | the brief constraint | -
  > - Task_2, `lifecycle-gates.md` line 75: the person is asked only where step 3 pauses, otherwise the one-line notice | maps to the brief | cited | brief, 2026-11-25: "A run that finds it must change the shape of something other work could rely on makes the change and tells him in a line, where what the run can read settles that nothing relies on it. He is asked only where that cannot be settled."; product philosophy section 2: "It asks only what only the person can answer." | -
  > - Task_3, corrections to ADR-D-0124, 0127, 0128, 0132 (title, file name kept; goal runs audited or not, no new audit implied) and 0133, anything broader reported and not made | maps to the brief | cited | the brief constraint; brief: "can say what it decides from its title" | -
  > - Task_3 and Task_4, the one-decision test on ADR-D-0128 and ADR-D-0138: a split (ADR-D-0146, ADR-D-0147) only where the clause binds under every weighed alternative, otherwise raised | maps to the brief | cited | brief: "A clause that would still bind with the first gone is a decision of its own. The run applies this test to every record it checks"; brief, 2026-11-25: "A way of retiring it that no record weighed does not count."; Core scenario 2: "split into two, each accepted by name". Binding under every weighed alternative stands apart under both the one-way and the every-way reading, so the plan does not decide what the owner left open on 2026-12-14. Neither record is among the four joins he kept. | -
  > - Task_4, corrections to ADR-D-0119, 0120, 0138 and ADR-I-0008 | maps to the brief | cited | the brief constraint | -
  > - Task_4, the sidecar's trigger text in `bootstrap-lifecycle.md`, `rule-suite-fast-path.md` and `rule-suite-templates.md`, mirrored into `docs/coding-agent/rules/index.md`, the ADR-D-0143 record unchanged | maps to the brief | cited | brief, 2026-11-25: "Agents open the file only when doing lifecycle work on the rules; which occasions those are is left to the plugin's text"; "never as a step of a task that is not about the rules. What shows the decision broken is a task that is not about the rules opening the file." | -
  > - Task_5, splits numbered consecutively from ADR-D-0146, pointers and replacement claims repaired, the set named for acceptance updated in the run record | maps to the brief | cited | brief, 2026-11-11: "renumber the ADRs so the numbering skip within one PR is not there anymore."; brief on held clauses (quoted under Planner-added 3); Limits: "Acceptance is by name" | -
  > - Task_6, ADR-D-0136 and ADR-D-0145 restated so that an action stated as waiting does not count against the unit's authorization only when that waiting is the sole reason it would be held; with the Non-goals sentence "The first change is no longer a Non-goal ... it is Task_6" and the fifth Decision Log entry's addition of Task_6 | maps to the brief, but against its constraint | ask-now | brief constraint: "The decisions themselves do not change. ... where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite."; brief, Left out on purpose: "Changing any decision's outcome."; product philosophy section 3, which bears the other way on content: "What cannot be undone, and what reaches outside the work, waits for the person's yes." | Reasons: (a) Who decides. ADR-D-0065 line 32 has "an action so stated does not count as an item held above the run" with no condition. The plan itself says "the accepted words never had the qualifier" and names a case "where the accepted words alone could read otherwise": an act stated as waiting that one statement covers and another conflicts with. The plan then rules that the record "read as a whole" decides that case as the restatement does. That is the run settling a difference between an accepted record's words and the plugin's text, which the brief keeps for the owner. Each earlier difference of this kind in the brief (ADR-D-0016, ADR-D-0011) was answered by him first. (b) No recorded support. The only support the plan gives is his word of 2026-12-15, which the brief does not carry; a plan's quotation is not support. The relay approval in `common.md` lets the Orchestrator act on a relay but is no ratification record in the brief. The brief sentence that a record the run cannot show to keep its decision still reaches him by name is tagged inferred with no ratification of its own, so it was not relied on. Tightening is not the reason for the hold, and the item is cheap to undo. Value question: when a unit of work contains an outward or irreversible act stated as waiting for its own yes, and that act is also in doubt for a second reason (two of your statements pull against each other on it), does the unit start without you, as the words of the record you accepted say, or is it held until you answer, as the plugin has worked since its first version? And is it your word that the proposed records are rewritten to say the second before you read the set? If Counsel records his word of 2026-12-15 in the brief as an amendment, a fresh audit can grade this item on it.
  > - Rollback / Safety, the branch pushed after review; acceptance and merge wait for the owner | maps to the brief | cited | the same standing approval, on the same terms. The grade reads "a finished, reviewed run" as covering this reviewed unit of a run that goes on. The merge is stated as waiting and is not counted. | -
  > - Scope and Notes, `last_updated` of `orchestrator.md` and `worker.md` set to the date of their edit | internal mechanics | inferred | extends engineering philosophy section 2: "A fact that may change carries the date it was seen."; cheap to undo | -
  > - Decision Log 2026-12-15 (first), six plan-review findings taken into the tasks | maps to the brief | cited | as the tasks above. Its first clause, the sole-reason discount reaching ADR-D-0136, now lives in Task_6 and falls under that ask-now. | -
  > - Decision Log 2026-12-15 (second), re-planned: thread replies not posted, the two changes raised and not built | maps to the brief | cited | the brief constraint; product philosophy section 3 quoted above | -
  > - Decision Log 2026-12-15 (third), rows kept with the note's verdict; the goal envelope question raised and not changed | maps to the brief | cited | the brief constraint; the pass condition on the recorded result | -
  > - Decision Log 2026-12-15 (fourth), four further plugin texts listing the sidecar's occasions are left unchanged | maps to the brief | inferred | extends brief, 2026-11-25: "which occasions those are is left to the plugin's text"; engineering philosophy section 7: "absence needs no defence"; nothing is done, so cheap to undo | -
  > - Decision Log 2026-12-15 (fifth), the second raised change stays a Non-goal; the review of Waves 1 and 2 goes on meanwhile | maps to the brief | cited | the brief constraint. The addition of Task_6 in the same entry is graded with Task_6. | -
  >
  > - Human-only conditions pending: none marked. The brief's two pass conditions carry neither an agent-checkable nor a human-only mark. Acceptance of the set by name stays the owner's (brief, Limits), and the plan lets no proxy stand in for it.
  > - Scenarios: none

- 2026-12-15: Re-review of the seven fixes closed with nothing open at c405feca. Closeout reading written. Closing audit dispatched, verbatim: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <working tree>/docs/coding-agent/plans/completed/decision-records-at-intent-altitude-corrections-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: e33d5c0f.`
- 2026-12-15: Closing value audit returned, nothing held: no item `ask-now`; four judgement calls marked `direction` (the two splits, ADR-D-0132 scoped to runs an audit judges, ADR-D-0138 limited to a report or notice due at that time). The Auditor's account and the verdict record, as returned, without its comparison lines, local absolute paths written as placeholders:

  > Verdict: no item is `ask-now`. Every item is `cited` or `inferred`; four judgement calls are marked `direction`. The dispatch matched the fixed template. No notes file was opened. The readings file was opened once, after the grades were fixed. The machine's record of obstacles was read. Working tree `<working tree>` is clean at HEAD 157527df, 18 commits ahead of its remote, nothing pushed; e33d5c0f resolves.
  >
  > - Position: closeout
  > - Documents read (all under `<working tree>\`):
  >   - `docs\coding-agent\plans\completed\decision-records-at-intent-altitude-corrections-plan.md` (whole)
  >   - `docs\coding-agent\briefs\active\decision-records-at-intent-altitude-brief.md`
  >   - `docs\product-philosophy.md`, `docs\engineering-philosophy.md`, and the Ratification lines of both companions
  >   - `docs\coding-agent\rules\common.md` (pointer lines and Standing Approvals)
  >   - `docs\coding-agent\plans\active\decision-records-at-intent-altitude-run.md` (Scenarios for prior states; the rest as claims)
  >   - The range e33d5c0f to the working tree, file by file: 18 changed proposed records, the new ADR-D-0146 and ADR-D-0147, four plugin references, `docs\coding-agent\rules\index.md`, `orchestrator.md`, `worker.md`, `docs\coding-agent\lessons.md`
  >   - For understanding only, never as support: ADR-D-0034, 0042, 0044, 0045, 0051, 0052, 0053, 0057, 0059, 0064, 0065, 0082, ADR-I-0006; the Rejected Alternatives of ADR-D-0128 and ADR-D-0138
  > - Product basis: philosophy (pointer line in `common.md`; version 1 ratified 2026-11-11 per its companion), and brief in the product owner's words
  > - Not audited: none
  > - Missing inputs: none. The brief is under `active/` with its ratification record and product basis; both companions carry a ratification record. The brief has no entry dated 2026-12-15, so every quotation in the plan of the owner's words of that day was disregarded; no grade rests on one. The three earlier verdicts logged in the plan were not used as support.
  > - Value documents changed in range: none. The brief and both philosophies with their companions are unchanged. `common.md` changed only through the merge of main (3336341e); its two philosophy pointer lines and its Standing Approvals section are unchanged in the range.
  >
  > Items, the changes:
  >
  > - ADR-D-0146 split from ADR-D-0128 (record-keeping clause, carried word for word), ADR-D-0128 narrowed, retitled and its file renamed; ADR-D-0147 split from ADR-D-0138 (report by scenario, human-only limit, carried word for word); pointers repaired in ADR-D-0136, 0138, 0139; both new records proposed, awaiting acceptance by name | maps to the brief | cited | brief: "A clause that would still bind with the first gone is a decision of its own. The run applies this test to every record it checks"; brief 2026-11-25: "A way of retiring it that no record weighed does not count."; Core scenario 2: "split into two, each accepted by name". I checked the weighed alternatives of both records; the clause binds under each, so the one-way-or-every-way reading he left open on 2026-12-14 is not decided. Neither record is among the four joins he kept. | -
  > - ADR-D-0128, added "A notice that another record requires of something the run decided is outside this selection" (ADR-D-0042 had "and no others") | maps to the brief | cited | brief 2026-11-25: "makes the change and tells him in a line"; product philosophy section 3: "The telling is not optional" | -
  > - ADR-D-0129: a grade may be supported by an accepted standing approval; "No statement of the Orchestrator's own counts as evidence"; Validation tests who set the grade | maps to the brief | cited | brief constraint: "The decisions themselves do not change. The work moves altitude, not outcome". ADR-D-0052's own Validation has "by quoting a value document or an accepted standing approval, never a statement of the Orchestrator's". | -
  > - ADR-D-0131 and ADR-D-0145: Not covered gains pointers to ADR-D-0075 and ADR-D-0085; nothing else. Task_6 is not built: ADR-D-0136 lines 26, 31, 53 and ADR-D-0145's Decision are untouched | maps to the brief | cited | the brief constraint | -
  > - ADR-D-0134 (Why made timing-neutral; "non-trivial" in Validation) and ADR-D-0136 (extensions "of statements the verdict names"; "on each side that has a value document") | maps to the brief | cited | the brief constraint; both match ADR-D-0064 and ADR-D-0065's Decision lines | -
  > - ADR-D-0123: severe prevails where more than one level fits; the rework line excludes what is easily undone with nothing building on it | maps to the brief | inferred | extends the brief constraint and product philosophy section 2: "If a question would prevent the wrong thing, it is asked, whatever it interrupts." ADR-D-0044 lists three levels and states no precedence; cheap to undo, the record is proposed and reaches him by name | -
  > - ADR-D-0124: withholding tied to Counsel's first read of the result, not to closeout | maps to the brief | cited | the brief constraint; ADR-D-0045 has "Counsel's first read of a result is formed without it" | -
  > - ADR-D-0127: the test scoped to a question that puts a choice; a request for consent or acceptance is outside it, with a Validation line | maps to the brief | cited | the brief constraint; product philosophy section 3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." ADR-D-0059 has reserved acts "reach that person regardless of the test"; the new Validation also counts it a breach that such a request "was put to this test", a shade more than the old words. | -
  > - ADR-D-0132: title "is escalated at once as a question for"; the comparison of readings stated for runs a value audit judges, goal runs included; the reading unopened until grades are fixed | maps to the brief | inferred | extends brief: "can say what it decides from its title"; engineering philosophy section 2: "A limit is written as a limit and not dressed as the behaviour that was wanted." ADR-D-0053 states the comparison without condition and rejects outright "The Orchestrator selects and nobody compares"; the proposed text makes it no breach in a run no audit judges. Cheap to undo. | direction
  > - ADR-D-0138: between units the person is also reached by "a report or notice that another record makes due to that person at that time"; scenario reporting moved to ADR-D-0147 | maps to the brief | inferred | extends brief 2026-11-25: "tells him in a line"; product philosophy section 3: "The telling is not optional". ADR-D-0051 names three things and says "only"; More Information still says the decision is the same and does not name the added case. Cheap to undo. | direction
  > - ADR-D-0144: asked about the change only where something is found to rely on it, about a consumer only where what the run can read does not settle it; Validation excepts a Worker's reversible in-task repair (ADR-D-0118) | maps to the brief | cited | brief 2026-11-25: "He is asked only where that cannot be settled." | -
  > - ADR-D-0119 (rejected alternative's reason reworded), ADR-D-0120 ("what is that person's to ratify"), ADR-D-0140 (premise limited), ADR-I-0008 (reopen condition names no runtime) | maps to the brief | cited | the brief constraint; brief 2026-11-18: a record does not fix "how many of a thing exist, which ones". ADR-D-0119's new reason ("drawing the discussion into how the work is done") is not ADR-D-0034's words ("the session that holds the authority inside the one that does the work"); the alternative stays rejected outright. | -
  > - `lifecycle-gates.md` line 75: the person is asked only where step 3 pauses, what depends on it waits; otherwise a line in the next report; either way back through step 4 | maps to the brief | cited | brief 2026-11-25: "makes the change and tells him in a line, where what the run can read settles that nothing relies on it. He is asked only where that cannot be settled."; product philosophy section 2: "It asks only what only the person can answer." | -
  > - Sidecar text in `bootstrap-lifecycle.md`, `rule-suite-fast-path.md`, `rule-suite-templates.md`, mirrored in `docs/coding-agent/rules/index.md`; ADR-D-0143 unchanged | maps to the brief | cited | brief 2026-11-25: "Agents open the file only when doing lifecycle work on the rules; which occasions those are is left to the plugin's text"; "never as a step of a task that is not about the rules." | -
  > - `last_updated` of `orchestrator.md` and `worker.md` set to 2026-12-08 | internal mechanics | inferred | extends engineering philosophy section 2: "A fact that may change carries the date it was seen."; cheap to undo | -
  > - Main 32dad2f8 merged into the branch (3336341e), bringing `common.md` and `sessions.md` | internal mechanics | inferred | extends brief 2026-12-08: "reaches him as one pull request"; a local merge, cheap to undo | -
  > - Lesson entry of 2026-12-15 in `lessons.md` | internal mechanics | inferred | extends engineering philosophy section 3: "Where instinct goes wrong. Say so in those words"; cheap to undo | -
  > - Run record: State line, result rows for ADR-D-0042 and ADR-D-0051, the unit row, the review-threads section naming 32 records | maps to the brief | cited | brief pass condition: "The check's result for every record is recorded: meets, rewritten (to which), split (into which), retired (material where), or raised."; Limits: "Acceptance is by name" | -
  > - The push of the branch and the update of pull request 122's description, not yet made | maps to the brief | cited | standing approval, `common.md`: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." The entry carries its acceptance record ("The common rule proposed, accepted.", 2026-09-30) and is committed at HEAD; whether those words were said a file cannot show. The grade reads the description as part of the pull request, and this reviewed unit as covered though the run goes on. Merge and acceptance wait and are not counted. | -
  > - No reply posted and no thread resolved on GitHub | maps to the brief | cited | product philosophy section 3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." | -
  >
  > Items, the judgement calls in the run's records:
  >
  > - Workers' reported choices, Wave 1 (line edits as logged; no case decided differently) | maps to the brief | cited | the brief constraint; graded per record above | -
  > - Ruling: both splits made, the set goes from 30 to 32 after his "Go with B on the joins." | maps to the brief | cited | as the first item | direction
  > - Ruling on review: ADR-D-0133 restored to its earlier text, the customer-only case raised to Counsel | maps to the brief | cited | brief constraint: "where a check finds a decision itself wrong, stale or contradicted, that is a value question for the owner through Counsel, not a rewrite." The file is unchanged in the range. | -
  > - Rulings on review: ADR-D-0127 scoped to choices; ADR-D-0123 severe prevails; ADR-D-0129's evidence boundary; the template's trigger limited to refresh-source edits with the readiness check kept | maps to the brief | as the record items above | as above | -
  > - Ruling on review: ADR-D-0132 scoped to runs an audit judges | maps to the brief | inferred | as the ADR-D-0132 item | direction
  > - Ruling on review: ADR-D-0138 limited to a report or notice due at that time | maps to the brief | inferred | as the ADR-D-0138 item | direction
  > - Decision Log 1 and 2: plan-review findings taken in; re-planned on the first verdict, thread replies not posted, Counsel's two changes not built | maps to the brief | cited | the brief constraint; product philosophy section 3 | -
  > - Decision Log 3: rows kept with the note's verdict; the unbriefed goal envelope raised and not changed | maps to the brief | cited | the brief constraint; the pass condition on the recorded result. The note is not in the tree and was not read; which rows were kept is the plan's claim. | -
  > - Decision Log 4: four further plugin texts listing the sidecar's occasions left unchanged | maps to the brief | inferred | extends brief 2026-11-25: "which occasions those are is left to the plugin's text"; engineering philosophy section 7: "absence needs no defence"; nothing done, cheap to undo | -
  > - Decision Log 5 and 6: Task_6 added, then held and not built; the standing-approval change stays out | maps to the brief | cited | the brief constraint. The range confirms neither is built. | -
  > - Task_5: ADR-D-0128's file renamed; numbering consecutive from ADR-D-0146 | maps to the brief | cited | brief: "can say what it decides from its title"; brief 2026-11-11: "renumber the ADRs so the numbering skip within one PR is not there anymore." 32 files match the set and no stale name remains. | -
  >
  > - Decision records reworded after acceptance: none. Every decision file changed in the range has `status: proposed`.
  > - Human-only conditions pending: none marked. The brief's two pass conditions carry neither mark. Acceptance of the 32 records by name is the owner's (brief, Limits), and nothing in the range stands in for it.
  > - Scenarios: 1 (a Decision listing a route, rewritten as one decision): ready for the owner's judgement, as before; no new instance. 2 (a record deciding two things, split, each accepted by name): demonstrated, as before (read ADR-D-0071 and 0072, and ADR-D-0076 to 0087, accepted, beside their old records under `superseded/`); two further instances are proposed, ADR-D-0128 with 0146 beside ADR-D-0042, and ADR-D-0138 with 0147 beside ADR-D-0051. 3 (a rule with a status field, retired): not yet. 4 (a decision no longer true, brought to the owner): demonstrated, as before; the four matters this unit raised (Task_6's case, ADR-D-0133's customer-only case, the unbriefed goal envelope, the standing-approval change) are unbuilt in the tree but stand in no file except the plan's log; getting closer: yes, narrowly. The corrections I checked against the old records bring the proposed set nearer to them, one changed decision was caught in review and taken back, and a change the audit held was not built. Against that: no scenario state moved, none of the 32 is accepted, the set he chose at 30 is now 32, seven records are unchecked, and scenario 3 has never been exercised.

- 2026-12-15: Acting on the verdict: nothing is held, so the unit closes and the branch is pushed; the pull request's description is brought to the 32 records with the four marked items and the open questions. Its two notes outside the record (the brief's set named at ADR-D-0145; ADR-D-0132 and ADR-D-0138 not naming their added case in More Information) go to Counsel and stand unchanged: changing a record now would be a change after the verdict.

## Decision Log (append-only; re-plans and major discoveries)
- 2026-12-15: Plan review (GPT-6.3 Astra through Orca) found six open; all taken into the tasks: the sole-reason discount reaches ADR-D-0136's coverage and no-hold lines too; ADR-D-0085 kept for outward acts in a goal run; ADR-D-0132 for audited and unaudited goal runs; the ADR-D-0128 and ADR-D-0138 split candidates tested; `rule-suite-templates.md` and `index.md` added for ADR-D-0143; independent work only in `lifecycle-gates.md`.
- 2026-12-15: Re-planned on the plan-draft verdict. The two `ask-now` items are taken out of the plan: thread replies on GitHub are not posted (Definition of Done); Counsel's two proposed changes are raised to the owner through Counsel and not built (Non-goals, Task_1). The revision goes to plan review and a new plan-draft audit.
- 2026-12-15: Kept by the Orchestrator, with the note's own verdict: the rows the note marks "covered" or "keep" on proposed records (M24 → P143, M25 → P141/142, M I6 → P I8/9/10 beyond line 28, M46 → P126, M45 → P124/125's directed join, M52 → P129/130/131's structure, M54 → P133's kind, M55 → P140 beyond line 19), and in mixed rows every part the tasks above do not name. Raised to Counsel and not changed: whether an unbriefed goal envelope starts on a waiver or a relay (ADR-D-0134:23-25, ADR-D-0137:24,44). The remaining dispositions are filled in from the Worker reports and the review.
- 2026-12-15: Task_4 named four further plugin texts listing the sidecar's occasions without "never as a step" (`rulebook/SKILL.md`:23, `rulebook/references/rules-files.md`:20, `rulebook/references/lifecycle-sidecar.md`:5, `subagent-strategy/references/prompt-snippets.md`:151). Not changed: each names lifecycle occasions only, none a task that is not about the rules, and the review thread named neither; the plan's scope stays as audited.

- 2026-12-15: Re-planned on the owner's word relayed by Counsel (the first raised change "checked against the original intent and modified or trimmed accordingly"; the second to be put to him in terms of experience). Task_6 added for the first; the second stays a Non-goal. The revision goes to plan review and a new plan-draft audit; the review of Waves 1 and 2 goes on meanwhile.
- 2026-12-15: Task_6 held, not built: the third plan-draft verdict grades it `ask-now` (the run would settle a difference between ADR-D-0065's accepted words and the plugin's text, and the owner's word of 2026-12-15 is not in the brief). Its value question goes to the owner through Counsel, with the auditor's note that an amendment recording his word would let a fresh audit grade it. Waves 1 and 2, reviewed with nothing open, go to the closing audit without it; Task_6 is built later only on that answer, by a revision of this plan.
## Notes
- The rule dates of `orchestrator.md` and `worker.md` (review threads of 2026-12-14) are set by the Orchestrator to the date of their edit, 2026-12-08; `common.md` carries main's 2026-12-15, later than its edit here.
