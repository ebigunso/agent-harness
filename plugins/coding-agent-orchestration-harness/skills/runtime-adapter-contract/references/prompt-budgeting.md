# Prompt Budgeting

Runtime adapters preserve shared semantics while fitting each runtime's prompt behavior. A definition's length follows from what it holds (`SKILL.md` core rules): who the role serves, what it is for, pointers, defaults and hard lines.

## Copilot Adapters

- The Orchestrator definition points to `orchestration-harness` for its gates and keeps the hard lines on the person's consent visible.
- Keep each role's text agreeing with its Claude and Codex copies; the Orchestrator and Counsel have Copilot and Claude copies only.
- Avoid copying detailed procedures that already live in `orchestration-harness` references.

## Claude Code Adapters

- Say the same thing as the Copilot and Codex copies of each role.
- Keep Claude-specific mechanics concise and reference-driven.

## Codex

- Keep the Codex `AGENTS.md` snippet free of workflow text.
- Install inert role templates through bootstrap; their `developer_instructions` are the roles' definitions in Codex.
- Keep Codex-specific connector and platform mechanics concise and local to Codex templates.

## Review Heuristic

Adapter prompt divergence is acceptable when:

- runtime mechanics require it;
- it does not change what the role is told;
- the adapter still points to shared policy;
- logical roles and hard lines remain aligned;
- wording differences do not create semantic differences.
