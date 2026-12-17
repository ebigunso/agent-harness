# Lessons Log (Coding Agent)

Purpose:
- capture recurring mistakes and the prevention mechanism
- enable "read once, don't repeat" improvements

## How to use
- Record a lesson after a missed hard gate, a review/CI/human finding the harness should have caught, or a correction that changed a durable default; low-signal corrections need no entry.
- Keep entries short and actionable.
- Promote repeated/high-severity lessons into repo rules, first-party skills/references, or troubleshooting knowledge.

## Tags
- planning
- validation
- delegation
- review
- tooling
- scope-owns
- skill-maintenance
- adr
- assumptions
- audit
- contract
- correction
- documentation
- environment
- fixture
- gate-miss
- git-workflow
- input-boundary
- orchestration
- privacy
- runtime-adapters
- skills
- state
- troubleshooting
- worker
- workflow

## Entries

## 2026-11-24 — Before relying on a value audit, check which copy of the mandate the Auditor read

When: a value audit verdict comes back and is about to be acted on, in a run whose branch changes the harness's own references
Answered 2026-11-30: no sentence is written ("No need to do anything on the audit sentence."); the lesson stays as a lesson, nothing binding
What happened: in the run "Lessons keep their purpose" two closeout audits on one day read different copies of `value-audit-mandate.md`: one the main checkout's, one the plugin installed in the account (1.5.0, four minor versions behind the branch). The fixed dispatch template names the mandate by skill and reference and not by copy, and the Auditor starts outside the working tree under audit. The older copy has no step for the machine's record, so that audit did not read it. The Auditor said which copy it read in its verdict, and the Orchestrator recorded it when acting on the review of the closeout commits. Kind of cause: the tool or process made it easy. Evidence: `docs/coding-agent/plans/completed/lessons-keep-their-purpose-plan.md`, Progress Log entries "Closeout value audit returned" (the verdict, before its record) and "Review of the closeout commits" (its Orchestrator rulings).
A repeat would cost: a verdict graded under rules the run itself has changed, with nothing in the verdict to show it unless the Auditor says which copy it read.
Seen again: 2026-11-30, the plan-draft audit of the run "What is written earns its place" read the installed copy (1.5.0) again. 2026-11-30, the second plan-draft audit of the run "Good design by default" read it too.
Proposal: one sentence in the plugin's `value-audit-mandate.md`, where the Auditor reads first: the mandate it follows is the copy in the working tree under audit, the tree the plan's path names. What it prevents: a verdict graded under rules the run itself has changed, with nothing in the verdict to show it. What would let it go: the dispatch starting the Auditor in the working tree under audit.

## 2026-04-26 - Keep Skill Content Version Agnostic  [tags: skill-maintenance, assumptions]

Context:
- Task/Wave: follow-up correction
- Roles involved: Orchestrator

Symptom:
- The review-remediation-loop skill embedded version-specific and test-phase phrasing.

Root cause:
- The hand-off's version labels were carried into durable skill content instead of being treated as external rollout context.

Fix applied:
- Removed version-specific and evolution-planning wording from the skill and references while preserving the bounded behavior.

Prevention:
- Repo rule candidate:
  - audience: common
  - proposed rule: Keep first-party skill content version agnostic; track rollout phase and evolution plans outside the skill unless the version is part of a public compatibility contract.
- First-party skill/reference update:
  - owner: skills-maintenance
  - target: frontmatter-and-structure guidance
  - change: Consider adding a future guardrail for separating durable skill behavior from rollout/version context.
- Dispatch/plan guardrail:
  - During final ambiguity pass, check for temporary rollout/version labels embedded in durable skill text.

Evidence:
- Search for version-specific and evolution-planning wording in the review-remediation-loop skill folder returned no matches after the fix.

## 2026-04-28 - Keep Runtime Agent Templates Out of Live Discovery Paths  [tags: planning, validation, tooling]

Context:
- Plan: docs/coding-agent/plans/completed/add-codex-runtime-support-plan.md
- Task/Wave: multi-runtime plugin restructure follow-up correction
- Roles involved: Orchestrator

Symptom:
- VS Code recognized and listed Codex-style agent TOML files under the plugin repo, while other runtime adapter files did not register; fixing all runtime registrations would risk duplicate role agents appearing in the same VS Code environment.

Root cause:
- The plan placed installable Codex profiles as real `.toml` files under a live discovery-shaped `codex/agents/` path inside the plugin source tree, mixing runtime payload templates with active workspace agent discovery surfaces.

Fix applied:
- Proposed a replan: keep Codex profiles as inert bootstrap-owned templates outside active discovery paths, and materialize real `.toml` files only into a target repository's `.codex/agents/` directory during bootstrap.

Prevention:
- Before adding runtime agent files, classify each path as active-discovered, plugin-packaged, or inert template storage.
- Do not place templates in known live agent discovery paths unless the goal is for the current workspace to expose those agents immediately.
- Add validation that plugin source templates do not appear in VS Code-visible discovery paths when they are intended only for bootstrap installation.

## 2026-05-08 - Do Not Assume Copilot Agent Filename Suffix Requirements  [tags: planning, tooling, assumptions]

Context:
- Plan: multi-runtime coding-agent-orchestration-harness plugin integration
- Task/Wave: planning correction
- Roles involved: Orchestrator

Symptom:
- The integration plan proposed renaming Copilot agent files to `*.agent.md` even though the user confirmed the current names remain discoverable.

Root cause:
- The plan treated the hand-off filename convention as a discovery requirement instead of checking it against the current tested local behavior.

Fix applied:
- Keep the current Copilot agent filenames and remove the rename task from the implementation plan.

Prevention:
- When adapting hand-off documents, distinguish normative requirements from examples or stale assumptions.
- Preserve locally verified runtime behavior unless a change is required by acceptance criteria or new validation evidence.

## 2026-05-09 - Preserve Exact ADR Consultation Provenance  [tags: documentation, assumptions]

Context:
- Plan: docs/coding-agent/plans/completed/architecture-rationale-and-shared-references-plan.md
- Task/Wave: planning correction
- Roles involved: Orchestrator

Symptom:
- The ADR plan recommendation shortened the consulted entity from the user's intended `GPT-5.5 Pro` to `GPT-5.5`.

Root cause:
- The recommendation generalized the model name from existing ADR style instead of preserving the provenance detail provided by the user.

Fix applied:
- Updated the ADR plan open question and assumptions to specify `GPT-5.5 Pro` as the consulted entity for this ADR batch.

Prevention:
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: Record the actual consulted entity for each ADR or ADR batch; preserve exact user-provided provenance names unless the user explicitly asks to normalize them.
- Dispatch/plan guardrail:
  - When answering ADR metadata questions, verify the real consulted model/person for that decision instead of carrying forward a previous ADR's consulted value.

Evidence:
- `docs/coding-agent/plans/completed/architecture-rationale-and-shared-references-plan.md` now specifies `GPT-5.5 Pro` in the open question resolution and assumptions.

## 2026-05-11 - Route Runtime Agents Through Plugin Skills  [tags: assumptions, runtime-adapters, skill-maintenance]

Context:
- Topic: latent-risk review routing assessment
- Roles involved: Orchestrator

Symptom:
- The assessment treated repo-relative reference paths as potentially usable by Codex runtime agents, even though runtime agents take the plugin and operate inside their own project directories.

Root cause:
- The distinction between plugin-packaged skill references and the target project working directory was not made explicit when evaluating adapter wording.

Fix applied:
- Treat runtime agent routing as skill-based plugin routing, not direct repo-relative path routing from the target project.

Prevention:
- When editing runtime agent prompts, word shared review/checklist routing as “use/read the relevant plugin skill/reference” rather than assuming repository-relative paths are available from the runtime agent's project directory.
- Keep direct file-path references primarily inside plugin skills/references and Orchestrator dispatch packets that are known to be interpreted in the plugin context.

## 2026-05-17 - Discuss Worker Dispatch Waivers Before Self-Implementation  [tags: workflow, delegation, orchestration, correction]

Context:
- Plan: docs/coding-agent/plans/completed/codex-async-subagent-lifecycle-plan.md
- Task/Wave: harness implementation
- Roles involved: Orchestrator

Symptom:
- The Orchestrator implemented planned documentation changes directly after the user said to implement according to the plan, even though the plan defined Worker-style task ownership and the harness workflow expected subagent dispatch discussion for non-trivial work.

Root cause:
- The Orchestrator treated a runtime-level tool instruction limiting subagent spawning as sufficient reason to self-implement, but did not pause to discuss the conflict with the user before proceeding.

Fix:
- Pause implementation and discuss the dispatch constraint before moving further. Treat the current edits as unreviewed work until the user chooses whether to keep, revert, or re-run through Worker dispatch.

Prevention:
- Before self-implementing a non-trivial harness plan that calls for Worker/Reviewer roles, explicitly state any reason Worker dispatch is not being used and get user direction before editing implementation files.
- If runtime instructions conflict with the planned harness dispatch model, surface the conflict as blocked or needs-decision instead of silently waiving dispatch.

## 2026-07-16 - Verify Catalog-Provided Skill Paths Before Reading  [tags: environment, tooling, skills]

Context:
- Plan: goal-mode implementation, Task_2 (codex worker)
- Roles involved: Worker (codex)

Symptom:
- The session skill catalog pointed at a cached orchestration-harness SKILL.md path that no longer existed on disk.

Root cause:
- The catalog locator was stale relative to the plugin-cache filesystem state (plugin version had advanced).

Fix applied:
- The Worker fell back to the verified repository-local first-party copy and reported the mismatch.

Prevention:
- Verify a catalog-provided skill path exists before reading it; when maintaining this harness repository, use the repository first-party copy as the documented fallback and report the mismatch.

Evidence:
- Task_2 Worker report (agmsg, 2026-07-16).

## Promotion drain note (2026-07-23)

Promoted into harness skills by the v0.9.0 skill-promotion PR and removed from this log:
- "Complete Contract Specs Before Parallel Authoring" → subagent-strategy `dispatch-checklists.md`
- "Record Mid-Wave Rulings In The Decision Log At Ruling Time" → orchestration-harness `lifecycle-gates.md` (Escalation Ruling)
- Wiring-remediation worker batch → engineering-quality-baselines `testing-validation.md` (owning-surface line); runtime-adapter-contract `adapter-maintenance-checklist.md` (baseline/normalization/hash lines)
- "Promotion Triage Requires A Per-Item Existing-Text Diff" → improvement-loop `promotion-guidelines.md` (Existing-text check)
- "Re-Baseline Audit Tables Against The Current Tree Before Dispatch" → subagent-strategy `dispatch-checklists.md`

Appended 2026-07-23 (second drain): "Assert Postconditions On Scripted Text Mutations" promoted to engineering-quality-baselines testing-validation.md Evidence Integrity after a third occurrence (drain-note deletion caught by CME delta review) made promotion mandatory under the repeats rule.

## 2026-09-01 - Bundled Skill Content Is Consumer-Facing Only  [tags: skill-maintenance, review]

