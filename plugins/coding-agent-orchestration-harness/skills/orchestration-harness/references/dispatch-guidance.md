# Dispatch Guidance

Use this reference when preparing Researcher, Worker, and Reviewer prompts.

## General Prompt Framing

What every prompt carries, and what it points at rather than restates, is in `subagent-strategy` (Core rule 4, and `references/dispatch-checklists.md` Every dispatch).

## Researcher Dispatch

Researcher is read-only for design work. For design, independent evidence or critique use `design-cycle.md` Read-only assignments instead of the planning output below.

Research, a plan task of type `research` included, goes to a Researcher, on the option chosen as `subagent-strategy/references/model-routing.md` "Choosing where research goes" states.

Researcher may:

- read workspace files;
- inspect docs/rules/plans;
- run bounded UI research through a selected provider when it materially improves planning;
- create evidence in line with its task;
- create artifacts only under the provider-defined artifact root when using browser/UI tooling;
- modify an existing file only when the dispatch names that file as granted, specifically, where the research objective needs it; with no grant it modifies no existing file.

Researcher must not:

- implement changes;
- edit plan files;
- call nested subagents.

Ask Researcher for focused findings toward what the research before a plan establishes (`SKILL.md` Research Dispatch Gate), with relevant files, risks, existing patterns, and planning recommendations.

For a plan task of type `research`, include its `task_id`, title, acceptance criteria and the validation items it assigns to its executor, and ask for the task report the Researcher agent's Research task dispatch section states.

## Worker Dispatch

Worker executes exactly one atomic Task_X, of any type but `research`; a research task goes to a Researcher (Researcher Dispatch above).

Include:

- `task_id`, title, and type;
- `owns`;
- `depends_on`;
- acceptance criteria;
- Worker-owned validation items;
- expected YAML report contract;
- explicit permission for bounded UI probes when the task includes UI/frontend work;
- pre-rulings for what foreseeably reaches beyond the task's work (for example "the documented setup step, whose output lands outside `owns`, is pre-authorized"), so the Worker does it without a round trip.

What is inside the work it was given and can be undone, the Worker decides and does, and says what it did; what reaches beyond that work comes to the Orchestrator, with what it found, when it is met (the Worker's definition). A pre-ruling is needed only for the second.

Worker must not:

- modify outside `owns`, except a minimal touch its own edit needs to meet the acceptance criteria or a change a pre-ruling in the packet names, either one reported;
- perform shared-state Git mutations unless explicitly delegated;
- claim Reviewer-owned validation is satisfied.

## Reviewer Dispatch

Reviewer is review-only. For an open choice use `design-cycle.md` First reading before sending a plan or wave packet.

Provide a Reviewer packet when available:

- phase/wave objective;
- tasks included;
- changed files;
- acceptance criteria;
- required validation checklist;
- Worker validation evidence;
- Worker UI probes, if any;
- known waivers;
- known blockers/questions;
- risk areas.

A re-review scoped to a delta gives its reviewer what the earlier review covered and what it found, so that a reviewer who saw nothing of that review can judge the delta. The delta alone reads as the whole change to a reviewer who does not know what was already checked, and nothing guarantees the reviewer is the one who checked it.

Reviewer must independently verify required Reviewer-owned evidence. Worker probes may inform review but do not replace Reviewer acceptance evidence.

When Reviewer uses browser/UI tooling, artifacts must stay under the selected provider-defined artifact root, such as `.playwright-cli/` for `playwright-cli`.

Use the plugin-root-relative `skills/wave-integration/references/reviewer-packet-template.md` as the packet shape after Worker waves.

## Auditor Dispatch

The Auditor's dispatches, the value audit and the in-loop goal assessment, take nothing from this file: no packet, no Context / Rationale, no constraints. Text and timing: `references/value-level-operation.md` for the audit, `references/goal-mode.md` Assessment Cadence for the assessment.

## Parallel Dispatch

Dispatch Workers in parallel by default when:

- dependencies are met;
- `owns` are disjoint;
- parallelism does not introduce known conflict or ordering risk.

Choose sequential execution when ordering materially reduces risk, one task generates inputs for another, or the plan explicitly calls for sequential gating.
