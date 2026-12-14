# Rule Suite Bootstrap Lifecycle

## Full Suite

Bootstrap always creates all five rule files plus `_lifecycle.json`:

- `docs/coding-agent/rules/index.md`
- `docs/coding-agent/rules/common.md`
- `docs/coding-agent/rules/worker.md`
- `docs/coding-agent/rules/orchestrator.md`
- `docs/coding-agent/rules/reviewer.md`
- `docs/coding-agent/rules/_lifecycle.json`

## Write Order

1. `common.md`
2. `worker.md`
3. `orchestrator.md`
4. `reviewer.md`
5. `_lifecycle.json`
6. `index.md`

`index.md` is written last and acts as the success marker.

## Derived Validity

Do not rely on a stored status flag alone.

A rule suite is valid when:

- `index.md` exists;
- required files exist;
- `index.md` and role rule files share `suite_id`;
- `_lifecycle.json` exists;
- schema version matches the plugin-required schema;
- no relevant source drift or contradiction is known.

## Decision Records Detection And Placement

During full bootstrap, detect candidate decision-record conventions: `docs/decisions/`, `docs/adr/`, and `ADR-*` file globs — scoped to tracked paths only (`git ls-files`), since gitignored trees such as review worktrees or vendored sibling checkouts can carry another repository's ADRs and must never count as this repository's convention.

Record the resulting Decision Records line in `common.md` and always report what was recorded in the bootstrap output; a detected convention (outcome 1) is recorded without a confirmation step. Three outcomes:

1. Convention detected: point at it — `Decision records: follow <path>; match the existing ADRs' numbering and sections.`
2. No convention, placement approved: the Orchestrator copies the two drop-ins from `skills/durable-docs-authoring/references/` — `adr-template.md` to `docs/decisions/template.md` and `adr-repo-readme.md` to `docs/decisions/README.md` (track directories are created on the first ADR), and records the placement in the sidecar's `source_evidence`. The pointer then reads as outcome 1, at `docs/decisions/`.
3. No convention, placement declined: record the harness-default form — `Decision records: no repo convention — harness default template applies (durable-docs-authoring references/adr.md).` Re-offer placement only at rule-suite refresh, never per task.

Placement is a repository mutation and is gated on explicit user approval at bootstrap time.

At targeted refresh, verify the Decision Records line against tracked paths only (`git ls-files`, the same scope as bootstrap detection) and flag any contradiction (pointer to a missing convention, or an unrecorded tracked convention present) to the user.

A targeted refresh also brings `docs/decisions/template.md` up to date with the plugin's `adr-template.md` where setup placed it (outcome 2). Setup placed it when the sidecar's `source_evidence` records the placement or, for a suite bootstrapped before placements were recorded there, when the file's tracked history (`git log --follow`) shows it was added at bootstrap as the plugin's drop-in, together with the README. A convention recorded by detection (outcome 1) and a repository that declined placement (outcome 3) are not touched, and where neither source shows a placement the template is taken as the repository's own.

- The copy is the same as the plugin's template: nothing is done or reported.
- The copy differs, its history shows only setup's own writes, the placement and any earlier refresh, and the file as it stands now is the committed one, with nothing staged or unstaged against it (`git status --porcelain -- docs/decisions/template.md` prints nothing): replace it with the plugin's template. History shows where the file came from, not that its present content is still setup's, so both are needed, whether the placement is known from `source_evidence` or from history.
- The copy differs and anything else holds: its history shows any other change or does not tell, it carries a staged or unstaged edit, it is deleted or replaced locally, or where its present content came from cannot be established. Leave it as it is, show the user in the refresh output how it differs from the plugin's template, and replace it only on the user's word.

The README placed beside it is not refreshed: it states the layout and numbering the repository's existing records follow, and it holds none of the template's prompts. No record already written is changed. Report in the refresh output what was done to the copy: replaced, or left as edited with its differences shown.

## Philosophy Lines

At full bootstrap and at every targeted refresh, the Repository Reference Documents section of `common.md` holds exactly one line for each of the two philosophies, product and engineering, in one of the four forms `references/rules-files.md` gives. For each philosophy:

