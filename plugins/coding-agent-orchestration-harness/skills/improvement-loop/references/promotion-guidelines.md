# Promotion Guidelines (Lesson → Durable Prevention)

Use these rules to decide where prevention belongs.

## Promote to repo rules (`docs/coding-agent/rules/*.md`) when:
- the prevention is a behavior constraint or workflow guardrail
- it applies broadly within the repo
- it can be expressed as a short, testable rule

## Stage as a harness migration candidate when:
- the prevention is a reusable workflow or tool integration
- it benefits multiple repos/tasks
- the likely durable owner is a first-party harness skill, reference, agent adapter, validator, or ADR
- applying it immediately would require editing bundled plugin content

### How to stage harness migration candidates

- Stage the proposal in `docs/coding-agent/skill-candidates.md` using the Rulebook `plugins/coding-agent-orchestration-harness/skills/rulebook/references/skill-candidates-file.md` format.
- Use `docs/coding-agent/skill-drafts/*.md` when the candidate needs a fuller draft before a harness-maintenance pass.

Destination:
- `docs/coding-agent/skill-candidates.md`
- `docs/coding-agent/skill-drafts/*.md`, when useful

By default, edit bundled harness content only during an explicit harness-maintenance task.

## Create or route to a wrapper skill proposal when:
- the lesson may belong in a durable first-party governance skill rather than repo-local rules
- it would otherwise bloat Orchestrator instructions or repo rules
- the candidate needs a fuller draft before a harness-maintenance pass can decide ownership

## Promote to troubleshooting knowledge when:
- the lesson is about a recurring environment/tool failure
- it has a repeatable “symptom → cause → safe steps” structure
- it can live as a repo-local troubleshooting note or be staged as a harness migration candidate

## Not promoted here
- Only when value-level operation is on (`orchestration-harness/SKILL.md` Repository Rule Entry states the condition; otherwise this item does not apply): a result the owner rejects, or an inferred call the owner confirms, says what the owner wants and is a candidate amendment to the product philosophy or the engineering philosophy. It goes to Counsel in the closeout list (`orchestration-harness/references/completion-closeout.md`) and is never promoted into a repo rule or staged as a skill change. A harness defect behind it (a wrong stop, a skipped decision) is still a lesson and is promoted as above.

## Existing-text check (required per item)
- Before staging or scheduling any promotion item, read the target file and quote the closest existing line, stating the delta the item adds — no delta, no item.

## Severity heuristic
- If it caused broken output or wasted significant time → always record a lesson and propose prevention.
- If it repeats twice → promotion is required (repo rule, harness migration candidate, troubleshooting note, or accepted residual-risk record), not optional.
