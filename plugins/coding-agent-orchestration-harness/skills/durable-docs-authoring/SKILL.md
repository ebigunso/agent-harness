---
name: durable-docs-authoring
description: Authoring and restructuring rules for durable documentation and decision records (ADRs). Use when writing, revising, renaming, or restructuring a document meant to stay accurate over time, or when an ADR is being considered, proposed, or drafted, including when a plan, an older record, or an instruction directs one to be written. Not for code comments, commit messages, or transient notes.
---

# Skill: durable-docs-authoring

This skill prevents recurring structural defects in durable documentation: ambiguous terminology, mixed abstraction levels, stale time-relative language, flat emphasis, and misleading names.

A document is built to what good design means by default, stated once for every kind of work in `engineering-quality-baselines/references/core-principles.md#good-design-by-default`.

---

## Text that binds

Text that binds a later session or the person directing the work (a rule, a decision record, a brief, a plan's requirement, a skill, an agent definition) says what the thing is for and why, and leaves the case it does not list to its reader, who decides it from that purpose.

- A hard line is kept where something cannot be undone, where the person's consent is at stake, where a program reads the exact words, or where it has been shown that the model does not do the thing unaided.
- What the harness does by default is stated as a default. An explicit decision of the person directing the work passes; the most a session does is advise against it.
- A form keeps its sections. A section with nothing to say says so in a word and is not filled for the sake of filling, so that its reader can tell a judgement from a slip. In work on the harness, a section that has nothing to say in most uses is taken out of the form itself.

---

## Progressive disclosure

When this skill triggers, read the authoring rules and pre-finalization check before drafting or restructuring:
- Read references/authoring-rules.md

When deciding whether a decision meets the admission test for a decision record (ADR), proposing or drafting one, retiring or replacing one, or presenting one for acceptance: read references/adr.md. Run its admission test on every proposed record, including one a plan or an older record told you to write.