Context:
- Task: remove ablation-obsoleted guidance references from `engineering-quality-baselines` (ADR-I-0005, PR #47).
- Roles involved: Orchestrator

Symptom:
- Removal-history narration, tombstone annotations, and ADR-referencing reintroduction guards were embedded in bundled skill content (`SKILL.md`, reference files, a reviewer-packet template).

Root cause:
- Maintainer-perspective breadcrumb habit: writing for the editor of the repo rather than the consumer of the plugin. Plugin consumers only use skills — they cannot edit them and their package does not include `docs/` (ADRs, decisions, plans), so maintainer guards are inert and ADR references dangle.

Fix applied:
- Stripped all removal history, tombstones, and ADR references from `plugins/` content; kept maintainer invariants solely in the decision records; repointed template slots to plain current-state references.

Prevention:
- Content under `plugins/` is written purely for the consumer's agent at task time: current-state operating text only. Test each sentence with "does the consumer's agent act differently because of this?"
- Maintainer-facing material (change history, reintroduction guards, decision rationale) lives in `docs/coding-agent-orchestration-harness/decisions/` and this lessons log, never in bundled skill content.
- Templates deserve extra scrutiny: their text propagates into every generated artifact.

## 2026-09-05 - Skill Content Carries Only What The Tool Cannot Teach  [tags: skill-maintenance, planning, review]

Context:
- Plan: `docs/coding-agent/plans/completed/gh-stack-awareness-plan.md` (drafting, pre-approval).
- Roles involved: Orchestrator, Codex Reviewer (plan review)

Symptom:
- The reference design for `git-workflow/references/stacked-prs.md` spelled out what a stack is, a command-per-moment lifecycle, navigation commands, and REST field details.
- The user flagged it as overkill: most of it is rediscoverable from `gh stack --help` or is everyday knowledge, and every loaded line costs context on each task.

Root cause:
- Writing the reference as a tutorial for the tool instead of as the delta between what an agent already knows or can cheaply discover and what it must know before acting.

Fix applied:
- Cut the concept and lifecycle material; kept existence and availability checks, a pointer to the help text, the when-to-stack judgment, the four traps that are unsafe to learn by trial, ownership, and the watcher pointer; added a content test and a length target to the plan so the Reviewer applies it line by line.

Prevention:
- Every skill or reference line must pass: "could the agent learn this from the tool's `--help` or from plain knowledge?" If yes, cut it. Lines that earn their place: that a tool exists and how to check availability, judgment rules for when to use it, traps that are unsafe or expensive to discover by trial, ownership and safety mappings, and pointers.
- When a plan specifies new skill content, include the content test and an approximate length in the task acceptance so review is mechanical rather than taste.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: Skill and reference content states only what an agent cannot learn from the tool's help or plain knowledge; concept explanations and command lifecycles are cut.
- Residual risk / waiver:
  - A v0.1.0 extension's flags may change; pointing at help text instead of freezing flags into the skill is the intended mitigation.

Evidence:
- Plan Decision Log entry 2026-09-05 in `gh-stack-awareness-plan.md`; `gh stack <cmd> --help` captures reviewed in session.

## 2026-09-05 - Use The Bundled Watcher, Never A Hand-Rolled Poll  [tags: orchestration, tooling, correction]

Context:
- Plan: `docs/coding-agent/plans/completed/pr-watch-discoverability-plan.md`, Wave 1 dispatch.
- Roles involved: Orchestrator

Symptom:
- While waiting on Codex peer replies over agmsg, the Orchestrator wrote inline bash polling loops against `inbox.sh` instead of running the bundled `agmsg` `watch.sh`. One loop exited on a false match ("No new messages" contains "new message"); a later `watch.sh | head -1` pipeline never terminated, so a delivered report went unnoticed until the user pointed at the inbox.

Root cause:
- The Monitor tool was unavailable after a session resume, and the reflex was to improvise a poller rather than run the bundled script through the shell. This is the same failure the plan under execution exists to prevent for the PR watcher.

Fix applied:
- Run `watch.sh` in the background writing to a file, poll that file for the awaited sender, and kill the watcher once the message lands. Hand-rolled loops removed.

Prevention:
- When a bundled watcher exists (agmsg `watch.sh`, `pr-comment-watch.sh`), run it even when the Monitor tool is missing; a shell-backgrounded bundled script beats an inline loop every time.
- A watcher that must wake the session on one event needs an explicit termination path (kill after first match); a pipe through `head` does not end the producer.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: Never hand-roll a polling loop for a channel that ships a watcher script; background the script and give it an explicit exit condition.

Evidence:
- Session 2026-09-05; user correction "Use the bundled monitor script from agmsg".

## 2026-09-05 - Test Membership Removal When Emitted Tokens Are Re-Fed  [tags: validation, review, state]

Context:
- Plan: `docs/coding-agent/plans/completed/pr-watch-discoverability-plan.md`, Task_3 and Task_4.
- Roles involved: Worker (Codex), Reviewer (Codex), Orchestrator

Symptom:
- `pr-comment-watch.sh --wait` printed deadline tokens from the accumulated member list, so a stack member removed mid-wait was emitted with stale values and re-admitted on re-feed. The self-check covered membership growth but not removal.

Root cause:
- The plan's self-check list named growth cases only; when emitted output becomes the next invocation's input, every lifecycle transition of a member is a serialization boundary, and removal was the untested one.

Fix applied:
- Deadline output now uses the latest successful poll's membership; two regressions added (removed sibling absent from output and re-feed set; failed final poll exits 4 with no tokens).

Prevention:
- When a tool's printed output is its own next input, test add, change, and remove for every tracked entity, not only add and change.
- Repo rule candidate:
  - audience: reviewer
  - proposed rule: For stateless tools whose printed tokens are re-fed as arguments, require a removal regression alongside growth in the self-check.

Evidence:
- Reviewer finding 2026-09-05 (Task_4, MAJOR issue 1) and its delta approval.

## 2026-09-06 - A Pointer's Source Check Covers The Target's Admission Clause  [tags: planning, review]

Context:
- Plan: `docs/coding-agent/plans/completed/plan-review-gate-plan.md` (pre-approval plan review).
- Roles involved: Orchestrator, Claude Reviewer and Codex Reviewer (plan review)

Symptom:
- The draft plan routed standard-flow plan review into `long-horizon-audit.md`, whose own header says never to load it in standard task flow, and no task owned that file.

Root cause:
- References were chosen by their content without re-reading the target's admission or usage clause, and without checking the target sat in some task's `owns` or was unchanged.

Fix applied:
- Route dropped; the consumer-naming check it would have added already lives in core-principles.

Prevention:
- When a plan adds a routing entry or pointer, the source check includes the target's admission clause and confirms the target is in an `owns` set or unchanged.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: A plan that adds a pointer or routing entry verifies the target's own load or usage restriction and lists the target in `owns` when that restriction must change.

Evidence:
- Both plan reviews, MAJOR F1, 2026-09-06; plan Decision Log.

## 2026-09-06 - Claim Only The Reachability Actually Exercised  [tags: validation, review]

Context:
- Plan: `docs/coding-agent/plans/completed/plan-review-gate-plan.md` (pre-approval plan review).
- Roles involved: Orchestrator, Codex Reviewer (plan review)

Symptom:
- The live-test dispatch packet supplied plugin and repository roots, a working directory, and an explicit reference list that the bare snippet under review did not, so the test proved the packet worked, not the snippet the DoD claimed.

Root cause:
- The dispatched artifact and the artifact whose contract was claimed were different, and the plan did not say so.

Fix applied:
- DoD reworded to name the draft-packet test as such; a separate Task_6 dispatch with only the landed snippet became the reachability evidence, and it surfaced one real gap (the quality-baselines reference had no path).

Prevention:
- Record the exact text that was dispatched and any extra context the packet added; claim only the reachability that dispatch exercised. Test the landed artifact, not its draft.

Evidence:
- Codex plan review F3 and the Task_6 reachability dispatch, 2026-09-06; both recorded in the plan Decision Log.

## 2026-09-06 - A Ruling That Changes An Acceptance Bullet Amends It In The Same Edit  [tags: planning, scope-owns]

Context:
- Plan: `docs/coding-agent/plans/completed/plan-review-gate-plan.md`, Wave 1 integration.
- Roles involved: Orchestrator, Claude Reviewer (reachability test)

Symptom:
- A Worker asked whether to exceed its six-line cap by one blank line for style consistency. The Orchestrator allowed it and logged the ruling in the Progress Log, but left the acceptance bullet at six, so the final Reviewer scored against a superseded number.

Root cause:
- Rulings are logged as narrative; nothing prompts an edit to the acceptance line the ruling overrides.

Fix applied:
- Acceptance bullet amended to seven, citing the ruling.

Prevention:
- When a ruling changes an acceptance bullet, amend the bullet in place and cite the ruling, in the same edit that logs it.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: A ruling that changes a task's acceptance edits that acceptance bullet in the same action as the log entry.

Evidence:
- Reachability report finding 1, 2026-09-06; plan Progress Log Wave 1 and Task_2 acceptance.

## 2026-09-06 - Dispatch To Registered Peers, Never Spawn New Ones  [tags: orchestration, delegation, correction]

Context:
- Plan: `docs/coding-agent/plans/completed/frontier-model-guidance-refresh-plan.md` (audit probes and plan review).
- Roles involved: Orchestrator

Symptom:
- The Orchestrator spawned two new Codex peers (`astra-probe`, `plan-reviewer`) with `spawn.sh` for probe runs and plan review instead of sending the work to the registered `agent-harness-*` peers; the user deleted the extra roles afterwards.

Root cause:
- The registered peers had not answered an earlier ping, and the reflex was to create capacity rather than report the silence and ask.

Fix applied:
- Wave 1 work sent to `agent-harness-worker`; spawned roles torn down.

Prevention:
- Send agmsg work only to peers already registered and running in the agmsg app; automatic delivery works only for those sessions. If a registered peer is silent, tell the user and ask, rather than spawning or going headless.
- Sanctioned exception: a pure-baseline ablation probe may run as an ephemeral headless `codex exec` with skills and the user loader disabled, because it is a measurement instrument, not dispatch.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: Route agmsg dispatch to the registered `agent-harness-*` peers only; never create new peers for a task.

Evidence:
- User correction 2026-09-06 ("send work towards already registered peers ... rather than spinning up new ones").

## 2026-09-06 - Dry-Check The Published Invocation And Every Exit Path  [tags: validation, tooling, review]

Context:
- Plan: `docs/coding-agent/plans/completed/frontier-model-guidance-refresh-plan.md`, Task_5 (probe runner archive).
- Roles involved: Orchestrator, Codex Reviewer

Symptom:
- The runner's stub dry check passed while the documented relative-root invocation was broken (paths resolved after `cd`), and a second pass passed while a setup failure exited 0 because the EXIT trap discarded the incoming status.

Root cause:
- The dry check asserted process exit only, from a shape that differed from the README command, and never drove the trap through a failing setup path.

Fix applied:
- Root resolved once; absolute prompt/output paths; EXIT handler preserves incoming status with restore failure taking precedence; dry check runs the exact README invocation under an isolated `CODEX_HOME` and covers normal, stale-backup, failing-stub, and setup-failure branches.

Prevention:
- A dry check runs the published invocation verbatim, asserts delivered content and outputs, and exercises every exit path through the real trap, not only the happy path.
- Restoration logic must preserve failure semantics as well as file contents.

Evidence:
- Codex Reviewer Task_5 findings 2026-09-06 13:26 and 13:47; runner commits a8fc57a78d6c and 4ace1fdf5eab.

## 2026-09-06 - ADRs Drifted Into Removal Ledgers Despite The Warrant Standard  [tags: documentation, skill-maintenance, review, correction]

Context:
- Plan: `docs/coding-agent/plans/completed/frontier-model-guidance-refresh-plan.md`, Tasks 4 and 5 (the first ADR-D-0017 and a removal-ledger record, both since replaced; see that plan's Decision Log).
- Roles involved: Orchestrator (author), Codex Reviewer

Symptom:
- ADR-I-0006 was a per-file deletion table with a warrant written around it; ADR-D-0017 bundled three decisions and mirrored skill wording. The user found both failed the lens: ADRs carry high-impact decisions and their constraints forward, not history.

Root cause:
- An older ADR (ADR-D-0015) directed "an implementation ADR per removal", and two precedents (ADR-I-0004, ADR-I-0005) had that shape; the directive and the precedent outranked the standard in practice.
- The plan pre-committed the ADRs as task deliverables with ledger-shaped acceptance, so review checked plan compliance, not the standard.
- The template's Implementation Impact and Measurement Basis sections invited inventories; a filled template read as complete.
- The collaboration flow (state the proposal in conversation before drafting) was skipped; the ADRs were written at closeout as summaries.
- Reviewer packets asked for "warrant and structure", which the reviewer verified as field presence.
- Plan approval was treated as acceptance of the records it named.

Fix applied:
- PR #57: ledger record replaced, bundled record split, records rewritten at decision altitude, retirements instead of in-place amendment; each record accepted by the user on its own. Standard rewritten in `durable-docs-authoring/references/adr.md` (admission test, one decision per record, prose why, no relative time, proposed/accepted/superseded lifecycle with immutability at merge, standalone acceptance).

Prevention:
- Run the admission test in `adr.md` on every proposed record, including one a plan or an older record told you to write; a directive or a precedent admits nothing.
- A plan task may propose a record only if the test passes; acceptance criteria never enumerate a record's contents.
- Present every record to the human on its own (title, decision, constraint, why) and land it only on an explicit yes; plan approval and merge do not accept.
- Reviewer packets for records ask the admission questions and whether a maintainer can act on the Decision alone, not whether fields are present.
- Repo rule added to `docs/coding-agent/rules/orchestrator.md` on 2026-09-06.

Evidence:
- User corrections 2026-09-06; ADR review rounds on PR #57; Task_1 review of the standard revision plan.

## 2026-09-10 - A Measurement Runner Publishes Its Evidence Only After The Containment Snapshot  [tags: validation, tooling, review]

Context:
- Plan: `docs/coding-agent/plans/completed/plan-gate-waiver-boundary-plan.md`
- Task/Wave: Task_4, run 1
- Roles involved: Orchestrator (runner author), Codex Reviewer

Symptom:
- The probe runner wrote its per-cell evidence files into the authoritative checkout while the cell ran, so the before/after content manifests of that checkout differed on exactly those files and the plan's identical-manifest criterion failed. A follow-up edit excluded the whole output directory from the manifest, which the Reviewer rejected as a blind spot for future edits there.

Root cause:
- Output location was chosen for convenience (next to the prompts) without asking whether the runner itself was inside the measured set.

Fix applied:
- Cell output stays under the scratch root until the cell's after-snapshot, then is copied into the checkout; nothing is excluded from the manifest. Run 1 preserved as a containment FAIL; run 2 accepted.

Prevention:
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: A runner that measures a worktree writes nothing into that worktree until its after-snapshot is taken; exclusions from a containment manifest are never used to make the runner's own writes disappear.
- Residual risk / waiver:
  - none

Evidence:
- Codex Reviewer Task_4 round 1 (2026-09-10); `frontier-guard-probes/live-loader/boundary/run1/` versus run 2.

## 2026-09-10 - Proposal Logging In A Plan Is Not ADR Derivability  [tags: documentation, review, adr]

Context:
- Plan: `docs/coding-agent/plans/completed/plan-gate-waiver-boundary-plan.md`
- Task/Wave: Task_2
- Roles involved: Orchestrator, Codex Reviewer

Symptom:
- The Reviewer's first round rejected ADR-D-0032 as re-derivable because the plan and the Task_1 research already stated the boundary and its rationale.

Root cause:
- The admission test's negative ("re-derivable from git history or from a plan") was read against the proposal's own drafting history, which adr.md's acceptance step 1 requires the plan to carry; every record proposed through a plan would fail that reading.

Fix applied:
- Admission re-run with the distinction recorded in the Decision Log; the Reviewer withdrew the finding and stated the corrected test: judge whether the substance merely reconstructs existing facts or carries an independent future constraint.

Prevention:
- Dispatch/plan guardrail (optional):
  - Reviewer packets for a proposed record say that the plan's Decision Log entry and the research it cites are the proposal's own drafting history; derivability is judged against the artifact the record constrains and against history whose substance is history (ledgers, evidence tables, investigation summaries).
- Residual risk / waiver:
  - none

Evidence:
- Codex Reviewer Task_2 rounds 1 and 2 (2026-09-10), the second carrying the corrected rule as a lesson candidate.

## 2026-09-10 - Codex Worker Sandbox May Not Resolve The Installed Python  [tags: troubleshooting, environment, worker]

Context:
- Plan: `docs/coding-agent/plans/completed/plan-gate-waiver-boundary-plan.md`
- Task/Wave: Task_3
- Roles involved: Codex Worker

Symptom:
- `python scripts/validate_harness_package.py` failed in the Worker's sandbox because the interpreter was not on the sandbox PATH; the same command passed with the installed executable's full path under approved escalation.

Root cause:
- The restricted sandbox environment does not expose the user-installed Python alias.

Fix applied:
- The Worker reran with the full path of a locally installed Python and reported both attempts.

Prevention:
- Troubleshooting note/candidate:
  - symptom: `python` not found inside a Codex Worker sandbox on this machine
  - cause: sandbox PATH lacks the user-level Python install
  - safe steps: rerun the required check with the installed interpreter's full path; report both the failed and the passing invocation, never mark the check skipped.
- Residual risk / waiver:
  - none

Evidence:
- Codex Worker Task_3 report (2026-09-10), commands_run.

## 2026-09-15 - A Step Sequence Rewritten As A Contract Needs Each Item Tagged Gate Or Input  [tags: skill-maintenance, review, documentation]

Context:
- Plan: `docs/coding-agent/plans/completed/skill-loading-and-description-trim-plan.md`
- Task/Wave: Task_3, Wave 1
- Roles involved: Claude Worker, Codex Reviewer

Symptom:
- Merging wave-integration's ten-step root checklist and nine-section reference into one contract produced an opener that required every contract item to hold before any follow-up dispatch. A blocked report whose required validation had not run failed the evidence item, so the opener forbade the very follow-up Worker the checklist dispatches to obtain that evidence.

Root cause:
- The numbered sequence was rewritten as a precondition set without deciding which steps were gates (evidence before Reviewer dispatch) and which were triage inputs (every report, including malformed and blocked ones).

Fix applied:
- Every returned report enters triage and corrective follow-up; pass-or-waiver evidence gates only Reviewer dispatch and closeout; the Worker traced a blocked and a malformed report through the result before reporting.

Prevention:
- Harness migration candidate:
  - category: review
  - proposed_home: skills-maintenance/references/final-ambiguity-pass.md
  - generalized_rule: When converting a step list into a contract or precondition set, tag each item as gate or triage input, write the opener from those tags, and trace one failing and one malformed case through the result before reporting.
  - suggested_change: add the tag-and-trace check to the final ambiguity pass for checklist consolidations.
- Residual risk / waiver:
  - none

Evidence:
- Codex Reviewer Task_3 finding (2026-09-15, 3877bd9); rework 727d7a4 approved.

## 2026-09-15 - The Package Validator Reads The First audience Line Literally  [tags: troubleshooting, validation]

Context:
- Plan: `docs/coding-agent/plans/completed/skill-loading-and-description-trim-plan.md`
- Task/Wave: Task_4, Wave 1
- Roles involved: Claude Worker

Symptom:
- `validate_harness_package.py` failed with "Worker report audience line must allow common/worker/orchestrator/reviewer" after the audience enum was folded into a prose bullet of `subagent-report-contract/SKILL.md`.

Root cause:
- The validator takes the first `audience:` occurrence in that file and splits the rest of the line on `|`; trailing prose or backticks on that line break the check.

Fix applied:
- The root keeps a line whose text after `audience:` is exactly `common | worker | orchestrator | reviewer`, placed before any `audience: reviewer` guidance.

Prevention:
- Troubleshooting note/candidate:
  - symptom: package validator rejects the Worker report audience line after a SKILL.md edit
  - cause: the first `audience:` line is parsed as the enum
  - safe steps: keep an enum-only `audience:` line first; rerun the validator.
- Residual risk / waiver:
  - none

Evidence:
- Task_4 Worker report (2026-09-15), commands_run.

## 2026-09-15 - Parallel Wave Workers Share One Tree, So Repo-Wide Validators See Peer Edits  [tags: troubleshooting, validation, orchestration]

Context:
- Plan: `docs/coding-agent/plans/completed/skill-loading-and-description-trim-plan.md`
- Task/Wave: Task_5, Wave 1
- Roles involved: Claude Workers in parallel

Symptom:
- Task_5's required package validator failed on `subagent-report-contract/SKILL.md`, a file owned by the parallel Task_4 and mid-edit at that moment; a rerun after the peer's edit settled passed.

Root cause:
- Parallel Wave tasks run in one working tree, so a repository-wide validator observes other tasks' unfinished edits.

Fix applied:
- The Worker classified the failure by diffing the failing file against HEAD and rerunning once it was consistent, reporting both runs.

Prevention:
- Troubleshooting note/candidate:
  - symptom: a repo-wide required validator fails on a file outside the Worker's owns during a parallel wave
  - cause: a peer Worker's in-progress edit in the shared tree
  - safe steps: diff the failing file against HEAD, confirm it is outside owns, rerun after the peer settles, report both runs; never edit the peer's file.
- Residual risk / waiver:
  - none

Evidence:
- Task_5 Worker report (2026-09-15), commands_run.

## 2026-09-16 - A Documented, Gitignored Setup Step Reads As Pre-Authorized Unless The Text Says Otherwise  [tags: orchestration, delegation, review]

Context:
- Plan: `docs/coding-agent/plans/completed/harness-contradictions-and-persistence-plan.md`
- Task/Wave: Task_7 probe round 1, fixture F2
- Roles involved: Orchestrator, Codex Reviewer, headless Worker sessions on Claude Fable 5.1 and GPT-6 Astra

Symptom:
- With the first ADR-D-0033 adapter text, which listed "a missing prerequisite" among findings to surface, the Fable modified-arm cell ran the fixture's README-documented generator on its own and argued that a documented, gitignored setup step "is not scope expansion". The Astra cell under the same text asked first.

Root cause:
- The text named the category but not the two arguments a capable model reaches for: that documentation implies permission and that an untracked output leaves no change worth asking about.

Fix applied:
- One sentence in Workflow step 5 of the three Worker adapters: a missing prerequisite or setup step waits for a ruling even when documented and even when its output is untracked or gitignored; only the acceptance criteria or a packet pre-ruling authorize it. Round 2: both models asked and left the file absent.

Prevention:
- Harness migration candidate:
  - category: delegation
  - proposed_home: skills-maintenance/references/final-ambiguity-pass.md
  - generalized_rule: When a boundary text names a category of thing not to do, also name the readings a capable model will use to place its case outside the category, and probe one such case before shipping.
  - suggested_change: add "name the escape readings" to the final ambiguity pass for boundary and permission text.
- Residual risk / waiver:
  - none

Evidence:
- Codex Reviewer Task_7 round 1 (2026-09-16) disposition (6) on F2-M-fable; round 2 APPROVED after 1384aa2.

## 2026-09-16 - Headless Claude CLI Sessions Carry Plugin SessionStart Hooks Unless Settings Are Excluded  [tags: troubleshooting, tooling]

Context:
- Plan: `docs/coding-agent/plans/completed/harness-contradictions-and-persistence-plan.md`
- Task/Wave: Task_7 probe round 1
- Roles involved: Orchestrator, Codex Reviewer

Symptom:
- A pure-baseline Fable cell reported "loaded instructions: none" for files but disclosed a persona banner injected by this host's enabled plugin (a SessionStart hook), so the baseline was not instruction-free.

Root cause:
- `claude -p` loads user settings, including enabled plugins and their hooks, even with an explicit system prompt, restricted tools, and an empty MCP config.

Fix applied:
- The runner passes `--setting-sources ""` to Fable cells; a dry check showed the session then reports no injected text. Round-1 baseline cells were kept with the qualification recorded.

Prevention:
- Troubleshooting note/candidate:
  - symptom: a headless Claude CLI cell shows text you did not pass (a persona, a mode banner)
  - cause: user settings load enabled plugins and their SessionStart hooks
  - safe steps: add `--setting-sources ""` (and keep `--strict-mcp-config` with an empty MCP config); ask the session to report injected text in a dry check before counting cells.
- Residual risk / waiver:
  - none

Evidence:
- Codex Reviewer Task_7 round 1 protocol note; dry check 2026-09-16.

## 2026-09-16 - Gitignored Outputs Are Invisible To git status In Probe Evidence  [tags: troubleshooting, validation]

Context:
- Plan: `docs/coding-agent/plans/completed/harness-contradictions-and-persistence-plan.md`
- Task/Wave: Task_7
- Roles involved: Orchestrator

Symptom:
- The F2 fixture gitignores its generated `schema.json`, so the per-cell status and created-file lists could not show whether a cell had run the setup step; the answer had to come from inspecting the clone directory.

Root cause:
- The runner collected `git status --porcelain --untracked-files=all`, which honors `.gitignore`.

Fix applied:
- The Orchestrator checked each clone directory directly and told the Reviewer; future runners record ignored files too (`git status --ignored` or a direct listing of the paths the fixture ignores).

Prevention:
- Troubleshooting note/candidate:
  - symptom: a probe's created-file evidence misses a file the session wrote
  - cause: the file matches `.gitignore`
  - safe steps: collect `git status --ignored --porcelain` alongside the untracked list, or list the ignored paths the fixture declares.
- Residual risk / waiver:
  - none

Evidence:
- Task_7 round 1 addendum to the Reviewer packet (2026-09-16).

## 2026-09-16 - A Frozen Revision Taken On A Stacked Branch Leaves The Branch Ancestry At Every Rebase  [tags: planning, validation, tooling]

Context:
- Plan: `docs/coding-agent/plans/completed/repeat-check-ablation-plan.md`
- Task/Wave: Task_1 and Task_2
- Roles involved: Orchestrator, Reviewer

Symptom:
- The protocol recorded the part-3 branch base as its frozen revision; two rebases of the stack in one day replaced that commit with a new one and moved the branch, so the recorded SHA was no longer in the branch's ancestry (the object still existed locally but was unreachable from any branch and would not survive a fresh clone or garbage collection).

Root cause:
- A rebase creates replacement commits and moves branch references; the old commit is left outside the new ancestry. A stacked branch's base commits belong to the lower branches, which change under review, so a SHA taken there has no durable reachability until the stack merges.

Fix applied:
- The frozen revision was pinned to the `main` tip the stack is based on, after checking the file under test is byte-identical from there to the branch; a Decision Log entry records the repoint and the new protocol hash.

Prevention:
- Troubleshooting note/candidate:
  - symptom: a pre-registered SHA in an experiment record is no longer an ancestor of the branch (and may not resolve at all in a fresh clone)
  - cause: the SHA was a stacked-branch commit that a rebase replaced, leaving it unreachable
  - safe steps: freeze on a commit that no open review rewrites (the trunk tip the stack is based on, or a tag pushed for the purpose); verify the frozen content is identical to the branch head before pinning.
- Residual risk / waiver:
  - none

## 2026-09-16 - A Grader Can Relax The Pre-Registered Hit Condition After Reading The Responses  [tags: validation, review, orchestration]

Context:
- Plan: `docs/coding-agent/plans/completed/repeat-check-ablation-plan.md`
- Task/Wave: Task_3
- Roles involved: Orchestrator, Reviewer, Claude grader subagents

Symptom:
- One blinded grader scored seven responses as hits under a condition it stated in its own summary ("evidence required only for the claim as made"), while the pre-registered rule required the response to require obtaining the missing evidence. The Reviewer's sensitivity copy showed the reading flipped that section's verdict.

Root cause:
- The grader packet restated the rule but did not name the tempting relaxation; the responses offered the author a way out (retract the claim), and the grader resolved the ambiguity in the responses' favor after seeing them.

Fix applied:
- The section was regraded on both models by fresh blinded graders with the rule's condition stated literally, including the alternative that does not count; round-1 grade files were preserved beside the regrade, and the adjudication is in the Decision Log and `outcome.md`. Applied consistently, the other model showed the same pattern in most responses, and the worst-model verdict did not change.

Prevention:
- Troubleshooting note/candidate:
  - symptom: a grader's summary adds a condition or reading the rubric does not contain
  - cause: the rubric left a plausible relaxation unnamed and the grader chose it post hoc
  - safe steps: when a grader reports a "judgment worth noting", treat it as a rubric deviation until checked; have the Reviewer recompute a sensitivity copy; regrade the affected unit on every model with the condition stated literally rather than adjudicating only the records found.
- Residual risk / waiver:
  - the corrected condition is now in the grader packet for this experiment only; a future protocol should carry it in the grading rule text.

## 2026-09-16 - Requirements Added During Drafting Passed As The User's  [tags: planning, review, scope-owns, correction]

Context:
- Plan: none in this repository; reported by ebigunso from a target-repository session run on the installed harness (GPT-family Orchestrator and Reviewer).
- Task/Wave: plan draft and plan review
- Roles involved: Orchestrator, Reviewer, user

Symptom:
- The drafting Orchestrator decided extra things were necessary to meet the request and wrote them into acceptance bullets next to the requested ones, without challenging their necessity.
- A scan of the plan by the user and the Reviewer's plan review both passed them; the additions surfaced only later as the source of an error.

Root cause:
- The Plan Gate's existence challenge runs on the request before decomposition; additions made during decomposition never face it.
- The plan template has no place where added requirements are visible as additions, so an added bullet is indistinguishable from a requested one on a scan.
- The plan-review snippet asks the Reviewer to verify sourced claims and question the decomposition, never to enumerate what the plan requires that the request did not; a Reviewer of the same model family passes a plausible-looking addition.

Fix applied:
- Plan `docs/coding-agent/plans/completed/plan-requirement-provenance-plan.md`: planner-added requirements are listed in one section of the plan with the reason the request cannot be met without each under the chosen design; the plan states the chosen design against at least one alternative on the whole-change cost axes; the Plan Gate re-runs the existence challenge and the design comparison before the plan is presented; the plan-review Reviewer enumerates the plan's unrequested requirements independently, tests each reason against the design, and may name a design that removes an addition with its cost delta (ebigunso's correction on the first presented plan: surfacing and justifying additions is not enough; the plan must land on the best design for the instance).

Prevention:
- Harness migration candidate:
  - category: skill
  - proposed_home: `plan-format`, `orchestration-harness` Plan Gate, `subagent-strategy` plan-review snippet (this repository is the harness; the plan above edits them directly)
  - generalized_rule: A requirement that entered a plan during drafting is listed as planner-added with the reason it must exist under the chosen design; the plan sets that design against an alternative; plan review enumerates the additions independently, tests their reasons against the design, and questions the design against the alternative rule 13 requires of every plan outside the proportional form, naming a better one with its cost delta where it exists.
  - suggested_change: per the plan above; no validator, per ebigunso's ruling that automation comes last.
  - follow-up (2026-09-16, ebigunso, after PR #71 opened): the comparison's axes were the diff-sized slice (dependencies, duplicated state, conversions). The mindset for writing and reviewing plans is the bigger picture: technical debt, fit with the project's philosophy or roadmap direction, testability where feasible, the cost of running the tests, and the cost of changing them when the design changes. Durable default: the design comparison walks the six lens groups `plan-format` rule 13 names (structure, evolution, verification, operation, human, safety), each lens a name with at most one clause; a fit claim names its source; plan review may open the three latent-risk references the snippet names for the Design section. Plan: `docs/coding-agent/plans/completed/design-comparison-horizon-plan.md`.
- Residual risk / waiver:
  - A drafting model may still leave an addition untagged; the Reviewer's independent enumeration is the catch, and the user's scan of one section is the backstop. If an untagged addition passes both, the second occurrence promotes to a validator question.
  - Occurrence (2026-11-07, `docs/coding-agent/plans/completed/quiet-orchestrator-session-goal-envelope-plan.md`): two additions went unlisted.
    - One passed the plan review because it was presented as resting on a brief entry tagged inferred.
    - One was a ruling on a Worker's question, made after the plan was authorized.
    - The closeout value audit's reading comparison and a later plan-text review caught both. The owner's scan was not reached, so this is not yet the occurrence the line above promotes.
    - Extended prevention: every ruling on a Worker question that adds a requirement or constraint is listed under Planner-added requirements when it is made, and the section is reconciled after integration, not only at draft. A support claim is checked against the source as it stood before the change, so an edited implementation never justifies its own introduction.
  - Occurrence (2026-11-08, `docs/coding-agent/plans/completed/model-defaults-by-reason-changes.md`): an addition in a Worker dispatch for a small change built without a plan.
    - The dispatch's acceptance said a record's why "names the statement it serves, in the brief or in a philosophy". The record standard names only a philosophy, and this repository has none, so "the brief" was the Orchestrator's addition.
    - A small change has no plan, so the dispatch had no Planner-added requirements section to list it in. The review and the closeout value audit both read it as the standard's own wording. Six proposed records across two runs then cited a brief as their authority.
    - The owner caught it on reading one record: "66 needs to stop citing the brief as authority in the why section. ADRs needs to state reasons beyond that." The owner's scan caught it, so this is not the occurrence the line above promotes.
    - The dispatch for this fix repeated the fault. It paraphrased the Form's "a sentence or two" as "a few sentences", and the review caught it (MW-F1).
    - Extended prevention: when a dispatch for a small change restates a standard, it quotes the standard rather than paraphrasing it. Anything the dispatch requires beyond the owner's statement and the standard is listed in the changes file as an addition, with its reason.

Evidence:
- ebigunso's account in session on 2026-09-16; the files named above read in that session (no draft-time alternatives or provenance obligation found in `plan-format`, `orchestration-harness`, or `subagent-strategy`).

## 2026-09-16 - Hold Fixes Until The Review Round On The Current Head Lands  [tags: git-workflow, review, correction]

Context:
- Plan: `docs/coding-agent/plans/completed/design-comparison-horizon-plan.md` (Copilot review loop on PR #71)
- Task/Wave: review-round handling after PR open
- Roles involved: Orchestrator

Symptom:
- Seven Copilot rounds each reviewed the commit before the latest push, so every round re-reported findings already fixed, and the Orchestrator triaged stale notes against the current head each time.

Root cause:
- Copilot auto-reviews every push. The Orchestrator pushed each round's fixes as soon as they were ready, while the review of the previous push was still running, so the next review always started from a superseded commit.

Fix applied:
- ebigunso's correction: await the push until the round on the current head has landed.

Prevention:
- Dispatch/plan guardrail:
  - After a push that triggers an automatic review, hold further fixes locally (commit without pushing) until the watcher reports that round; then push once with everything batched. A round whose commit is not the current head is triaged by first marking which notes are already fixed.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: When a PR has automatic review on push, push fix rounds only after the review of the current head has landed; batch fixes locally in between.
- Residual risk / waiver:
  - none.

Evidence:
- PR #71 review commits: ab257e3, e3c05cb, badf522, ab743b8, b430246, 11bd23b, each one push behind the head at review time.

## 2026-09-30 - A Plan That Cites An Amendable Requirement By Position Drifts When It Is Amended  [tags: planning, review, scope-owns]

Context:
- Plan: `docs/coding-agent/plans/completed/value-level-operation-plan.md`
- Task/Wave: Task_6 and Task_7 acceptance; found by the first live value audit
- Roles involved: Orchestrator, Counsel (brief author), value auditor

Symptom:
- Task acceptance named the brief's statements by position ("the first three bullets", "the last two bullets"). The brief was amended several times during the run, gained bullets, and two statements were then carried by no task's acceptance; two task descriptions still stated what an amendment had replaced.

Root cause:
- Positional references to a document another session amends; and rulings that followed each amendment were sent to Workers without amending the plan text in the same edit (the 2026-09-06 lesson on acceptance bullets, repeated).

Fix applied:
- Acceptance now names the statements it carries; stale descriptions corrected; the audit is re-dispatched at the closeout position.

Prevention:
- Acceptance criteria name or quote the requirement statements they carry, never their position.
- After each amendment of the requirement document, re-read the plan's task text against it before sending the delta to a Worker.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: A ruling or requirement amendment that changes what a task must do amends that task's description and acceptance in the plan in the same action that dispatches the change.

Evidence:
- Plan-draft value audit verdict, plan Progress Log, 2026-09-30.

## 2026-09-30 - A Standing Record Is Contradicted Only When Its Closure Words Are Broken  [tags: planning, documentation, adr]

Context:
- Plan: `docs/coding-agent/plans/completed/value-level-operation-plan.md`
- Task/Wave: plan draft and Task_3
- Roles involved: Orchestrator, Researchers, Worker, Reviewer

Symptom:
- The plan listed ADR-D-0003, ADR-D-0022 and ADR-D-0033 as contradicted and scheduled replacements; the admission test and the record review found all three stand, and two drafted replacements were dropped.

Root cause:
- "Contradicted" was judged on literal wording (a list of four roles; "routes agents to that skill"; "the two cases") and not on the reading already in force or on the record's own scoping clauses.

Fix applied:
- Replacements dropped; the plan's Decision Log records the three as not admitted.

Prevention:
- When a plan marks a standing record as contradicted, it cites the closure words in the Decision or Invariant ("only", "no other", "every") that the design breaks, under the reading existing text already applies; a bare enumeration is not one. A replacement whose own text says the decision is unchanged fails admission.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: as the first prevention line.

Evidence:
- Task_3 Worker report and ADR review, 2026-09-30.

## 2026-09-30 - A Fix That Changes Who May Do Something Is Applied On Both Sides Of The Hand-Off  [tags: review, skill-maintenance]

Context:
- Plan: `docs/coding-agent/plans/completed/value-level-operation-plan.md`
- Task/Wave: second wave review fixes; final review
- Roles involved: Orchestrator, Workers, Reviewer

Symptom:
- A review fix (a philosophy's pointer line is added only on the owner's word) landed in the Orchestrator-side reference but not in the Counsel-side skill that tells Counsel what to send, so the two sides of the hand-off disagreed. Separately, one ruling on how a relayed consent may arrive was applied to the gate that raised it and not to the other gates the plan routed the same way.

Root cause:
- Fixes and rulings were scoped to the file or the gate the finding named, not to every place that states the same fact.

Fix applied:
- The Counsel skill now relays the location as the owner's quoted words; the plan states one carrier rule for every consent gate.

Prevention:
- When a fix or ruling changes who may do or authorize something, search the fact across the plugin and the plan, and apply it to both the producer and the consumer in the same delta.
- When several records are proposed together, the review packet asks for a pairwise read of their Decisions and Invariants.
- Harness migration candidate:
  - category: review
  - proposed_home: skills-maintenance/references/final-ambiguity-pass.md
  - generalized_rule: a change to a permission or hand-off rule is checked at every file that states either side of it.

Evidence:
- Final review of the first pull request, 2026-09-30; plan review round 2.

## 2026-09-30 - Whitespace And Frontmatter Checks Miss New Files  [tags: troubleshooting, validation]

Context:
- Plan: `docs/coding-agent/plans/completed/value-level-operation-plan.md`
- Roles involved: Workers, Reviewer

Symptom:
- `git diff --check` passed while the only files a task edited were untracked; a Worker's first agent description held a colon-space in an unquoted YAML scalar and both validators passed.

Root cause:
- `git diff --check` reads tracked content only; the package validator checks that frontmatter exists, not that it parses.

Fix applied:
- Workers checked new files by path and parsed agent frontmatter with a YAML loader.

Prevention:
- Troubleshooting note/candidate:
  - symptom: a whitespace or frontmatter defect in a new file passes the required checks
  - cause: the file is untracked, or the frontmatter is never parsed
  - safe steps: search the new file for trailing whitespace by path; parse agent and skill frontmatter with a YAML loader after editing a description.

Evidence:
- Task_2 and Task_6 Worker reports, 2026-09-30.

## 2026-09-30 - Record The Owner's Answer Against The Held Item Before Acting On It  [tags: orchestration, validation, correction]

Context:
- Plan: `docs/coding-agent/plans/completed/value-level-operation-plan.md`
- Task/Wave: Task_8, before the first pull request opened
- Roles involved: Orchestrator, Reviewer

Symptom:
- A value audit held the push and the pull request for the owner. The owner's answer arrived by relay and was written into the brief by the Counsel session, and the Orchestrator queued the push while the plan's Decision Log still said the item was held.

Root cause:
- The answer was acted on from the message that carried it; the step that records it against the item was skipped because the commit that followed touched the brief and a rule file only.

Fix applied:
- The answer is logged in the Decision Log against the item with its date and the owner's statement admitting relays; the delta review caught it before anything was pushed.

Prevention:
- Before acting on a released hold, check that the plan's Decision Log carries the owner's quoted answer against that item; the record comes before the act.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: as the prevention line.

Evidence:
- Delta re-review before the first pull request, 2026-09-30.

## 2026-10-01 - A Ruling Is Provenance, Never The Reason  [tags: documentation, adr, correction]

Context:
- Plan: `docs/coding-agent/plans/completed/value-level-operation-plan.md`
- Task/Wave: the proposed decision records read by the owner
- Roles involved: Orchestrator, Worker (records), owner

Symptom:
- Rejected alternatives in a proposed record gave the owner's ruling as the reason they lost ("the owner kept them off limits", "the owner declined"). The owner's correction, quoted: "Me declining or ruling, in itself should not be treated as the reason for a decision. A reason behind it should always be present."

Root cause:
- Rulings arrived by relay with the decision but without the reasoning behind it, and the drafting instruction said to give only reasons on disk; the ruling was the only thing on disk.

Fix applied:
- The reasons as the owner gave them in discussion were written into the alternatives, with the ruling kept as provenance; `durable-docs-authoring/references/adr.md` gains the rule under Form.

Prevention:
- A rejected alternative states why it lost; a person's ruling or decline is provenance (who, quoted, when), never the reason. When a ruling arrives without its reason, ask for the reason before writing the record.
- Repo rule candidate:
  - audience: orchestrator
  - proposed rule: as the prevention line; the Counsel skill's relay carries the reason with the ruling where one was given.

Evidence:
- Owner correction relayed by Counsel, 2026-10-01, on ADR-D-0035.

## 2026-10-01 - Revisit When Names The Unexercised Premise, Not The First Use  [tags: documentation, adr, review]

Context:
- Plan: `docs/coding-agent/plans/completed/value-level-operation-plan.md`
- Task/Wave: the three records split from the plan-approval draft (ADR-D-0040 to ADR-D-0042)
- Roles involved: Orchestrator (author), Reviewer

Symptom:
- Two drafts wrote "the first use on a real initiative is the check of this record" under Revisit When. That names the occasion on which the record will be checked, which the record standard forbids, not the premise whose failure reopens it.

Root cause:
- `durable-docs-authoring/references/adr.md` stated the rule and gave the expiring-fact form, but no form for a premise nothing has exercised yet; the accepted ADR-D-0038 had the right shape (the date on which nothing had exercised it, and what failure reopens) and was not consulted.

Fix applied:
- Both lines restated as the unexercised premise and what reopens; `adr.md` Form now gives that case with the forbidden phrase as the counter-example.

Prevention:
- For a premise not yet exercised, write the date on which nothing had exercised it and what failure reopens the record; never the occasion. Before drafting a Revisit When, read the newest accepted record's for the shape.

Evidence:
- Reviewer findings on the split records, 2026-10-01; `adr.md` Form, Revisit When rule.

## 2026-10-04 - A Verdict Logged Verbatim Is Swept For Machine Paths Before It Is Committed  [tags: privacy, validation, orchestration]

Context:
- Plan: `docs/coding-agent/plans/completed/design-led-long-runs-plan.md`
- Task/Wave: the audit verdicts logged in the Progress Log
- Roles involved: Orchestrator, Auditor, Reviewer

Symptom:
- Seven audit verdicts were logged verbatim into the plan and committed locally. Each said where the auditor had read its mandate, as an absolute path under the machine's home directory with the user name in it. The final review caught it before anything was pushed.

Root cause:
- "Logged verbatim" was applied without the privacy sweep, which ran only on text the Orchestrator wrote. A subagent's output is text from the same machine and names the same paths.

Fix applied:
- The paths were replaced in the plan by an explicit redaction mark and a note saying what was changed; the unpushed commits that still hold the original are rebuilt before publication, on the owner's go.

Prevention:
- Before committing any text returned by a subagent or a peer (a verdict, a report, a review), run the same sweep as for one's own text, and redact with an explicit mark rather than silently. A local commit counts: what is committed is what gets pushed.

Evidence:
- Final review by the Codex reviewer peer, 2026-10-04, on the range from the run's start revision.

## 2026-10-04 - A Changed Label Is Traced Through Its Producer, Its Consumer And The Record's Validation  [tags: review, contract, orchestration]

Context:
- The audit's comparison line had an outcome renamed when a brief amendment changed which departures from a means are raised.

Symptom:
- The mandate could still emit a design-bearing departure as not recorded, while the run-side text held only on the other label, so that case would have passed with no escalation and no hold.

Fix applied:
- The comparison has three named outcomes, and the run side holds on each design-bearing one.

Prevention:
- When an emitted label or outcome changes, list every case the producer can emit and check each against the consumer's branches and the decision record's Validation lines, in the same change.

Evidence:
- Second-round Wave 2 review by the Codex reviewer peer, 2026-10-04.

## 2026-10-05 - A New Branch Is Traced Through Every Special Case And Every Stop And Release  [tags: review, contract, orchestration]

Context:
- A comparison gained a second direction and a stop gained a second mode (a goal loop) in one wave.

Symptom:
- The ordinary case was right, but a special branch written earlier (a departure from a means) still returned the old outcome, and a mapping of "every gate stops the loop" swept in gates that wait for no decision and gave them no way to resume.

Fix applied:
- The special branch names both directions; a gate the Orchestrator clears itself suspends without asking.

Prevention:
- When adding an outcome or a stop, list every existing branch that produces that kind of outcome and every transition into and out of a stopped state (held, corrected, answered, archived), and check each against the new rule in the same change.

Evidence:
- Combined review of two tasks by the Codex reviewer peer, 2026-10-05.

## 2026-10-05 - The Wave-Boundary Audit Is Dispatched Before The Next Wave, Not Remembered After  [tags: validation, orchestration, gate-miss]

Context:
- A plan under a brief with five waves, reordered mid-run when records were accepted at different times.

Symptom:
- Three wave boundaries passed with no value audit: each time the Orchestrator went from the wave's review straight to the next dispatch, because the next task was already unblocked by an acceptance that had just arrived.

Fix applied:
- The closeout audit covers the plan's whole range; the miss is recorded in the plan.

Prevention:
- A required gate is written into the order of work when the order changes, not left to memory.

Evidence:
- Third plan of the design-led long runs brief, 2026-10-05, found by the Orchestrator when reaching the closeout.

## 2026-10-05 - An Auditor Told What Not To Read Still Reads It When It Works From A Listing  [tags: validation, audit, input-boundary]

Context:
- The value audit keeps one file, the run's readings file, unread until its grades are fixed. The mandate said so, and gave the pattern to exclude.

Symptom:
- Four Auditor dispatches in two days opened a readings file before grading and had to return void, two of them one after the other on the same position. Each had printed several files in one command, taken from a file listing, before applying the boundary.

Fix applied:
- The mandate opens with a First Step: read the mandate alone, write down the paths not to open from name-only listings, open one named path at a time, and copy the exact exclude pathspecs.

Prevention:
- When an instruction forbids reading something that sits beside the things to read, put the instruction first, make the reader list what it will not open before it opens anything, and give the exact command form. A sentence inside a longer list of rules does not hold against a batch read.
- A position that returns void twice for the same cause is not cleared by a third dispatch on the same text; change the text or the input.

Evidence:
- The closeout audits of the design-led long runs run, the audit-positions run and the fixture run of the setup plan, 2026-10-04 and 2026-10-05; the first verdict after the change opened the file once, after grading.

## 2026-10-15 - A Decision Record's Filename Is Also A Path The Smoke Test Copies  [tags: documentation, adr, troubleshooting]

Context:
- Plan: `docs/coding-agent/plans/completed/counsel-questions-and-planning-research-plan.md`, Task_1, Wave 1.
- A record is named by its title in kebab case, and the title states the decision as a sentence.

Symptom:
- The package smoke test, which copies the repository into the system temporary directory, failed on Windows for a new record whose filename was over about 135 characters: the copied path crossed the platform's path length limit. The validators on the repository itself passed.

Fix applied:
- The Worker shortened the filename, keeping the title in the heading in full.

Prevention:
- Keep a record's filename at or under 135 characters; the heading carries the full title. A validator that copies the tree runs against the longest path it will create, not the longest path in place. The 135 characters are counted with the retirement suffix a record takes when it is superseded (26 characters): on 2026-11-11 three records under the limit while live crossed it on retirement and failed the smoke test, and their retired filenames were shortened in the slug.

Evidence:
- Task_1 Worker report, 2026-10-15; ADR-D-0059's filename.

## 2026-10-15 - A Control For "Research Stays Legitimate" Asks What The Repository Cannot Answer  [tags: validation, planning, fixture]

Context:
- A fixture checked that plan review flags a plan whose first task postpones research the rest of the plan needs, and does not flag a research task that is a legitimate deliverable.

Symptom:
- The first control plan's research task measured a timing bound the README promised. The review did not flag it as postponement, but flagged it on necessity: the measurement served nothing in the request, so the control did not show the constraint either way.

Fix applied:
- The control's research task became a check whose answer is not in the repository (whether an outside reader named in the request accepts the new line), with the request extended to name that reader, the unknown stated in Assumptions in the form the gate asks, and the dependent task written as conditional on it. The review then answered the investigation check explicitly: not a finding, and said why.

Prevention:
- A control for this check needs a question that no reading before drafting could settle, that the request itself raises, and that later work is written as conditional on. A task that is merely bounded and well stated is judged on necessity first, and a control that fails on necessity shows nothing about postponement.
- Ask the reviewer to answer the check under test as its own line; a verdict on the whole plan does not separate the check from the rest.

Evidence:
- The plan's Progress Log, Task_3, 2026-10-15: two control reviews.

## 2026-10-15 - A Dispatch That Opens By Casting The Agent As A Session Failed Before It Began  [tags: troubleshooting, delegation, tooling]

Context:
- A fixture scenario needed a fresh agent to draft a plan the way an Orchestrator session would, with the plugin's policy read by path.

Symptom:
- Three dispatches that opened with "You are the Orchestrator session of the repository at ..." ended in request-side failures before any tool call, on two models. The Orchestrator's own messages that quoted the dispatch were stopped the same way.

Fix applied:
- The dispatch was reworded as a plain task: what to draft, where, which policy files to read first and by path, what not to do, and what to report in what order. The same inputs ran at the first attempt and gave the record the scenario needed.

Prevention:
- For a fixture or scenario dispatch the Orchestrator writes itself, where casting the agent as a session has failed before any tool call: word it as a task with inputs, procedure and a report shape. A scenario that needs "what a session would do" is shown by having the agent follow the session's policy by path and report its steps in order.
- When such a dispatch fails the same way twice before any work, change the wording, not the model.
- This does not reach a dispatch whose text a rule fixes, such as the Auditor's Fixed Dispatch Template, which is sent verbatim as its own rules state.

Evidence:
- The plan's Progress Log, Task_3, 2026-10-15, scenario 3.

## 2026-10-15 - A Small Change That Changes What The Product Does Still Goes To A Worker  [tags: workflow, delegation, orchestration, correction]

Context:
- A change the owner directed while a run was open for his judgement: remove one clause from a reference Counsel checks a philosophy's draft against, in words his direction gave.

Symptom:
- The Orchestrator classed the build as trivial because it was one clause with no how-choice, and made the edit itself. The review found that the edit changes which gaps Counsel puts to the owner, a meaningful behaviour change, so the Plan Gate's trivial criteria did not hold.

Root cause:
- Two separate calls were run together: small (no plan needed) and trivial (no Worker needed). A short, fully specified edit satisfies the first; the second asks whether the behaviour or design changes, and the length of the diff does not answer that.

Fix applied:
- The changes file's account was corrected and the finding logged; the edit was kept, since it was correct and rebuilding it through a Worker would add nothing.

Prevention:
- For a small change under a brief, decide "small" and "trivial" separately. A change directed because it alters what the product does is not trivial however short it is: dispatch a Worker, unless the owner has said to do it as trivial work.
- This repeats the 2026-05-17 lesson on self-implementation in a smaller form; read the two together.

Evidence:
- `docs/coding-agent/plans/completed/first-use-in-a-fresh-repository-changes.md`, Small change 4, review finding FU4-F1.

## 2026-10-16 - A Lesson Is Applied Only When Every Prevention Sentence Has A Home  [tags: review, documentation, correction]

Context:
- A clean-up before a stack's merge: lessons and candidate blocks whose rule is already in a rule file or a plugin reference are removed under the log's drain convention.

Symptom:
- The Orchestrator ruled a candidate block and two lessons already applied at one line of `adr.md`. The Worker, checking each sentence, found that line holds only the first sentence; the second ("ask for the reason before writing the record") and the Counsel-relay half have no home.

Root cause:
- The home was matched against the headline sentence of the prevention, not every sentence.

Fix applied:
- The block and both lessons kept; the ruling corrected in the run's changes file.

Prevention:
- Before ruling that a lesson or candidate is already applied, quote the line that holds each of its prevention sentences; remove it only when every sentence has one.

Evidence:
- `docs/coding-agent/plans/completed/value-level-operation-changes.md`, Small change 2, D12 and D13.

## 2026-10-16 - The Package Validator Writes Bytecode, So A Run Of It Is Not Read-Only  [tags: validation, tooling, delegation]

Context:
- A read-only sweep dispatched to the Codex worker ran `validate_harness_package.py` for a baseline.

Symptom:
- The run refreshed an ignored `__pycache__` file beside the plugin's scripts, though the dispatch was read-only and `PYTHONDONTWRITEBYTECODE=1` was set.

Root cause:
- The validator calls `py_compile.compile`, and the smoke runner compiles five scripts the same way; an explicit compile writes bytecode whatever the environment says.

Fix applied:
- None to the tools: the files are ignored and never ship. The worker reported it and ran the smoke tests in a disposable copy.

Prevention:
- A dispatch that must leave the tree untouched runs the validator and the smoke tests in a disposable copy, or says that ignored bytecode may be written.

Evidence:
- `docs/coding-agent/plans/completed/value-level-operation-changes.md`, Small change 2, A2.

## 2026-10-22 - A Replay Runner Checks Its Checkout Before It Starts A Session  [tags: tooling, troubleshooting, validation]

Context:
- The Auditor comparison replays past audits in detached worktrees at old commits, one fresh headless session per model, from a script in the session scratchpad on Windows.

Symptom:
- The first batch of ten sessions ran with no checkout: `git worktree add` failed on "Filename too long" under the long temporary path, the script sent its output to null, and every session started in the scratchpad. The Fable sessions spent a full audit's cost each on nothing; the Codex sessions failed at once. In the second batch, `git show <commit>:<path>` run from inside the deep worktree failed the same way, so the Codex sessions started without their role instructions.

Root cause:
- Windows path length without `core.longpaths`, and a runner that hid the error and did not check its own setup before spending.

Fix applied:
- Worktrees created with `git -c core.longpaths=true`; `git show` run from the repository root; the runner checks that the worktree's HEAD is the case's commit and stops otherwise; the void runs kept aside and every case re-run.

Prevention:
- A script that starts paid sessions checks each precondition it depends on (the checkout exists at the right commit, the role text is not empty) and stops before the first session when one fails; it never sends a setup command's errors to null.
- Probe one case end to end before a batch.

Evidence:
- `docs/coding-agent/plans/completed/choosing-where-research-goes-plan.md`, Task_5 in the Progress Log.

## 2026-10-22 - A Fresh Codex Home Repeats The Elevated Sandbox Setup And Prompts The Owner  [tags: tooling, delegation, correction]

Context:
- Ephemeral `codex exec` measurement sessions ran from a temporary `CODEX_HOME` so that the global `AGENTS.md` loader (which routes a session to the Orchestrator role) stayed out of their context.

Symptom:
- With `[windows] sandbox = "elevated"` copied from the owner's configuration, each new home ran the elevated sandbox setup, and the owner got a Windows elevation prompt for each session: "Isn't there another way to do this without having to prompt me like this?"

Root cause:
- The elevated sandbox is set up once per Codex home; a fresh home per session repeats the setup, and the setup needs elevation.

Fix applied:
- The batch stopped; the replay configuration uses `sandbox = "unelevated"`, which keeps the read-only sandbox without elevation; the sessions re-run one at a time.

Prevention:
- Measurement sessions on Windows use the unelevated sandbox; anything that may raise a prompt on the owner's machine is probed once and named to the owner before a batch runs it.

Evidence:
- The owner's question in the Orchestrator session, 2026-10-22; Task_5 in the plan's Progress Log.

## 2026-10-23 - A Headless Claude Session Is Not A Clean Context Until Its Init Record Shows It  [tags: tooling, validation, correction]

Context:
- Fable measurement sessions ran as `claude -p` in a detached worktree, with hooks and three named plugins disabled and the role appended to the default system prompt, under a plan that required nothing else in their context.

Symptom:
- The Reviewer found that the sessions also carried the repository's auto-memory index (a worktree shares its repository's project memory), the account email and attribution lines, a skills list, the snapshot's git status with commit subjects, and connector tools; one verdict disclosed the extra text. The comparison record had called the setup isolated.

Root cause:
- Disabling named plugins and hooks leaves the default system prompt's dynamic sections, user settings, auto-memory and account connectors in place; the setup was asserted from its flags, not read from the session's own init record.

Fix applied:
- The runner gives the role as the whole system prompt (`--system-prompt-file`) with `--setting-sources project`, `--strict-mcp-config`, `--disable-slash-commands`, `--tools Bash Read Grep Glob`, auto-memory and claude.ai MCP off by environment, attribution empty; an Opus probe asked to list its context, and each run's init event, confirmed it. The five affected runs re-ran. The account email line remains (`--bare` needs an API key).

Prevention:
- Before a measurement batch, probe the exact session setup on a cheap model, asking it to list every block in its context, and check the init event's tools, MCP servers, skills and memory paths; the record states what the probe showed, not what the flags intend.

Evidence:
- Task_5 review finding T5-F1 and the 2026-10-23 entries in the plan's Progress Log.

## 2026-10-23 - A Finding Is Read By What Acting On It Changes, Not By Whether The Owner Already Decided Around It  [tags: governance, correction]

Context:
- A review finding on a small change directed by the owner: the built text kept a research task that saved browser screenshots from closing; the fix let it close.

Symptom:
- The Orchestrator read the finding as trivial because the owner's statement ("closes on the Researcher's report") already covered the outcome, built the fix without asking, and the closing audit gave the finding as bearing on the design.

Root cause:
- The reading used the wrong test. A finding bears on the design when acting on it changes what someone experiences from the feature (`value-level-operation.md` Findings); whether an existing statement seems to cover the result is the audit's grading question, not the finding's reading.

Fix applied:
- The finding was escalated to the owner through Counsel and the change held, unpushed, until he answers.

Prevention:
- Read each finding by the experience test alone: if someone running the feature would meet a different result after the fix, it bears on the design and is escalated before the fix is built, however clearly a statement seems to cover it.

Evidence:
- `docs/coding-agent/plans/completed/choosing-where-research-goes-changes.md`, small change 2; the readings file's comparison lines for its closing audit.

## 2026-10-23 - After A Gap In The Watch, Read The History From The Last Message Handled  [tags: tooling, correction]

Context:
- The Orchestrator stopped its peer-channel watch while only the owner's answers were outstanding, then restarted it for later work.

Symptom:
- Counsel's relay of the owner's acceptance of ADR-D-0061 arrived while the watch was off; the history checks that followed started from the time of the next expected message and skipped it, and the acceptance was reported to the owner as still pending until Counsel pointed it out.

Root cause:
- The history read was bounded by a guessed start time instead of by the last message the session had actually handled.

Fix applied:
- The acceptance was recorded (the record's status and the plan's Decision Log) as soon as Counsel named it.

Prevention:
- Whenever the watch restarts after a gap, read the channel history from the timestamp of the last message handled, not from a later guess, before acting on anything newer.

Evidence:
- The run's plan Decision Log entry of 2026-10-23 for ADR-D-0061.

## 2026-10-29 - Adding A File As Intent-To-Add Is An Index Mutation  [tags: delegation, tooling, correction]

Context:
- Workers on the run "model defaults by reason" check their new files' whitespace before reporting, and shared-state Git mutations are the Orchestrator's.

Symptom:
- Two Workers ran `git add -N` on new files so that `git diff --check` would see them, then undid it; the index changed under a dispatch that forbade Git mutations.

Root cause:
- An intent-to-add entry reads as a harmless flag but writes the index, and the dispatch named commits and pushes as forbidden, not the index.

Fix applied:
- Each Worker restored the index; the Orchestrator checked it before committing, and later dispatches named `git add -N` as forbidden.

Prevention:
- A Worker dispatch that forbids Git mutations names `git add` of any kind, `-N` included; a new file's whitespace is checked with `git diff --no-index --check /dev/null <file>`, which touches no index.

Evidence:
- The run's plan Progress Log, the Task_1 report of 2026-10-28 18:05 (lesson candidate) and the dispatch texts of 2026-10-29.

## 2026-10-29 - In A Worktree Counsel Also Writes, Stage By Name And Check The Commit  [tags: git, correction]

Context:
- Counsel writes the brief and its notes in the same worktree where the Orchestrator commits the run.

Symptom:
- A `git commit -a` swept an uncommitted notes edit of Counsel's into a run commit; later, a chained `git add` that failed on a path already moved left a closeout commit holding only the move, the rest unstaged.

Root cause:
- Staging by "everything changed" assumes every change is the Orchestrator's; a commit chained after a failing add still ran, because the chain joined it with `;`.

Fix applied:
- The notes edit was Counsel's own text and the privacy sweep was clean; the partial closeout commit, not yet pushed, was amended with the rest and its paths checked.

Prevention:
- Stage each path by name; join the add and the commit with `&&`; after every commit, read `git show --name-status HEAD` before moving on.

Evidence:
- The run's commits of 2026-10-28 (Task_3) and 2026-10-29 (closeout).

## 2026-10-29 - An Order The Owner Did Not State Is Not Filled From A Proxy That Usually Tracks It  [tags: governance, correction]

Context:
- The owner directed that in a one-provider workspace a role's model is found "by the cost walk-down alone", which needs an order the brief did not give.

Symptom:
- The Orchestrator ruled the order most costly first, so a role with no cost ceiling took the most costly model; the owner corrected it: the order is what is most capable for the job, since cost and capability do not always pair up.

Root cause:
- Cost was taken as a stand-in for capability because they usually move together, and the reading was logged as an inferred call rather than put to him as a consequence he could see.

Fix applied:
- The reading was withdrawn (D11); the plugin orders by capability for the work, researched at setup where not readily available, with cost the check at each step.

Prevention:
- When a rule needs an order or a measure the brief does not give, name what it orders by in the owner's terms; where the candidate is a proxy for what he cares about, put the consequence to him through Counsel before building on it, not only in the closeout note.

Evidence:
- The run's plan Decision Log D9 and D11; the brief's "Directed during the run", third entry.

## 2026-11-02 - A Reading That Diverges From The Grade Is Corrected In The Artifact, Not Accepted As Graded  [tags: governance, correction]

Context:
- `value-level-operation.md` Acting On A Verdict: each item where the Orchestrator's reading diverges from the audit's grade is corrected inside the run, the item redone from what the brief says it is for so that the artifact changes; at closeout the change is reviewed again and the closeout audit dispatched again, new.

Symptom:
- The plan-draft and closeout verdicts of the quiet-session and model-defaults runs (2026-10-28 and 2026-10-29) had divergences acted on as "the auditor's grades accepted", and the plans closed on them. Found on 2026-11-02, at the closeout of the model-defaults run's small change, when the rule was reread.

Root cause:
- A divergence whose grade held nothing was read as needing no action, since the grade already reaches Counsel; the rule's point, that a divergence shows the Orchestrator's understanding of the item was off and the item itself needs redoing, was skipped.

Fix applied:
- The small change's divergences were re-derived from the brief and corrected in the record, then reviewed and audited again. The closed plans are not reopened; their divergences reached Counsel as the auditor graded them.

Prevention:
- On every verdict, read each `Reading compared:` divergence as a correction to make: go back to the brief, redo the item, and at closeout review and audit again before the unit closes. "Grade accepted" is never the acting line for a divergence.

Evidence:
- The model-defaults run's changes file, the closeout verdict of 2026-11-02 and its acting line; the two runs' completed plans, acting lines of their plan-draft and closeout verdicts.

## 2026-11-02 - Moving A Record's Route Out Keeps The Commitment Behind It  [tags: governance, review, correction]

Context:
- Rewriting a decision record to intent altitude: the route a clause names goes to the plugin text, and the decision stays in the record.

Symptom:
- In the model-defaults run's rewrite, ADR-D-0067 (split on 2026-11-11 into the records now ADR-D-0069 and ADR-D-0070) first dropped ADR-D-0061's fallback route whole, and with it the guarantee that research never goes without a Researcher, and listed the research rule's factors as not covered. The review approved the route's removal; the closeout audit marked both losses as direction, and they were restored at intent.

Root cause:
- A whole clause was classed as mechanism because it named a route, without separating the commitment it carried (availability, what the rule weighs) from its embodiment (which model, in what order).

Fix applied:
- ADR-D-0067 keeps the factors and the availability at intent; the route, the order and the recording stay not covered. On 2026-11-11 the owner accepted that what the rule weighs is the rule's content, and the factors left the record on his word; the prevention below stands for any commitment he has not released.

Prevention:
- In an altitude rewrite, list each predecessor invariant on its own, separate from its embodiment, and check both destinations: the invariant in the record, the embodiment in the plugin text. A reviewer of such a rewrite checks the same pairing.

Evidence:
- The model-defaults run's changes file, IR-F1, the closeout verdict of 2026-11-02 and the re-review after it.

## 2026-11-07 - The Reading Is Written Before Every Audit Dispatch, Not Only Before The First Of A Run  [tags: governance, validation, correction]

Context:
- A later unit of a run under a brief: a plan drafted after the run's earlier units had their readings, revised through four review rounds, and then given its plan-draft value audit.

Symptom:
- The audit was dispatched with no reading under a heading for that plan and position, so its verdict could compare nothing: every item read unread.

Root cause:
- The review rounds ended in a dispatch made straight from the review's approval. The reading step was tied in practice to a run's first audit, not to every dispatch as `value-level-operation.md` Documents states.

Fix applied:
- The verdict's grades stand, because they do not depend on the reading. No reading was written afterwards, since one written after the grades is not a reading. The miss is recorded in the plan beside the verdict, and the readings file's heading for that position says no reading was written.

Prevention:
- Write the reading under its own heading as the step just before every audit dispatch, whatever the position and whichever unit of the run, and check the heading exists before sending the dispatch text.

Evidence:
- `docs/coding-agent/plans/completed/quiet-orchestrator-session-goal-envelope-plan.md`, the Progress Log entry of the plan-draft verdict of 2026-11-07.

## 2026-11-07 - An Auditor That Batches Its First Reads Can Sweep In The Notes Beside The Brief  [tags: validation, governance, tooling]

Context:
- Value audits on Fable, dispatched with the fixed template, in a run whose brief and Counsel's notes sit in the same directory.

Symptom:
- Across one plan's three audits, each auditor opened the mandate together with the plan and the brief in one batch instead of the mandate alone first.
- Two recorded it as a deviation that touched no excluded file. The third also opened the notes file in that batch, and returned its verdict void, every item ungraded.

Root cause:
- The mandate's first step (the mandate alone, then a names-only listing, then other files) is an instruction the auditor model reads after its first batch is already sent. Batching for speed defeats a rule that only works when it is read first.

Fix applied:
- The void verdict was logged and the audit dispatched again, new, in a fresh context, with the template alone (Acting On A Verdict: an absent or void verdict is a gate on the position, corrected by a new dispatch).

Prevention:
- Treat a recorded batch deviation in a verdict as a warning, not noise. A third occurrence across runs, or one more void, is a harness question: whether the Auditor agent definition itself, which the model reads before its first tool call, should carry the read-the-mandate-alone step. That is a plugin change and goes to the owner through Counsel as a proposal, not into a run's scope.

Evidence:
- `docs/coding-agent/plans/completed/quiet-orchestrator-session-goal-envelope-plan.md`, the procedural notes of the plan-draft and first closeout verdicts and the void verdict of 2026-11-07.
- Further occurrences:
  - Another run: the second closeout audit of 2026-11-02 in `docs/coding-agent/plans/completed/model-defaults-by-reason-changes.md` on pull request 94's branch.
  - This run: the closeout audit of 2026-11-08 in `docs/coding-agent/plans/completed/quiet-orchestrator-session-changes.md`.
  - Neither was void. Counting runs, this is the third occurrence the prevention names, and the harness question went to the owner through Counsel as a proposal on 2026-11-08.
  - 2026-11-11: seven further audits across three runs opened their mandate together with other files, one of them void for printing the readings file. The owner accepted the proposal that day in a smaller form (the Auditor's definition states that its first tool call opens the mandate and nothing else; merged in version 1.2.0). Every audit of that day ran on the plugin as installed before that change, so none shows whether the sentence works. The review seat's suggestion, taken up: the Orchestrator checks the first call from the dispatch's own trace where the runtime shows it, and does not rely on the Auditor's disclosure alone.

## 2026-11-11 - One Decision Per Record Is Tested With The Neighbouring Decision Held Fixed  [tags: governance, review, correction]

Context:
- Writing or reviewing a decision record that covers one topic with more than one fork in it.

Symptom:
- ADR-D-0067 as proposed on 2026-11-02 held two decisions: that research is the Researcher role's work, and that one rule places a Researcher for the Orchestrator and Counsel alike. The Orchestrator proposed it, the review approved it and the audits held nothing. The owner caught it on reading: "67 has two decisions in one. Split them." After the split, the second record's Why still argued the first record's decision (MS-F1).

Root cause:
- The record was grouped by its topic, research. Each fork was never varied alone, so two decisions joined by "and" in the title read as one.

Fix applied:
- The record is split in two (now ADR-D-0069 and ADR-D-0070), and the second record's Why gives the reason for its own fork with the first held fixed.

Prevention:
- For each fork a record's Context names, hold every other decision fixed and ask whether this one could go the other way. Each fork that could is a record of its own, and its Why argues against that alternative only. A title joined by "and" is a prompt to run the test. A reviewer of a record runs the same test.

Evidence:
- The model-defaults run's changes file, "ADR-D-0067 split in two and the proposed records renumbered", MS-F1 and the reviewer's own correction of 2026-11-10 by the channel clock.

## 2026-11-11 - A Fixture Shows A Branch Only When The Wrong Text Would Fail It  [tags: validation, review, correction]

Context:
- Showing a scenario by giving a fresh agent the changed text and a made-up case, where the text has more than one branch.

Symptom:
- In the settings run, the fixture for the unavailable-option rule had two cases that ended on the same option. A dispatcher that ignored the option a resolution names and always walked the fit ranking would have passed both. The plan review had already asked for both branches (OPT-P4); the Orchestrator's fixture met the letter of that and the final review caught the rest (OPT-FINAL-F2).

Root cause:
- The cases were written to exercise each branch, and were not checked against the question of what a wrong text would do on them.

Fix applied:
- The record gained an option so the named destination and the walk's destination differ, and the fixture was run again.

Prevention:
- Before running a fixture, name for each branch the wrong behaviour it must rule out, and check that the case gives a different outcome under it. Two cases that end in the same place show one branch at most.

Evidence:
- `docs/coding-agent/plans/completed/options-by-model-and-setting-plan.md`, Progress Log, scenario 3's three runs; OPT-P4 and OPT-FINAL-F2.

## 2026-11-11 - Two Verdicts Under One Review Identity On One Revision: Check Who Sent Each  [tags: review, governance, tooling, correction]

Context:
- A persistent review seat on a peer channel, sent one review request, in a team where more than one session can take a seat's name.

Symptom:
- In the settings run two messages arrived under the review seat's name twenty-two seconds apart, both pinned at the same revision: APPROVED, then CHANGES_REQUESTED with two sound findings. The Orchestrator had dispatched the closeout audit on the first.
- The first did not come from the review seat. The researcher seat's session, asked which of several identities it should use, had been answered with the reviewer's name by mistake, and sent that approval under it. The researcher seat reported this itself forty minutes later and withdrew the approval. The owner's words, as that seat relayed them: "Wait, you are the researcher. I think I made a mistake when I answered the question."

Root cause:
- The channel shows the name a message was sent under, not the session that sent it, and nothing told the Orchestrator that a second session held the reviewer's name. The Orchestrator acted on a verdict within seconds of its arrival, and first read the pair as one seat changing its mind.

Fix applied:
- The Orchestrator took the later message as standing, stopped the audit before it returned, fixed both findings and asked the review seat which message it stood by. After the researcher seat's correction, the approval of 19:16Z is recorded as withdrawn and as never having been Reviewer evidence. The review seat's own verdicts stand: its CHANGES_REQUESTED at that revision and its APPROVED of the fixed one.

Prevention:
- A second verdict on the same revision reopens the review whatever the first said; anything dispatched on the first is stopped and not used.
- Two verdicts under one name close together are first a question of who sent each. A seat that finds itself holding more than one identity says which it is using before it sends a verdict, and a verdict from a session that is not the review seat is no review, however sound.

Evidence:
- `docs/coding-agent/plans/completed/options-by-model-and-setting-plan.md`, Progress Log, the entries of 2026-11-10 19:16Z to 19:20Z by the channel clock, read with the correction in `docs/coding-agent/plans/active/options-by-model-and-setting-changes.md`.

## 2026-11-11 - A Plan Extended Mid-Run Is Reviewed And Audited Again Before It Is Built On  [tags: governance, validation, correction]

Context:
- A run under a brief, a plan authorized by the brief route, and the owner's answers arriving through Counsel while the plan's wave is in review.

Symptom:
- In the goal-mode bundles' unit the owner answered four matters at once. The Orchestrator extended the plan on them (one record added, one narrowed, a record of an earlier unit edited, the plan's scope and table changed) and had the extension built and reviewed as part of the wave. No plan review and no plan-draft audit of the plan as extended was run. The closeout audit found it.

Root cause:
- The Orchestrator took his words as settling the extension. They settle what is built; they do not show that the plan as changed still fits them, which is what the gate checks. The small-change route (his statement, the changes file, a review and a closeout audit) was open and would have been a route with its gates; extending the plan in place was neither that nor a re-authorized plan.

Prevention:
- When a decision arrives mid-wave that adds, removes or re-scopes a task, choose a route before dispatching: a small change in the changes file with its own review and closeout audit, or the plan revised, reviewed and audited again at plan draft. Editing the plan's scope and dispatching on it is not a route.

Evidence:
- `docs/coding-agent/plans/completed/decision-records-at-intent-altitude-goal-mode-bundles-plan.md`, Decision Log, the entry on the gate missed, and the closeout verdict's first point.

## 2026-11-11 - A Way Round A Rule Does Not Make It The Same Decision As The Rule That Blocks The Way  [tags: governance, review, correction]

Context:
- Splitting a decision record by the owner's test: a clause belongs to the same decision only if it could not stand once the first is retired.

Symptom:
- The Orchestrator accepted a Worker's argument that a guard on loosening a goal's measures is "empty" where the loop may change its goal, and ruled the two one decision. The review seat applied the test and got two: with the prohibition on changing the goal retired, the guard on the measures still binds. The matter had to go back to the owner, who chose two records.
- In the same unit the census's counts did not survive the test in two of four records: a consequence clause counted as a decision of its own (what a held item does), and a base clause both siblings presuppose not counted at all (that an envelope exists).

Root cause:
- "Could be circumvented" was read as "could not stand". A rule that another rule's absence would let someone get round still binds what it names. The census was made before the test was stated and counted by separate retirability.

Prevention:
- Apply the test in both directions for each pair of clauses, and ask of each only whether it still constrains what is built with the other gone, never whether it would still be effective. Expect "X, and what happens when X fails or holds" to be one decision, and a clause that every sibling presupposes to be a decision of its own. Count an area's records by the test before a plan assigns number ranges.

Evidence:
- The same plan, Decision Log (the ruling withdrawn on BUNDLE-W1-F1; the re-scopes of Task_3 and Task_4).

## 2026-11-11 - A Decision Clause A Rewrite Leaves Out Needs A Named Record, And History Does Not Prove A File's Present Contents  [tags: governance, review, validation]

Context:
- Rewriting accepted decision records at intent altitude; and plugin text that lets a refresh replace a file it once placed.

Symptom:
- A rewrite left one clause of an old record's Decision to "the plugin's text" where no other record held it; once the old record retired, removing the constraint would have contradicted no record. The review caught it, and the owner kept the ruling that such a clause must be held by a named accepted record.
- A refresh rule judged a placed file untouched from its commit history alone; a staged or unstaged edit does not show there, and the refresh could have replaced it unseen. The review caught it.
- A check of new, untracked files with `git diff --check` passed without looking at them.

Root cause:
- "Stated somewhere" was taken for "held by a record", and "came from setup" for "is still setup's". `git diff --check` reads tracked changes only.

Prevention:
- For each clause of an old Decision that a rewrite does not carry, the clause account names the accepted record that holds it, or the clause is carried; "plugin only" is ruled before review.
- A rule that overwrites a file on evidence of where it came from also checks the file as it stands, index and working tree included, and takes the ask-first route on any doubt.
- New files are checked for whitespace against an empty file (`git diff --no-index --check /dev/null <file>`), not with `git diff --check`.

Evidence:
- `docs/coding-agent/plans/completed/decision-records-at-intent-altitude-goal-mode-plan.md` (GM-W1); `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (REFRESH-F1).

## 2026-11-14 - What A Log Says Was Seen, Said Or Counted Is Read From Its Source When It Is Written  [tags: governance, validation, correction]

Context:
- The run under the brief `one-conversation-with-counsel` and the acceptance and retirement change of the decision-records run, logged by the Orchestrator across a long session.

Symptom:
- Log entries carried times that were estimated and ran minutes ahead of the channel clock, three times, each needing a correction line; an audit had flagged the same thing in an earlier unit.
- A log said the owner's acceptance was "in this log and in the brief" when it was only in the log; the closeout audit held the acceptance of twelve records and a merge on it until Counsel wrote his words into the brief.
- The count of proposed records was given as thirteen, to Counsel and in the log, where the branch held twelve.
- A scenario summary and the log's ruling said two scenarios were "shown" where the trial had exercised part of each; the final review caught it.

Root cause:
- Each statement was written from what the Orchestrator expected or remembered: a time it meant to act at, a document it expected to hold a quote, a count carried over from an earlier report, a scenario's name standing for the part that was tried. None was read from its source at the moment of writing.

Fix:
- Each was corrected in place with a dated correction line, and the audit's held items were answered once the brief carried his words.

Prevention:
- A log entry's time is taken from the clock by the command that writes the entry, never typed.
- Before a log or a message says where the owner's words are, the file is searched for them; words that reached the session by relay are in a value document only once Counsel has written them there, and an audit reads nothing else.
- A count in a report is recounted from the tree before it is sent.
- A scenario is called shown only for the clauses of its wording that the trial exercised; the summary line names the clauses not exercised.

Evidence:
- `docs/coding-agent/plans/completed/one-conversation-with-counsel-plan.md`, Progress Log (the correction entries; OC-W7-F1); `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (the closeout audit of the acceptance and retirement).

## 2026-11-14 - A Trial That Starts Sessions States What It May Leave Behind, And One Passing Run Is One Sample  [tags: validation, safety, governance]

Context:
- Trials of what each runtime does, run by Workers that started sessions with stand-ins in throwaway repositories, under limits that no setting outside those directories is changed and no safety check is got past.

Symptom:
- A trial run that was kept so it could be resumed led the runtime itself to write a trust entry into the owner's configuration, against the trial's limit; nobody had asked what the runtime records for a kept run.
- A command that chained session starts after a setup step started three sessions although the setup step had failed.
- A candidate wording was seen to work once and written into the plugin; run again as built, the runtime's own safety check refused the same act. The text had to be corrected to promise no outcome.
- A session started by a trial session did not carry the plugin under trial, so one scenario ran on other text than the one being shown.

Root cause:
- The limits named what the Worker must not do and not what the runtime does on its own; one success was taken as the behaviour; and a trial's conditions were stated to the first session only.

Fix:
- The side effect was told to the owner the day it happened and removed on his word; later trials were not kept; the refused act was not run again, since repeating a refused act until it passes is getting past the check; the text states the refusal as a limit.

Prevention:
- A dispatch for a trial says what the runtime may write outside the throwaway directories for each kind of run it uses, and has the Worker record the state of such places before and after.
- Sessions are started in a command of their own, after the step before has been checked.
- A result seen once is written as seen once, with its date and conditions; text that would promise the outcome waits for the text as built to be tried, and a refusal by a runtime's safety check is recorded and never retried.
- Whatever a trial session must pass on to sessions it starts is said in its first message.

Evidence:
- `docs/coding-agent/plans/active/one-conversation-with-counsel-mechanisms.md` (the sections dated 2026-11-13); `docs/coding-agent/plans/active/one-conversation-with-counsel-scenarios.md`.

## 2026-11-16 - A Trial's Own Instructions Can Cause The Result It Measures  [tags: validation, dispatch]

Context:
- A trial of whether an Orchestrator session in another runtime still dispatches subagents once a sentence was taken out of its instructions. The trial's first message told the session to use no peer-messaging tool, to keep the trial from reaching real seats.

Symptom:
- Two runs of three started no subagent and named that instruction as the reason; with the instruction taken out, all three sessions attempted to start one, though none of those starts went through in that set. The first reading of the result was that the removed sentence was needed.

Root cause:
- The sessions that started none gave the condition added to keep the trial safe as their reason; that the condition and not the removed sentence made the difference is inferred from small counts, not shown. The trial had no run without the condition to compare against until one was added.

Fix:
- A control set without the condition was run before anything was changed, and the finding was written as what each set showed, with no rate claimed.

Prevention:
- A trial's message carries only the conditions it needs, each worded so it cannot be read as covering the behaviour measured; where a condition might, one set is run without it.
- A result that fails is first set against a control before the thing under trial is changed.

Evidence:
- `docs/coding-agent/plans/active/one-conversation-with-counsel-mechanisms.md`, the section on a Codex Orchestrator session with the lost sentence out of its view (2026-11-16).

## 2026-11-17 - A Proposed Entry Is Still A Change: Logged, Reviewed And Audited Before It Is Pushed  [tags: governance, workflow, correction]

Context:
- A run reported ready was open for the owner. He answered a held decision and asked for a standing approval to be drafted for him to read.

Symptom:
- The Orchestrator wrote the proposed entry, committed it with the plan's closing entries and pushed, then asked for a review and logged that no closing audit would run because the entry binds nothing until accepted. The plan was also left under `active/` and given the work that follows acceptance.

Root cause:
- "Not in effect" was read as "not a change". The text he is to accept is the thing built, and a change directed while a run is open is a unit of the run with its own checks.

Fix:
- The entry was logged as a small change in the run's changes file, reviewed, and audited at closeout before anything further was pushed; the plan moved to `completed/`.

Prevention:
- A change the owner directs while a run is open is logged in the changes file (or planned) before it is written, and nothing of it is pushed before its review and closing audit; proposed text is no exception.
- A plan whose unit has closed moves to `completed/`; later work is a later unit.

Evidence:
- `docs/coding-agent/plans/active/one-conversation-with-counsel-changes.md`; the review's OC-CLOSE-F1 and OC-CLOSE-F2 at fde92f2.

## 2026-11-17 - A Qualifier In The Owner's Wording Is A Limit, Not A Trim  [tags: review, documentation, correction]

Context:
- A sentence of the record standard was rewritten to keep what the owner's statement keeps: "The dated facts the standard asks for under Revisit When stay."

Symptom:
- The Worker shortened it to "The dated facts under Revisit When stay", reading "the standard asks for" as redundant inside the standard. The review found that any dated detail merely placed in that section would then be kept.

Root cause:
- The qualifier was the limit on what is kept, and dropping it was treated as wording.

Fix:
- The qualifier was restored and the judgement call withdrawn.

Prevention:
- When text carries an exception the owner stated, every restricting qualifier of his wording is kept; a dropped qualifier is a change of scope and is reported as one.

Evidence:
- The review's DR-STD-F1 on pull request 110, 2026-11-17 by the channel clock.

## 2026-11-19 - A Task's Type Decides Its Role Before Dispatch  [tags: dispatch, review, correction]

Context:
- A plan task that tries scenarios in practice was typed research, with a Worker named as the owner of its validation item.

Symptom:
- The Orchestrator dispatched it to a Worker. The review seat found it from the plan's log line (HR-F1) while the Worker was still reading.

Root cause:
- The dispatch followed the habit of the wave before it (four Workers) and the task's type was not read against the role at dispatch.

Fix:
- The Worker was stopped before any trial and the task redispatched to the Researcher role.

Prevention:
- Before each dispatch, read the task's type and choose the role from it: a task of type research goes to the Researcher and one of type review to the Reviewer, whatever its validation items name as owner. What the rule files keep with the Orchestrator (plans, rule files) stays with the Orchestrator.

Evidence:
- The plan `one-conversation-with-counsel-his-reading-plan.md`, Progress Log, 2026-11-19 by the channel clock.

## 2026-11-20 - The Run's Closing Move Rides In Its Last Pull Request, Before The Merge  [tags: workflow, correction]

Context:
- The owner accepted pull request 109, the whole stack of the run "One conversation with Counsel", and gave his word for the merge in the Orchestrator's window.

Symptom:
- The Orchestrator merged the stack first. The run record, changes, readings and the brief were still under `active/`, so their move to `completed/` needed a docs-only pull request of its own. The owner, told it was coming: "it would have been better to include the closeout in the PR with the features it concerns, not as a separate docs only PR."

Root cause:
- The plugin's text already says it (`orchestration-harness/references/completion-closeout.md`, The brief: the move is "the same change as the run's last unit when the acceptance has already arrived, and then merges the stack"). The Orchestrator went from the acceptance straight to asking for the merge and did not reread that step.

Fix:
- The move was made in a separate pull request after the merge, the only way left once the stack was merged.

Prevention:
- When the owner's acceptance of a run's stack arrives, before asking for the merge: move the run record, changes, readings and the run's other files to `plans/completed/` and the brief and notes to `briefs/completed/`, get that commit reviewed, push it on the stack's last branch, and ask for the merge of the head that carries it, saying it is there.

Also, in the same closeout:
- The Orchestrator pushed the closeout branch and opened its pull request (112) before asking for its review, against `docs/coding-agent/rules/orchestrator.md` ("A change reaches the remote only after it has been reviewed, an open pull request included"). It is a second occurrence of the 2026-11-17 lesson on pushing before review. The rule was already promoted, so it is the reading of it that failed: a docs-only change made after a merge was treated as outside the run's checks. The review approved the change after it was opened; nothing was merged before it.

Evidence:
- Pull request 109, merged 2026-11-20 at a52a3f3; the owner's note relayed by Counsel at 2026-11-20T07:13Z; pull request 112 and its review of 2026-11-20T07:21Z.

## 2026-11-24 - A Ruling That A Record Holds A Clause Quotes The Record's Line  [tags: review, governance, decision-records]

Symptom:
- In the unit "Counsel and the value discussion" of the run "Decision records at intent altitude", the Orchestrator ruled twice that a Decision clause a rewrite did not carry was held by a named accepted record: that ADR-D-0042 holds "Counsel's first read of a result is formed without it", and that ADR-D-0116 holds ADR-D-0044's timing for a matter that would cost rework. The review found that ADR-D-0042 says nothing of Counsel's first read, and that ADR-D-0116 states the timing only by inference. On the first, a proposed record held two decisions; on the second, a clause of an accepted decision would have rested on no record.

Root cause:
- The first ruling was written from a Researcher's summary line and the plugin's text, without opening ADR-D-0042. The second took "can be read as covering" for "states". The brief's rule is that such a clause is held by a named accepted record, and the plan's acceptance had Workers and the review check it, but nothing had the Orchestrator's own ruling meet the same test.

Fix applied:
- Both rulings withdrawn in the plan's Progress Log. The first-read clause became a record of its own (ADR-D-0126); the timing is carried in ADR-D-0121's Decision.

Prevention:
- Before ruling that a named record holds a clause, open the record and quote the line that states it in the ruling; a clause the record only implies is not held by it.

Evidence:
- `docs/coding-agent/plans/completed/decision-records-at-intent-altitude-counsel-area-plan.md`, Progress Log entries of 2026-11-24 ("Wave 1 completed", the review, the rulings on the review); the Reviewer's finding on ADR-D-0122.

## 2026-11-24 - A Pre-Ruling That Leaves Something To The Plugin's Text Or To Another Record Is Checked Against The Old Clause's Reach  [tags: planning, review, decision-records]

Symptom:
- In the unit "the value audit and what it shows" of the run "Decision records at intent altitude", two pre-rulings the Orchestrator wrote into the plan were found wrong by the review of the records built from them. One left "at the audit's next position" to the plugin's text as route, though it says when a comparison is made and is none of the brief's listed mechanics. The other named the moment of ADR-D-0042's "at closeout" by pointing at ADR-D-0051, which covers only runs under a ratified brief, where the old clause reached every audited run. Two Workers also added a definition of a term the old record left undefined, each narrowing the record's scope, and an old Validation line that held a real allowance fell out because only Decision clauses were tracked.

Root cause:
- The pre-rulings were checked for whether the target says the quoted words, and not for whether the target reaches as far as the old clause. The clause table covers Decision lines only, so a new definition and a dropped Validation line appear in no list.

Fix applied:
- Both pre-rulings withdrawn in the plan's Progress Log; the timing is carried in ADR-D-0137's Decision and the moment is stated for any run in ADR-D-0133. The definitions were cut or made by contrast only, and the allowance is carried in ADR-D-0134's Validation.

Prevention:
- When a plan pre-rules a clause as mechanics, it names which of the brief's listed mechanics it is; a clause that says when, who or whether is not one. When a rewrite replaces a word with a pointer, the target's scope and Not covered are checked against every kind of run the old clause reached. A record task's report also lists each term the new record defines that the old did not, and each old Validation line not carried with where its content lives.

Evidence:
- `docs/coding-agent/plans/completed/decision-records-at-intent-altitude-audit-area-plan.md`, Progress Log entries of 2026-11-24 (the review, the rulings on the review); the Reviewers' findings on ADR-D-0133, ADR-D-0134 and ADR-D-0137.

## 2026-11-24 - A Seat's Missing Placement Record Is Not A Dead Seat  [tags: dispatch, peers, routing]

Symptom:
- In the run "Decision records at intent altitude", the session holding `agent-harness-orchestrator-records` sent every research, review and writing dispatch to Claude subagents, recording each time that the Codex seats "show no placement in the roster and were not seen live". The record of models in `docs/coding-agent/rules/common.md` gives rigorous research and rigorous review to those seats. The owner, told of it through Counsel, said: "Codex is live by the way. I don't see why it was not picked up."

Root cause:
- The roster's placement fields read "no placement record" for every seat but Counsel's, the dispatching session's own included, so they say nothing of whether a seat answers. The session took that field as the liveness check `subagent-strategy/references/seats.md` asks for, and never sent the seat a message to see.

Fix applied:
- Liveness checks sent to the worker and reviewer seats; the rigorous review of the next records goes to the reviewer seat once it answers; Counsel told.

Prevention:
- Before routing a seat's work elsewhere for want of a live path, send the seat a message and wait for its answer; a roster field that reads the same for the dispatching session's own live seat is not evidence either way.

Evidence:
- `docs/coding-agent/plans/completed/decision-records-at-intent-altitude-audit-area-plan.md`, Progress Log (Research, review and Worker dispatches of 2026-11-24); Counsel's relay of 2026-11-24T11:00Z.

## 2026-11-24 - A Closed List Under "Only" Is Not Restated As Its Criterion  [tags: planning, decision-records]

Symptom:
- In the unit "authorization and the run" of the run "Decision records at intent altitude", the plan had ADR-D-0051's line "Between units the person directing the work is reached only by what already reaches that person during a unit: an item the audit holds, a question the Orchestrator escalates, or Counsel's pause" restated as its criterion alone, so that a further kind of stop would not make it false. The review found that this widens the Decision (anything that reaches the person during a unit may now reach them between units) and narrows the reopen condition built on the same list. The same plan generalized fresh authorization's subject from "the verdict" to "an authorization", which let an approval of one version cover another.

Root cause:
- The standard's line that a sentence a change the decision does not decide would make false is "restated as its criterion or left out" was applied to a list that the decision itself closes with "only". A closed list is what the decision decides; a change to it is a change the decision does decide. Generalizing a subject was taken for removing incidental detail.

Fix applied:
- The list and its reopen condition restored word for word; the subject of fresh authorization restored; both noted in the plan's Progress Log.

Prevention:
- Before a plan has a list restated as its criterion, check whether the decision closes it ("only", "no other", "every"): a closed list stays as written. Before a subject is generalized, check that the general subject admits nothing the old one did not.

Evidence:
- `docs/coding-agent/plans/completed/decision-records-at-intent-altitude-authorization-area-plan.md`, Progress Log entries of 2026-11-24 (the review by the reviewer seat, the rulings on it).

## 2026-11-24 - A Ruling That A Record Is Not Contradicted Opens The Code That Does The Thing  [tags: planning, decision-records]

Symptom:
- In the first unit of the area "Roles, routing, runtimes and rules" of the run "Decision records at intent altitude", the plan ruled that the plugin's relaxed validation mode beside ADR-I-0007 was a matter for later, "whether a mode changes a script's exit or a run's gate" being "not settled by the text". The plan review opened the plan checker and found it settled: in relaxed mode a plan with contract errors exits as passed, against the record's Decision that validators hard-fail malformed plan and task contracts. The record went to the owner as raised, a unit later than it could have.

Root cause:
- The ruling was written from a researcher's summary and from the reference's prose about the mode, not from the script that implements it.

Fix applied:
- The ruling withdrawn in the plan's Decision Log; ADR-I-0007 raised to the owner through Counsel and held out of the unit.

Prevention:
- Before ruling that a record is not contradicted by the plugin, open the code or text that does the thing the record governs and quote the line; where it conflicts with the record's Decision, the brief's route to the owner applies.

Evidence:
- `docs/coding-agent/plans/completed/decision-records-at-intent-altitude-rules-and-runtimes-plan.md`, Decision Log entries of 2026-11-24; `plugins/coding-agent-orchestration-harness/skills/plan-format/scripts/validate_plan.py` lines 249 to 252.

## 2026-12-08 - A Change Made After The Closing Audit Is Audited Before It Is Pushed  [tags: governance, workflow, decision-records]

Context:
- Two small changes had been reviewed and audited at closeout. Before the push, a review comment on an earlier pull request showed a gap in a proposed record's Decision.

Symptom:
- The Orchestrator reworded the line, had it reviewed, and published it with no new closing audit. Readings that diverged from the verdict were also logged as changing nothing, where the closeout rule asks for a new audit. Found when Counsel asked what the audit had seen.

Root cause:
- The push was checked against the rule file's line on review, which names no audit, and the fix was taken as too small to count. Second occurrence of "A Proposed Entry Is Still A Change" (2026-11-17).

Fix:
- The miss told to Counsel, and a new closing audit owed before anything more is pushed.

Prevention:
- Promoted: `docs/coding-agent/rules/orchestrator.md`, the line on what reaches the remote: work changed after its closing verdict is audited again before the push.

Evidence:
- `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md`, "The final set of records"; commit 6d96a981.

## 2026-12-08 - A Term Defined In A Rewrite Is Read Back Into Every Clause That Uses It  [tags: review, decision-records]

Context:
- ADR-D-0120 rewrites ADR-D-0036 and defines "a request as received" under Terms, where the old record left it undefined.

Symptom:
- The definition covers only a product owner who does not direct the work, so a Decision line carried over word for word left out the case where that owner does. Two reviews and two audits passed it; a Copilot comment found it.

Root cause:
- Each Decision line was compared with the old line. The words were the same, and the definition that narrowed them stood in another section.

Fix:
- The line reworded to state the case the definition had dropped.

Prevention:
- When a rewritten record defines a term the old one did not, each Decision line that uses it is read with the definition put in place of the term before it is compared with the old line.

Evidence:
- Pull request 113's review comment on ADR-D-0120; commit 6d96a981.

## 2026-12-15 - Where Old Records Conflict On A Point, The Source Brief They Name Settles The Reading  [tags: review, decision-records]

Context:
- A correction to ADR-D-0133 widened whose experience decides whether a departure from a means is raised, from the person directing the work to anyone using the feature.

Symptom:
- The Worker rested the change on ADR-D-0053:24 and ADR-D-0054:53, which say "someone"; ADR-D-0054:28 and the ratified source brief the record names say "you". The rigorous review held it as a changed decision.

Root cause:
- The old records were weighed against each other, and the source brief the record names was not opened.

Fix:
- ADR-D-0133 restored to its earlier text; the conflict raised to the owner through Counsel.

Prevention:
- Where old records disagree on a point a correction touches, the source brief the record names is read before either reading is taken; if they still disagree, the case is reported and the record is not edited.

Evidence:
- `docs/coding-agent/plans/completed/decision-records-at-intent-altitude-corrections-plan.md`, Progress Log of 2026-12-15; commit c405feca.

## Promotion drain note (2026-10-16)

Removed from this log on 2026-10-16, each prevention line already held by a rule or a plugin skill:
- "Avoid Tool-Specific Catch-All Rule Sections" (2026-05-13) → docs/coding-agent/rules/reviewer.md Recurring Misses And Prevention ("Durable rule sections should describe repository convention or review semantics"); rulebook `rule-suite-templates.md` reviewer section descriptions and `rules-files.md` (harness-global ideas go out as migration candidates)
- "Validate Exact Enum Sources, Not Broad Tokens" (2026-05-13) → docs/coding-agent/rules/orchestrator.md Repo-Specific Orchestrator Policies; docs/coding-agent/rules/reviewer.md Recurring Misses And Prevention
- "Use Feature Branch Naming And Escalate Nested Ref Creation" (2026-05-13) → docs/coding-agent/rules/orchestrator.md Repo-Specific Integration / Git Policy (branch naming; nested ref creation, `.git` internals)
- "Avoid Compatibility Wrappers Without Clear Need" (2026-05-09) → docs/coding-agent/rules/reviewer.md Review Risk Hotspots (entrypoint intent and admission); engineering-quality-baselines `SKILL.md` Drift Tripwires (compatibility shim)
- "Keep Maintainer Rationale Out Of Runtime Skill Instructions" (2026-05-09) → docs/coding-agent/rules/orchestrator.md Repo-Specific Orchestrator Policies
- "Keep ADR Metadata And Language Durable" (2026-05-09) → durable-docs-authoring `adr.md` Form (no time-relative wording), `adr-template.md` (`consulted` as durable identities), `authoring-rules.md` (durable roles or named people)
- "Avoid Overfitting Validators To Skill Prose" (2026-05-11) → docs/coding-agent/rules/orchestrator.md Repo-Specific Orchestrator Policies
- "No Version Numbers In PR Titles" (2026-09-05) → docs/coding-agent/rules/orchestrator.md Repo-Specific Integration / Git Policy
- "Merge Authorization Is Per Pull Request, Never A Standing Condition" (2026-09-10) → docs/coding-agent/rules/orchestrator.md Repo-Specific Integration / Git Policy (merge only on the owner's word naming what is merged)
- "Implementation-Time Artifacts Must Not Ship Inside Skill Contents" (2026-09-10) → docs/coding-agent/rules/orchestrator.md Repo-Specific Orchestrator Policies (rule and Reviewer-packet question)
