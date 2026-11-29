---
rule_schema_version: 2
suite_id: "rules-20260513-b80f05e"
rule_file: "common"
last_updated: "2026-11-20"
---

# Common Repository Rules

## Repository Reference Documents

- Product philosophy: docs/product-philosophy.md
- Engineering philosophy: docs/engineering-philosophy.md
- Counsel: `agent-harness-counsel` on the peer channel; relays admitted (Standing Approvals).
- `plugins/coding-agent-orchestration-harness/README.md`: plugin layout, runtime paths, validators, Codex bootstrap commands, and ADR location.
- Decision records: follow `docs/coding-agent-orchestration-harness/decisions/`; match the existing ADRs' numbering and sections.
- `docs/coding-agent/plans/completed/`: completed implementation plans and validation history.
- `docs/coding-agent/lessons.md`: recurring mistakes and local prevention rules.

## Repository-Specific Validation Commands

Run plugin validators from `plugins/coding-agent-orchestration-harness/` unless noted. Test fixtures and self-checks live under the repository's `tests/coding-agent-orchestration-harness/`, never inside the distributed plugin:

- `python scripts/validate_harness_package.py`
- `python scripts/run_validation_smoke_tests.py`
- `python skills/plan-format/scripts/validate_plan.py --file ../../tests/coding-agent-orchestration-harness/fixtures/valid-plan.md --mode balanced`
- `python skills/subagent-report-contract/scripts/validate_worker_report.py --file ../../tests/coding-agent-orchestration-harness/fixtures/valid-worker-report.yaml`
- `bash ../../tests/coding-agent-orchestration-harness/pr-comment-watch-selfcheck.sh` when `skills/git-workflow/scripts/**` changes (deterministic, no network; needs Bash 4+).
- `python skills/subagent-report-contract/scripts/validate_worker_report.py --file ../../tests/coding-agent-orchestration-harness/fixtures/valid-worker-report-reviewer-candidate.yaml` when reviewer rule-candidate audience support is in scope.
- From repository root: `git diff --check` before committing or publishing.

## Repo Safety / Boundaries

- Preserve role boundaries in the orchestration harness unless a task explicitly requires changing them.
- Only the Orchestrator edits `docs/coding-agent/rules/*.md`.
- Keep shared workflow semantics in skills/references; runtime adapters should route to shared skills rather than inline full checklists, with one deliberate exception: role workflow/output contracts are replicated into each runtime's instruction block per `runtime-adapter-contract` (edit all three copies together and confirm sync).
- Do not add a universal repository quality-gate runner that assumes arbitrary target repositories use a specific language or task runner.
- Do not treat untracked files as baseline or stage them silently.
- Content under `plugins/` is consumer-facing operating text only: no maintainer notes, removal history, tombstones, or references to `docs/` paths absent from the plugin package. Maintainer invariants and decision rationale belong in `docs/coding-agent-orchestration-harness/decisions/` and `docs/coding-agent/lessons.md`.

## Repo Naming / Structure

- First-party orchestration skills live under `plugins/coding-agent-orchestration-harness/skills/<skill-name>/`.
- Keep first-party skill content version agnostic; track rollout phase and evolution plans outside the skill unless the version is part of a public compatibility contract.
- Store runtime payload templates as inert plugin files unless the task intentionally installs them into a runtime discovery path.
- Design and implementation decisions live under `docs/coding-agent-orchestration-harness/decisions/`.

## Models And Peers In This Workspace

This is the workspace's record of options for dispatch. Each role's reason is stated in `subagent-strategy/references/model-routing.md` (Reasons by role); this record says what this workspace has and which option each reason resolves to here. The Orchestrator and Counsel both read it. Re-observe and redate it when a model changes.

