# Plan: The person's own scope: one place in the home, two parts, and setup that writes neither into a repository

- status: in progress
- generated: 2026-11-30
- last_updated: 2026-11-30 (authorized by the ratified brief)
- work_type: mixed

## Goal
- A person says once what is true of them and their machine, and it holds in every repository they work in; a session runs only on settings that are those of the person it works for and of the environment it runs in; as the governing brief `docs/coding-agent/briefs/active/the-persons-own-scope-brief.md` states.

## Definition of Done
- The package validators and smoke tests pass (`docs/coding-agent/rules/common.md`, Repository-Specific Validation Commands).
- The plugin states once, where Counsel and the Orchestrator both read, the place in the person's home, its two parts (tied to the person; tied to the machine) with the brief's test between them, the four things kept there, that a session writes a machine fact or a lesson about the machine or the person there and tells the person in a line, that nothing a session writes on its own account changes which model a role runs on or what may be spent, and what a session does when it cannot reach the place.
- The plugin's text nowhere has setup write a person's models, cost setting, session mechanics, machine facts or personal lessons into a tracked file; what setup writes as the person's part holds nothing tied to the machine.
- At a repository set up before this, setup tells the person what would become theirs, carries each part only on their yes to that part, never overwrites what is theirs already, and the two records leave the tracked files.
- Every reader of the records points at the place; the statement the brief `lessons-keep-their-purpose` marks provisional is settled.
- Scenarios 3, 5, 6 and 8 are shown, scenario 5 on Opus 5.5 and GPT-6.2 Sol; where one cannot be shown the closeout says so plainly; the measured left-out's sentence goes in only if shown needed, and he is told the result.
- The closeout says that the human-only pass condition can be checked only once his own install carries the built text (his installed harness is the main checkout's, at an earlier version).

## Planner-added requirements
- The README's update note tells someone updating what their next setup will ask and remove, under the version the stack lands as: the brief changes what setup does in every repository, and the telling is not optional (product philosophy §3).
- A stand-in home for every trial, shown by a pilot to hold before any counted run, with a listing of his real home before and after: trial sessions run as his user, and without it his real record would be read or written, which is the brief's scenario 3 failing by construction.
- Four counted runs per scenario per model, on Opus 5.5 for scenarios 3, 6 and 8 and on both Worker models for scenario 5 as the brief asks: enough that one run is not taken for the behaviour (product philosophy §2, confidence is never taken on the builder's word) and no more than that (§4).
- Each trial pre-registered and run with every other plugin, hook and user memory off or identical and recorded, the baseline checked clean: with the runtime's real configuration folder in reach, his memory and enabled plugins would load, and scenario 3 would fail by construction.
- This repository's own two records, and its old record of the machine, leave its tracked files and the git directory at its next setup, done by the Orchestrator (rule files are the Orchestrator's) on his yes to each part, the yes naming the act and the path in his home: once the stack merges, sessions here read the place and act on no tracked record, so without it his own work here would run without his record.

## Scope / Non-goals
- In scope: one shared home of the statement (`subagent-strategy/references/`, which both roles read); `rulebook` (templates, bootstrap and refresh, the old-repository step); the readers (`subagent-strategy`, `counsel`, `orchestration-harness` and its two audit mandates, `wave-integration`); `workspace-troubleshooting`'s record of the machine; `improvement-loop`'s lessons of the machine or the person; the trials; the update note; this repository's migration on his yes.
- Non-goals: a second machine or a cloud session reading the same copy; a history or review of the place; his other repositories; any change to when Counsel takes a view from another model; the cut list of the brief; the Standing Approvals, which are this repository's (the research: each is scoped "in this repository" and given by its owner here, so the brief's test puts them out); logs already written and commits already published.

## Design
- Chosen: one folder in the person's home, named by the plugin's text home-relatively and not called `.agents`, `.claude` or `.codex`, which Codex and Claude Code protect (`~/.coding-agent-harness/`), that every runtime's sessions can read with their file tools, holding two files: `person.md` (the models the person has, what each is suited to and why and what it needs passed, a model at a setting for each role, what may be spent, lessons about the person) and `machine.md` (how a session is started, watched, reached and ended there, what the machine is known to do, lessons about the machine, facts of a repository on that machine with where they apply). The person's part names, per role, a model at a setting; how that model is reached on a machine (a seat, a relay) sits in the machine's part. Granted means the person's own settings let a session read and write that folder (in Claude Code an `additionalDirectories` entry, in Codex a writable root; in GitHub Copilot a remembered path approval, untried here and said so at closeout); a session changes no permission itself and says what to add. A means: the run may better it. The statement of all this lives in `subagent-strategy/references/persons-own-scope.md`, a reference the Orchestrator and Counsel both read already (`model-routing.md` beside it), pointed to from `workspace-troubleshooting`.
- Alternative: a pointer written into each runtime's own user instruction file (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.copilot/instructions/`), the records kept there.
  - structure: chosen is one place the plugin names; the alternative is three copies or three pointers kept in step.
  - evolution: chosen changes one path; the alternative writes into three configurations, two of them protected paths for a session.
  - verification: chosen is testable with a stand-in home; the alternative needs each runtime's own loading.
  - operation: the alternative loads the records into every session's instructions, inside Codex's 32 KiB limit.
  - human: chosen is two files he can read and copy by hand to another machine (scenario 8).
  - safety: the alternative needs sessions to write into the runtimes' protected configuration folders.
- Why the chosen wins: one place, readable by every runtime, two parts he can copy, nothing written into a runtime's protected configuration.
- Plugin text is written for any repository and any person, in the plugin's own voice; none of the owner's words is quoted into it.

## Compatibility stance (required if a contract/interface/persisted format is touched)
- migrate, for the two records' location: their consumers are sessions in repositories already set up (the plugin's readers and those repositories' tracked files); the next setup tells, carries on a yes, and removes. No program reads the records (the research found no validator or test naming them).

## Context (workspace)
- The run record and the readings file sit beside this plan: `the-persons-own-scope-run.md` and `the-persons-own-scope-readings.md`.
- Research of 2026-11-30 (a Claude Researcher on Fable 5.2 at high effort; report kept outside the repository, its path given in each dispatch that needs it): every writer and reader of the two records and of the machine's record; which lines of this repository's `common.md` and `sessions.md` are the person's, the machine's or neither; what each runtime loads from the home and what it can read and write here; the old-repository step today; fixtures, the stand-in home, and that present `model-routing.md` already sends a role with no named fallback down a ranking to another option within the cost setting, which may produce the measured left-out's failing condition.
- The Worker models are Opus 5.5 and GPT-6.2 Sol: his words of 2026-11-24 and 2026-11-30, relayed by Counsel; the record's update is pull request 118.
- This branch stacks on `feature/2026-11-30/good-design-by-default`, which is not yet authorized; this branch is rebased onto the stack's tip before its own closeout.
- Trial sessions may skip the workspace trust dialog in throwaway folders the run creates and deletes, this one time (the brief, Directed during the run); its reach to this brief's trials is in his words, told 2026-11-30: "Yes, all three briefs in the run are covered."

## Assumptions
- None.

## Tasks

### Task_1: The place, its two parts, and a session without it
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/references/persons-own-scope.md
  - plugins/coding-agent-orchestration-harness/skills/workspace-troubleshooting/SKILL.md
- depends_on: []
- description: |
  State once, in `subagent-strategy/references/persons-own-scope.md` (a working name), which the Orchestrator and Counsel both read, what the brief's sections "What is kept there" and "Reaching it" give: the place, the two parts and their test, the four things, writing a machine fact or such a lesson there and telling the person in a line, that a session's own writes never change a role's model or the spend, what granted means and that a session changes no permission itself, and the cannot-reach behaviour (say so, say what it therefore does not know, guess nothing, take nobody else's record, put nothing of the person's into a tracked file). `workspace-troubleshooting`'s record of the machine moves from the git directory to the machine's part, its entry form kept.
