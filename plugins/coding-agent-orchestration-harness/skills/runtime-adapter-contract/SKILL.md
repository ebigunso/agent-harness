---
name: runtime-adapter-contract
description: Maintains runtime-specific adapter files for the harness. Use when editing Copilot, Claude, or Codex agent definitions, manifests, role names, tool permissions, prompt length, or bootstrap behavior.
---

# Runtime Adapter Contract

Use this skill when maintaining runtime-specific harness adapter files.
Paths in this skill are relative to the plugin root unless explicitly labeled repo-relative.

Runtime adapters include:

- Copilot agent definitions under `agents/`;
- Claude agent definitions under `claude/agents/`;
- the plugin-root `settings.json`, which names the agent a Claude Code session runs as when its opener chose none;
- the Codex `AGENTS.md` snippet and inert agent templates under `codex/`;
- runtime plugin manifests.

## Core rules (always apply)

- Shared policy remains canonical in shared skills and references.
- An agent definition is read by every dispatch of its role in every repository, so it carries what that reader needs and no more: who the role serves and what it is for; pointers to the role's home and to the sources it acts from; what the harness does by default, stated as a default; and the hard lines, kept where something cannot be undone, where the person's consent is at stake, where a program reads the exact words, or where it has been shown that the model does not do the thing unaided; and a line an agreement in force keeps, naming the agreement. A line for a case that arises in few repositories is not among them.
- A role's workflow, procedure and formats stay in its home. A definition may carry a bounded copy of a role's contract where a runtime needs it to hold the role there, and is not required to. A report form whose only home is the definition, as the Researcher's are, stays in it.
- The copies of one role say the same thing. When one changes, update every runtime copy and diff their instruction bodies to confirm they agree outside runtime-specific lines. Researcher, Worker, Reviewer and Auditor each have three copies. The Orchestrator and Counsel each have two, the Copilot and Claude agents, and no Codex copy.
- Runtime mechanics, tool names, connector policy, and platform-specific loading details may diverge.
- Keep role physical names mapped in `skills/orchestration-harness/references/runtime-role-map.md`.
- Keep the Codex `AGENTS.md` snippet free of workflow text; a role template's `developer_instructions` is that role's definition in Codex.
- Tool permissions should match role boundaries but may vary by runtime.

## Progressive disclosure (read only what you need)

- Use `references/adapter-maintenance-checklist.md` before finishing adapter edits.
- Use `references/prompt-budgeting.md` when changing prompt length or kernel shape.
- Use `references/tool-capability-matrix.md` when changing tool permissions or role capabilities.
