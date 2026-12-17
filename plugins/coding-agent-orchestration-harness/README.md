# Coding Agent Orchestration Harness

This plugin provides a shared orchestration harness for GitHub Copilot, Claude Code, and Codex.

## Updating To 1.10.0

For an open design question, one Researcher can follow the evidence through to a recommendation. An independent Reviewer checks the direction against your request before dependent work begins. A failed prediction during ordinary work can reopen the choice. Clear changes keep their existing review path.

The run reports what it learned separately from what it delivered. Ending an investigation leaves an unmet goal open. Existing approvals, spending limits and audits still apply.

If you installed Codex agent profiles with the bootstrap, review any local edits and run it again with `--overwrite-agents` to update the profiles.

## Updating To 1.9.0

Ten things differ from versions before 1.9.0:

- The role definitions are shorter. Each says who the role serves and what it is for, points to the skill that holds its procedure, states the harness's defaults as defaults, and keeps as hard lines only what cannot be undone, what needs your consent, words a program reads, and what the model has been shown not to do unaided, with a few lines an accepted decision keeps. Codex agent profiles installed by an earlier version keep the old text until they are replaced; run the Codex bootstrap again with `--overwrite-agents`.
- A Worker decides and does what is inside the work it was given and can be undone, and says in its report what it did, instead of stopping for a ruling on each finding its acceptance criteria did not decide. What reaches beyond that work, such as a shared type, schema, boundary or contract, or a setup step whose output lands outside the task's files, goes to the Orchestrator when the Worker meets it. Before changing something others may use, the Worker finds out who uses it. A push, a publication, a message sent or a change to a remote service still waits for your consent, which reaches the Worker only through its assignment, and it makes no commit its assignment does not name.
- A limitation a session notices in what it builds is settled with a quick check where one would settle it: reading the code, running the case, searching for the consumer. Where checking is out of reach, the report says so once. The limitation becomes a check, fallback, test, comment or caution in the work only when it covers a case that arises, in ordinary use or as a recorded failure shows, and that nothing else covers. Where your engineering philosophy or rules ask for more protection, they govern.
- Reviews weigh what is present that should not be with the same standing as what is missing: a guard for a case that does not arise, or that something else already covers, is a finding. A finding that asks for something to be added names the case that arises; without one, nothing is added. A view asked of another model, as advice or as a review, asks what to cut as well as where the draft fails.
- Text that binds (a rule, a decision record, a brief, a plan's requirements) says what it is for and why, and leaves the cases it does not list to its reader. A rule a session writes into `docs/coding-agent/rules/` carries its reason and no list of exceptions. What the harness does by default is stated as a default; your explicit decision passes it, and a session may advise against it. The update rewrites no rule already in the repository.
- Forms keep every section, and one with nothing to say reads `None` instead of being left out or filled for the sake of filling. The plan template has no Open Questions section: an unknown research could not settle goes under Assumptions as unverified, with what it needs and from whom. A decision record's Rejected Alternatives and More Information say None rather than being omitted. Plans and records already in the repository stay as written.
- Reports change shape. The Reviewer's has no Strengths, Recommendations or Next Steps; each issue it finds says what would resolve it, and Issues Found and Questions for Orchestrator say None when empty. The Researcher's answers every section, a word where one has nothing, and closes with what could not be established and what it noticed beyond the question, in place of risks and up to five open questions. The Worker's summary and the Orchestrator's closing report say what could not be checked within reach, and the closing report's questions item reads none when there are none. The quality routing note carries no top risks or residual risk.
- An assignment a session sends carries what the sender knows and the receiver could not find, points at sources instead of restating them, and asks for no act that waits on someone's decision: it names that part of the work and whose decision it is.
- What good design means is stated once, as a default for every kind of work, code or not, in `engineering-quality-baselines/references/core-principles.md`: five qualities of the result, never a method, a named pattern or a measure. Each part has one job, and its name says it; someone who knows what the product is for and how the repository is laid out can predict where a thing is; one thing is changed in one place, and where copies are needed it is plain which is the source; the work holds the fewest ideas that fully do what was asked; and where things differ in who they are for, who may change them or how long they hold, a reader can tell which is which. The new parts of any work have them without your asking. Where your philosophy or rules speak to how your work is structured, stricter or looser, they govern. The gate on clear responsibility boundaries, written for layers of code, is gone with its Pass, At Risk and Fail grading, its levels of rigor and its output template: `references/architecture-gates.md` no longer exists, and the quality routing note and its stop condition carry no At Risk items.
- Where something that already exists keeps new work from having those qualities, how far putting it right reaches decides what happens (`orchestration-harness/references/lifecycle-gates.md`, Replan Procedure). Where it stays inside the work, it is put right and you are told in a line. Where it would reach beyond, the work is built around it, and the Worker's summary and the closing report say what was left and what putting it right would take. You are asked only where what you asked for cannot be done otherwise. A pause for your confirmation, on a change that is contract-shaped, cannot be undone or faces outward, holds back only the act asked about and what depends on it; other work goes on meanwhile, where before no further Worker was dispatched until you answered.

## Updating To 1.8.0

Two behaviours differ from versions before 1.8.0:

- A session with no role chosen is Counsel: in Claude Code wherever the plugin's settings load, and in Codex and GitHub Copilot in a repository where the harness's setup has written that default. For the Orchestrator, open the session as the Orchestrator: in Claude Code launch it with `claude --agent coding-agent-orchestration-harness:harness-orchestrator` or set `agent` in your own settings, either of which overrides the plugin's default; in GitHub Copilot select the `Orchestrator` agent in the Agent dropdown; in Codex invoke `$orchestration-harness` by name in the first message.
- The managed block in the Codex home (`~/.codex/AGENTS.md`) does not route coding requests to the Orchestrator: it gives a session no role and says how each role is chosen. A block written by an earlier version keeps routing them until it is replaced; run the Codex bootstrap again with `--user-instructions add` to replace it. For the Orchestrator in Codex, invoke `$orchestration-harness` by name in the first message.

A repository set up by an earlier version keeps its means to start and watch a session in `docs/coding-agent/rules/common.md`; the next refresh of its rule suite moves them to `docs/coding-agent/rules/sessions.md`, which only Counsel and the Orchestrator read.

## Runtime Paths

- Copilot agents: `agents/*.md`
- Claude agents: `claude/agents/*.md`
- Claude Code default agent: `settings.json`
- Codex inert templates: `codex/agent-templates/*.toml`
- Codex home instructions snippet: `codex/snippets/AGENTS.md`
- Default-role block that setup writes into a repository: `skills/rulebook/references/rule-suite-templates.md`
- Shared skills: `skills/`

Runtime adapters route to `skills/orchestration-harness/SKILL.md`, the canonical runtime workflow policy. The Counsel agents route to `skills/counsel/SKILL.md` instead and never load `orchestration-harness`.

## Role Map

Logical roles are stable; physical names vary by runtime.

| Logical role | Copilot | Claude | Codex |
|---|---|---|---|
| Orchestrator | Orchestrator | harness-orchestrator | main Codex thread following `$orchestration-harness` |
| Researcher | Researcher | harness-researcher | harness_researcher |
| Worker | Worker | harness-worker | harness_worker |
| Reviewer | Reviewer | harness-reviewer | harness_reviewer |
| Auditor | Auditor | harness-auditor | harness_auditor |
| Counsel | Counsel | harness-counsel | main Codex thread following `$counsel` |

Canonical reference: `skills/orchestration-harness/references/runtime-role-map.md`.

## Working through unknowns

Give the run a result or question, what it can decide and any limits. The [design cycle](skills/orchestration-harness/references/design-cycle.md) explains when the Researcher seeks independent evidence, how the Reviewer challenges a recommendation and when the run changes direction.

## Counsel Session

Counsel is a separate session from the Orchestrator: the owner opens it to discuss what the product does or should do, at the level of behaviour and decisions. It is never dispatched as a subagent, dispatches only the read-only Researcher, and does not read plans or diffs. It may do quick reads of code in service of the discussion; grounding that needs bulk code reading, and every check-up on the project's state, goes to a Researcher.

In Claude Code a session opened with no agent chosen is Counsel; in Codex and GitHub Copilot that default exists only in a repository where the harness's setup has written it. How a session gets either role in each runtime, and the limits of each way, is in `skills/orchestration-harness/references/runtime-role-map.md`, How A Session Gets Its Role. The Codex bootstrap installs no Counsel template.

## Key Skills

- `orchestration-harness`: canonical Orchestrator policy and hard gates.
- `counsel`: canonical Counsel session policy.
- `value-documents`: forms, locations and ownership of the value documents; the home of no role.
- `plan-format`: Task_X plan structure and waves.
- `subagent-strategy`: dispatch strategy and prompt checklists.
- `subagent-report-contract`: Worker YAML report contract.
- `wave-integration`: Orchestrator-owned Worker wave integration checklist.
- `runtime-adapter-contract`: runtime adapter maintenance rules.
- `playwright-e2e-evidence`: UI/E2E evidence shape.
- `git-workflow`: safe Git workflow.
- `rulebook`: repository rule updates.
- `improvement-loop`: post-correction handling.
- `workspace-troubleshooting`: systematic failure triage.
- `skills-maintenance`: first-party skill maintenance.

## Validators

Run these commands from this plugin directory (`plugins/coding-agent-orchestration-harness/` in the repository checkout). Test fixtures and the watcher self-check live outside the distributed plugin, under the repository's `tests/coding-agent-orchestration-harness/`:

```bash
python scripts/validate_harness_package.py
python scripts/run_validation_smoke_tests.py
python skills/plan-format/scripts/validate_plan.py --file ../../tests/coding-agent-orchestration-harness/fixtures/valid-plan.md --mode balanced
python skills/subagent-report-contract/scripts/validate_worker_report.py --file ../../tests/coding-agent-orchestration-harness/fixtures/valid-worker-report.yaml
```

Validation is contract-first: hard for structure and required evidence, flexible for exact prose and strategy.

## Codex Bootstrap

Codex agent templates are installed by:

```bash
python skills/codex-harness-bootstrap/scripts/install_codex_harness.py
```

Useful flags:

- `--scope user` installs into `~/.codex/agents/`.
- `--scope repo` installs into `.codex/agents/` under the selected repository.
- `--repo-root <path>` selects the target repository for repo scope.
- `--dry-run` previews writes/skips without writing files.
- `--check` compares installed files against source templates and requires the managed manifest for a successful check.
- `--verify` checks required installed files and the managed install manifest.
- `--overwrite-agents` replaces existing installed templates.
- `--user-instructions add|skip|ask` controls the user-scope `AGENTS.md` block.

Normal installs write `.coding-agent-orchestration-harness-install.json` in the target agents directory by default. Use `--no-write-manifest` only when manifest creation is intentionally unwanted.