- An existing pointer line is left as it is. At refresh, a pointer whose file is gone or moved is flagged to the user and the line left unchanged; removing or repointing it is on the owner's word (`skills/value-documents/SKILL.md`).
- An existing awaiting line is left as it is, except that a file it names that is gone drops from it: the files that remain, even one alone, still await the person's word, and with none left it becomes the none-yet line.
- With neither a pointer line nor an awaiting line, look among tracked paths only (`git ls-files`, the same scope as decision-record detection) for a document that states, in whatever words, that it is this repository's product philosophy or its engineering philosophy and whose ratification is recorded, the owner's quoted words with a date, as `skills/value-documents/SKILL.md` requires of every philosophy: in its companion beside it (`<philosophy-stem>-companion.md`). This is how setup looks, not a form a philosophy must take. A file a none-yet line names as not the philosophy is never recorded or brought to the person again.
  - Exactly one such document, plainly this repository's own: record its pointer line without asking.
  - Exactly one, but it looks as if it may belong to something else in the repository: write the awaiting line naming it, not its pointer line and not the none-yet line, and bring it to the person in the report. Judge this from where the file sits and what the files around it are: a file inside a vendored project, an example or a test fixture may state what it is for that project rather than for this repository.
  - More than one, wherever each sits: record none and write the awaiting line naming every one, not the none-yet line, and bring them to the person in the report to pick.
  - None: write the none-yet line.
  - A none-yet line keeps naming any file the line it replaces named as not the philosophy.
- The person's objection to a pointer setup recorded replaces the line with the none-yet line naming that file. The person's word on an awaiting line replaces it: yes to one of its files, with that file's pointer line, and nothing is written about the others; no to all of them, with the none-yet line naming each.

Report, in the bootstrap or refresh output, line by line and only for a line this run wrote: a pointer line recorded, with its file; an awaiting line written, with each file it names, for a single file why it may belong to something else, and that the person's word decides: yes to one file records its pointer, no to all leaves the philosophy none yet and none of them is recorded or brought again; a none-yet line written, with what the philosophy gives and that it starts by opening a Counsel session. A none-yet or awaiting line that was already there is not reported again, so each is told once, when its line is first written. A pointer whose file is gone or moved is flagged in every refresh that finds it so, whether or not any line changed. Nothing else is reported as missing.

Setup never writes, drafts, starts, templates or offers a form for a philosophy's content, and infers none from the repository's code or documents: a philosophy comes only from discussion with the person entitled to state it.

## Models Record