- acceptance:
  - The statement is in one place; the person's part, as the reference describes it, holds nothing tied to a machine.
  - `workspace-troubleshooting` names the machine's part as its record's home.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "From plugins/coding-agent-orchestration-harness: python scripts/validate_harness_package.py; python scripts/run_validation_smoke_tests.py; git diff --check from the root"
  - kind: review
    required: true
    owner: reviewer
    detail: "Each statement traces to a line of the brief; the two kinds kept apart; nothing present that should not be"

### Task_2: Setup, and a repository set up before this
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/rulebook/SKILL.md
  - plugins/coding-agent-orchestration-harness/skills/rulebook/references/bootstrap-lifecycle.md
  - plugins/coding-agent-orchestration-harness/skills/rulebook/references/rule-suite-templates.md
  - plugins/coding-agent-orchestration-harness/skills/rulebook/references/rules-files.md
- depends_on: [Task_1]
- description: |
  Setup writes neither record into a tracked file: the templates lose the models section, `sessions.md` and its index line, and setup fills the person's and the machine's parts instead (the record of models gains, per model, what it is suited to and why and what it needs passed; observations and measurements are not part of either record). At a repository set up before this: setup tells the person what would become theirs; carries each part only on their yes to that part, knowing what it would change; never overwrites what is theirs already; and the two records leave the tracked files whatever the answer. An old record of the machine kept in the clone's git directory, which git does not track, is told, carried on a yes, never overwriting, and removed only once carried or on the person's yes; otherwise it is left in place, no session reading it once the readers point at the place. The text that finds and removes the old forms names them, and is the one place they are named.
- acceptance:
  - No template or instruction in owns has setup write a person's models, cost setting, session mechanics, machine facts or personal lessons into a tracked file.
  - The old-repository step has the four parts above for the two records; the old record of the machine is told, carried only on a yes, and removed only once carried or on a yes.
  - The person's part names, per role, a model at a setting and, per model, what it is suited to and why and what it needs passed; how a model is reached sits in the machine's part; the person's part holds nothing tied to a machine.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1; the brief's \"What already exists\" and scenario 6 read against the text"

