# Dispatch Checklists (Subagent Calls)

Use these checklists to prevent vague or over-broad subagent prompts.

## Every dispatch
These hold for every Researcher, Worker and Reviewer dispatch, by whatever relay it goes, before the role's own list. An Auditor dispatch is its fixed template and nothing else.

- A dispatch is there so that whatever receives it can do the work from the dispatch and the files it names. So it:
  - says what the dispatcher knows and the receiver could not find: a decision reached in an exchange and written nowhere, a consumer beyond the receiver's reach, whose decision a part of the work is. Instinct goes wrong by writing "as before" or "the earlier finding", which only the dispatcher can read;
  - points at a source and does not restate it, so that what the source says is read by whoever has it open. A paraphrase of a record, a rule or the receiver's own definition puts the dispatcher's reading in place of the text, and a ruling on what a record holds is made by opening it, not from memory. Where the receiver cannot read a source, the dispatch carries the part that applies, as it does the machine's record below;
  - asks for no act that is to wait on someone's decision. A part of the work that is someone else's to decide is named, with whose it is, and left out of what is asked: a Worker asked for such an act tends to make it first and refer it afterwards.
- Work handed on part-way, to a replacement for a sub-agent that was lost or after a blocker, says where it stands, in the dispatch or in a file it names:
  - what the unit is for;
  - what is decided, and on whose word;
  - what is done, and at which revision;
  - what remains;
  - what is still open;
  - what may already have been done outside the repository.
- The hand-off is there so that whatever takes the work up neither repeats an act already performed nor undoes a decision already made. That the earlier messages are stored somewhere is not enough: a store of messages does not say which of them still hold.
- The dispatch names the machine's record of obstacles, or carries the entries that apply where what receives it cannot read the record (`workspace-troubleshooting`, What this machine is known to do). The Auditor's template carries no entry, because its mandate has the auditor read the record itself.
- Where the repository has a lessons log, the dispatch names the entries that bear on the task, or carries them where what receives it cannot read the log, as it does the machine's record (`improvement-loop/references/settling-lessons.md`).

## Researcher dispatch checklist
Include:
- Objective (one per invocation; split otherwise)
- Scope (what area/modules to inspect; what to ignore)
- Required deliverables (which sections must be filled)
- Sources to consult (repo rules + reference docs paths)
- Browser artifact rule: if browser exploration is used, name the selected provider and save evidence under the provider-defined artifact root
- Local-only browser rule (localhost/127.0.0.1 unless explicitly configured)
- For rule-suite bootstrap or refresh research, require read-only deliverables: existing suite status, inspected sources, validation mapping, agent instruction files, repo reference docs, safety boundaries, review hotspots, contradictions, suggested operation, and confidence.
- For forensic research (census or inventory work), require an auditable deliverable: complete census, file:line evidence for every claim, and explicit zero-hit reporting for anything searched but absent.

Optional (only if it materially steers decisions):
- Context / Rationale
  - why constraints exist
  - what risks/tradeoffs matter
  - what to ignore and why

## Worker dispatch checklist
Include:
- Task_X id, title, type
- owns (paths/globs)
  - For retire/delete tasks: run a repo-wide search for the retired name at plan time and put every referencing file — including scripts, validators, and manifests — into owns, or sequence against the task owning them
- depends_on
- acceptance criteria
- validation items (kind/required/owner/detail)
- Consumers of what the task touches that the dispatcher knows of and the Worker could not find (outside the repository, in another task's work); finding those it can find is the Worker's own, as its definition states.
- Escape hatch for surface-minimizing constraints: any constraint like "smallest possible diff" must state that preserving existing types, schemas, and boundaries outranks it — a workaround-shaped fix is surfaced, not forced through.
- When dispatching from a triage or audit table, re-baseline each listed item against the current file state first and mark pre-landed items verify-only — derived artifacts go stale the moment other work merges.
- For parallel authoring waves: confirm each dispatch prompt is spec-complete on its own — a Worker must not need a sibling task's output or an unstated convention to satisfy acceptance.
- Output contract: name `subagent-report-contract`. What it and the Worker's definition require, required validation included, is not repeated, except where the receiver does not load them.

Optional (only if it materially steers decisions):
- Context / Rationale
  - why this task is framed this way
  - compatibility constraints
  - why scope must remain narrow

## Reviewer dispatch checklist
Include:
- Review scope (one wave/phase)
- Objective + acceptance criteria
- List of changed files
- Required validation checklist (what is REQUIRED vs optional, and who owns it)
- If E2E/visual is required:
  - include the E2E spec (shape per playwright-e2e-evidence)
  - require evidence screenshots under the provider-defined artifact root
  - require console/network notes if specified
- When review-specific repository policy matters, include `docs/coding-agent/rules/reviewer.md` in the packet and name any relevant review hotspots from that file.
- For plan review, the packet is the inputs the Reviewer snippet (plan review) in `prompt-snippets.md` names; no changed-files list.

Optional (only if it materially steers decisions):
- Context / Rationale
  - why certain checks are required
  - risk areas to pay extra attention to
- Latent-risk routing hints:
  - relevant latent-risk category
  - plugin skill and conditional reference to use
  - one sentence explaining why the category applies

## Auditor dispatch checklist
The whole prompt is the Fixed Dispatch Template of `orchestration-harness/references/value-audit-mandate.md` or `orchestration-harness/references/goal-assessor-mandate.md`, with its fill-ins, and nothing else: no packet, no context, no optional items.