Setup fills the person's record of options (`subagent-strategy/references/model-routing.md`, The record of options) in the person's part of their own scope (`subagent-strategy/references/persons-own-scope.md`), in the form `references/rule-suite-templates.md` (The Person's Part) gives, where that part holds no record of models yet, or when the person asks for theirs to be filled again, as when a model they have is released. The person is the one setup works for. Their confirmed record is theirs in every repository: setup in another repository, and a refresh of any rule suite, leaves it as it stands. Where setup cannot write the place, it does as that reference states for a session whose access falls short, and writes the record nowhere else.

- Options: what the runtime offers: the session's own model, each model its subagent mechanism can be dispatched on, each kind of peer seat a session can create here (Sessions Record, below), and any other relay the environment offers for sending work to a sub-agent, with the model it runs on and the role it can hold. A seat that happens to exist is not an option: the session that dispatches starts and ends what it sends work to. With each goes the setting it runs at, as `model-routing.md` (The record of options) defines a setting: the reasoning effort the runtime lets a dispatch choose for each model, and the reasoning effort a seat can be created at. Setup reads these from the runtime and the workspace. The person's part keeps of an option only its model and setting; how it is reached on this machine goes in the machine's part (Sessions Record).
  - Two settings of one model are two options where they differ in what the model can do for some role's work, or in cost; settings that differ in neither are one option. Setup makes the capability finding and the cost judgement for each of them. Every model the person has gets its line in the record, whether or not a role resolves to it; of a model's settings, the record lists apart only those some role resolves to or falls back to. Setup knows them by resolving each reason first (Resolutions, below) and then keeping, for each resolution, the setting it resolves to and the one it names for the unavailable case, where it names one. A setting no resolution keeps is not listed apart, though it differs.
  - Where the runtime gives neither the dispatch nor the creation of a seat a choice of setting, the machine's part states the setting the option runs at. A setting setup cannot read is recorded as not known, never inferred.
- Tendencies: for each family among the options, what the person states at the hold or their record already says; otherwise the seed's entry (`subagent-strategy/references/model-tendencies-seed.md`). A family neither covers is taken as not yet observed. They go into the record as part of why each model is suited to what it is.
- Capability for the work: before resolving the reasons, setup takes what each option can do for each role's work, a model at each setting it may run at taken as an option of its own, and what an ask to it must carry for it to do that work, from what is readily available: the runtime's or the provider's own statements of its models, and what the person's record already says. Where that is not readily available, setup researches it through the Researcher role. Where the person has no confirmed record, the research goes as `model-routing.md` (Choosing where research goes) sends it where no recorded option fits: a Researcher subagent on the session's own model, never by the unconfirmed record; otherwise it goes by their confirmed record. The research asks nothing of the person and is not one of the hold's questions, and it completes before the record is shown at the hold, so the record shown carries every line the research and the reasons resolve, the cost-bounded lines awaiting what the person states there. What it finds is written as each model's line, the kinds of ask it is suited to and why, which is that option's capability finding in `model-routing.md`, and what it needs passed; where and when it was found is not part of the record.
- Resolutions: each role's reason (`model-routing.md`, Reasons by role) resolved against the options, their tendencies and what each can do for the work, one per work type where the reason splits. Each resolution line names its model at its setting; it rests on that model's line, which is the model's at that setting and not at another. Cost is judged the same way, for the model at its setting and never once for the model. Each resolution also names one model at a setting the role goes to when its own is unavailable at the time a dispatch is due, its fallback. Setup names one for each role and work type wherever a different model is capable for that work and accepted by the role's cost setting, which does not bind a role with no cost ceiling: the next such option below the resolution in that work's fit ranking. Another setting of the same model is never named as its fallback, since when a model cannot be run its other settings usually cannot either; another seat or relay reaching the same model is no fallback either, and is listed beside the first in the machine's part. It writes that none is named only where no such model exists; the person may change the line at the hold, as any other. Where none is named, or the named one is itself unavailable, the rule in `model-routing.md` (Tiers and fallback) decides. A reason whose cost setting turns on what the environment runs on or on the allowance is resolved once the person has stated them and any limits their statement leaves out are researched (the hold below).

The record is held as Philosophy Lines holds an awaiting line: its status line says it awaits the person's word, the setup output brings it to them, and their word decides.

- Setup cannot observe what the environment runs on or the person's budget allowance. What the environment runs on is asked for as enough to judge a model's cost against: which subscription plan, with its usage limits as they know them, or how large a pay-as-you-go budget. It asks them for both at the hold, unless their record already holds what they stated, writes what they state, and infers neither. It then shows them the filled record, these lines included, and asks them to confirm it. These are the step's only questions: which model a role goes to is the reasons' to decide, and the person may change any line at the hold.
- Where their answer names the kind of plan or budget without its limits or size, setup researches the named plan's limits by the same route as the capability research (Capability for the work, above) before it resolves the cost-bounded lines, and asks them nothing further for it. It writes what it found on the Runs on line, kept apart from what they stated; where nothing can be found, the line says so and the walk's fallback for a budget whose limits are unknown (the Worker's reason, `model-routing.md`) applies. Once they have confirmed and the limits are researched, setup writes the cost-bounded lines and the model lines they resolve to or fall back to, and reports them; no second confirmation is asked, since which model a role goes to is the reasons' to decide and the person may change any line.
- A confirmation that names no allowance is valid: the record says none was stated, and the walk in the Worker's reason (`model-routing.md`) finds the cost-bounded options.
- Where the person's part holds no confirmed record, setup writes the filled record there with its status line awaiting their word, and nothing is dispatched on it until they confirm.
- Where it holds a confirmed record that the person has asked to be filled again, setup leaves it in force, shows the filled record as proposed, and writes it in place of the confirmed one only on their confirmation. The lines they stated carry over as they are and are shown for them to keep or change, while limits setup researched are researched again.
- On their confirmation the status line says the person confirmed it.

## Sessions Record

Setup fills the machine's record of sessions in the machine's part of the person's own scope (`subagent-strategy/references/persons-own-scope.md`), where that part holds none yet, or when the person asks for it to be found again: the means the machine has to start a session in a role with a first message and without a person, to start one on a named model and effort and see from outside what it runs on, to see from outside whether one is alive and whether it is working or waiting, to give a session it started a further message, and to end one. An Orchestrator session is started by them where one has to be, and a session starts and ends what it sends work to by them, so the harness's text names no tool, and a tool that changes its commands changes this record and nothing else. With it setup writes, for each model at a setting the person's part names, how it is reached on this machine, or that there is no means here to start it. Both go in the form `references/rule-suite-templates.md` (The Machine's Part) gives. A record already there is the machine's in every repository on it: setup in another repository, and a refresh of any rule suite, leaves it as it stands, adding only how to reach a model the person's part names and it does not. Where setup cannot write the place, it does as Models Record states.

- Setup finds them in the installed runtimes' and tools' own documentation and, where the workspace's rules allow a session to be started, by one trial that changes no file and is ended once seen. Each is written as an instruction: what to do and on what conditions, which are what must already be so for it to work and when a way must not be used. The record carries no date, no count, no observation and no list of what was not tried. A means setup cannot establish is never inferred and is not written as an instruction; the record says in one plain line, where a reader would look for it, that there is no such means here, since that is a condition on what to do.
- What was seen, how often, whether a means was observed or only documented, and what was not tried is no part of the record and is written into no file: the setup output tells it. What the runtime itself gives needs nothing installed and is recorded as found. Where a peer channel would add something the machine lacks, such as a message that reaches a session while it works, the report says so as an offer and setup installs nothing: software on a person's machine and a settings file in the project reach outside the work, so they wait for the person's yes.
- The record is not held for confirmation and carries no status line: it holds means found by trying and no choice of the person's, so it is in force as written, and the setup output tells the person in a line what was written.

## Records From An Earlier Setup

An earlier version of setup kept the person's and the machine's records in the repository. This section is the one place that names those forms:

- in `docs/coding-agent/rules/common.md`, the section Models And Peers In This Workspace, whose older form also held a Sessions line; older still, such a record in `docs/coding-agent/rules/orchestrator.md`;
- `docs/coding-agent/rules/sessions.md`, its line in `index.md`, and the evidence file it names, by default `docs/coding-agent/sessions-evidence.md`;
- untracked, the record of what the machine is known to do, `harness-machine-obstacles.md` in the directory `git rev-parse --git-common-dir` names.

Whenever setup runs in a repository whose tracked files hold any of them, and before it fills either record (the untracked record alone starts nothing):

- They are in force for nobody from then on: no session routes, dispatches or spends by them, and what the person's own scope holds, or its absence, decides as `subagent-strategy/references/persons-own-scope.md` states.
- Setup tells the person it works for what would become theirs, part by part: what would go into their part (the models, the choice per role and its fallback, what the environment runs on and what may be spent) and into the machine's part (the means of sessions, how each model is reached here, what the machine is known to do), and what each would change in what they already have there. Of the records of models and of sessions, what was observed or measured, and their dates, are not carried. A line in the section that is neither the person's nor the machine's by the reference's test, such as a rule that holds for everyone who works on the repository, is neither carried nor removed: it stays in `common.md` outside the section, and the setup output names it.
- Each part is carried only on the person's yes to that part, given knowing what it would change; a yes to one part carries nothing of the other. What is carried is written in the form `references/rule-suite-templates.md` gives, and an entry of what the machine is known to do in its own (`workspace-troubleshooting`, What this machine is known to do); a line of the person's or the machine's that the form has no place for is carried as it stands. A part not carried is filled as Models Record or Sessions Record states, where the person's own scope lacks it.
- What the person already has there stays as it stands: nothing of theirs is overwritten, and only what their part lacks is carried.
- The tracked forms leave the repository in setup's change, whatever the answer and whether or not it has come yet; a part the person says yes to later is carried from the last commit that held them.
- The untracked record is told as above, carried into the machine's part only on the person's yes, never overwriting an entry already there, and removed once carried or on the person's yes to removing it. Otherwise it is left where it is, and no session reads it.
- The setup output says what was told, what was carried, and what left the repository.

## Default Role Block

In Codex and GitHub Copilot a plugin install cannot give a session a role, so in those two the default is carried by the repository's own instructions: at full bootstrap and at every targeted refresh, setup writes the default-role block `references/rule-suite-templates.md` gives into the repository's instruction file for each, so that a session opened there with no role chosen is Counsel and says so. Whom this reaches and what was seen of it is `orchestration-harness/references/runtime-role-map.md` (How A Session Gets Its Role).

- Codex: `AGENTS.md` at the repository root, in the Codex form. GitHub Copilot: `.github/copilot-instructions.md`, in the Copilot form.
- The block is everything from its start marker to its end marker, both included. Where the file holds both markers, setup replaces the block with the current one; where it holds neither, setup adds the block at the end; where there is no file, setup creates it holding the block alone.
- Setup changes nothing outside the markers, because the rest of such a file is the repository's own. Where a file holds one marker without the other, setup writes nothing to it and reports it.
- The setup report names each file written and says what the block does there.

## Counsel Relay Admission

Before Counsel's relays are admitted, setup is asked for by the session's first message: Counsel starts the session that sets the repository up and says so in that first message, or the owner, by his own choice, opens the session and asks there. Once relays are admitted, a later refresh he directs reaches the session as any decision does. At full bootstrap, and again only at a targeted refresh, when Repository Reference Documents has no Counsel line, setup writes the standing approval that admits Counsel's relays into `common.md` as proposed and the report offers it: the entry `references/rule-suite-templates.md` gives, on the terms of `orchestration-harness/references/value-level-operation.md` (The Carrier, Standing Approvals), naming Counsel's identity by the convention `<repository>-counsel` or as the owner names it. It is an offer, not something reported missing. In a session Counsel started the report goes to Counsel and says what the session waits for and from whom, since nobody is at that session's window.

- The proposed entry goes under Standing Approvals in `common.md`, adding the section if it is absent, marked proposed and not in effect, and the Counsel line is not written with it. Writing it accepts nothing: it is there so that the owner reads the entry itself, and it admits no relay until it is in effect.
- The owner's answer, yes or no, is given in this session or, in a session whose first message says Counsel started it, arrives as Counsel's relay quoting the owner's words, by whatever way Counsel reaches this session (`orchestration-harness/references/value-level-operation.md`, The Carrier, the first relay). In any other session no relay is admitted before the entry, unless the owner has told this session directly to accept Counsel's relays. On the owner's yes, the entry takes its record in place of the mark, who gave it and the owner's words quoted with the date, and the Counsel line is written in Repository Reference Documents in the form `references/rules-files.md` gives. Both go in the same change, and the yes covers the commit that puts the entry in effect. Where the yes arrived by relay, a runtime's own safety check may refuse that change, and the session then does as The Carrier states for the first relay: the entry stays proposed and not in effect.
- The entry is in effect only when the quoted words accept the entry as it stands, with the identity it names, and once it is committed; a yes to something else, or to accepting relays in general before the entry was shown, does not accept it. Show the entry and ask again.
- Setup may commit what it wrote, the proposed entry included, as its own change under the `git-workflow` pre-commit gate (seen 2026-11-13: three setup sessions each committed the whole suite in their first turn, on a branch made under the gate). A proposed entry in a commit is still not in effect: the change that puts it in effect is the one that replaces the proposed mark with the owner's quoted words and the date and adds the Counsel line. The yes covers the entry and nothing else in the suite: a part that still awaits the owner's word, such as an awaiting philosophy line, stays unsettled though a commit holds it.
- The commit of that change passes the `git-workflow` pre-commit gate like any other, and accepting the entry waives nothing of it. Where the gate stops a commit on the branch the repository's work is based on, the commit goes on another branch and the report names it. The entry is then in effect only for sessions that read that branch (Standing Approvals), until it reaches the base branch by a merge the owner accepts, as any merge, or the owner waives the gate.
- On the owner's no, given in this session or relayed as above, the proposed entry is removed and the session says so; removing it puts nothing in effect. A relayed no acted on this way is untried (The Carrier, the first relay).
- The admission is recorded in `common.md` and nowhere else. A note the Orchestrator keeps for itself, in its runtime memory or any other file, is not a place the harness reads.

## Full Bootstrap Triggers

Run full bootstrap when:

- no valid `index.md` exists;
- required files are missing;
- `_lifecycle.json` is missing;
- `index.md` and role rule file suite IDs do not match;
- old skeleton-only files are present;
- manifest integrity cannot be established.

## Schema Migration Triggers

Run schema migration when:

- rule files exist, but schema version is older than plugin-required schema.

Schema migration should be targeted. For schema v2, add or refresh `reviewer.md` and lifecycle metadata without rediscovering the whole repository unless existing rules are also invalid.

## Targeted Refresh Triggers

Run targeted refresh when:

- the current task edits lifecycle refresh-source paths;
- source drift is detected through the sidecar;
- Worker, Reviewer, Researcher, CI, or user feedback contradicts existing rules;
- the repository's tracked files hold a record an earlier setup kept in them (Records From An Earlier Setup).

## Repair Triggers

Run repair when:

- required files or front matter are missing;
- `index.md` and role rule files disagree on `suite_id`;
- `index.md` points to missing required files;
- `_lifecycle.json` cannot be parsed or does not name the required files.

Repair should restore suite integrity with the least repository rediscovery needed.

## Runtime Fast Path

Do not run bootstrap as a per-task ritual.

For trivial tasks, skip rule-readiness checks unless the task directly edits rule files, CI, validation sources, build manifests, or agent instruction files.

For non-trivial tasks, read `index.md` only when repo rules are needed for planning, validation, review, or repository-specific constraints.

Read `_lifecycle.json` only for bootstrap, repair, schema migration, targeted refresh, source-drift diagnosis, or contradiction handling.