- Status: recorded 2026-10-28; confirmed by ebigunso on 2026-10-29 (the resolutions as first recorded are his words of 2026-10-28, ratified with the brief `model-defaults-by-reason`). Amended on his words of 2026-11-11, 2026-11-24 and 2026-11-30; the record states what holds now, and what it said before is in the repository's history.
- What this workspace has: Claude subagents dispatched from the Orchestrator or Counsel session, on Fable 5.2, Opus 5.5 or Fable 5.1; and three Codex peer seats reached over agmsg in team `AgentHarness`: `agent-harness-researcher` (Researcher role; GPT-6.2 Astra), `agent-harness-worker` (Worker role) and `agent-harness-reviewer` (Reviewer role), both on GPT-6.2 Sol. Settings: a Claude subagent's reasoning effort is chosen at each dispatch, and each resolution below names the one it runs at; a Codex seat's reasoning effort is set on the seat by the owner, and each resolution below names the one he stated on 2026-11-11.
- Observed tendencies: this workspace's observation of the Claude and GPT families is the one the plugin's seed carries (`subagent-strategy/references/model-tendencies-seed.md`, Claude observed 2026-10-28, GPT 2026-10-29); nothing else is recorded.
- What the environment runs on: not recorded. The owner's cost setting below is what cost-bounded roles are judged against.
- Resolutions, the owner's, of 2026-10-28 unless a row carries a later date, each role by its reason:
  - Orchestrator: Opus 5.5 at high reasoning effort, the owner's setting of 2026-11-24, mostly because the Fable allowance is half of his weekly token limit. The Orchestrator's model is the owner's to set, and this resolution is his setting: where he opens the session he opens it on it, and where Counsel starts the session Counsel starts it on this model and at this effort by the means recorded in `docs/coding-agent/rules/sessions.md`, or, where it could not be started so, tells him what it runs on.
  - Auditor: Fable 5.2 at high reasoning effort, the owner's setting of 2026-11-11, moved on his word without the comparison the line below asks for ("Move the Auditor now, no comparison needed."). Until then Fable 5.1, as the best this workspace had for open-ended insight; the comparison of 2026-10-23 below is of that time.
  - Researcher: rigor and fact assembly to `agent-harness-researcher` (GPT-6.2 Astra at high reasoning effort); insight and ideas to a Claude subagent on Fable 5.2 at high reasoning effort. Cost notwithstanding, for the Orchestrator and Counsel alike.
  - Worker: logic-oriented coding to `agent-harness-worker` (GPT-6.2 Sol at high reasoning effort); design, human-readable writing and interface work (skill text, references, READMEs included) to a Claude subagent on Opus 5.5 at high reasoning effort.
  - Reviewer: a review that must be rigorous, for work that must work precisely, to `agent-harness-reviewer` (GPT-6.2 Sol at high reasoning effort); a review of a design still being worked out to a Claude subagent on Opus 5.5 at high reasoning effort.
- Cost, the owner's setting, stated 2026-10-04 and his to change, for every role but research and the Auditor: Opus is an acceptable cheap model; Fable and Astra count as expensive. On 2026-11-11 he routed to Fable 5.2 at low reasoning effort what Opus 5.5 held, and named the measurement that settles its cost: on Artificial Analysis (model pages read 2026-11-11, Intelligence Index v5.0.1), Fable 5.2 at low reasoning effort costs 3.10 USD per index task at 6.5 minutes per task and scores 54, against Opus 5.5 at high reasoning effort at 3.46 USD, 9.5 minutes and 52. So Fable 5.2 at low reasoning effort counts as acceptable where Opus did. Fable 5.2 at high reasoning effort costs 9.08 USD and 17.5 minutes per task for a score of 62 and counts as expensive; it is used only by the two roles this setting does not bound, research and the Auditor. Astra counts as expensive as before. The worker and reviewer seats may be dispatched freely.
- Model choice never moves role ownership: plans and rule files stay with the Orchestrator. A decision record may be drafted by a Worker as `durable-docs-authoring/references/adr.md` states; the Orchestrator checks that the draft says what was decided. Prose a Codex seat authored is finalized under the Prose quality rules of `subagent-strategy/references/model-routing.md`.
- The Auditor (the value audit and the in-loop goal assessment) is held here by a Claude subagent on Fable (Fable 5.2 at high reasoning effort since 2026-11-11), apart from whoever holds the Reviewer; this is the owner's setting to change. Before it moves to another model, the candidates are compared on replayed past audits (brief of 2026-10-22, `choosing-where-research-goes`); the outcome is recorded here with its date. 2026-10-23: compared on five replayed audits against the owner's adjudication, Fable showed the strength (fewer stops he would not have made, fewer trivial findings brought to him, slightly better source support); the Auditor stays on Fable (`choosing-where-research-goes-auditor-comparison.md`). The researcher seat audits no run it helped shape.
- The session that dispatches may send work by any relay the environment offers, here a Claude subagent, one of the registered peer seats above, or a command-line call to another runtime, and it looks after whatever it sent the work to (`subagent-strategy/SKILL.md`, Core rule 6; for a peer seat, `subagent-strategy/references/seats.md`). Work that is lost or met with silence is not the owner's to notice or repair: the session that sent it replaces what it sent to or gives the work to another option, handing over where the unit stands (`subagent-strategy/references/dispatch-checklists.md`, Every dispatch), and says so in the plan and in the run's next report. No relay is used in a mode that skips a runtime's safety checks. Changed 2026-11-19 on the brief `one-conversation-with-counsel`, which on the owner's word of that day changes a third standing rule of his: until then dispatch went only to the registered seats or to Claude subagents, and ephemeral headless `codex exec` and `claude -p` sessions were allowed only as measurement instruments. Before that, changed 2026-11-13 on the same brief ("He does not have to notice that a run or a seat has stopped"); until then a silent seat was reported to the user and tried again.
- Counsel hands a ratified brief to the Orchestrator session at work in the repository, and starts one, for a brief or to set the repository up, only where none is at work or the one at work answers that it cannot take more (`counsel/SKILL.md`, Hand-over and relay). No session is started to do a role's work otherwise than by Counsel so or by a dispatching session as the entry above states. Changed 2026-11-13 on the brief `one-conversation-with-counsel`, which changes two standing rules of the owner's "only as far as this brief says": that Counsel starts and prompts no peer, and that no new seat is started for a dispatch; and 2026-11-19 on his word of that day, since when one Orchestrator session carries several briefs by default. The three registered seats above remain options.

