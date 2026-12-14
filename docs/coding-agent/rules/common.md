---
rule_schema_version: 2
suite_id: "rules-20260513-b80f05e"
rule_file: "common"
last_updated: "2026-12-15"
---

# Common Repository Rules

## Repository Reference Documents

- Product philosophy: docs/product-philosophy.md
- Engineering philosophy: docs/engineering-philosophy.md
- Counsel: reached over Orca's orchestration mail (`docs/coding-agent/rules/sessions.md`); relays admitted (Standing Approvals).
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
- Keep shared workflow semantics in skills/references; runtime adapters should route to shared skills rather than inline full checklists, and each runtime's definition of a role says who the role serves, what it is for, its pointers and its hard lines, per `runtime-adapter-contract` (edit every runtime's copy together and confirm they agree).
- Do not add a universal repository quality-gate runner that assumes arbitrary target repositories use a specific language or task runner.
- Do not treat untracked files as baseline or stage them silently.
- Content under `plugins/` is consumer-facing operating text only: no maintainer notes, removal history, tombstones, or references to `docs/` paths absent from the plugin package. Maintainer invariants and decision rationale belong in `docs/coding-agent-orchestration-harness/decisions/` and `docs/coding-agent/lessons.md`.

## Repo Naming / Structure

- First-party orchestration skills live under `plugins/coding-agent-orchestration-harness/skills/<skill-name>/`.
- Keep first-party skill content version agnostic; track rollout phase and evolution plans outside the skill unless the version is part of a public compatibility contract.
- Store runtime payload templates as inert plugin files unless the task intentionally installs them into a runtime discovery path.
- Design and implementation decisions live under `docs/coding-agent-orchestration-harness/decisions/`.

## Roles And Dispatch

Which model each role runs on, what may be spent and how each model is reached are the person's and the machine's, kept in the person's own scope (`subagent-strategy/references/persons-own-scope.md`), not here. These rules are this repository's, for everyone who works on it.

- Model choice never moves role ownership: plans and rule files stay with the Orchestrator. A decision record may be drafted by a Worker as `durable-docs-authoring/references/adr.md` states; the Orchestrator checks that the draft says what was decided. Prose a Codex session authored is finalized under the Prose quality rules of `subagent-strategy/references/model-routing.md`.
- The Auditor (the value audit and the in-loop goal assessment) is held apart from whoever holds the Reviewer. A session that did research for a run does not audit it.
- The session that dispatches may send work by any relay the environment offers, as the machine's part of the person's own scope names them (`subagent-strategy/references/persons-own-scope.md`), and it looks after whatever it sent the work to (`subagent-strategy/SKILL.md`, Core rule 6). Work that is lost or met with silence is not the owner's to notice or repair: the session that sent it replaces what it sent to or gives the work to another option, handing over where the unit stands (`subagent-strategy/references/dispatch-checklists.md`, Every dispatch), and says so in the plan and in the run's next report. No relay is used in a mode that skips a runtime's safety checks. Changed 2026-11-19 on the brief `one-conversation-with-counsel`, which on the owner's word of that day changes a third standing rule of his: until then dispatch went only to the registered seats or to Claude subagents, and ephemeral headless `codex exec` and `claude -p` sessions were allowed only as measurement instruments. Before that, changed 2026-11-13 on the same brief ("He does not have to notice that a run or a seat has stopped"); until then a silent seat was reported to the user and tried again.
- Counsel hands a ratified brief to the Orchestrator session at work in the repository, and starts one, for a brief or to set the repository up, only where none is at work or the one at work answers that it cannot take more (`counsel/SKILL.md`, Hand-over and relay). No session is started to do a role's work otherwise than by Counsel so or by a dispatching session as the entry above states. Changed 2026-11-13 on the brief `one-conversation-with-counsel`, which changes two standing rules of the owner's "only as far as this brief says": that Counsel starts and prompts no peer, and that no new seat is started for a dispatch; and 2026-11-19 on his word of that day, since when one Orchestrator session carries several briefs by default.

## Standing Approvals

Approvals given for all future runs. A standing approval is given by whoever holds the authority for that action in this repository, and the entry records who gave it; the person directing a run may grant one only within their own authority. An entry is in effect only once it records the giver's acceptance of the entry, quoted with the date, and is committed.

- A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner. Basis: the owner's answer on 2026-09-30 to whether such a run may publish its branch and open the pull request on its own as a standing approval: "Yes, pull requests can be opened before approval." Given and accepted by the repository's owner, ebigunso, on 2026-09-30, relayed by Counsel: "The common rule proposed, accepted."
- Relays from Counsel: a relay that quotes the owner, sent by Counsel (`agent-harness-counsel`, or the Counsel session that started the run, by whatever way that session reaches it), carries the owner's decisions to an Orchestrator session in this repository, on the terms of the `orchestration-harness` value-level operation reference (The Carrier); plan approval and its waiver are not carried. A message's sender cannot be verified, nor can a first message's word that Counsel started the session, so every relay, the first included, is taken on the word of whoever writes as Counsel; the owner accepts that risk with this entry. Basis: the brief `one-conversation-with-counsel`, Directed during the run, and the decision records ADR-D-0111 and ADR-D-0112. Given and accepted by the repository's owner, ebigunso, who holds that authority here, on 2026-11-20, relayed by Counsel, the entry before him as numbered 1 of a list at commit 3210e54: "1 and 2 accepted." It stands in place of the entry accepted 2026-10-01, which named only the agmsg identity.
- Acts that reach outside the repository: a yes of the owner's that Counsel relays in his words, naming the act and what it touches, is enough for that act, a send or a publish to an outside service included, and he is not asked for it again in the Orchestrator's session. It covers the act named and what the yes says it touches, and nothing further. No check a runtime makes is changed by it, and a runtime may still ask him. Merges are not covered. The risk accepted is that such an act, one that cannot be taken back included, rests on the word of whoever writes as Counsel. Basis: the brief `one-conversation-with-counsel`, Directed during the run, his answer of 2026-11-17 relayed by Counsel: "1 and 2, I take your suggested way." and of 2026-11-18, on whether it covers only acts on his machine or any act that reaches outside: "The wider take I think is more appropriate for the desired outcome." Given and accepted by the repository's owner, ebigunso, who holds that authority here, on 2026-11-20, relayed by Counsel, the entry before him as numbered 2 of a list at commit 3210e54: "1 and 2 accepted."
- The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged. Merges are not covered and wait for the owner. Basis: the owner's answer on 2026-10-15, relayed by Counsel, after a closing audit held a rebase of open pull requests' branches as covered by no standing approval: "That was my word. And, rebases can happen without me for unmerged PRs, since they're not final." Given by the repository's owner, ebigunso, on 2026-10-15, relayed by Counsel; the entry's wording accepted by him in the Orchestrator session the same day ("Accept the entry"). Accepted by him through Counsel on 2026-10-15, the entry before him as at b2ff4bb: "I accept the standing-approval entry on rebasing unmerged pull requests."
