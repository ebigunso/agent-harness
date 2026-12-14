---
name: rulebook
description: Maintains repository rule files under docs/coding-agent/rules/*.md. Use when bootstrapping, repairing, migrating, refreshing, updating repo rules, applying repo-local rule_candidates, adding repo reference documents, or staging harness migration candidates.
---

# Skill: rulebook

This skill defines how the Orchestrator maintains repository rule files as the source of truth for repo-specific constraints and operating rules.

This skill is for RULES. Cross-repo harness improvements are staged separately in `docs/coding-agent/skill-candidates.md` and drafts under `docs/coding-agent/skill-drafts/`.

---

## Core rules (always apply)

- Only the Orchestrator edits docs/coding-agent/rules/*.md (single-writer).
- Worker proposes repo-local rule_candidates; Orchestrator curates and applies them.
- New rules must be short, declarative, unambiguous.
- Deduplicate aggressively; avoid rule proliferation.
- Do not place cross-repo harness migration ideas in role rule files; stage them in `docs/coding-agent/skill-candidates.md` or `docs/coding-agent/skill-drafts/*.md`.
- Update last_updated when editing a rules file.
- Treat `docs/coding-agent/rules/index.md` as the low-token routing file and bootstrap success marker.
- Treat `docs/coding-agent/rules/_lifecycle.json` as the machine-oriented lifecycle sidecar. Read it only for bootstrap, repair, schema migration, targeted refresh, source-drift diagnosis, or contradiction handling.
- Do not run full rule-suite bootstrap as a per-task ritual.

---

## Progressive disclosure (read only what you need)

If you need the required structure and sections of each rules file:
- Read references/rules-files.md

When adding or updating a repository reference document, read `references/rules-files.md` (the common.md entry under Required sections).

If you need to decide whether to bootstrap, repair, migrate, or refresh the rule suite:
- Read references/bootstrap-lifecycle.md

When filling the person's record of models or the machine's record of sessions, which setup writes into the person's own scope and never into a rule file, read `references/bootstrap-lifecycle.md` (Models Record; Sessions Record); where a repository still holds them from an earlier setup, the same reference (Records From An Earlier Setup).

If you need template content for a new or repaired rule suite:
- Read references/rule-suite-templates.md

If you need lifecycle sidecar shape or refresh-source guidance:
- Read references/lifecycle-sidecar.md

Before writing, merging, or materially revising any repository rule, read `references/rule-writing-style.md`.

When staging or updating a harness migration candidate, read `references/skill-candidates-file.md`.

If you want an optional helper to update last_updated reliably:
- Run scripts/update_last_updated.py
