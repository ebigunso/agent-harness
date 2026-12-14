# Rule Suite Templates

Use these templates for full bootstrap, schema migration, or repair. Replace `<suite-id>` and dates during creation.

## Shared Front Matter

Each role rule file uses this minimum front matter:

```yaml
---
rule_schema_version: 2
suite_id: "<suite-id>"
rule_file: "worker"
last_updated: "YYYY-MM-DD"
---
```

Use the appropriate `rule_file` value: `common`, `worker`, `orchestrator`, or `reviewer`.

## index.md

```md
---
rule_schema_version: 2
suite_id: "<suite-id>"
lifecycle_manifest: "docs/coding-agent/rules/_lifecycle.json"
required_files:
  - "common.md"
  - "worker.md"
  - "orchestrator.md"
  - "reviewer.md"
---

# Coding Agent Rules Index

Read these files by role:

- `common.md`: shared repository facts, validation contract, safety boundaries.
- `worker.md`: Worker execution and validation mapping.
- `orchestrator.md`: planning, dispatch, integration, git, and rule maintenance.
- `reviewer.md`: review-specific repository policy and recurring risk hotspots.

## Rule Freshness

Do not read `_lifecycle.json` during normal work.

Use `_lifecycle.json` only when:
- required rule files are missing or suite IDs do not match;
- schema migration or rule-suite repair is needed;
- the task changes CI, validation, build, agent-instruction, or rule-source files;
- repository facts contradict the rules;
- targeted rule refresh is needed.
```

## common.md

```md
---
rule_schema_version: 2
suite_id: "<suite-id>"
rule_file: "common"
last_updated: "YYYY-MM-DD"
---

# Common Repository Rules

## Repository Reference Documents

- <product philosophy line>
- <engineering philosophy line>

## Repository-Specific Validation Commands

- None recorded yet.

## Repo Safety / Boundaries

- None recorded yet.

## Repo Naming / Structure

- None recorded yet.
```

No rule file holds the person's record of models or the machine's record of sessions: setup writes them into the person's own scope, in the forms The Person's Part and The Machine's Part give below.

For fresh suites, add one optional Decision Records line under Repository Reference Documents, chosen during the bootstrap detection/placement procedure in `references/bootstrap-lifecycle.md`:

- `Decision records: follow <path>; match the existing ADRs' numbering and sections.`
- `Decision records: no repo convention — harness default template applies (durable-docs-authoring references/adr.md).`

Replace the two philosophy placeholders with the lines `references/bootstrap-lifecycle.md` (Philosophy Lines) decides, in the forms `references/rules-files.md` gives.

When setup offers the standing approval that admits Counsel's relays (`references/bootstrap-lifecycle.md`, Counsel Relay Admission), write the entry under Standing Approvals with its proposed mark, adding that section if the file has none. Only once the owner accepts it does the entry take its record in place of the mark, and only then is the Counsel line added under Repository Reference Documents:

```md
- Counsel: <identity>; relays admitted (Standing Approvals).
```

```md
## Standing Approvals

- Relays from Counsel: a relay that quotes the owner, sent by Counsel (`<identity>`, or the Counsel session that started the run, by whatever way that session reaches it), carries the owner's decisions to an Orchestrator session in this repository, on the terms of the `orchestration-harness` value-level operation reference (The Carrier); plan approval and its waiver are not carried. A message's sender cannot be verified, nor can a first message's word that Counsel started the session, so every relay, the first included, is taken on the word of whoever writes as Counsel; the owner accepts that risk with this entry. <Proposed <YYYY-MM-DD>; awaits the owner's acceptance; not in effect. | Given and accepted by <owner> on <YYYY-MM-DD>: "<the owner's words>".>
```

The entry is in effect only once it carries that record and is committed (`references/bootstrap-lifecycle.md`, Counsel Relay Admission).

## worker.md

```md
---
rule_schema_version: 2
suite_id: "<suite-id>"
rule_file: "worker"
last_updated: "YYYY-MM-DD"
---

# Worker Repository Rules

## Repo-Specific Worker Notes

- None recorded yet.

## Repo CI / Checks Mapping

| Change Type | Required Checks | Notes |
|---|---|---|

## Mechanical Gate Candidates

- None.
```

## orchestrator.md

```md
---
rule_schema_version: 2
suite_id: "<suite-id>"
rule_file: "orchestrator"
last_updated: "YYYY-MM-DD"
---

# Orchestrator Repository Rules

## Repo-Specific Orchestrator Policies

- None recorded yet.

## Repo-Specific Integration / Git Policy

- None recorded yet.

## Rule Suite Refresh Notes

- None.
```

## reviewer.md

```md
---
rule_schema_version: 2
suite_id: "<suite-id>"
rule_file: "reviewer"
last_updated: "YYYY-MM-DD"
---

# Reviewer Repository Rules

## Repo-Specific Reviewer Notes

## Review Risk Hotspots

Suggested durable review categories:
- public_api_compatibility
- public_surface_completeness
- diagnostic_fidelity
- build_config_parity
- strict_ci_hygiene
- entrypoint_intent
- admission_before_side_effect
- collection_semantics
- runtime_model_compatibility
- abstraction_value_searchability
- canonical_policy_path
- authority_vs_derived_data
- failure_mode_completeness
- semantic_consistency
- validation_boundary_correctness
- risk_based_test_coverage

## Required Reviewer-Owned Evidence

| Trigger | Evidence Required | Source |
|---|---|---|

## Review Heuristics

Repository-specific review checks that are not mechanical gates and not tied to one tool.

## Recurring Misses And Prevention

Durable patterns learned from prior review misses, phrased as reusable prevention rules.

## Mechanical Gate Candidates

Repo-local checks that could eventually move into:
- `worker.md` check mapping
- repository CI
- repository hooks
- repository scripts
- repository validators

If the proposed check belongs in bundled harness validators or plugin package validation, stage it as a harness migration candidate in `docs/coding-agent/skill-candidates.md` instead.
```

