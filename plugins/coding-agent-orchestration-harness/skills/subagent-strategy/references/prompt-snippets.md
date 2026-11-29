# Prompt Snippets (Concise)

These are text snippets to adapt into your agent/runSubagent wrapper.
Keep them single-scope, and adapt them as `dispatch-checklists.md` (Every dispatch) states.

## Researcher snippet (validation mapping focus)

Objective:
- Map required validation and CI checks for the likely touched paths.

Context / Rationale (optional; only what steers decisions):
- <why validation mapping matters for this task>
- <any constraints/tradeoffs>

Deliverables:
- C) Validation and CI (commands + workflows)
- D) Plan-fill inputs: validation items for each Task_X (kind/required/owner/detail)
- Open questions a check within reach could not settle, up to 5, or none.

Rules:
- Read docs/coding-agent/rules/common.md and orchestrator.md if present.
- Do not edit workspace files.
- If you do browser exploration, name the selected provider and save evidence under that provider's artifact root.

## Researcher snippet: rule-suite bootstrap or refresh

Objective:
Discover repository facts needed to bootstrap, migrate, repair, or refresh `docs/coding-agent/rules/*`.

Scope:
Read-only. Do not edit rule files.

Deliverables:
- existing rule-suite status
- source files inspected
- validation / CI command mapping
- agent instruction files found
- repo reference docs
- safety boundaries
- review hotspots
- rule/source contradictions
- suggested operation: full_bootstrap | schema_migration | targeted_refresh | repair | none
- confidence

## Researcher snippet (UI baseline focus)

Objective:
- Establish current UI behavior baseline and propose E2E/visual spec fields.

Context / Rationale (optional; only what steers decisions):
- <what UI risks matter and why>
- <what flows are critical>

Deliverables:
- E2E/Visual Findings: flows, viewports, screenshots under the selected provider artifact root, console/network notes
- D) Plan-fill inputs: Reviewer-owned E2E validation item + draft spec fields

Rules:
- Use the selected browser automation provider for browser automation.
- Localhost/127.0.0.1 only unless explicitly configured.

## Reviewer snippet (plan review)

Scope:
- Review the draft plan at <plan> before it is approved or authorized. The artifact is the plan file, not a diff.
- Inputs: the plan; the request as given at <request> (the Orchestrator fills it with the original request text verbatim; when only a paraphrase is available it says so, and you report the provenance check as unverified); Researcher output at <path or "none">; the plugin root.

Procedure:
- Run `python <plugin root>/skills/plan-format/scripts/validate_plan.py --file <plan> --mode balanced` first. Its pass output is the required validation evidence; do not re-check by hand what it checks.
- Read `<plugin root>/skills/plan-format/SKILL.md`; apply `<plugin root>/skills/engineering-quality-baselines/SKILL.md` per its plan-review routing entry.
- Open every source an Assumption, Context claim, or Design fit claim names and confirm it says what the plan says; also open the documents the request names and, when present, the repository rule suite (`docs/coding-agent/rules/*.md`), since rule 12 exempts requirements sourced from them. You may also read the entries of `docs/coding-agent/lessons.md` that bear on the plan; a lesson is no source of a requirement.
- List every Definition of Done item, acceptance bullet, and constraint in the plan that is planner-added by `plan-format` rule 12's definition (not from the request, a document the request names, or the repository's rule suite; a requirement that came from a lesson is planner-added and is listed with its reason), then compare that list with the plan's `Planner-added requirements` section. Each item on your list missing from the section, or the section itself missing rather than reading `- None`, is a finding. Each listed item's reason is weighed by the next bullet.
- Ask of each piece of the design, each planner-added requirement included, two questions against the goal as the request gives it. What is it for: name the thing in the goal the piece serves; for a piece that exists to prevent something, the situation it prevents and how likely that is in everyday use. What does it cost: debt, operational complexity, effect on future change, and blast radius relative to the task. A preventive piece that does not make its case is a finding, and so is a planner-added requirement whose reason does not hold under the chosen design. So is a smaller design the answers point to, one that removes an addition, a dependency, a copy of state, or a conversion, stated with what it changes on the lens groups `plan-format` rule 13 names and its cost delta; the smaller design is the questions' outcome, never a size target. Where the repository's engineering philosophy or rules say otherwise, they win (`engineering-quality-baselines` Precedence).
- Read the plan's `Design` section against the whole change. A plan without the section, one in the proportional form whose change touches a rule 13 trigger, or one not in the proportional form that lacks an `Alternative:` differing on a lens or lacks why the chosen one wins, is a finding. A fit claim without a named source, or one its source does not support, is a finding. A `Design` section that claims a difference on a lens the alternatives cannot affect is a finding. When the `Design` section touches failure or degradation, runtime cost, or data exposure, you may open the matching reference and nothing else under latent-risk: failure or degradation, `<plugin root>/skills/engineering-quality-baselines/references/review-latent-risk-failure.md`; runtime cost, the hot-path row of `<plugin root>/skills/engineering-quality-baselines/references/review-latent-risk.md`; data exposure, `<plugin root>/skills/engineering-quality-baselines/references/review-latent-risk-diagnostics.md`. The Orchestrator owns the rewrite.
- Read each task whose work is investigation: its `type` is `research`, or its description is to investigate, explore, or find out what later tasks will do. It is a finding when it merely postpones research needed to make the rest of the plan concrete, so that later tasks wait on its outcome for their scope, acceptance, or validation. It is not a finding when the request is itself an investigation, or when a bounded experiment or implementation-stage check is genuinely necessary, and the task states the question it answers, the expected evidence, and how its outcome affects later work (`<plugin root>/skills/orchestration-harness/references/lifecycle-gates.md` Research Dispatch Details). The three statements alone exempt nothing.
- Read each implementation task, any task whose `type` is not `research`. It is a finding when its description has it read, investigate, or find out something first and then make the change, research bundled in, as in "read the module first and then change it"; that research belongs to a Researcher before drafting or to a research task of its own (`<plugin root>/skills/orchestration-harness/references/lifecycle-gates.md` Research Dispatch Details). It is not a finding when the description states only the change. Report this check as a line of its own, finding or not.
- Report a plan that is unacceptably long. When the run is under value-level operation, weigh that between a plan's draft and its close a value audit runs only on a revision of the plan.

