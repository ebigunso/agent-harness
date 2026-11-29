# Adapter Maintenance Checklist

Use this checklist before completing runtime adapter changes.

## Scope

- Identify which runtime is affected: Copilot, Claude, Codex, or manifest packaging.
- Classify each line the change touches: who the role serves and what it is for, a pointer, a default, a hard line of one of the four kinds the `SKILL.md` core rules name, a line an agreement in force keeps (naming it), a report form the definition is the only home of, or runtime mechanics. Anything else belongs in a shared skill or reference, not a definition.
- Keep shared policy and procedures canonical in shared skills/references.

## Role Names

- Check `skills/orchestration-harness/references/runtime-role-map.md`.
- Preserve existing public physical names unless a migration plan exists.
- Prefer namespaced names for new physical agents where collisions are plausible.

## Instruction Bodies

- Treat the Copilot agent body, Claude subagent body, and Codex role-template `developer_instructions` as runtime instruction blocks.
- Keep the copies of each role saying the same thing across its instruction blocks.
- Keep runtime-specific additions local to the runtime that needs them, such as tool names, connector policy references, and platform mechanics.
- Keep the Codex `AGENTS.md` snippet free of workflow text; do not confuse it with role-template `developer_instructions`.
- Counsel has two instruction blocks, the Copilot `Counsel` agent and the Claude `harness-counsel` agent; keep them synchronized with each other. Codex has none: a Counsel session there is the `counsel` skill, with no template.
- The default-role block that setup writes into a repository has a Codex form and a Copilot form (`rulebook/references/rule-suite-templates.md`, Default Role Block); keep the two the same except in how each runtime opens the Orchestrator.
- Auditor has three instruction blocks pointing only to the mandate named in its fixed location-only dispatch; keep them synchronized and restate no mandate or procedure.

## Copy Sync

When editing the text a role's copies share:

1. Update every runtime's instruction body for that role.
2. Compare bodies only: exclude YAML frontmatter and TOML configuration fields.
3. Diff every body pair after the edit.
4. Classify every remaining differing line as intentional runtime-specific behavior; reconcile any unexplained drift.

- Verify frontmatter and preload baselines against the actual adapter files before encoding keep/remove lists in plans; distinguish removal authorization from descriptive context.
- Use line-bounded connector-block normalization when comparing bodies; never use dot-all greedy matching.
- Print pairwise body hashes before treating a synchronization mismatch as content drift.

## Tool Permissions

- Match tools to role boundaries.
- Researcher and Reviewer remain read/review oriented. Auditor is read-only, dispatched only by the Orchestrator, and dispatches nothing.
- Worker may edit within `owns` and run assigned validation.
- Counsel writes value documents, may do quick reads of code but never reads plans or diffs, dispatches only the Researcher, and is never dispatched.
- Shared-state Git mutations remain Orchestrator-controlled unless explicitly delegated.

## Final Checks

- Manifest paths still point to the intended runtime directories.
- Adapter bodies route to `orchestration-harness`, except the Counsel agents, which route to `counsel` and never load `orchestration-harness`.
- Pairwise body diffs contain only classified runtime-specific differences.
- Each line a definition carries is one the Scope classification admits; no definition restates a procedure its role's home holds.
- New skills live under shared `skills/` unless runtime-specific by design.
