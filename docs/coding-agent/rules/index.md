---
rule_schema_version: 2
suite_id: "rules-20260513-b80f05e"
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
- `sessions.md`, where the workspace has one: its means to start, message, watch and end a session. Read only by a session that does one of these.

## Rule Freshness

Do not read `_lifecycle.json` during normal work.

Use `_lifecycle.json` only for lifecycle work on the rules, never as a step of a task that is not about the rules. Lifecycle work is called for when:
- required rule files are missing or suite IDs do not match;
- schema migration or rule-suite repair is needed;
- a task has edited a refresh-source path of the rules; the targeted refresh this calls for is work of its own;
- repository facts contradict the rules;
- targeted rule refresh is needed.

A task that changes CI, validation, build, agent-instruction, or rule-source files gets a rule-readiness check, made without opening `_lifecycle.json`.