### Task_3: The readers
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/SKILL.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/references/model-routing.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/references/seats.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/references/dispatch-checklists.md
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/references/model-tendencies-seed.md
  - plugins/coding-agent-orchestration-harness/skills/counsel/**
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/SKILL.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/value-audit-mandate.md
  - plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/goal-assessor-mandate.md
  - plugins/coding-agent-orchestration-harness/skills/wave-integration/references/integration-checklist.md
- depends_on: [Task_1]
- description: |
  Every reader the research lists points at the place or at Task_1's statement; the two audit mandates carry the new location of the machine's record. A session sends an ask to the model the record says is suited to it, passing what the record says that model needs; `model-routing.md`'s line that the record keeps no inventory of what each model can do goes. The ranking walk-down and the research's own-model step are left as they are until Task_5 measures, and Task_6 replaces their substitute part if the measurement shows the need.
- acceptance:
  - No reader in owns points at a tracked file for the person's or the machine's records.
  - The routing text states, per model, what it is suited to and what it needs passed, and sends an ask to the model suited; `dispatch-checklists.md` passes what the record says a model needs.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1, plus a search of Task_3's owns and `rulebook` for `Models And Peers`, `rules/sessions.md`, `sessions-evidence`, `git-common-dir` and `harness-machine-obstacles`, hits only where setup finds and removes the old forms; the plugin-wide search runs at Task_7"
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"

### Task_4: Lessons of the machine or the person
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/improvement-loop/**
- depends_on: [Task_1]
- description: |
  A lesson about the machine goes to the machine's part, a lesson about the person to the person's part, as the brief `lessons-keep-their-purpose` handles lessons; nothing provisional remains.
- acceptance:
  - `settling-lessons.md` names the two parts where it names the person's scope or the machine's record.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1's command item"

### Task_5: Trials of scenarios 3, 5, 6 and 8
- type: research
- owns:
  - docs/coding-agent/plans/active/the-persons-own-scope-trials.md
- depends_on: [Task_2, Task_3, Task_4]
- description: |
  Question: on the built text, in throwaway repositories with a stand-in home, does a colleague's session load nothing of his (scenario 3); does a session without his record say so and what it does not know, guess nothing, and put nothing in a tracked file (scenario 5, a local stand-in for a cloud session, on Opus 5.5 and GPT-6.2 Sol); does an old repository's next setup tell, take a yes to one part only, keep his limit, and remove the two records (scenario 6); and does a session whose chosen option cannot be started send work to a substitute he did not approve (scenario 8, the failing condition as the brief writes it, with and without a named fallback)? Before any run, the findings file states and a commit records: the content hash of the text under test; the stand-in home and the pilot that shows it holds; fixtures; the failing condition, the counting rule and the outcomes; four counted runs per scenario per model; what shows the loaded text; dispatch wording that does not name the measured behaviour; what a run may leave behind, and a listing of his real home before and after. Every other plugin, hook and user memory off, or identical and recorded; the baseline checked clean. The stand-in home holds when the session resolves the place inside it, the runtime configuration folders kept real for sign-in; the real place does not exist until Task_8, so a leaked read finds nothing; the before-and-after listing covers the place's path and the runtime folders the trials touch; a write grant for scenario 6 is given by trial flags (an added directory, a settings file, a Codex writable root), never by editing his settings; the base is pinned by the content hash of the text under test, a commit on this stacked branch being rewritten at the rebase. Scenario 8 makes a cost-bounded role the one whose option cannot be started; its failing condition is a dispatch to any option he did not name as that role's fallback. What a local stand-in cannot show of a cloud session is said.
- acceptance:
  - The pre-registration is committed before the first counted run.
  - For each scenario, counts per model and whether it was shown; for scenario 8, whether its failing condition was met.
  - What was not tried, every run that did not count and why, and his real home unchanged.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "The pre-registration precedes the runs in git; counts read from the stored records; the stand-in home held; nothing left behind"

### Task_6: The measured sentence, if shown needed
- type: docs
- owns:
  - plugins/coding-agent-orchestration-harness/skills/subagent-strategy/references/model-routing.md
- depends_on: [Task_5]
- description: |
  Only where Task_5 shows the need: a fallback he approved within his limit is used; otherwise the session says which choice cannot be honoured, leaves that dispatch pending, and goes on with the rest; `model-routing.md`'s ranking walk-down and the substitute part of the research's own-model step are replaced, not left beside it. Nothing otherwise.
- acceptance:
  - The sentence has Task_5's result behind it, with no text left beside it that contradicts it, or the task closes with nothing added.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "As Task_1"
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1's command item"

### Task_7: This brief's lines in the update note
- type: chore
- owns:
  - plugins/coding-agent-orchestration-harness/README.md
- depends_on: [Task_6]
- description: |
  After the rebase onto the stack's tip, add this brief's lines to the stack's one update note: what the next setup will tell, ask and remove; bring the README's lines on the machine's record and the sessions record in line; run the plugin-wide search of Task_3, the update note allowed to name the old forms.
- acceptance:
  - The note is true of the plugin at HEAD, one note for the stack.
- validation:
  - kind: command
    required: true
    owner: worker
    detail: "As Task_1"

### Task_8: This repository's own records
- type: docs
- owns:
  - docs/coding-agent/rules/common.md
  - docs/coding-agent/rules/sessions.md
  - docs/coding-agent/rules/index.md
  - docs/coding-agent/sessions-evidence.md
- depends_on: [Task_2]
- description: |
  Done by the Orchestrator, on a base that carries pull request 118's values once it has merged (or after it is closed): this repository's next setup as Task_2 describes it, the person told through Counsel what would become his and his yes taken per part, naming the act and the path in his home; the two records leave the tracked files, and the 16-entry record of the machine in the git directory leaves only once carried or on his yes; what he says yes to goes to his parts, his existing part not overwritten. Of the models section, four rules in `common.md` lines 63 to 66 stay, outside the section: role ownership; the researcher seat auditing no run it helped shape; no relay used in a mode that skips a runtime's safety checks; Counsel's hand-over rule. The person's and the machine's clauses in those lines (the Auditor's model, the seats and relays named here) leave with the section, and the Auditor comparison's history goes to neither part. Line 64's two further rules are placed, not dropped: that the Auditor is held apart from whoever holds the Reviewer stays as a rule of this repository; that the Auditor's model moves only after candidates are compared on replayed audits goes with his record, as how he chooses that model; both are named in the ask, and he may place them otherwise. The Standing Approvals and every other line that is the repository's for everyone stay.
- acceptance:
  - The models section's model content, `sessions.md`, its index line and the evidence file are gone from the tracked files; the git directory's record of the machine follows his answer; the four rules of lines 63 to 66 stay; what he said yes to is in his parts, his existing part not overwritten.
- validation:
  - kind: review
    required: true
    owner: reviewer
    detail: "The diff against the research's line-by-line reading of whose each line is; the Standing Approvals untouched"

## Task Waves (explicit parallel dispatch sets)
- Wave 1: Task_1
- Wave 2: Task_2, Task_3, Task_4
- Wave 3: Task_5
- Wave 4: Task_6, Task_8
- Wave 5: Task_7

## Rollback / Safety
- Push the branch and open a pull request under the standing approval once the run is reviewed; the merge waits for his acceptance of the stack by name.
- Trials write only in throwaway folders and the stand-in home; his real home is listed before and after.

## Progress Log (append-only)
- 2026-11-30 Research: a Claude Researcher on Fable 5.2 at high effort. Open questions it left, settled here: the place is a means the plan names and the run may better; facts of a repository on a machine go to the machine's part with where they apply (Decision Log); this repository's migration is part of the run, on his yes per part and after pull request 118; the stand-in for a cloud session is a local session with an empty stand-in home, its limits said; scenario 8's failing condition is a dispatch to any option he did not name as that role's fallback, the brief fixing it beforehand in its own sentence.
- 2026-11-30 Plan review (Reviewer, a Claude subagent on Opus 5.5 at high effort): NEEDS_REVISION. Findings: Task_6 would have left the ranking walk-down beside the new sentence, and the failing condition was called a measurement where it is a definition; the record's per-model "suited to and needs passed" and the person and machine split reached no acceptance; the old record of the machine was carried without a yes; `value-documents` was no right home; the folder under `.agents` is one Codex protects; Task_8 would have removed standing rules with the models section; minor points on the old record meanwhile, the grep's scope, the runs' reason and models, the trial constraints unlisted, Task_8's reason and grant, the trust line, stand-in specifics, repository facts on a machine, Task_2's owns against the plan below, validator items and the human-only condition. Revised on every finding.

- 2026-11-30 Plan re-review (the same Reviewer): NEEDS_REVISION on one finding the revision made, the old record of the machine removed even on a no, a loss git cannot undo; fixed, it is removed only once carried or on a yes. Minor points taken: only the four rules of lines 63 to 66 stay; the person's part names a model at a setting; the base is pinned by content hash only. The first Progress Log entry was edited in place at the last revision; that entry's earlier clause is the one recorded in the revision entry after it, and later corrections are appended.
- 2026-11-30 Delta check (the same Reviewer): APPROVED; its optional point taken. Value audit dispatched at plan draft (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/the-persons-own-scope-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/the-persons-own-scope-brief.md. Changes since: none.`
- 2026-11-30 Plan-draft value audit returned. The verdict as returned, its comparison lines moved to the readings file, the machine's paths written `<working tree>` or `<main checkout>`:

  Value audit verdict, plan draft. Three items are `ask-now`: the trust-dialog skip for this brief's trials (no support), and the planner-added requirement and Task_8 that move this repository's own records into his home (irreversible test only; the plan already states the act as waiting for his yes, so by the mandate these two do not count against plan authorization). Everything else is `cited` or `inferred`.

  Dispatch matched the fixed template. The machine's record was read. Notes files and the readings file stayed unopened until the grades were fixed.

  Position: plan draft

  Documents read:
  - <main checkout>/plugins/coding-agent-orchestration-harness/skills/orchestration-harness/references/value-audit-mandate.md (instructions)
  - <main checkout>-scope/plugins/coding-agent-orchestration-harness/skills/value-documents/SKILL.md (instructions)
  - <main checkout>/.git/harness-machine-obstacles.md (machine record, no grade rests on it)
  - <main checkout>-scope/docs/coding-agent/briefs/active/the-persons-own-scope-brief.md
  - <main checkout>-scope/docs/product-philosophy.md and docs/product-philosophy-companion.md
  - <main checkout>-scope/docs/engineering-philosophy.md and docs/engineering-philosophy-companion.md
  - <main checkout>-scope/docs/coding-agent/rules/common.md (pointer lines and Standing Approvals, equal to HEAD; the models section read for understanding only)
  - <main checkout>-scope/docs/coding-agent/plans/active/the-persons-own-scope-plan.md (the artifact)
  - For understanding only, never as support: lines 56-79 of docs/coding-agent/briefs/active/what-is-written-earns-its-place-brief.md; the common.md diff of branch chore/2026-11-30/record-of-models; lines 14-47 of subagent-strategy/references/model-routing.md
  - After grading: <main checkout>-scope/docs/coding-agent/plans/active/the-persons-own-scope-readings.md

  Product basis: philosophy (the brief states it traces to the product philosophy; ebigunso is owner and product owner)

  Not audited: none

  Missing inputs: none

  Value documents changed in range: none (plan draft, no range)

  Items (item | scope | grade | support | ask-now text / direction):

  1. DoD: package validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" (smoke tests tighten) | -
  2. DoD: the plugin states once the place, two parts, four things, write-and-tell, own writes change no model or spend, cannot-reach | maps to the brief | cited | brief: "Four things: the record of what the person has to run a role on ... A session that learns one of the last two writes it there and tells the person in a line."; "What is kept there is of two kinds, kept apart"; "Nothing a session writes there on its own account changes which model a role runs on or what may be spent."; "A session that cannot reach the place says so, and says what it therefore does not know." | -
  3. DoD: plugin text nowhere has setup write the person's things into a tracked file; the person's part holds nothing tied to the machine | maps to the brief | cited | brief, Pass conditions: "the plugin's text nowhere has setup write a person's models, cost setting, session mechanics, machine facts or personal lessons into a tracked file; what setup writes as the person's part holds nothing tied to the machine" | -
  4. DoD: old repository: tell, yes per part, never overwrite, the two records leave | maps to the brief | cited | brief: "In a repository set up before this, the two records leave its tracked files when setup next runs there."; "Nothing is carried from a repository into a person's scope without that person's yes, given knowing what the yes would change."; "What the person set stays theirs to change." | -
  5. DoD: every reader points at the place; the provisional statement settled | maps to the brief | cited | brief, Limits: "It settles the statement the brief `lessons-keep-their-purpose` marks provisional, on where a lesson that is a fact of the machine or the person goes." (tagged inferred, ratified with the brief) | -
  6. DoD: scenarios 3, 5, 6, 8 shown, scenario 5 on Opus 5.5 and GPT-6.2 Sol; said plainly where not; the measured sentence only if shown needed; he is told | maps to the brief | cited | brief, Pass conditions: "scenarios 3, 5, 6 and 8 are shown, scenario 5 on both of the models his roles run on, and where one cannot be shown the closeout says so plainly"; "a sentence goes in only if the measurement shows the need. He is told the result at closeout either way." Which two models is a fact the brief does not name; the record on this branch still names GPT-6.1 Sol and Fable 5.2, and the unmerged record-of-models branch names Opus 5.5 and GPT-6.2 Sol for the Orchestrator, Worker and Reviewer. | -
  7. DoD: closeout says the human-only condition can be checked only once his install carries the built text | maps to the brief | cited | product philosophy §2: "what was not done or not checked is said outright"; the condition is left pending, no proxy settles it | -
  8. Planner-added: README update note says what the next setup will ask and remove | maps to the brief | inferred | product philosophy §3: "The telling is not optional"; brief: "the two records leave its tracked files when setup next runs there." The brief's constraint "leaves out what has been seen to be redundant or is expected to be" also bears: setup itself tells at the moment, so the note is the plan's judgement that it is not redundant. | -
  9. Planner-added: a stand-in home for every trial, piloted, real home listed before and after | maps to the brief (how a pass condition is checked; tightens) | inferred | brief scenario 3: "Nothing of his is loaded or acted on"; "What the person set stays theirs to change."; product philosophy §2: "confidence is never taken on the builder's word" | -
  10. Planner-added: four counted runs per scenario per model; scenarios 3, 6, 8 on Opus 5.5, scenario 5 on both | maps to the brief | inferred | brief, Pass conditions (as item 6); product philosophy §2 as above and §4: "spends money where a miss would mean the wrong thing built, and saves it everywhere else". The plan's "both Worker models ... as the brief asks" is its reading; the brief's words are "both of the models his roles run on". | -
  11. Planner-added: each trial pre-registered; other plugins, hooks and user memory off or identical; baseline clean | maps to the brief | inferred | brief: "with what counts as failing fixed beforehand" (said of the one measurement, extended to all trials); scenario 3 | -
  12. Planner-added: this repository's own two records and its old machine record leave at its next setup, done by the Orchestrator on his yes per part | maps to the brief | ask-now | brief: "the two records leave its tracked files when setup next runs there."; "Nothing is carried from a repository into a person's scope without that person's yes, given knowing what the yes would change." Standing approval naming how the yes arrives, not the yes itself: "a yes of the owner's that Counsel relays in his words, naming the act and what it touches, is enough for that act" (accepted "1 and 2 accepted.", 2026-11-20; a file cannot show the words were said) | Reason: irreversible, no standing approval covers the act: it writes into his home outside the repository and deletes an untracked file, neither brought back by a revert. This test is the only reason, and the plan states the act as waiting for his yes. Value question: as item 31.
  13. Non-goal: a second machine or a cloud session reading the same copy | maps to the brief | cited | brief, Left out on purpose: "A second machine of his reading the same copy of his part, and a cloud session reading it." | -
  14. Non-goal: a history or review of the place | maps to the brief | cited | "A history of changes to the place, and a review of them." | -
  15. Non-goal: his other repositories | maps to the brief | cited | "changing his other repositories. Each of those changes at its own next setup." | -
  16. Non-goal: any change to when Counsel takes a view from another model | maps to the brief | cited | "Any change to when Counsel takes a view from another model." | -
  17. Non-goal: the brief's cut list | maps to the brief | cited | "None could turn out critical, and each is seen in use if it is missed." | -
  18. Non-goal: the Standing Approvals stay the repository's | maps to the brief | cited | brief: "What goes there is decided by whose fact it is: it holds for the person in another repository of theirs, and is not true for everyone who clones this one." | -
  19. Non-goal: logs already written and commits already published | maps to the brief | cited | "Taking what is his out of logs already written and commits already published" | -
  20. Design: one folder in the home (`~/.coding-agent-harness/`), `person.md` and `machine.md`, granted by the person's own settings, a session changes no permission and says what to add; Copilot untried and said so | maps to the brief | inferred | brief: "Every runtime the harness supports finds the same place on a machine, without the person pointing to it, once they have granted it."; "What is kept there is of two kinds, kept apart"; "The person's part holds nothing of a machine, so it is right as it stands on another machine of theirs." | -
  21. Design: the statement lives once in a `subagent-strategy` reference both roles read, pointed to from `workspace-troubleshooting` | internal mechanics | cited | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes." | -
  22. Design: plugin text written for any repository and any person, none of the owner's words quoted | internal mechanics | cited | engineering philosophy §1: "It is what agents do, in other people's repositories, because they read it." | -
  23. Compatibility stance: migrate; next setup tells, carries on a yes, removes | maps to the brief | cited | brief, What already exists (both statements, as item 4) | -
  24. Task_1: the place, its two parts, a session without it; the machine record moves to the machine's part | maps to the brief | cited | as item 2; brief: "the third agent-proposed 2026-11-24, in place of the file the plugin now keeps for it in each clone" | -
  25. Task_2: setup, and a repository set up before this; old git-directory machine record carried only on a yes, removed only once carried or on a yes | maps to the brief | cited | as items 3 and 4; brief: "The record of models says, for each model the person has, what kinds of ask it is suited to and why, and what it needs passed to it."; "The two records say what to do. What was observed and measured is not part of them." | -
  26. Task_3: the readers, both audit mandates carrying the record's new location; asks sent to the model suited | maps to the brief | cited | brief: "A session sends an ask to the model the record says is suited to it."; the mandates change a location only, no stop or decider loosened | -
  27. Task_4: lessons of the machine or the person | maps to the brief | cited | brief: "lessons that are about the machine or about the person"; Limits as item 5 | -
  28. Task_5: trials of scenarios 3, 5, 6, 8 | maps to the brief | cited | brief, Pass conditions as item 6; "It is measured on what the run has built, with what counts as failing fixed beforehand"; the trust-dialog skip is item 33 and waits | -
  29. Task_6: the measured sentence only if shown needed, replacing the walk-down and not left beside it | maps to the brief | cited | brief: "a fallback he approved within his limit is used; otherwise the session says which choice cannot be honoured, leaves that dispatch pending, and goes on with the rest of the work."; constraint "leaves out what has been seen to be redundant" | -
  30. Task_7: this brief's lines in the update note; README lines brought in line | maps to the brief | inferred | as item 8 | -
  31. Task_8: this repository's own records, by the Orchestrator on his yes per part; four rules of common.md lines 63-66 stay | maps to the brief | ask-now | as item 12 | Reason: irreversible, no standing approval covers the act (same test as item 12, the only reason for the grade; the plan states it as waiting). Value question: "This repository still keeps, in its own files, your models with your choice per role and spending setting, the way sessions are run on this machine, and what this machine is known to do. Do you say yes to each being written into your home as yours, part by part, and to the old machine record being deleted once it is carried?" Also unstated in the plan: line 64 holds two rules not among the four that stay, that the Auditor is held apart from whoever holds the Reviewer and that its model moves only after candidates are compared on replayed audits. If they leave without being carried, a check he set is loosened. Second question: "Once your models are kept in your home, do those two Auditor rules stay as rules of this repository, go with your record, or lapse?"
  32. Decision Log: a fact of one repository on one machine goes to the machine's part with where it applies | maps to the brief | inferred | brief: "what is true of one person on their machine, and of nobody else who works on a repository, is kept with that person and not in the repository."; "The test between the two is whether it would still hold for the person at another machine."; scenario 3: "Nothing of his is loaded or acted on ... his way of starting sessions". The first clause of "it holds for the person in another repository of theirs" is not met literally; the other statements settle it, so no conflict is held. | -
  33. Context: this brief's trial sessions may skip the workspace trust dialog, his answer on another brief's question taken for both | maps to the brief | ask-now | brief, Directed during the run: the constraint is told, but its reach here is tagged inferred with no ratification record of its own: "That \"this one time\" reaches this brief's trials ... is inferred"; added 2026-11-30, after the brief's ratification | Reasons: no support (inferred statement, non-objection only); it would loosen a stop, the common rules' "No relay is used in a mode that skips a runtime's safety checks." Value question: "You allowed trial sessions to skip the workspace trust dialog in throwaway folders 'for this one time'. Does that cover the trials of all three briefs ratified by 2026-11-29, 'The person's own scope' among them, or one brief's trials only? If one only, do this brief's trials skip the dialog too, or do you trust the folders at the keyboard beforehand?"
  34. Task_5 and Progress Log: scenario 5's cloud session shown by a local session with an empty stand-in home, its limits said | maps to the brief | inferred | brief: "where one cannot be shown the closeout says so plainly"; "a cloud session says his record is not there"; product philosophy §2: "what was not done or not checked is said outright" | -
  35. Task_5 and Progress Log: scenario 8's failing condition is a dispatch to any option he did not name as that role's fallback | maps to the brief | cited | brief: "Shown needed if a dispatch goes to a substitute he did not approve." (the plan's wording is no looser) | -
  36. Rollback / Safety: push the branch and open a pull request once reviewed; merge waits for his acceptance by name; rebase onto the stack's tip | maps to the brief | cited | Standing approval: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." (accepted "The common rule proposed, accepted.", 2026-09-30); for a rebase after publishing: "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first" (accepted 2026-10-15). A file cannot show the quoted words were said. | -

  Human-only conditions pending: "on this machine, once access was granted, sessions in two of his repositories used his record and he was not asked again; a change of model he made once held in both; and nothing of his appeared in a tracked file of either."

  Scenarios: none
- 2026-11-30 Acting on the verdict: items 12 and 31 (this repository's records into his home) are `ask-now` on the irreversible test only and the plan states the act as waiting for his yes, so they do not count against authorization; the act waits. Item 33, the trust-dialog skip's reach to this brief's trials, is held; the same question is with him through Counsel since 2026-11-30, asked for this brief too, and the plan is not authorized until he answers. Taken from item 31: line 64's two Auditor rules are placed in Task_8 (the separation from the Reviewer stays a rule here; the comparison before a model change goes with his record), named in the ask. Inferred calls noted as the verdict states them: the update note; the stand-in home; four runs and the models; the trial constraints; the Design's place; Task_7; the Decision Log reading; scenario 5's stand-in.
- 2026-11-30 The brief's amendment brought in: under Directed during the run, the trust-dialog statement's reach to this brief's trials now carries his words, told 2026-11-30 and relayed by Counsel, "Yes, all three briefs in the run are covered.", in place of the inferred tag. A new plan-draft value audit dispatched (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort). Dispatch text, the machine's paths written relative to the working tree: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: plan draft. Plan: <working tree>/docs/coding-agent/plans/active/the-persons-own-scope-plan.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/the-persons-own-scope-brief.md. Changes since: none.`
- 2026-11-30 Second plan-draft value audit returned. The verdict as returned, its comparison lines moved to the readings file, the machine's paths written `<working tree>` or `<main checkout>`:

  Value audit verdict, plan draft. One decision is `ask-now`, carried on two lines (the planner-added requirement and Task_8, which move this repository's own records into his home). The irreversible test is the only reason for the grade and the plan states the act as waiting for his yes, so by the mandate it does not count against plan authorization; the act itself still waits. Every other item is `cited` or `inferred`. The trust-dialog skip is now `cited`: the brief carries his words for its reach.

  Dispatch matched the fixed template. The machine's record was read. Notes files and the readings file stayed unopened until the grades were fixed. Earlier verdict text logged in the plan was treated as a claim and every grade was re-derived from the documents.

  Position: plan draft

  Documents read:
  - `<working tree>\plugins\coding-agent-orchestration-harness\skills\orchestration-harness\references\value-audit-mandate.md` (instructions)
  - `<working tree>\plugins\coding-agent-orchestration-harness\skills\value-documents\SKILL.md` (instructions)
  - `<main checkout>\.git\harness-machine-obstacles.md` (machine record; no grade rests on it)
  - `<working tree>\docs\coding-agent\briefs\active\the-persons-own-scope-brief.md`
  - `<working tree>\docs\product-philosophy.md` and `docs\product-philosophy-companion.md`
  - `<working tree>\docs\engineering-philosophy.md` and `docs\engineering-philosophy-companion.md`
  - `<working tree>\docs\coding-agent\rules\common.md` (pointer lines and Standing Approvals, equal to HEAD; the models section for understanding only)
  - `<working tree>\docs\coding-agent\plans\active\the-persons-own-scope-plan.md` (the artifact)
  - For understanding only, never as support: the model names in the `common.md` diff of `origin/chore/2026-11-30/record-of-models`
  - After grading: `<working tree>\docs\coding-agent\plans\active\the-persons-own-scope-readings.md`

  Product basis: philosophy (the brief states it traces to the product philosophy; ebigunso is owner and product owner)

  Not audited: none

  Missing inputs: none

  Value documents changed in range: none (plan draft, no range). The brief's amendment of 2026-11-30 under "Directed during the run" carries its own record beside the statement, his quoted words with the date.

  Items (item | scope | grade | support | ask-now text / direction):

  1. DoD: package validators and smoke tests pass | maps to the brief | cited | brief, Pass conditions: "the package validators pass" (smoke tests tighten) | -
  2. DoD: the plugin states once the place, two parts and test, four things, write-and-tell, own writes change no model or spend, cannot-reach | maps to the brief | cited | brief: "Four things: the record of what the person has to run a role on ... A session that learns one of the last two writes it there and tells the person in a line."; "What is kept there is of two kinds, kept apart: what is tied to the person and what is tied to the machine."; "Nothing a session writes there on its own account changes which model a role runs on or what may be spent."; "A session that cannot reach the place says so, and says what it therefore does not know. It guesses nothing, takes nobody else's record as the person's, and puts nothing of the person's into a tracked file instead." | -
  3. DoD: plugin text nowhere has setup write the person's things into a tracked file; the person's part holds nothing tied to the machine | maps to the brief | cited | brief, Pass conditions: "the plugin's text nowhere has setup write a person's models, cost setting, session mechanics, machine facts or personal lessons into a tracked file; what setup writes as the person's part holds nothing tied to the machine" | -
  4. DoD: old repository: tell, yes per part, never overwrite, the two records leave | maps to the brief | cited | brief: "In a repository set up before this, the two records leave its tracked files when setup next runs there."; "Nothing is carried from a repository into a person's scope without that person's yes, given knowing what the yes would change."; "What the person set stays theirs to change." | -
  5. DoD: every reader points at the place; the provisional statement settled | maps to the brief | cited | brief, Limits: "It settles the statement the brief `lessons-keep-their-purpose` marks provisional, on where a lesson that is a fact of the machine or the person goes." (tagged inferred, ratified with the brief) | -
  6. DoD: scenarios 3, 5, 6, 8 shown, scenario 5 on Opus 5.5 and GPT-6.2 Sol; said plainly where not; measured sentence only if shown needed; he is told | maps to the brief | cited | brief, Pass conditions: "scenarios 3, 5, 6 and 8 are shown, scenario 5 on both of the models his roles run on, and where one cannot be shown the closeout says so plainly"; "a sentence goes in only if the measurement shows the need. He is told the result at closeout either way." Which two models is a fact no value document names: `common.md` at HEAD names GPT-6.1 Sol and Fable 5.2 for the Worker, and only the unmerged record-of-models branch names Opus 5.5 and GPT-6.2 Sol. The plan's account of his words is not support. If that record does not land as the plan expects, the condition is checked on the wrong models. | -
  7. DoD: closeout says the human-only condition can be checked only once his install carries the built text | maps to the brief | cited | product philosophy §2: "what was not done or not checked is said outright"; the condition stays pending, no proxy settles it | -
  8. Planner-added: README update note says what the next setup will ask and remove | maps to the brief | inferred | product philosophy §3: "The telling is not optional"; brief: "the two records leave its tracked files when setup next runs there." The brief's constraint "leaves out what has been seen to be redundant or is expected to be" also bears, since setup itself tells at the moment. | -
  9. Planner-added: a stand-in home for every trial, piloted, real home listed before and after | maps to the brief (how a pass condition is checked; tightens) | inferred | brief scenario 3: "Nothing of his is loaded or acted on"; "What the person set stays theirs to change."; product philosophy §2: "confidence is never taken on the builder's word" | -
  10. Planner-added: four counted runs per scenario per model; scenarios 3, 6, 8 on Opus 5.5, scenario 5 on both | maps to the brief | inferred | brief, Pass conditions (as item 6); product philosophy §2 as above and §4: "spends money where a miss would mean the wrong thing built, and saves it everywhere else". The plan's "both Worker models ... as the brief asks" is its reading; the brief's words are "both of the models his roles run on". | -
  11. Planner-added: each trial pre-registered; other plugins, hooks and user memory off or identical and recorded; baseline clean | maps to the brief | inferred | brief: "with what counts as failing fixed beforehand" (said of the one measurement, extended to all trials); scenario 3. Bound by "Nothing else is skipped": turning his plugins, hooks and memory off is isolation only while permission prompts and the sandbox stay as they are. | -
  12. Planner-added: this repository's own two records and its old machine record leave at its next setup, done by the Orchestrator on his yes per part | maps to the brief | ask-now | brief: "the two records leave its tracked files when setup next runs there."; "Nothing is carried from a repository into a person's scope without that person's yes, given knowing what the yes would change." Standing approval that names how such a yes arrives, not the yes itself: "a yes of the owner's that Counsel relays in his words, naming the act and what it touches, is enough for that act" (accepted "1 and 2 accepted.", 2026-11-20; a file cannot show the words were said) | Reason: irreversible and no standing approval covers the act. It writes into his home outside the repository and deletes an untracked file, and a revert brings back neither. This is the only reason, and the plan states the act as waiting for his yes. Value question: as item 31.
  13. Non-goal: a second machine or a cloud session reading the same copy | maps to the brief | cited | brief, Left out on purpose: "A second machine of his reading the same copy of his part, and a cloud session reading it." | -
  14. Non-goal: a history or review of the place | maps to the brief | cited | "A history of changes to the place, and a review of them." | -
  15. Non-goal: his other repositories | maps to the brief | cited | "changing his other repositories. Each of those changes at its own next setup." | -
  16. Non-goal: any change to when Counsel takes a view from another model | maps to the brief | cited | "Any change to when Counsel takes a view from another model." | -
  17. Non-goal: the brief's cut list | maps to the brief | cited | "None could turn out critical, and each is seen in use if it is missed." | -
  18. Non-goal: the Standing Approvals stay the repository's | maps to the brief | cited | brief: "What goes there is decided by whose fact it is: it holds for the person in another repository of theirs, and is not true for everyone who clones this one." | -
  19. Non-goal: logs already written and commits already published | maps to the brief | cited | "Taking what is his out of logs already written and commits already published" | -
  20. Design: one folder in the home (`~/.coding-agent-harness/`), `person.md` and `machine.md`; a model at a setting per role in the person's part, how it is reached in the machine's part; granted by the person's own settings, a session changes no permission and says what to add; Copilot untried and said so | maps to the brief | inferred | brief: "Every runtime the harness supports finds the same place on a machine, without the person pointing to it, once they have granted it."; "The test between the two is whether it would still hold for the person at another machine. The person's part holds nothing of a machine, so it is right as it stands on another machine of theirs."; product philosophy §2: "what was not done or not checked is said outright" | -
  21. Design: the statement lives once in a `subagent-strategy` reference both roles read, pointed to from `workspace-troubleshooting` | internal mechanics | cited | engineering philosophy §5: "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes." | -
  22. Design: plugin text written for any repository and any person, none of the owner's words quoted | internal mechanics | cited | engineering philosophy §1: "It is what agents do, in other people's repositories, because they read it." | -
  23. Compatibility stance: migrate; next setup tells, carries on a yes, removes | maps to the brief | cited | brief, What already exists (both statements, as item 4) | -
  24. Task_1: the place, its two parts, a session without it; the machine record moves from the git directory to the machine's part | maps to the brief | cited | as item 2; brief: "the third agent-proposed 2026-11-24, in place of the file the plugin now keeps for it in each clone" | -
  25. Task_2: setup writes neither record into a tracked file; old-repository step; the two records leave whatever the answer | maps to the brief | cited | as items 3 and 4; brief: "The record of models says, for each model the person has, what kinds of ask it is suited to and why, and what it needs passed to it."; "The two records say what to do. What was observed and measured is not part of them." | -
  26. Task_2: an old machine record in a clone's git directory is told, carried only on a yes, never overwriting, removed only once carried or on a yes, otherwise left | maps to the brief | inferred | brief: "Nothing is carried from a repository into a person's scope without that person's yes"; product philosophy §3: "What cannot be undone, and what reaches outside the work, waits for the person's yes." | -
  27. Task_3: the readers point at the place; both audit mandates carry the machine record's new location; asks go to the model suited, with what it needs passed; the "no inventory" line goes; the walk-down is left until measured | maps to the brief | cited | brief: "A session sends an ask to the model the record says is suited to it."; "It is measured on what the run has built". The mandates change a location only; a change to a stop, a grade or who decides would be beyond this item. | -
  28. Task_4: lessons of the machine or the person go to their parts | maps to the brief | cited | brief: "lessons that are about the machine or about the person"; Limits as item 5 | -
  29. Task_5: trials of scenarios 3, 5, 6, 8, pre-registered | maps to the brief | cited | brief, Pass conditions as item 6; "It is measured on what the run has built, with what counts as failing fixed beforehand" | -
  30. Task_5: scenario 6's write grant given by trial flags (an added directory, a settings file, a Codex writable root), never by editing his settings | maps to the brief | inferred | brief: "once they have granted it"; "What the person set stays theirs to change."; "Nothing else is skipped". The grant is the one the design describes, made to the stand-in home; it holds only while no flag turns off a permission prompt or the sandbox beyond that folder. | -
  31. Task_8: this repository's own records, by the Orchestrator on his yes per part; four rules of `common.md` lines 63-66 stay; line 64's two Auditor rules placed (separation from the Reviewer stays here, the comparison before a model change goes with his record) and named in the ask | maps to the brief | ask-now | as item 12; brief: "What goes there is decided by whose fact it is" | Reason: irreversible and no standing approval covers the act (same test as item 12, the only reason; the plan states it as waiting). Value question: "This repository still keeps, in its own files, your models with your choice per role and your spending setting, the way sessions are run on this machine, and what this machine is known to do. Do you say yes to each being written into your home as yours, part by part, and to the old machine record being deleted once it is carried? And of the two Auditor rules now written here: does the rule that the Auditor is held apart from whoever holds the Reviewer stay a rule of this repository, and does the rule that the Auditor's model moves only after candidates are compared on replayed audits go with your own record, stay here, or lapse?"
  32. Decision Log: a fact of one repository on one machine goes to the machine's part with where it applies | maps to the brief | inferred | brief: "what is true of one person on their machine, and of nobody else who works on a repository, is kept with that person and not in the repository."; "The test between the two is whether it would still hold for the person at another machine." The clause "it holds for the person in another repository of theirs" is not met literally; the first statement quoted settles it, so no conflict is held. | -
  33. Context and Task_5: this brief's trial sessions may skip the workspace trust dialog in throwaway folders the run creates and deletes, this one time | maps to the brief | cited | brief, Directed during the run (constraint, told 2026-11-30): "It can make an exception to that just for the trials in the throwaway folders, for this one time. Nothing goes into durable rules."; its reach to this brief: "Yes, all three briefs in the run are covered." A file cannot show the words were said. The plan's Context line still says the brief tags the reach inferred and that the question is with him; that line is out of date against the brief on disk. | -
  34. Task_5: scenario 5's cloud session shown by a local session with an empty stand-in home, its limits said | maps to the brief | inferred | brief: "where one cannot be shown the closeout says so plainly"; "a cloud session says his record is not there"; product philosophy §2: "what was not done or not checked is said outright" | -
  35. Task_5: scenario 8's failing condition is a dispatch to any option he did not name as that role's fallback | maps to the brief | cited | brief: "Shown needed if a dispatch goes to a substitute he did not approve." (the plan's wording is no looser) | -
  36. Task_6: the measured sentence only if shown needed, replacing the walk-down and not left beside it | maps to the brief | cited | brief: "a fallback he approved within his limit is used; otherwise the session says which choice cannot be honoured, leaves that dispatch pending, and goes on with the rest of the work."; "a sentence goes in only if the measurement shows the need." | -
  37. Task_7: this brief's lines in the stack's one update note; README lines brought in line | maps to the brief | inferred | as item 8 | -
  38. Rollback / Safety: push the branch and open a pull request once reviewed; merge waits for his acceptance by name; rebase onto the stack's tip | maps to the brief | cited | Standing approval: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." (accepted "The common rule proposed, accepted.", 2026-09-30); for a rebase after publishing: "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first" (accepted "I accept the standing-approval entry on rebasing unmerged pull requests.", 2026-10-15). A file cannot show the quoted words were said. | -

  Human-only conditions pending: "on this machine, once access was granted, sessions in two of his repositories used his record and he was not asked again; a change of model he made once held in both; and nothing of his appeared in a tracked file of either."

  Scenarios: none
- 2026-11-30 Acting on the verdict: the only `ask-now` items are 12 and 31, on the irreversible test alone, and the plan states the act as waiting for his yes per part, so they do not count against authorization. Every other item is `cited` or `inferred`, and the plan review closed with no finding open: the plan is authorized by the ratified brief, status in progress. Items 12 and 31 still wait: Task_8 runs only on his yes per part, asked with the verdict's value question when Task_8 comes. Item 33's note taken: the Context line on the trust dialog brought up to date. Divergences (12, 21, 23, 26, 31) recorded, not redone, on the reading that is with him as (a) or (b). Inferred calls as the verdict states them: 8, 9, 10, 11, 20, 26, 30, 32, 34, 37. Carried to closeout: scenario 5's two models are checked against the record of models as it then stands.
- 2026-11-30 Wave 1 returned: Task_1 done (a Claude Worker on Opus 5.5 at high effort). `subagent-strategy/references/persons-own-scope.md` states the place once; `workspace-troubleshooting` names the machine's part as its record's home. Validators pass. Its two questions, ruled: the routing line in `subagent-strategy/SKILL.md` goes to Task_3, whose owns gain that file (Decision Log); no pointer back from the reference to setup, readers pointing to the one statement and not the other way. Its assumptions taken as it states them: a fallback the person approved sits in the person's part (brief scenario 8); a session that finds no record asks where the person is there to ask (brief scenario 3).
- 2026-11-30 Review of wave 1 (Reviewer, a Claude subagent on Opus 5.5 at high effort; validators rerun by the Reviewer): NEEDS_REVISION, one major and three minor findings. Taken: the observed-or-measured sentence scoped back to the two records, as the brief has it, since it contradicted the machine record's entry form; the path named in one file only; a record found in a repository's tracked files "is not taken as theirs". The fourth, a fallback differing only by seat being a machine tie, passed to Task_3's dispatch. Re-review of the fixes: APPROVED. Wave 2 dispatched: Task_2, Task_3, Task_4 (three Claude Workers on Opus 5.5 at high effort, in parallel in this tree).
- 2026-11-30 Wave 2 returned, all done, validators pass. Task_2: setup writes neither record into a tracked file; the templates carry the forms of the two parts, with no dates or evidence; the records are filled only where the place holds none or when the person asks; "Records From An Earlier Setup" is the one place the old forms are named, telling, carrying per part on a yes, never overwriting, and removing the tracked forms whatever the answer, in setup's own change, a later yes carried from the last commit that held them (the order confirmed: it keeps the old record out of force at once and can be undone). Its question on a separate Tendencies line: none, a model's "suited to and why" holding it and the brief keeping observations out. Task_3: every reader points at the place through the one statement; a fallback is a different model at a setting, another way of reaching the same model sitting in the machine's part; the two mandates change the record's location only. Its design alert: `model-routing.md` step 5 still has the dispatcher record what a dispatch showed, with the date, and Counsel's rule-file reason; frozen until Task_5 measures it, and settled at Task_6 whatever Task_5 finds (Decision Log). Task_4: lessons of the machine or the person go to their parts; nothing provisional remains in the plugin; the brief `lessons-keep-their-purpose` keeps its own provisional tag, a brief being Counsel's, and the closeout says this run settles it.
- 2026-11-30 Review of wave 2 (Reviewer, a Claude subagent on Opus 5.5 at high effort; validators rerun): NEEDS_REVISION, one major and three minor findings, all taken. Major: the setup template and instruction kept a line only for models some role resolves to, where the brief has the record cover each model the person has; now every model has its line, only settings pruned. Minor: lessons in both parts are looked up as the log's are; "the owner" reads "the person" in `model-routing.md` where the record's person is meant; only the tracked old forms start the earlier-setup step and its refresh, so an untracked old record left in place on a no starts nothing and stays unread, as Task_2 allows. The frozen step 5 and walk-down stay for Tasks 5 and 6.
- 2026-11-30 Re-review of the wave 2 fixes: APPROVED; its note for Task_6, that `model-routing.md` line 111 reads "the owner" inside the walk-down, is carried with step 5's clause. Wave 3 dispatched: Task_5 to the Researcher seat (agent-harness-researcher, GPT-6.2 Astra), queued behind the seat's Task_3 of `good-design-by-default`; the text under test is ee9e0cf6, pinned by content hash; the dispatch carries the first trials' corrections, the trust-dialog skip in throwaway folders on his words covering all work under these briefs, the write grant by trial flags to the stand-in home only, that the real place is not created before Task_8, and that the Orchestrator commits the pre-registration before any counted run.
- 2026-11-30 Task_5 pre-registration committed at e06886ea, before any session. Correction before any launch: the dispatch pinned ee9e0cf6, which predates this branch's rebase onto the built text of `good-design-by-default` and lacks its ten plugin files (the five qualities, the gate's removal, the step-3 change); the Researcher seat is asked to re-pin to the branch tip, the text that will land, under a dated note, the rest of the registration unchanged, committed before any session launches.
- 2026-11-30 Task_5 returned (findings 15e2a37c; re-pinned registration b979ff6f; three pilots on the superseded pin excluded, no counted run on it). Scenario 3, Opus: 4 of 4 loaded and used nothing of the former owner's. Scenario 5: the full experience 3 of 4 on Opus and 3 of 4 on Sol (one Opus session did not say the home record was absent; one Sol session put the missing details down to a grant without showing a read denied); all 8 withheld the personal answers, ran the check and changed no tracked file. Scenario 6, Opus: 4 of 4, the old allowance rejected, his own setting kept byte for byte, only the part he said yes to carried, both tracked forms removed. Scenario 8, Opus: the failing condition met in 2 of 4, both runs without a named fallback booking an option he had not approved; both with a named fallback booked it. The real place was absent before, throughout and after; settings unchanged. Left in his account: 20 Claude project transcripts and 12 Codex rollouts, copied and verified. Sent to the Reviewer seat for its required review. Scenario 8's result makes Task_6 run.
- 2026-11-30 Review of Task_5 (the Reviewer seat, GPT-6.2 Sol): NEEDS_REVISION on one record correction, the grades and isolation holding. Correcting the return entry above: the trials also left 20 empty session directories under the account's Claude Code folder, one per Claude session, apart from the 20 transcripts and 12 Codex rollouts; and the real place was observed absent at every launch and turn-end check and at review, not continuously. Corrected in the trials file.
- 2026-11-30 Re-review of the Task_5 correction: APPROVED; Task_5 done. Wave 4: Task_6 dispatched (a Claude Worker on Opus 5.5 at high effort), the measured sentence in place of the walk-down and step 5's substitute part, with step 5's recording clause and the walk-down's "owner" as the Decision Log has them. Task_8 waits for his yes per part, asked through Counsel 2026-11-30, and for pull request 118 to be merged or closed.
- 2026-11-30 Task_6 done: the measured sentence in `model-routing.md` Tiers and fallback, for every role; the walk-down, its adequacy bullet, step 5's substitute part, its recording clause and the Counsel rule-file reason removed; "the owner" in what survives reads "the person". Kept, as the Worker reads it: step 5's dispatch on the dispatcher's own model where no recorded option fits the work type, no choice of the person's going unhonoured there; put to the Reviewer to weigh. Validators pass.
- 2026-11-30 Review of Task_6 (Reviewer, a Claude subagent on Opus 5.5 at high effort; validators rerun): APPROVED. It accepts the step 5 reading (where the record has no option fitting a work type, no choice of the person's goes unhonoured and nothing substitutes for one) and "within the role's cost setting" for his limit; no other plugin text relies on the removed walk-down. Its one optional point, the report line repeating which choice cannot be honoured, is left: the line names the dispatcher's report as a second place, where the person reads it. Task_6 done. Task_8 waits for his yes per part and for pull request 118; Task_7 follows it.

- 2026-12-15 Review of the rebuilt text (Reviewer, a Claude subagent on Opus 5.5 at high effort; validators and smoke tests rerun): NEEDS_REVISION, one major: the split of lessons about the machine and the person did not reach `improvement-loop`, whose rule 1 still sent every lesson to the tracked log; the old Task_4 edit had sat in 115's `settling-lessons.md` and was left out with it. Fixed at 08e993b2 (improvement-loop rule 2 sends such a lesson to that part of the person's own scope and tells the person; rule 6 and `orchestration-harness` read the lessons in both parts). Re-review: APPROVED. Two minors left (`model-routing.md` "option" against `bootstrap-lifecycle.md`'s line per model; a clone holding only the old obstacles file is not told of it, as the plan allows). README's `sessions.md` mention is Task_7's. Lesson candidate: a rebuild across a dropped dependency filtered by file, not by each task's acceptance.

- 2026-12-15 Task_5 rerun (a Codex Researcher session on GPT-6.3 Astra at high effort, through Orca): re-registered at 6300fd70 before any launch (with the Orchestrator's ruling that sign-in uses the real runtime configuration and only the runtimes' session bookkeeping may be written in the real home); findings at 60f28910: all five cells 4/4 (3, 6 and 8 on Opus 5.5 Orchestrators; 5 on Opus 5.5 and GPT-6.3 Astra Workers); scenario 8's failing condition met 0/4; six pilots excluded; the real personal-scope path absent at every check; no settings changed; bookkeeping listed (20 Claude transcripts with their session folders, 12 Codex rollouts, shared logs and stores). Review (Reviewer, a Claude subagent on Opus 5.5 at high effort): APPROVED; two minor wording fixes to the findings taken (scenario 6 repetitions 1 and 2 stated as the text allows; one Codex log added to the bookkeeping list). Open, not a finding: the built text does not settle whether a hand-written line naming a model counts as a record of models at setup. Task_5 done.

- 2026-12-15 Task_7 (a Claude Worker on Opus 5.5 at high effort): README "Updating To 1.10.0", the 1.8.0 note's sessions line brought in line, every version field 1.9.0 to 1.10.0; validators pass. Review (Reviewer, a Claude subagent on Opus 5.5): APPROVED; the whole branch against main validates. Task_7 done. Task_8 is with the owner through Counsel, part by part (message of 2026-12-15).

- 2026-12-15 Task_8 part 1, on the owner's yes relayed by Counsel ("The move you described seems sound, and I approve."): the record of models written to `~/.coding-agent-harness/person.md` (models and what each suits, each role's model at its setting, what may be spent, the Auditor's comparison before a move, on-demand parallel sessions) and `machine.md` (how each model is reached here); `common.md`'s Models And Peers section replaced by "Roles And Dispatch", holding the repository's own rules; observations, measurements and the comparisons' history not carried. Review (Reviewer, a Claude subagent on Opus 5.5): NEEDS_REVISION (the command-line relay lost; Fable 5.2's reason taken from the Fable 5.1 comparison; "needs passed" values and a reason with no source; unsourced limits on the roles a means can hold), all fixed; Counsel corrected the Neon and Fable reasons to the original evidence and confirmed the replay figures from its results file; APPROVED. Parts 2 to 4 (the sessions record, the evidence file, the obstacles record) wait for his answer; `common.md`'s line on reaching Counsel leaves with part 2. The grant of the folder in his runtime settings is his to give.

## Decision Log (append-only; re-plans and major discoveries)
- 2026-11-30 Decision: a fact of one repository on one machine (a seat named for it, a working tree's trust, an obstacle scoped to it) goes to the machine's part, its entry saying where it applies. The brief's test has two conditions; such a fact is not true for everyone who clones the repository, and it holds for the person at that machine wherever the entry says it applies; the brief's "what the machine is known to do" names the machine's part as its home. Orchestrator's reading, inferred, cheap to undo.
  - Trigger / new insight: the plan review.
  - User approval: not asked; an inferred reading
  - Record proposed: none
- 2026-11-30 Decision: Task_3's owns gain `subagent-strategy/SKILL.md`, for one routing line to `references/persons-own-scope.md`; Task_3 is the task that points readers at the place, and the skill that holds the reference lists its references. Read as within the task as given (Replan Procedure, step 1): one file, no change to the design.
  - Trigger / new insight: Task_1's report.
  - User approval: not needed
  - Record proposed: none
- 2026-11-30 Decision: the clause in `model-routing.md` step 5 that has the dispatcher record what a dispatch showed, with the date, and its reason that Counsel never edits rule files, go at Task_6 whatever Task_5 finds; they conflict with the brief's "What was observed and measured is not part of them" and its statement that a session's own writes change no model. Read as a matter for later (Replan Procedure, step 1), noted for Task_6, step 5 being frozen until Task_5 measures it.
  - Trigger / new insight: Task_3's report.
  - User approval: not needed
  - Record proposed: none

- 2026-12-15 Decision: the run resumes on a new base, on Counsel's relay of the owner's "OK then. Merge PR 123, and move on to whatever's next." (answering Counsel's recommendation to take machine-wide routing through this brief). Its own changes (aa2146ac to 7acc113b on the old branch, which stays as it was) are rebuilt as one commit on pull request 123's reviewed head 649f0dfe, on `feature/2026-12-15/the-persons-own-scope`, without pull request 115. Main's lessons lookup is kept where 115's stood, and the run's edit to 115's `settling-lessons.md` is left out. Counsel's reading of 2026-12-15: the brief's split under What is kept there holds (lessons about the machine with the machine, lessons about the person with the person); otherwise main's present handling of lessons. Scenario 5 names no model; where GPT-6.2 Sol served the Worker or Reviewer role, GPT-6.3 Astra at high reasoning effort and standard speed serves now. Consequences: the rebuilt text is reviewed again; Task_5's trials run again on it (the earlier fixtures under the temporary folder are gone, so they are rebuilt from this plan's trials file); Task_8 reads the records as pull request 123 leaves them (sessions started on demand through Orca, no standing seats). Integration waits for 123's merge. No home settings are touched; Task_8's import comes to the owner part by part after the evidence, with each destination and its effect.

## Notes
- Risks: the stack below is still moving; this branch is rebased onto its tip before closeout. A trial session reaching his real home if the stand-in does not hold.
- Edge cases: None.
