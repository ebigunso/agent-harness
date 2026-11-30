# Execution Plan Lifecycle (Active → Completed)

This reference describes how execution plans are maintained over time.

---

## 0) Roadmaps vs execution plans

- Roadmaps stay at high-level chunk granularity; add concrete Task_X detail only for the next executable chunk.
- Keep roadmaps and concrete execution plans in separate files with independent lifecycles.
- Name plans by the outcome they achieve, not by sequence number.

## 1) Create

- Create under `docs/coding-agent/plans/active/`.
- Use the plan template and fill:
  - tasks
  - validation ownership
  - task waves
  - initial assumptions

## 1b) Review

- Dispatch a Reviewer per the `subagent-strategy` plan-review snippet; record what the review changed in the Decision Log.

## 2) Approve

- status: `draft` → `approved`, when execution is authorized as `orchestration-harness` Plan Gate states (the user's approval or waiver, or a ratified brief).
- Record key approvals/constraints in Decision Log if needed.

## 3) Execute

- status: `in_progress`
- Execute wave-by-wave.
- After each wave:
  - append a Progress Log entry (what completed + validation evidence)

### Deviations mid-execution

If a deviation occurs mid-execution (unexpected outcome, blocked/failed, reviewer revision, waiver needed, new insight):
1) Record the insight in the Decision Log: trigger, plan delta, tradeoffs, and approval status.
2) Surface it in the next report or wave integration and update tasks/waves/validation as needed.
3) Apply the `improvement-loop` skill for correction events.
4) Follow the `orchestration-harness` Replan Procedure for every discovered issue (it reads each as within the task, a change to the design, or a matter for later), and the always-active `engineering-quality-baselines` Drift Tripwires: what is inside the work a Worker was given and can be undone, it decides, does and reports; what reaches beyond that work comes to the Orchestrator when it is met.

## 4) Close

Before closing:
- ensure required validations are evidenced (or waived)
- ensure review gate is satisfied (or waived)

Then:
- status: `done`
- move file to `docs/coding-agent/plans/completed/`

Under a ratified brief a plan is one of a run's units, beside any small change built without a plan: it closes this way while the run may continue into its next unit, and `candidate ready` comes only when the run is reported ready. The run, its record and its closeout: `orchestration-harness` `references/completion-closeout.md`.

## 5) Post-mortem improvements (recommended)

If a deviation occurred:
- record the lesson and settle what it shows as the `improvement-loop` skill's `references/settling-lessons.md` states
- add/update reference docs (how-to-run / validation / ui-e2e / troubleshooting)