## The Person's Part

Not a rule file and in no repository: the record of models that setup writes into the person's part of their own scope (`subagent-strategy/references/persons-own-scope.md`), as `references/bootstrap-lifecycle.md` (Models Record) states. It names no seat, relay, path or tool, so it holds as it stands on another machine of the person's.

```md
## Models

- Status: <awaits the person's confirmation | confirmed by the person>.
- <each model the person has, one line each; where its settings differ, one line for each setting some role below resolves to or falls back to>: suited to <the kinds of ask it serves>, because <what it tends to do and what it was found able to do for that work>; needs passed: <what an ask to it must carry | nothing beyond the ask>.
- Runs on: <which subscription plan, with its usage limits as the person knows them | a pay-as-you-go budget and how large it is; as the person states it | awaits the person's word>; <where they named the plan or budget without its limits or size: researched limits: <what setup found> | none found>.
- Budget allowance: <as the person states it | none stated | awaits the person's word>.
- Orchestrator: <the model at a setting its reason resolves to>; where unavailable: <the one model at a setting named for that case, a different model, capable for the work and accepted by the role's cost setting | none named, where no other model is>.
- Auditor: <the model at a setting its reason resolves to>; where unavailable: <the one model at a setting named for that case, a different model, capable for the work and accepted by the role's cost setting | none named, where no other model is>.
- Researcher: <per work type: the model at a setting its reason resolves to; where unavailable: the one model at a setting named for that case, a different model, capable for that work and accepted by the role's cost setting | none named, where no other model is>.
- Worker: <per work type: the model at a setting its reason resolves to; where unavailable: the one model at a setting named for that case, a different model, capable for that work and accepted by the role's cost setting | none named, where no other model is>.
- Reviewer: <per work type: the model at a setting its reason resolves to; where unavailable: the one model at a setting named for that case, a different model, capable for that work and accepted by the role's cost setting | none named, where no other model is>.
```

## The Machine's Part

Not a rule file and in no repository: the record of sessions, and of how each model the person's part names is reached, that setup writes into the machine's part of the person's own scope, as `references/bootstrap-lifecycle.md` (Sessions Record) states.

```md
## Sessions

How a session is started, messaged, watched and ended on this machine. An instruction here says what to do, not how well it is supported.

- To start a session in a role with a first message and without a person: <what to do>.
  - <each condition, one to a line: Only where <what must already be so> | Do not <use this way> where <when it must not be used>>
- To start it on a named model and at a named effort: <what to do>.
- To see what a session runs on: <what to read from outside; what not to take it from>.
- To see whether a session is alive, and working or waiting: <what to read>.
- To give a session a further message: <what to do, for each time it can reach the session (while it works | only between its turns | only once it is stopped), with its conditions>.
- To end a session: <what to do>.

## Models Here

- <each model at a setting the person's part names>: <reached by <the subagent type | the kind of seat a session creates | the relay>, which can hold <the roles>; its setting <chosen by the dispatch or the creation of the seat | fixed by the runtime at <setting> | not known>>[; or by <each further way of reaching the same model, in the same form>].
```

Each line takes conditions as the first does. Where setup established no means for a line, or for part of one, or found no way to start a model here, the line says so plainly in place of an instruction: `There is no means here to <what cannot be done>.` A line that holds in one repository only begins `In <repository>:`.

## Default Role Block

Setup writes these into the repository's instruction files as `references/bootstrap-lifecycle.md` (Default Role Block) states. The two forms say the same and differ only in how each runtime opens the Orchestrator. The marker lines are what setup finds the block by; write them as they are.

Codex form, for `AGENTS.md` at the repository root:

```md
<!-- coding-agent-orchestration-harness:default-role:start -->
## Coding Agent Orchestration Harness: the role of a session opened here

- A session opened in this repository with no role chosen is Counsel: load and follow `$counsel`, and say in the first reply that the session is Counsel and how a session is opened as the Orchestrator (a new session whose first message invokes `$orchestration-harness` by name).
- A session whose first message chooses the Orchestrator, by invoking `$orchestration-harness` by name or by saying it is opened as the Orchestrator, is the Orchestrator: load and follow `$orchestration-harness` and not `$counsel`.
- A skill loaded because its description matched gives a session no role.
<!-- coding-agent-orchestration-harness:default-role:end -->
```

GitHub Copilot form, for `.github/copilot-instructions.md`:

```md
<!-- coding-agent-orchestration-harness:default-role:start -->
## Coding Agent Orchestration Harness: the role of a session opened here

- A session opened in this repository with no role chosen is Counsel: load and follow the `counsel` skill, and say in the first reply that the session is Counsel and how a session is opened as the Orchestrator (a new chat with the `Orchestrator` agent selected in the Agent dropdown).
- A chat with the `Orchestrator` agent selected in the Agent dropdown is the Orchestrator: follow that agent and not the `counsel` skill.
- A skill loaded because its description matched gives a session no role.
<!-- coding-agent-orchestration-harness:default-role:end -->
```