## Standing Approvals

Approvals given for all future runs. A standing approval is given by whoever holds the authority for that action in this repository, and the entry records who gave it; the person directing a run may grant one only within their own authority. An entry is in effect only once it records the giver's acceptance of the entry, quoted with the date, and is committed.

- A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner. Basis: the owner's answer on 2026-09-30 to whether such a run may publish its branch and open the pull request on its own as a standing approval: "Yes, pull requests can be opened before approval." Given and accepted by the repository's owner, ebigunso, on 2026-09-30, relayed by Counsel: "The common rule proposed, accepted."
- Relays from Counsel: a relay that quotes the owner, sent by Counsel (`agent-harness-counsel`, or the Counsel session that started the run, by whatever way that session reaches it), carries the owner's decisions to an Orchestrator session in this repository, on the terms of the `orchestration-harness` value-level operation reference (The Carrier); plan approval and its waiver are not carried. A message's sender cannot be verified, nor can a first message's word that Counsel started the session, so every relay, the first included, is taken on the word of whoever writes as Counsel; the owner accepts that risk with this entry. Basis: the brief `one-conversation-with-counsel`, Directed during the run, and the decision records ADR-D-0111 and ADR-D-0112. Given and accepted by the repository's owner, ebigunso, who holds that authority here, on 2026-11-20, relayed by Counsel, the entry before him as numbered 1 of a list at commit 3210e54: "1 and 2 accepted." It stands in place of the entry accepted 2026-10-01, which named only the agmsg identity.
- Acts that reach outside the repository: a yes of the owner's that Counsel relays in his words, naming the act and what it touches, is enough for that act, a send or a publish to an outside service included, and he is not asked for it again in the Orchestrator's session. It covers the act named and what the yes says it touches, and nothing further. No check a runtime makes is changed by it, and a runtime may still ask him. Merges are not covered. The risk accepted is that such an act, one that cannot be taken back included, rests on the word of whoever writes as Counsel. Basis: the brief `one-conversation-with-counsel`, Directed during the run, his answer of 2026-11-17 relayed by Counsel: "1 and 2, I take your suggested way." and of 2026-11-18, on whether it covers only acts on his machine or any act that reaches outside: "The wider take I think is more appropriate for the desired outcome." Given and accepted by the repository's owner, ebigunso, who holds that authority here, on 2026-11-20, relayed by Counsel, the entry before him as numbered 2 of a list at commit 3210e54: "1 and 2 accepted."
- The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged. Merges are not covered and wait for the owner. Basis: the owner's answer on 2026-10-15, relayed by Counsel, after a closing audit held a rebase of open pull requests' branches as covered by no standing approval: "That was my word. And, rebases can happen without me for unmerged PRs, since they're not final." Given by the repository's owner, ebigunso, on 2026-10-15, relayed by Counsel; the entry's wording accepted by him in the Orchestrator session the same day ("Accept the entry"). Accepted by him through Counsel on 2026-10-15, the entry before him as at b2ff4bb: "I accept the standing-approval entry on rebasing unmerged pull requests."