Deliverables:
- Each finding names the fact, record, or reference it contradicts. What the plan has that it should not is a finding with the same standing as what it lacks; a finding that asks for an addition names the case that arises, and without one nothing is added.
- Your verdict is advisory to the Orchestrator. Question the decomposition given; do not rewrite the plan.

## Reviewer snippet (ADR review)

Review <record> against `durable-docs-authoring/references/adr.md`:
- What future design or implementation does the decision constrain?
- What would ignoring it cost to detect or undo?
- Can its reasoning be reconstructed from the artifact, git history, or a plan?
- Can its why be stated for a first-time reader in a sentence or two?
- Does it contain stale, superseded, or wrong content?
- Is its only constraint "do not re-add these files"?
- Does it concern the repository's product domain?
- Does it ratify an existing exception without considering remediation?
- Can a maintainer act on the Decision alone?
- Which section is re-derivable?
- Is implementation wording mirrored?
- Is any wording time-relative?
- Is more than one decision present?

## Reviewer snippet (E2E/visual gate)

Scope:
- Review this wave only. Validate acceptance criteria and REQUIRED validation evidence, and weigh what the wave has that it should not with the same standing as what it lacks.

Context / Rationale (optional; only what steers decisions):
- <why certain issues are high-risk>
- <what to focus on>

If E2E/visual is required:
- Execute the E2E spec using the selected browser automation provider.
- Save evidence screenshots under the provider-defined artifact root and reference them.
- If required evidence is missing, Status must be NEEDS_REVISION.

## Reviewer snippet (latent-risk routing)

Use only when the changed code may involve:
- state, invariants, authority, derived data, or collection semantics
- fallible operations, fallback behavior, or degradation
- contract divergence or scope-sensitive decisions
- hot-path cost or runtime model compatibility
- brittle future edits, dead surface, or low-value abstraction
- validation boundaries or risk-specific test gaps
- public API compatibility or public surface completeness
- diagnostics, telemetry, or observability metadata
- build cfg/features, strict-CI hygiene, or test-production parity
- entrypoint intent, admission semantics, or candidate-vs-accepted sets

Scope:
- Review this wave only.
- Use the plugin's `engineering-quality-baselines` skill.
- First follow `engineering-quality-baselines/references/review-latent-risk.md`.
- Then read only matching conditional references.

Deliverables:
- Applicable latent-risk findings only.
- File:line evidence for each finding.
- For each risky behavior, the regression test shape that is missing, and each guard, fallback or test present for a case that does not arise. A finding that asks for an addition names when its case arises; without one nothing is added.

Rules:
- Do not print the full checklist.
- Do not report irrelevant `N/A` criteria.
- Do not approve if an applicable latent-risk item is FAIL without waiver or accepted residual risk.

## Reviewer snippet (repo review policy)

Use when review-specific repository policy matters.

Rules:
- Include `docs/coding-agent/rules/reviewer.md` in the packet if present and relevant.
- Name relevant review hotspots from that file.
- Do not read `_lifecycle.json` unless lifecycle work is part of the review.

## Value audit dispatch (not a snippet to adapt)

An Auditor dispatch. The whole prompt is the Fixed Dispatch Template in `orchestration-harness/references/value-audit-mandate.md`, verbatim, with nothing added. When it is dispatched: `orchestration-harness/references/value-level-operation.md`.
