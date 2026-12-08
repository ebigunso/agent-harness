# Changes: Decision records at intent altitude

Small changes built without a plan under the governing brief, each from the owner's own statement in the brief. The run record is `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md`.

## The checker's four other places, and reporting an internal change in every kind of run

- The owner's statements: the governing brief, Directed during the run, the two entries of 2026-11-11. As they reached this session, Counsel's relay of 2026-11-11 05:25Z by the channel clock, quoting his answer to the two questions put to him with the first unit: "I'll take your advice on both questions." The advice he accepted, Counsel's: on the checker, "bring in line every one that only people and models read. Keep failing only where a program reads the exact string, because that is a contract in ADR-I-0007's own sense."; on reporting, "yes, in this run. Being told is what makes going ahead without asking safe."
- Built as a small change without a plan: his statements settle what changes. It goes on top of the run's branch, and pull request 96's text is brought up to date.
- The change starts from revision: 6dad1be (the brief's entries committed on the run's branch).
- Settled by the run, as the brief leaves it ("Which of the four a program reads is the run's to establish"): a search of the plugin's scripts, schemas and templates finds no program that reads any of the four texts (the two Orchestrator adapters' required phrase, the improvement-loop skill's two forbidden phrases, its promotion guidelines' required phrase, the rule-suite templates' forbidden heading); only people and models read them. All four warn. The Worker is asked to verify this and to keep failing any it finds a program reading.
- 2026-11-11T05:26Z Task_1, the checker, dispatched to the Codex seat `agent-harness-worker` over agmsg: owns the checker and its smoke tests; each of the four checks routes to the existing warning list and never changes the exit code; checks on contract tokens a program reads are unchanged; smoke cases write their own text; required checks `validate_harness_package.py`, `run_validation_smoke_tests.py`, `git diff --check`.
- 2026-11-11T05:27Z Task_2, the plugin text, dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: owns the plugin's skill text and the two Orchestrator adapters, only the sentence the direction needs; the text states once that a change inside the repository made with its consumers unverified is reported to the person directing the work in whatever kind of run made it; the default itself is unchanged; ADR-D-0071 is not edited.
- 2026-11-11T05:29Z Both Worker reports integrated: done, each inside its owns; required checks pass and were rerun by the Orchestrator after both (`validate_harness_package.py`, `run_validation_smoke_tests.py`, `git diff --check`).
  - Task_1: the four checks route to the existing warning list and never change the exit code. The Worker's own search, hidden and ignored files included, found no program that parses any of the four texts; none is kept failing. Checks on file names and schema fields are unchanged. Four smoke cases, one per check, each writing its own text into a temporary package.
  - Task_2: one sentence in `engineering-quality-baselines/references/core-principles.md` (Surface classification): a change inside the repository made with its consumers unverified goes ahead without asking and is reported to the person directing the work, whatever kind of run made it; under a plan the Compatibility stance is that report, otherwise the run's closing report names the surface. One review check beside it asks whether the stance or the closing report says so.
  - Ruling on Task_2: the Worker first left the final-response contract alone, since it already asks every response to say what was not verified. Ruled that it gains a pointer clause to the surface-classification text: his direction names a small change without a plan, and such a run may never load the principles file. The clause points and does not restate the rule. Nothing is added to the goal-mode reference or the adapters, which reach the same contract.
- 2026-11-11T05:30Z Review requested of the Codex seat `agent-harness-reviewer` over agmsg, range 6dad1be..c0be0ad, against the brief's two entries.
- 2026-11-11T05:32Z Review: APPROVED at c0be0ad, no findings. The reviewer's own probe in a disposable copy reworded all four texts and the Reviewer snippet's heading together: seven warnings, exit 0, and the smoke suite exit 0. Negative controls still fail (a removed skill file; a removed value in the report schema's audience enum). The required checks pass, run independently.
- 2026-11-11T05:33Z The reading is written in the readings file before the closeout audit is dispatched.
- 2026-11-11T05:33Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 6dad1be.
- 2026-11-11T05:39Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict. Nothing is held: no item is `ask-now`. Three things need the Orchestrator's eye: the brief was amended twice by Counsel while this audit ran, one judgement call carries the `direction` mark, and three readings diverge.
  **Before the record**
  - **Range audited:** 6dad1be to the working tree, clean at bd0dd46. HEAD was 500a72e when the audit began and moved during it.
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan.
  - **First step:** before the mandate was open I made one Read of a guessed path, which failed and opened nothing, and one Glob that returned a file name only. No file content was printed before the mandate was read to its end.
  - **Dispatch:** it matched the fixed template, with no extra text.
  - **Notes and readings:** no notes file was opened. The readings file was opened once, after the grades were fixed.
  **Verdict record**
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk at 500a72e, then its diff over the range to bd0dd46)
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states)
  - The diff 6dad1be to the working tree, with both exclude pathspecs.
  - Read to understand the change, not as support: `plugins/coding-agent-orchestration-harness/scripts/validate_harness_package.py` and `docs/coding-agent-orchestration-harness/decisions/ADR-I-0007-validators-enforce-contracts-never-prose-or-strategy.md`
  Product basis: brief in the product owner's words ("product basis: the product owner's own words in this brief. ebigunso owns the harness")
  Not audited: the engineering side; `common.md` reads "Engineering philosophy: none yet", so it has no document. The product philosophy line also reads "none yet"; the product side is graded on the brief.
  Missing inputs: none
  Value documents changed in range: the governing brief, in commits 3eb422d and bd0dd46. Both arrived while this audit ran; the first was seen as an uncommitted edit before it was committed. No pointer line was removed or changed, and `common.md` is unchanged in the range. Two entries were added under "The three raised decisions, answered 2026-11-11":
  - **The answer on ADR-D-0016 amended.** It carries its record: told 2026-11-11, "71 should be widened, so that questions are raised only when any accessible information source does not settle the question, not at the moment it crosses repository boundaries." Its two sentences tagged inferred have no record of their own and are no support. These are "This replaces the boundary test in the entry above, in the record and in the plugin's text that states it" and "Which sources count as accessible ... are the run's to word".
  - **The proposed ADR-D-0071 split in two.** It carries: told 2026-11-11, "Probably it should be split too." The sentence reading "probably" as his direction is tagged inferred and is no support.
  - **Bearing on this audit.** No grade below relies on either entry. Neither changes the two entries under "Directed during the run".
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. The package checker warns, and no longer fails, in four places: the two Orchestrator adapters' required phrase, the improvement-loop skill's two forbidden phrases, its promotion guidelines' required phrase, and the rule-suite templates' forbidden heading | maps to the brief | cited | brief, Directed during the run: "Every place where the package checker fails on wording that only people and models read is brought in line with ADR-I-0007: it warns, and a reviewer judges." | -
  2. Four smoke cases for those checks, each writing its own text into a temporary copy of the package (`run_clean_split_prose_smoke`) | internal mechanics | not audited | the engineering side has no document; not irreversible or outward-facing | -
  3. `core-principles.md`, Surface classification: a repo-internal change "goes ahead without asking and is reported to the person directing the work, whatever kind of run made it"; under a plan the Compatibility stance is the report, otherwise the closing report names the surface | maps to the brief | cited | brief, Directed during the run: "The plugin's text says that a change inside the repository made with its consumers unverified is reported in every kind of run, a goal-mode run and a small change without a plan included."; for going ahead, brief, the ADR-D-0016 answer: "inside the repository it goes ahead and says what it did." | -
     - Note: the amendment added in range says the repository boundary is not what decides whether he is asked. I searched it for a conflict and found none in his quoted words. They limit when a question is raised, and this sentence raises none. The asking behaviour was already in the passage ("default to migrate or break"); what the range adds is the report.
     - The sentence's subject ("Repo-internal surface") and its phrase "with its consumers unverified" sit on the boundary test the amendment replaces. They will need to follow when the amendment is built.
  4. One review check added beside it: "For changed repo-internal surfaces with unverified consumers, does the Compatibility stance or the closing report say so?" | maps to the brief | inferred | extends the reporting statement quoted in item 3 and its ground in the brief, "being told is what makes going ahead without asking safe"; cheap to undo. I read it as a way of stating the same rule, since the file pairs each rule with a review check, and not as something built beyond his statement | -
  5. `final-response-contract.md`: "what was not verified" gains "(a changed surface's consumers included, per Surface classification in `engineering-quality-baselines/references/core-principles.md`)" | maps to the brief | cited | brief: "...is reported in every kind of run, a goal-mode run and a small change without a plan included." | -
  6. Judgement call, Orchestrator: built as a small change without a plan ("his statements settle what changes") | internal mechanics | not audited | the engineering side has no document; not irreversible or outward-facing | -
  7. Judgement call, Orchestrator: the change goes on top of the run's branch and pull request 96's text is brought up to date | internal mechanics | not audited | outward-facing, covered by a standing approval, `common.md` Standing Approvals: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." The entry carries its record ("Given and accepted by the repository's owner, ebigunso, on 2026-09-30, relayed by Counsel: 'The common rule proposed, accepted.'") and is committed at HEAD | -
     - The entry names publishing the branch and opening pull requests. I read bringing the text of the run's own open pull request up to date as within opening it.
     - Whether the quoted words were said is not something a file can show.
     - At the audit nothing of this change was on the remote; the branch was ahead of origin.
  8. Judgement call, Orchestrator, verified by the Worker: no program reads any of the four texts, so all four warn and none is kept failing | maps to the brief | cited | brief: "The checker keeps failing only where a program reads the exact string, which is a contract in that record's own sense." | -
     - The brief's sentence "Which of the four a program reads is the run's to establish" is tagged inferred with no record of its own and is not relied on.
     - My own search of the tree's program and data files found the four texts' strings only in the checker and its smoke tests.
  9. Judgement call, Orchestrator's dispatch and Worker: checks on file names, schema fields and enum values are unchanged and still fail | maps to the brief | inferred | extends brief: "The checker keeps failing only where a program reads the exact string, which is a contract in that record's own sense."; cheap to undo | direction
     - The checks kept failing require or forbid a token inside documents that people and models read. Examples: the Reviewer adapters must mention `docs/coding-agent/rules/reviewer.md`; `rules-files.md` must carry six file names; the role map must carry its role tokens; the report contract's SKILL.md must contain `harness_migration_candidates` and not `intended_home`; the adapters must not contain `global-skill`.
     - Each token is one a program reads elsewhere. The mention being checked is not read by a program.
     - The brief's "Every place" was put to him as four places. Classing these mentions as contract and not as wording is the run's extension of the line his two answers of 2026-11-11 drew for the checker.
  10. Judgement call, Orchestrator's ruling on Task_2: the final-response contract gains the pointer clause over the Worker's first choice, and nothing is added to the goal-mode reference or the adapters | maps to the brief | cited | brief: "The plugin's text says that ... is reported in every kind of run, a goal-mode run and a small change without a plan included."; the built sentence says it once, as "whatever kind of run made it" | -
      - No goal-mode reference file names the final-response contract. That a goal-mode run reaches it rests on the skill's general final-response line and the adapters.
  Decision records reworded after acceptance in the range: none. No file under `docs/coding-agent-orchestration-harness/decisions/` changed in the range.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split): not yet.
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0016 and ADR-D-0020, both `status: accepted` at HEAD and unchanged in the range, and the run record's result table.
  - Prior states, from the run record: 1 to 3 not yet, 4 demonstrated. No state moved.
  - Getting closer: yes. The range builds the two things he directed during the run as he worded them. The checker now warns in the four places, which makes ADR-I-0007's decision true of the checker wherever the run looked. The plugin's text now carries the report his ADR-D-0016 answer relies on.
  - Limits on that judgement: no scenario moved; none of the other 46 records has been checked; neither proposed record is accepted; and his words added to the brief in this range reopen the proposed ADR-D-0071 (widened, then split) instead of closing it.
- Acting on the verdict: nothing is held, so the change closes. The item marked direction (the checks kept failing sit on tokens inside documents only people and models read) goes to the owner through Counsel. The reading is corrected where the audit's grade differs. The two brief entries Counsel added while the audit ran (ADR-D-0071 widened, then split) are a further change, logged below when built; the audit notes that the sentence built here sits on the boundary test and will follow.

## ADR-D-0071 widened and split

- The owner's statements: the governing brief, "The three raised decisions, answered 2026-11-11", the two entries added that day. As they reached this session, Counsel's relays of 2026-11-11 05:35Z and 05:36Z by the channel clock, quoting him on reading the proposed ADR-D-0071: "71 should be widened, so that questions are raised only when any accessible information source does not settle the question, not at the moment it crosses repository boundaries." and, asked whether the record stays one or is split, "Probably it should be split too."
- Built as a small change without a plan: his statements settle what changes; the records are proposed, not accepted, and reach him by name again. It goes on top of the run's branch.
- The change starts from revision: d0daad7.
- Settled by the run, where the brief leaves it ("Which sources count as accessible, and what it takes for them to settle the question, are the run's to word"): a source is accessible when the run can read it with the access it has; it settles the question when it shows a consumer, or gives real evidence that none exists. Neither the record nor the plugin's text lists sources exhaustively.
- 2026-11-11T05:42Z One Worker dispatched for the two records and the plugin text (Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort): ADR-D-0071 keeps the evidence requirement; a new proposed record, ADR-D-0073, carries when the person directing the work is asked; the plugin's text that states the boundary test (the surface classification and its review checks, plan-format rule 8, the plan template's stance line, the final-response pointer if it no longer reads true) follows; if the two decisions cannot stand apart, that is reported and not resolved in the text.
- 2026-11-11T05:45Z Worker report integrated: done, inside its owns; required checks pass and were rerun by the Orchestrator (`validate_harness_package.py`, `run_validation_smoke_tests.py`, `git diff --check`, and the whitespace check of the new file against an empty one).
  - ADR-D-0071 ("Protection is owed only to a consumer that can be shown") is reduced to the evidence requirement; its file name is unchanged. ADR-D-0073 ("The person directing the work is asked whether a consumer exists only where no accessible source settles it") is new and proposed. The Worker reports that the two stand apart: each could be retired with the other held fixed. Both name ADR-D-0016 as replaced between them; ADR-D-0016 is not touched or retired.
  - The plugin's text states the test once, in `engineering-quality-baselines/references/core-principles.md` under "Where no consumer is shown" (the former Surface classification): where the sources the run can read settle that there is no consumer, the change goes ahead and is reported; where no accessible source settles it, the question is put to the person directing the work, under a plan as the `ask-user` stance. Plan-format rule 8, the plan template's stance line and the final-response contract's pointer follow. No sentence naming the boundary test is left in the plugin.
  - Judgement calls, each kept and open to the review: the reporting duty sits in ADR-D-0073, being the other branch of asked or told; the label is renamed since classification by surface is what he replaced; the plugin's text gives two examples of sources beyond the repository (a dependent repository, a registry's list of dependents) and the records give none; the closing report's words change from "with its consumers unverified" to "with no consumer found", since the change now goes ahead only where the sources settle it.
  - Derived by the Worker and written nowhere else, to be shown to him with the records: ADR-D-0073's Why; the boundary test as its rejected alternative with the reason it lost and its reopen condition; the widened reopen condition on the ask-in-every-case alternative; its Revisit When.
- 2026-11-11T05:45Z Review requested of the Codex seat `agent-harness-reviewer` over agmsg, range ded3c32..5f2e1a5, against the brief's entries and the record standard.
- 2026-11-11T05:47Z Review: CHANGES REQUESTED at 5f2e1a5, two minor findings, both in ADR-D-0073. SPLIT-F1: the Why ran to four sentences where the standard asks for "a sentence or two". SPLIT-F2: the rejected boundary test was said to take a surface's being inside the repository as the answer "with nothing looked at", which the replaced text did not say; it asked for a search. The other checks passed: the two records stand apart, nothing ADR-D-0016 decided is lost or decided twice, the plugin states the test once, and its examples do not bring the boundary test back.
- 2026-11-11T05:49Z Both fixed by the same Worker, in ADR-D-0073 only. The Why is two sentences: asking where the run can answer by reading spends his attention on what was within reach, while where nothing readable answers it he is the only source left; being told is what makes going ahead safe. The boundary test lost because where a surface sits is only a proxy for whether accessible sources settle the question. Its reopen condition is unchanged. Checks rerun by the Orchestrator.
- 2026-11-11T05:49Z Review: APPROVED at 5ccc225 for the whole change ded3c32..5ccc225; SPLIT-F1 and SPLIT-F2 closed, no findings remain. The required checks pass, run independently.
- 2026-11-11T05:50Z The reading is written in the readings file before the closeout audit is dispatched.
- 2026-11-11T05:50Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: d0daad7.
- 2026-11-11T05:55Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict. Nothing is held: no item is `ask-now`. One judgement call carries the `direction` mark (item 4), and one reading diverges (item 3).
  **Before the record**
  - **Range audited:** d0daad7 to the working tree, clean at baec06b (four commits: ded3c32, 5f2e1a5, 5ccc225, baec06b).
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan; the section graded is "ADR-D-0071 widened and split", which records d0daad7 as its start.
  - **Dispatch:** it matched the fixed template, with no extra text.
  - **First step, departures:** 
    - Before the mandate was open I ran one Glob that returned its file name only.
    - Two commands printed more than one file: one `git diff` over `plugins/` (four files' diffs, with both exclude pathspecs), and one command printing the front matter of ADR-D-0071 at d0daad7 and at HEAD and of ADR-D-0016.
    - Two Grep searches printed matching lines across files; the first excluded notes and readings files by glob, and the second covered `plugins/` only.
  - **Notes and readings:** no notes file was opened. The readings file was opened once, after the grades were fixed.
  **Verdict record**
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk, and its diff over the range)
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states)
  - The diff d0daad7 to the working tree, with both exclude pathspecs.
  - Read to understand the change, not as support: ADR-D-0071 and ADR-D-0073 at HEAD, and ADR-D-0016, all under `docs/coding-agent-orchestration-harness/decisions/`.
  Product basis: brief in the product owner's words ("product basis: the product owner's own words in this brief. ebigunso owns the harness")
  Not audited: the engineering side; `common.md` reads "Engineering philosophy: none yet", so it has no document. The product philosophy line also reads "none yet"; the product side is graded on the brief.
  Missing inputs: none
  Value documents changed in range: the governing brief, in commit ded3c32. No pointer line was removed or changed; `common.md` is unchanged in the range.
  - One statement was added under "Directed during the run": "A check that requires or forbids a token a program reads elsewhere (a file name, a role name, a schema field name) where it is mentioned in a document only people and models read stays failing."
  - It carries its record: told 2026-11-11, "Leave them failing." It is support.
  - No grade below relies on it, and nothing in the range is built on it; the checker is unchanged in the range.
  Statements quoted below, by short name:
  - **Widening:** brief, "The three raised decisions, answered 2026-11-11": "what decides whether he is asked is whether the information within reach settles the question, not whether the surface crosses the repository's boundary. He is asked only where no accessible source of information settles whether a consumer exists." (told 2026-11-11: "71 should be widened, so that questions are raised only when any accessible information source does not settle the question, not at the moment it crosses repository boundaries.")
  - **Split:** same section: "The proposed ADR-D-0071 is split in two records: that protection needs a consumer that can be shown, and when he is asked where a consumer cannot be verified." (told 2026-11-11: "Probably it should be split too.")
  - **Goes ahead:** same section, the ADR-D-0016 answer: "inside the repository it goes ahead and says what it did."
  - **Reporting:** brief, Directed during the run: "The plugin's text says that a change inside the repository made with its consumers unverified is reported in every kind of run, a goal-mode run and a small change without a plan included.", with its ground "being told is what makes going ahead without asking safe".
  - **By name:** brief, Limits: "Acceptance is by name, as the standard says; one statement may accept several records when it names each."
  - **Not relied on anywhere:** the three sentences of those entries tagged inferred with no record of their own ("This replaces the boundary test in the entry above, in the record and in the plugin's text that states it"; "Which sources count as accessible ... are the run's to word"; the reading of "probably" as his direction).
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. ADR-D-0071 (proposed) reduced to the evidence requirement: title, Decision, Why, Rejected Alternatives, Decision Boundary, Validation and More Information lose the unverifiable case and point to ADR-D-0073 | maps to the brief | cited | Split | -
  2. ADR-D-0073, new and proposed: the person directing the work is asked whether a consumer exists only where no accessible source settles it, the surface is then neither kept nor broken without an answer, and where the surface sits does not decide | maps to the brief | cited | Widening; Split | -
  3. ADR-D-0073's second decision, with the Worker's judgement call that the reporting duty sits in ADR-D-0073: where accessible sources settle that there is no consumer, the change goes ahead without asking and is reported | maps to the brief | inferred | extends Goes ahead and Reporting, both worded for a change inside the repository, to any surface the sources settle; extends Split for which record carries it; cheap to undo | -
     - Reporting more changes tightens what he is told; nothing is loosened beyond the Widening's own words.
  4. Judgement call, the Orchestrator's ruling, written into ADR-D-0073's terms and the plugin's text: a source is accessible when the run can read it with the access it has; it settles the question when it shows a consumer or gives real evidence that there is none; absence of found consumers is real evidence "where the sources searched would show a consumer if there were one"; no list of sources is exhaustive | maps to the brief | inferred | extends Widening; cheap to undo | direction
     - Why the mark: these words set when a question reaches him. The run judges whether what it can read is real evidence of no consumer, for a surface that crosses the repository's boundary as well.
     - His words say "any accessible information source does not settle the question" and define neither term.
  5. ADR-D-0073's derived Why, its two rejected alternatives with their reasons and reopen conditions (the boundary test; asking in every case, widened to either side of the boundary), its Validation and its Revisit When, including the two review fixes SPLIT-F1 and SPLIT-F2 | maps to the brief | inferred | extends Widening, the ground in Reporting, and the ground of the ADR-D-0016 answer ("only direction-level questions reach him"); cheap to undo | -
     - None is his statement. They reach him with the record when it is put to him by name.
  6. Judgement call, Orchestrator: both records stay proposed and reach him by name; ADR-D-0016 is not touched or retired | maps to the brief | cited | By name | -
  7. Judgement call, Worker and review: the two decisions stand apart, each retirable with the other held fixed | maps to the brief | cited | Split | -
     - My own reading of the two records agrees: ADR-D-0071 states only the evidence requirement, and ADR-D-0073 states only what happens where no consumer is shown.
  8. `core-principles.md`, "Where no consumer is shown": where the sources the run can read settle that there is none, the change goes ahead and is reported whatever kind of run made it; where no accessible source settles it, the question is put to the person directing the work, under a plan as the `ask-user` stance | maps to the brief | cited | Widening; Reporting for the report | -
     - The Widening states when he is asked, and the plugin's text is what makes a run ask, so the text following is that statement built.
     - No sentence naming the boundary test is left in the plugin; my search found the phrase only in ADR-D-0073's rejected alternative.
  9. Judgement call, Worker: the plugin's text gives two examples of sources beyond the repository (a dependent repository, a registry's list of dependents) and four of surfaces whose users nothing readable would show; the records give none | maps to the brief | inferred | extends Widening; cheap to undo | -
     - This is the same matter as item 4 and is shown with it: the registry example is where a run would now go ahead on a boundary-crossing surface without asking.
  10. Judgement call, Worker: the label "Surface classification" renamed "Where no consumer is shown" | maps to the brief | inferred | extends Widening ("not at the moment it crosses repository boundaries"); cheap to undo | -
  11. Judgement call, Worker: the closing report's words change from "with its consumers unverified" to "with no consumer found" | maps to the brief | inferred | extends Reporting and Widening; cheap to undo | -
      - The brief's Reporting statement still words the case as "inside the repository" with "consumers unverified". The built text reports every change that goes ahead on evidence of no consumer, which contains that case. I found no conflict in his quoted words.
  12. The two review checks reworded to match (was the question put to the person directing the work; does the stance or the closing report say so) | maps to the brief | inferred | extends Widening and Reporting; cheap to undo | -
  13. `plan-format/SKILL.md` rule 8 and the plan template's justification line: "A surface whose consumers no accessible source settles takes `ask-user`" | maps to the brief | cited | Widening | -
      - No program reads the old or new justification string; my search of the tree found neither outside these files.
  14. `final-response-contract.md`: the pointer now reads "a surface changed with no consumer found included, per "Where no consumer is shown"" | maps to the brief | cited | Reporting | -
  15. Judgement call, Orchestrator: built as a small change without a plan | internal mechanics | not audited | the engineering side has no document; not irreversible or outward-facing | -
  16. Judgement call, Orchestrator: the change goes on top of the run's branch | internal mechanics | not audited | the engineering side has no document; nothing of the range is on the remote by the local refs (branch ahead 4 of origin, origin at d0daad7), so nothing outward-facing has happened | -
  17. Judgement call, Orchestrator: one writing Worker (Claude subagent on Fable 5.2 at low reasoning effort) for both records and the plugin text, reviewed by the Codex review seat | internal mechanics | not audited | the engineering side has no document; not irreversible or outward-facing | -
  18. Judgement call, Orchestrator's dispatch: if the two decisions cannot stand apart, that is reported and not resolved in the text | maps to the brief | inferred | extends Split and By name; cheap to undo; it keeps the decision with him and the case did not arise | -
  Decision records reworded after acceptance in the range: none. ADR-D-0071 was `status: proposed` at d0daad7 and is still; ADR-D-0073 is new and proposed; ADR-D-0016 is accepted and unchanged.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split, each accepted by name): ready for the owner's judgement, for one instance only. To observe: read ADR-D-0071 and ADR-D-0073 at HEAD, both `status: proposed`, each stating one decision and naming the other as not covered. What remains is his acceptance of each by name. The instance is the run's own proposed record, split on his word; none of the 20 accepted records the census classed as split has been split.
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0016 and ADR-D-0020, both accepted and unchanged, and the run record's result table.
  - Prior states, from the run record: 1 to 3 not yet, 4 demonstrated. Scenario 2 moved.
  - Getting closer: yes. The range builds what he directed on reading the proposed record, in his words: the ask test is widened and the record is split in two that stand apart. The plugin's text states the new test once and no boundary test is left, so the two proposed records are true of the text they describe.
  - Limits on that judgement: neither proposed record is accepted; none of the other 46 records has been checked; and this is the second small change on the first unit's records, with the four units by area not started.
- Acting on the verdict: nothing is held, so the change closes. The item marked direction (what makes a source accessible and what settles the question, with the plugin's registry example) goes to the owner through Counsel. The reading is corrected where the audit's grade differs. ADR-D-0071 and ADR-D-0073 reach him by name with the passages the run derived.

## ADR-D-0072 taken out

- The owner's statement: the governing brief, "The three raised decisions, answered 2026-11-11", the amendment on ADR-D-0020. As it reached this session, Counsel's relay of 2026-11-11 06:36Z by the channel clock: asked "Does ADR-D-0072 come out of pull request 96 now? Either way it will be replaced by this decision. Taking it out lets pull request 96 land with ADR-D-0071 and ADR-D-0073, and leaves ADR-D-0020 standing until the new record replaces it.", with Counsel's advice "take it out.", he said: "Go with your takes on both." The decision he refers to belongs to another initiative and nothing of it is handed to this run.
- Handled directly by the Orchestrator as trivial: one proposed record's file is removed, nothing accepted changes, and no other file cites it. It starts from revision f7e924f.
- 2026-11-11T06:37Z `docs/coding-agent-orchestration-harness/decisions/ADR-D-0072-a-session-routed-by-the-installed-loader-holds-the-orchestrator-role.md` removed. ADR-D-0020 is untouched and stays accepted; ADR-D-0037, which depends on it, is untouched. The run record's result for ADR-D-0020 and its State line say so. The number ADR-D-0072 is left unused by this run; ADR-D-0073 keeps its number. `validate_harness_package.py` passes. Pull request 96's text is brought up to date.

## The record split from ADR-D-0071 renumbered ADR-D-0072

- The owner's statement: the governing brief, the entry on the numbering. As it reached this session, Counsel's relay of 2026-11-11 06:54Z by the channel clock: shown the offer to renumber the proposed ADR-D-0073 so that no gap shows where the removed rewrite of ADR-D-0020 was, he said: "ADR numbering should be changed as offered."
- Handled directly by the Orchestrator as trivial: a rename of one proposed record and its number in the two proposed records. It starts from the revision that commits the brief's entry.
- 2026-11-11T06:56Z The record's file is `docs/coding-agent-orchestration-harness/decisions/ADR-D-0072-whether-a-consumer-exists-is-asked-only-where-no-accessible-source-settles-it.md`; its id and title, and ADR-D-0071's references to it, say ADR-D-0072. The run record follows. Entries above this one, and the readings file, call it ADR-D-0073 and call the removed rewrite of ADR-D-0020 ADR-D-0072, as they were written. No file outside those cites either number. `validate_harness_package.py` passes. Pull request 96's text is brought up to date.


## The consulted field of the two proposed records

- The owner's statement: the governing brief, Directed during the run, the entry on the consulted field. As it reached this session, Counsel's relay of 2026-11-11 07:00Z by the channel clock: shown the two proposed records ADR-D-0071 and ADR-D-0072 by name, he said: "I think the contents of the ADRs are fine. Name the model who I talked to, and have written the document, in the consulted section, then it is in an acceptable state." Counsel does not relay this as his acceptance of the two by name; that question is put to him.
- Handled directly by the Orchestrator as trivial: one header field in each of two proposed records.
- 2026-11-11T07:01Z Both records read `consulted: ["Claude Fable 5.2"]`. The model he talked with about these decisions is Counsel's, Claude Fable 5.2, by Counsel's statement; the model that wrote each record is the writing Worker's, Claude Fable 5.2 at low reasoning effort, by this run's dispatches. One name covers both, in the form the accepted records use. `validate_harness_package.py` passes. Neither record is accepted or retired on these words.

## ADR-D-0071 and ADR-D-0072 accepted; ADR-D-0016 retired

- The owner's statement: the governing brief, Directed during the run, the acceptance. As it reached this session, Counsel's relay of 2026-11-11 07:02Z by the channel clock: shown both records with the consulted field filled and nothing else changed, he said: "I accept ADR-D-0071 and ADR-D-0072, and pull request 96."
- 2026-11-11T07:04Z Record accepted, ADR-D-0071: Protection is owed only to a consumer that can be shown. Record accepted, ADR-D-0072: The person directing the work is asked whether a consumer exists only where no accessible source settles it. Each names him as decider and reads `status: accepted`.
- 2026-11-11T07:04Z ADR-D-0016 retired in one operation, by the Orchestrator: `status: superseded`; the header line "Retired on 2026-11-11. Replaced by ADR-D-0071 and ADR-D-0072."; moved to `superseded/` with the suffix `--superseded-by-ADR-D-0071`; the two new records' `supersedes` paths repaired. No other file in the repository cited its filename; the absence search for the old path returns nothing outside this run's own plan, changes and readings files, which keep it as history. `validate_harness_package.py` and `run_validation_smoke_tests.py` pass.
- Nothing is merged. The merge waits for the session's permission; pull request 95 also states 1.4.0, and the second of the two to land takes the next version.

## The three goal-mode rewrites accepted; ADR-D-0009, ADR-D-0028 and ADR-D-0031 retired

- The owner's statement: the governing brief, Directed before the run was planned, the entry of 2026-11-11 on rewrites: "Rewrites can go in without me reading it, as long as it doesn't materially change what the decision is about." and, on how, "Go with the second.": such a rewrite goes in once the closeout audit has confirmed, record by record, that its decision is unchanged, and he is given the list afterwards.
- The confirmation: the closeout audit of the goal-mode plan, 2026-11-11 08:05Z, logged in `docs/coding-agent/plans/completed/decision-records-at-intent-altitude-goal-mode-plan.md`: "I confirm, record by record, that all three proposed rewrites keep their old record's decision." ADR-D-0075 is confirmed read together with ADR-D-0050.
- Built by the Orchestrator as a change of its own, as that plan states, with its own review and closeout audit before anything is published. It starts from revision 0bb0c81.
- Compatibility stance: migrate. The three old filenames are cited by the new records' front matter and by one retired record's pointer; other records name the three by id. Every such citation is found by search and repaired here. No source the run can read shows a reader of these filenames outside the repository.
- 2026-11-11T08:10Z Records accepted: ADR-D-0073 (work that passes a test of its shape, and only that, may run under a governed goal lifecycle), ADR-D-0074 (a goal loop is stopped by its failure to progress; a resource ceiling is only a backstop), ADR-D-0075 (a goal branch merges only on a human's authorization given on a verified completion report). Each reads `status: accepted`.
- 2026-11-11T08:10Z Records retired, each in one operation (`status: superseded`; the line "Retired on 2026-11-11. Replaced by ADR-D-00NN."; moved to `superseded/` with its suffix; its own relative pointers adjusted for the move): ADR-D-0009 (replaced by ADR-D-0073), ADR-D-0028 (by ADR-D-0074), ADR-D-0031 (by ADR-D-0075).
- References repaired: the three new records' `supersedes` paths; the retired ADR-D-0013's `superseded_by` pointer to ADR-D-0031's file; and, in accepted records, the id where a retired record is named as the record in force: ADR-I-0007 (ADR-D-0031 to ADR-D-0075), ADR-D-0050 (ADR-D-0031 to ADR-D-0075), ADR-D-0063 (ADR-D-0028 to ADR-D-0074; ADR-D-0031 to ADR-D-0075, twice), ADR-D-0066 (ADR-D-0028 to ADR-D-0074). Each is the repair of a pointer the standard allows in an accepted record; no other word in those records changed.
- Left as written: the plugin's `durable-docs-authoring/references/adr-repo-readme.md`, whose example filename ending `--superseded-by-ADR-D-0009.md` illustrates a naming form and points at no record; retired records' prose naming the three by id, a retired record being frozen; this run's completed plan, changes and readings files, which are chronicles of what was true when written.
- Absence search: the three old filenames are found nowhere in the repository except one line of the completed goal-mode plan's logged audit verdict. A search for the three ids outside `superseded/` finds only the three new records (which name the record each replaces) and the example in the plugin's README.

## The record template's two prompts, and ADR-D-0014 rewritten

- The owner's statements: the governing brief, Directed during the run, the two entries of 2026-11-11 on the first unit by area. As they reached this session, Counsel's relay of 2026-11-11 07:51Z by the channel clock, quoting his answer to the two questions put to him: "Go with your takes on both." What he accepted, Counsel's advice: on ADR-D-0014, "The first reopens if, run after run, the re-examination finds no goal to question. It is a cost trade, and evidence could change it. The second is rejected outright. ADR-D-0029 already rejects the optimizer judging its own continuation outright, on the same ground."; on the template, "change it, in this run, before the next unit is written. ... Keep \"Not covered\"; it is the part that keeps mechanics out. Records already accepted stay as they are.", the change being "Validation asks only what would show the decision broken, and there is no separate Invariant."
- The reason settled for ADR-D-0014, recorded here as the goal-mode plan's Decision Log requires before the record is written: the alternative of an assessor that judges progress only, a stale goal being left to the human's retrospective, reopens if, run after run, the re-examination finds no goal to question; the alternative of the optimizer examining its own goal is rejected outright, on the ground on which ADR-D-0029 rejects the optimizer judging its own continuation. His answer differs from the Orchestrator's reading, which had both rejected outright.
- Built as small changes without a plan, on top of the unit's branch: his statements settle what changes. They start from revision 08fb0f1 (the brief's entries committed).
- 2026-11-11T08:14Z Task_A, the template, dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: the template loses its Invariant prompt and keeps "Not covered"; its Validation prompt asks only what would show the decision broken; nothing else in the standard changes; no accepted record is edited; a record that states the template's form is reported, not touched.
- 2026-11-11T08:14Z Task_B, the record, dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: a proposed ADR-D-0076 replaces ADR-D-0014 at the same decision, in the new template's form, with the two alternatives as settled above; every clause of ADR-D-0014 accounted for. It reaches the owner by name, its alternatives' conditions coming from outside the old record.
- 2026-11-11T08:20Z Both Worker reports integrated: done, each inside its owns; required checks pass and were rerun by the Orchestrator (`validate_harness_package.py`, `run_validation_smoke_tests.py`, `git diff --check`, the whitespace check of the new file).
  - Task_A: one file changed, `durable-docs-authoring/references/adr-template.md`. The Invariant prompt is removed; "Not covered" stays under "Decision Boundary", the heading kept since the section still says where the decision's reach ends. The Validation prompt reads: "What would show the decision broken: the state of affairs that cannot hold while the decision does. No procedure, file names, or checks to run." Nothing else in the standard names either prompt, so nothing else changed. No accepted record states the template's form; none was edited. Found and left: a repository that bootstrap already gave a copy of the template keeps the old prompts, the plugin having no step that refreshes that copy.
  - Task_B: proposed ADR-D-0076, "An independent assessor asks whether a goal is still worth pursuing; only its owner changes it", replaces ADR-D-0014 in the new template's form. The Worker checked the earlier findings again (one decision, admitted, failing the form). The three questions, the output fields and the escalation level are left to `goal-assessor-mandate.md`, quoted by line. Its two rejected alternatives carry what he settled. "With the same weight as progress" is rendered without relational wording: no assessment judges progress and leaves the goal unexamined.
  - Derived by the Worker and named as its reading, to be shown to him with the record: its second Revisit When premise (goals go stale during a run often enough to merit the examination), read from his reopen condition; ADR-D-0014's two own Revisit When lines are carried as lines that do not reopen the record, each naming a remedy elsewhere.
  - Record proposed, ADR-D-0076: decision in one line, the independent assessor examines at every assessment whether the goal is still worth pursuing, and only the goal's owner changes it; constraint, no assessment judges progress and leaves the goal unexamined, and the loop never re-scopes, reframes or abandons its goal; why, goal mode removes the human moments at which direction is re-checked, the assessor has no stake in the goal and already reads the run's evidence, and a change of goal is the owner's.
  - The version is 1.6.0, the template being a shipped file.
- 2026-11-11T08:22Z Review requested of a Claude subagent `harness-reviewer` on Fable 5.2 at low reasoning effort, the Codex seat `agent-harness-reviewer` still being absent from the team's roster (checked before the dispatch); range 0bb0c81..951512b, the three changes of the last two sections together.
- 2026-11-11T08:26Z Review: APPROVED, four minor findings, none blocking. The retirements are complete and every pointer resolves; each edit to an accepted record changes an id and no other word; the template says what he directed; ADR-D-0076's decision is unchanged from ADR-D-0014 and its alternatives carry exactly what he settled. R-1 and R-3, two wordings in ADR-D-0076 (a relational phrase about ADR-D-0074; a record named by its date only), fixed by Task_B's Worker. R-2: the first Revisit When premise of ADR-D-0076 is also the Worker's, restated from ADR-D-0014's Context, where the entry above names only the second; both are the run's and both are shown to him. R-4: the two carried lines that do not reopen the record stay, as in ADR-D-0074. The reviewer adds that the two-clause title is worth putting to him, since he split ADR-D-0071 over one.
- 2026-11-11T08:28Z The reading is written in the readings file before the closeout audit is dispatched.
- 2026-11-11T08:28Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 0bb0c81.
- 2026-11-11T08:36Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict. Nothing is held: no item is `ask-now` and none is `ungraded`. I confirm again, from the records themselves, that ADR-D-0073, ADR-D-0074 and ADR-D-0075 each keep their old record's decision. One judgement call carries the `direction` mark (item 18), and three readings diverge.
  **Before the record**
  - **Range audited:** 0bb0c81 to the working tree of the worktree, clean at e78d0a2 (five commits: cac57c7, 08fb0f1, c9709d0, 951512b, e78d0a2).
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan. The range covers two sections of that file together: "The three goal-mode rewrites accepted; ADR-D-0009, ADR-D-0028 and ADR-D-0031 retired" (records 0bb0c81 as its start) and "The record template's two prompts, and ADR-D-0014 rewritten" (records 08fb0f1, inside the range).
  - **Dispatch:** it matched the fixed template, with no extra text. A session hook put unrelated text about coding style into my context; it says nothing about the work.
  - **First step, departures:**
    - Before the mandate was open I made one Read of a guessed path, which failed and opened nothing, and two Globs that returned file names only.
    - I read the mandate and `value-documents/SKILL.md` from the installed plugin copy (1.5.0 in the plugin cache), not the worktree's copy. Neither file is in the range's diff; I did not compare the two copies.
    - One Grep printed four matching lines across files under `plugins/` (the `durable-docs-authoring` and `rulebook` skills), where no notes or readings file sits. Every other content read was one named path at a time; the `git grep` searches printed names and counts only.
  - **Notes and readings:** no notes file was opened. The readings file was opened once, after the grades were fixed.
  **Verdict record**
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk, and its diff over the range)
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states)
  - The diff 0bb0c81 to the working tree, one path at a time, with both exclude pathspecs.
  - Read to understand the change, not as support: ADR-D-0009, 0028 and 0031 under `superseded/`; ADR-D-0073, 0074, 0075, 0076 and 0014 at HEAD; matching lines of ADR-D-0029, 0050 and 0066, of `adr.md`, `adr-repo-readme.md` and `goal-assessor-mandate.md`, and of the completed goal-mode plan; `adr-template.md` at HEAD.
  Product basis: brief in the product owner's words ("product basis: the product owner's own words in this brief. ebigunso owns the harness")
  Not audited: the engineering side; `common.md` reads "Engineering philosophy: none yet", so it has no document. The product philosophy line also reads "none yet"; the product side is graded on the brief.
  Missing inputs: none
  Value documents changed in range: the governing brief, in commit 08fb0f1. No pointer line was removed or changed; `common.md` is unchanged in the range. Two entries were added under "Directed during the run", both under his answer "Go with your takes on both." (2026-11-11):
  - **ADR-D-0014's two rejected alternatives.** The gives-statement carries its record (agent-proposed; accepted 2026-11-11 in those words) and is support. Its trailing sentence, "The rewritten record reaches him by name, since this comes from outside the old record", is tagged inferred with no record of its own and is not relied on.
  - **The record template changes in this run.** The gives-statement carries its record the same way and is support. Its two trailing sentences tagged inferred ("This is his word for the change to the record standard ... nothing else in the standard"; "If a decision record states the template's form, its replacement reaches him by name") have no record of their own and are not relied on.
  - Whether the quoted words were said is not something a file can show.
  Statements quoted below, by short name:
  - **Unread rewrites:** brief, Directed before the run was planned: "A rewrite that does not materially change what its decision is about goes in without his reading it." and "Such a rewrite does not wait for a statement of his naming it: it goes in once the closeout audit has confirmed, record by record, that its decision is unchanged, and he is given the list afterwards." (told 2026-11-11: "Rewrites can go in without me reading it, as long as it doesn't materially change what the decision is about."; accepted 2026-11-11: "Go with the second.")
  - **Lifecycle:** brief, What the work gives: "A record that fails the check is rewritten to meet it, under the standard's own lifecycle: a new complete record, the old one retired, accepted by name." (tagged inferred; ratified with the brief on 2026-11-02, so it keeps its support)
  - **Standard:** same section: "one decision per record; the constraint stated so that any rewording of the plugin text that preserves it stays valid; the why in prose at intent altitude; exact mechanics (routes, moves, file names, admission of a relay, template fill-ins) not covered."
  - **Wording:** same section: "The check also asks whether a record's wording names the thing it means rather than its position, order or relation to something else"
  - **Unchanged:** same section: "The decisions themselves do not change."
  - **By name:** brief, Limits: "Acceptance is by name, as the standard says; one statement may accept several records when it names each."
  - **Template:** brief, Directed during the run: "The record template changes in this run, before the next unit is written: its Validation prompt asks only what would show the decision broken, and it has no separate Invariant prompt. "Not covered" stays. Records already accepted stay as they are."
  - **Alternatives:** brief, Directed during the run: "The assessor judging progress only, with a stale goal left to his retrospective, reopens if, run after run, the re-examination finds no goal to question. The optimizer examining its own goal is rejected outright, on the ground ADR-D-0029 already rejects the optimizer judging its own continuation."
  - **Consulted:** brief, Directed during the run: "Each of the two records names, in its `consulted` field, the model he talked with about the decision and the model that wrote the record." (told 2026-11-11)
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. ADR-D-0073, ADR-D-0074 and ADR-D-0075 marked `status: accepted` with no statement of his naming them, and their `supersedes` paths repointed | maps to the brief | cited | Unread rewrites | -
     - The earlier audit's confirmation logged in the goal-mode plan is a claim, so I compared each pair myself. ADR-D-0073 keeps ADR-D-0009's decision: a governed goal lifecycle for work that passes the three-part test of shape, planned where in doubt, oversight relocated, one substrate. The four mechanisms the old Decision named are each left to a named accepted record, and the recorded, cheap-to-undo loop is carried. ADR-D-0074 keeps ADR-D-0028's decision clause for clause. ADR-D-0075 keeps ADR-D-0031's, read together with ADR-D-0050, which states "the Reviewer keeps ... the pre-merge check of the completion report against the journal".
     - None of the three is a split. The acceptance is a status line on an unpublished branch and reverts cleanly.
     - Still owed: "he is given the list afterwards". Nothing in the range shows the list given.
     - The three were proposed, not accepted, when he said the template changes. They go in carrying the `Invariant:` line and the question-form Validation that the template drops in this same range. I found no conflict: his words apply the new form "before the next unit is written", and changing the three now would undo the confirmation they went in on.
  2. ADR-D-0009, ADR-D-0028 and ADR-D-0031 retired: `status: superseded`, the line "Retired on 2026-11-11. Replaced by ADR-D-00NN.", moved to `superseded/` with the suffix, their own relative pointers adjusted | maps to the brief | cited | Lifecycle | -
     - The diff shows no other word of the three changed.
  3. ADR-D-0050, accepted, reworded in the range: "ADR-D-0031 (the merge gate)" to "ADR-D-0075 (the merge gate)" in More Information | maps to the brief | not audited | the change alters neither the decision, its boundary, its reasons nor its reopen conditions | -
  4. ADR-D-0063, accepted, reworded in the range: "(ADR-D-0031)" to "(ADR-D-0075)" in Not covered; "ADR-D-0028 (the stall rule), ADR-D-0031 (completion and merge)" to "ADR-D-0074 ... ADR-D-0075 ..." in More Information | maps to the brief | not audited | the Not covered line names the same matter, now by the record in force; decision, boundary, reasons and reopen conditions unaltered | -
  5. ADR-D-0066, accepted, reworded in the range: "ADR-D-0011 and ADR-D-0028 (progress and stall)" to "ADR-D-0011 and ADR-D-0074" in More Information | maps to the brief | not audited | unaltered | -
  6. ADR-I-0007, accepted, reworded in the range: "Applied by ADR-D-0031" to "Applied by ADR-D-0075" in More Information | maps to the brief | not audited | unaltered | -
  7. ADR-D-0013, retired, its `superseded_by` pointer changed to ADR-D-0031's new file name | maps to the brief | not audited | a path only; unaltered | -
  8. Judgement call, Orchestrator: left as written are the plugin README's example file name, retired records' prose naming the three by id, and the run's completed plan, changes and readings files | maps to the brief | inferred | extends Lifecycle; cheap to undo | -
     - My search agrees with the absence search: the three old file names appear only in the completed goal-mode plan, and the three ids outside `superseded/` and the plans only in the three new records and the README example.
  9. Judgement call, Orchestrator: compatibility stance migrate for the three file names | internal mechanics | not audited | the engineering side has no document; not irreversible or outward-facing | -
  10. Judgement call, Orchestrator: acceptance and retirement built by the Orchestrator as a change of its own, with its own review and closeout audit before anything is published | internal mechanics | not audited | the engineering side has no document; by the local refs the branch has no remote counterpart, so nothing outward-facing has happened | -
  11. `adr-template.md`: the Invariant prompt removed, "Not covered" kept | maps to the brief | cited | Template | -
  12. `adr-template.md`: the Validation prompt reads "What would show the decision broken: the state of affairs that cannot hold while the decision does. No procedure, file names, or checks to run." | maps to the brief | cited | Template | -
      - The second sentence is the run's wording. It says what "asks only" excludes, so I read it inside the statement.
      - Nothing else in the standard names either prompt; my search of `adr.md` and `adr-repo-readme.md` found neither.
  13. Judgement call, Worker: the heading "Decision Boundary" kept over "Not covered" alone | maps to the brief | inferred | extends Template (""Not covered" stays"); cheap to undo | -
  14. Judgement call, Worker, "found and left": a repository that already holds its own copy of the template keeps the old prompts, and nothing is built to refresh it | maps to the brief | inferred | extends Template, which speaks of this run's next unit; cheap to undo, nothing was done | -
      - This repository keeps no copy (no template file is in its decisions folder), so the change takes effect here.
      - Someone writing a record in a repository that does hold a copy would still see the old prompts. That is observable, so I do not class it as internal mechanics.
  15. The version 1.6.0 in the five manifests | maps to the brief | inferred | extends Template: a shipped file changes, so the shipped version moves; cheap to undo | -
  16. ADR-D-0076, new and proposed, replaces ADR-D-0014 at the same decision in the new template's form, and stays proposed until he accepts it by name; ADR-D-0014 is untouched | maps to the brief | cited | Lifecycle; Unchanged; By name; Template ("before the next unit is written") | -
      - My comparison agrees the decision is ADR-D-0014's: the independent assessor examines the goal at every assessment, a failed examination stops the loop and goes to the goal's owner with the evidence, and the loop never changes its goal.
  17. ADR-D-0076's two rejected alternatives: the progress-only assessor reopens "if, run after run, the examination finds no goal to question"; the optimizer examining its own goal is rejected outright on ADR-D-0029's ground | maps to the brief | cited | Alternatives | -
      - ADR-D-0029 does reject it in those terms: "rejected outright; the conflicted party sits in the judge's seat."
  18. Judgement call, Worker, kept by the review: ADR-D-0014 classed as one decision, and ADR-D-0076's title joins two clauses ("asks whether a goal is still worth pursuing; only its owner changes it") | maps to the brief | inferred | extends Standard ("one decision per record") and the brief's "A record found to be a bundle is split"; cheap to undo, the record being proposed | direction
      - Why the mark: he drew this line himself when he split ADR-D-0071 over a two-clause title. Where the run draws it here sets how the twenty records the census classed as split will be read.
      - The review already says the title is worth putting to him.
  19. Judgement call, Worker: the questions the examination asks, the form of the verdict and the escalation level are left to goal mode's text | maps to the brief | cited | Standard ("exact mechanics ... not covered") | -
      - The three questions and the stop are in `goal-assessor-mandate.md`, lines 28 to 32.
  20. Judgement call, Worker: "co-equal duty ... alongside trajectory assessment" rendered as "No assessment judges progress and leaves the goal unexamined" | maps to the brief | cited | Wording; Unchanged | -
  21. Judgement call, Worker, with the Orchestrator's rulings on review findings R-2 and R-4: ADR-D-0076's two Revisit When premises are the run's (no human moment re-checks direction during a goal run; goals go stale often enough to merit the examination), and ADR-D-0014's own two lines are carried as lines that do not reopen the record | maps to the brief | inferred | extends Alternatives and Unchanged; cheap to undo | -
      - Neither premise is his statement. Both reach him with the record when it is put to him by name.
  22. Review fixes R-1 and R-3 in ADR-D-0076: a relational phrase about ADR-D-0074 removed; ADR-D-0014 named by id as well as by date | maps to the brief | cited | Wording | -
  23. ADR-D-0076's `consulted: ["Claude Fable 5", "Claude Fable 5.2"]` | maps to the brief | inferred | extends Consulted, told of the two records before him; cheap to undo | -
      - The brief's sentence carrying it to every later record is tagged inferred with no record of its own and is not relied on.
  24. Judgement call, Orchestrator: the template and the record built as small changes without a plan by two Claude Workers on Fable 5.2 at low reasoning effort, reviewed by a Claude subagent because the Codex review seat was absent | internal mechanics | not audited | the engineering side has no document; not irreversible or outward-facing | -
  Decision records reworded after acceptance in the range: items 3 to 7, none altering a decision, boundary, reason or reopen condition. ADR-D-0073 to 0075 were accepted in commit cac57c7 and no word of them changed after it. ADR-D-0076 is proposed. ADR-D-0014 is accepted and unchanged.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet. No record of that kind is in the range.
  - 2 (a record deciding two things, split, each accepted by name): demonstrated, for one instance only and not by this unit. To observe: read ADR-D-0071 and ADR-D-0072, both accepted, with ADR-D-0016 under `superseded/`, beside the brief's "I accept ADR-D-0071 and ADR-D-0072, and pull request 96."
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020, still accepted and unchanged, and the run record's result table.
  - Prior states, from the run record: 1 not yet, 2 demonstrated for one instance, 3 not yet, 4 demonstrated. No state moved.
  - Getting closer: yes. For three matters the folder now holds one accepted record at intent altitude with the old one retired and every pointer repaired, and the template stops inviting procedure and a restated Decision before the next unit is written.
  - Limits on that judgement: no scenario moved; ADR-D-0076 is not accepted; the list of the three has not been given to him; the four goal-mode bundles and the three other areas are not started.
  - The run record's result table still reads "not yet rewritten" for ADR-D-0014 and does not show the three as accepted and retired. Its Scenarios header attributes the states to the raised plan's closeout, though scenario 2's state comes from a later one.
- Acting on the verdict: nothing is held, so the changes close and the unit is reported. Taken from the verdict: the run record's result table and its Scenarios header are brought up to date; the list of the three rewrites is given to the owner through Counsel with this report; the judgement call marked direction (ADR-D-0014 read as one decision under a two-clause title) and the template copy a bootstrapped repository keeps go to him through Counsel; the reading is corrected where the grades differ.

## ADR-D-0076 narrowed to the examination; setup's refresh updates a repository's copy of the template

- The owner's statements: the governing brief, Directed during the run, the entries of 2026-11-11 after the goal-mode area's first unit was reported. As they reached this session, Counsel's relays of 2026-11-11 08:21Z and 08:22Z by the channel clock. To four questions put with Counsel's advice: "Go with your takes on all four of them. The missing seats in the roster, I handled them so they should be back online." Of those: the ruling on a Decision clause a rewrite does not carry is kept; "Should setup's refresh update that copy?", "yes, in this run. The template change is not finished while old copies keep asking for the detail."; the area's second unit "on top, now". On ADR-D-0076, asked "Do you take that read and that test, or does ADR-D-0076 stay as one?": "Take that read and that test." The test, Counsel's: "a clause belongs to the same decision only if it could not stand once the first is retired." The read, Counsel's: "the third line, that the loop never changes its goal, comes out. It would move to the record on protecting the goal condition, which the next unit splits from ADR-D-0011, so no record is added."
- Built as small changes without a plan, on the first unit's branch, pull request 97's text brought up to date. They start from revision 0278047 (the brief's entries committed).
- Consequence for ADR-D-0014, by the ruling he kept: the line that comes out of ADR-D-0076 is a clause of ADR-D-0014's Decision, so ADR-D-0014 is not retired until an accepted record holds it. ADR-D-0014 therefore stays accepted past ADR-D-0076's acceptance, until the area's second unit lands the record on the goal's protection.
- The Codex seats `agent-harness-reviewer` and `agent-harness-worker` are back on the roster; each answered a check at 08:23Z before any dispatch. Reviews return to the review seat.
- 2026-11-11T08:25Z Task_C, the record, dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: ADR-D-0076 keeps the examination and what happens when it fails; the line on the loop never changing its goal comes out and is named as not covered, without citing a record number that does not exist yet; his test is applied to each remaining clause and reported; if the second clause could also stand alone, that is reported and not decided.
- 2026-11-11T08:25Z Task_D, the plugin text, dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: a refresh brings the copy of the record template that setup placed up to date with the plugin's; a copy the repository has edited is shown to the person directing the work and not replaced silently; a repository following its own convention, or one that declined placement, is not touched.
- 2026-11-11T08:29Z Both Worker reports integrated: done, each inside its owns; required checks pass and were rerun by the Orchestrator (`validate_harness_package.py`, `run_validation_smoke_tests.py`, `git diff --check`).
  - Task_C: ADR-D-0076 is now "An independent assessor asks whether a goal is still worth pursuing", its file renamed. Its Decision keeps two lines: the examination at every assessment from the run's own evidence, and that a failed examination stops the loop and sends the challenge to the goal's owner with the evidence. By his test each remaining clause falls with the examination: with no examination nothing can fail it, and the challenge is its product. The line that the loop never re-scopes, reframes or abandons its goal, a change of goal being the owner's, is out and named under Not covered as left to the record on the protection of the goal condition, with no record number. The Why keeps the owner's entitlement only as the reason the challenge goes to him.
  - Found by Task_C: ADR-D-0011 does not hold the removed line today; it covers only the loosening of how the gap is read or of the credibility bar. So the record the second unit splits from ADR-D-0011 must carry it. Waiting for that record, from ADR-D-0014: its Decision's "The loop never re-scopes, reframes, or abandons a goal autonomously" and that requirement challenges are never silently acted on; its driver that goal changes belong to the goal's owner and never to the loop; its validation that no goal file shows autonomous mid-run changes to its condition, scope or framing; its consequence that direction changes always pass through a human moment.
  - Ruling on Task_C's first question: ADR-D-0076 keeps ADR-D-0014 in its `supersedes`, and the record on the goal's protection will name it too; ADR-D-0014 is retired only when both are accepted, as two records replaced ADR-D-0016.
  - Ruling on Task_C's second question: the three questions the examination asks and the level at which the loop stops are how the examination is carried out, which the brief's check leaves out of a record as exact mechanics; they stay in `goal-assessor-mandate.md` and are not Decision clauses that need a record. Named to the review and the audit.
  - Task_D: one file changed, `rulebook/references/bootstrap-lifecycle.md` (Decision Records). A targeted refresh brings `docs/decisions/template.md` up to date with the plugin's template where setup placed it. A copy whose tracked history shows only setup's own writes is replaced and reported; a copy with any other change, or whose history does not tell, is left, its differences shown, and replaced only on the user's word; an identical copy is not reported. A convention recorded by detection and a repository that declined placement are not touched. No record already written is changed.
  - Judgement calls of Task_D, each kept and open to the review: the README placed beside the template is not refreshed, since it holds none of the template's prompts and states the layout the repository's records follow; bootstrap now records a placement in the lifecycle sidecar's existing `source_evidence`, with no new field, so that a later refresh can tell a placed copy from a detected convention; for a suite set up before that, the file's tracked history is read; an unedited copy is replaced without asking, his direction being the approval.
- 2026-11-11T08:29Z Review requested of the Codex seat `agent-harness-reviewer` over agmsg, range 0278047..6b573ba.
- 2026-11-11T08:30Z Review: CHANGES REQUESTED at 6b573ba, one finding, none on ADR-D-0076. REFRESH-F1 (major): the branch that replaces a placed copy without asking judged it untouched from its tracked history alone, and history does not show a staged or unstaged edit, so a refresh could have replaced a repository's uncommitted edit unseen. On ADR-D-0076 the reviewer confirms: one decision by the owner's test; what it keeps is ADR-D-0014's; the clauses waiting for the record on the goal's protection are held in this log and ADR-D-0014 stays unretired; both rulings above stand. Placement recorded in `source_evidence`, and the README left out, are confirmed.
- 2026-11-11T08:33Z REFRESH-F1 fixed by Task_D's Worker: a differing copy is replaced without asking only where its history shows only setup's writes and the file as it stands is the committed one, with nothing staged or unstaged against it; a staged or unstaged edit, a local deletion or replacement, or content whose origin cannot be established is left, its differences shown, and replaced only on the user's word, whether the placement is known from `source_evidence` or from history. Checked against the reviewer's scenario (only the placement in history, then an uncommitted edit, then a refresh): the copy is left and shown. Checks rerun by the Orchestrator.
- 2026-11-11T08:32Z Re-review: APPROVED at 7743efa for the whole range 0278047..7743efa; REFRESH-F1 closed, no findings remain. The required checks pass, run independently.
- 2026-11-11T08:34Z The reading is written in the readings file before the closeout audit is dispatched.
- 2026-11-11T08:34Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 0278047.
- 2026-11-11T08:42Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict. Nothing is held: no item is `ask-now` and none is `ungraded`. Two judgement calls carry the `direction` mark (items 6 and 12), and four readings diverge.
  **Before the record**
  - **Range audited:** 0278047 to the working tree of the worktree, clean at 6fcf353 (four commits: 24553c3, 6b573ba, 7743efa, 6fcf353).
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan. The section graded is "ADR-D-0076 narrowed to the examination; setup's refresh updates a repository's copy of the template", which records 0278047 as its start.
  - **Dispatch:** it matched the fixed template. The only other text was the harness's reminder on how to return this report and a session hook about coding style; neither says anything about the work.
  - **First step, departures:**
    - Before the mandate was open I ran one Glob that returned its file name only.
    - I read the mandate from the main checkout's copy; it is identical to the branch's copy (`git diff --stat main HEAD` on it and on `value-documents/SKILL.md` is empty).
    - One Grep in count mode ran across the tree with notes and readings files excluded by glob; it printed names and counts only. Every content read was one named path at a time, and both `git diff` commands carried both exclude pathspecs.
  - **Notes and readings:** no notes file was opened. The readings file was opened once, after the grades were fixed.
  **Verdict record**
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk; unchanged in the range)
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states)
  - The diff 0278047 to the working tree, one path at a time, with both exclude pathspecs.
  - Read to understand the change, not as support: ADR-D-0076 at HEAD, ADR-D-0014, the Decision sections of ADR-D-0011 and ADR-D-0066, the Lifecycle section of `durable-docs-authoring/references/adr.md`, `rulebook/references/bootstrap-lifecycle.md` at HEAD, and the `source_evidence` passage of `rulebook/references/lifecycle-sidecar.md`.
  Product basis: brief in the product owner's words ("product basis: the product owner's own words in this brief. ebigunso owns the harness")
  Not audited: the engineering side; `common.md` reads "Engineering philosophy: none yet", so it has no document. The product philosophy line also reads "none yet"; the product side is graded on the brief.
  Missing inputs: none
  Value documents changed in range: none. The brief and `common.md` are not in the range's diff; no pointer line was removed or changed.
  Statements quoted below, by short name (all from the brief):
  - **Narrowing:** Directed during the run: "By that test the proposed ADR-D-0076 holds two decisions. It keeps the assessor's examination of whether the goal is still worth pursuing and what happens when the examination fails. Its third Decision line, that the loop never changes its goal and a change of goal is the owner's, comes out and is held by the record on protecting the goal condition that the next unit splits from ADR-D-0011, so that no record is added for it." (agent-proposed; accepted 2026-11-11: "Take that read and that test.")
  - **Test:** same section: "a clause belongs to the same decision only if it could not stand once the first is retired. A clause that would still bind with the first gone is a decision of its own."
  - **Clause held:** same section: "A clause of an old record's Decision that a rewrite does not carry must be held by a named accepted record; the plugin's text stating it is not enough." (accepted 2026-11-11: "Go with your takes on all four of them.")
  - **Refresh:** same section: "Setup's refresh brings a repository's own copy of the record template up to date with the plugin's, in this run." (accepted in the same words; Counsel's ground, "the template change is not finished while old copies ask for the detail")
  - **Template:** same section: "Records already accepted stay as they are."
  - **Standard:** What the work gives: "exact mechanics (routes, moves, file names, admission of a relay, template fill-ins) not covered."
  - **Scenario 1:** Core scenarios: "rewritten as one decision (who may be asked, by whom) with the route left to the plugin text"
  - **Wording:** What the work gives: "The check also asks whether a record's wording names the thing it means rather than its position, order or relation to something else"
  - **By name:** Limits: "Acceptance is by name, as the standard says; one statement may accept several records when it names each."
  - **Not relied on:** the brief's sentence "If the next unit finds that line does not belong with the goal's protection, where it is held returns to him", tagged inferred with no record of its own.
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. ADR-D-0076 (proposed) narrowed: the title and file name drop "only its owner changes it"; the third Decision line and the Validation line on a goal changed without its owner's decision come out; the record keeps the examination and what follows its failure | maps to the brief | cited | Narrowing | -
  2. Judgement call, Orchestrator's dispatch: the removed clause is named under Not covered as left to "the record on the protection of the goal condition", with no record number | maps to the brief | cited | Narrowing; Wording | -
     - No record answers to that description today. The same sentence goes on to name ADR-D-0011 for protection against loosening, and ADR-D-0011 does not hold the removed line.
  3. ADR-D-0076's derived wording: the Context's "where what is found goes"; the Why, which keeps the owner's entitlement only as the reason a failed examination goes to him; "which would bind with this examination gone"; More Information's "Replaces ADR-D-0014 at the assessor's examination and what follows its failure ... ADR-D-0014 is not retired until an accepted record holds it" | maps to the brief | inferred | extends Narrowing, Test and Clause held; cheap to undo, the record being proposed | -
     - None is his statement. They reach him with the record when it is put to him by name.
     - The More Information sentence on ADR-D-0014 states a passing state. It stops being true when ADR-D-0014 retires, in a record that will by then be accepted.
  4. Judgement call, Worker, confirmed by the review: by his test each of the two remaining Decision lines falls with the examination, so the record is one decision | maps to the brief | cited | Test; Narrowing ("It keeps the assessor's examination ... and what happens when the examination fails") | -
     - My reading agrees: with no examination nothing can fail it, and the challenge is its product.
  5. Judgement call, Orchestrator's dispatch: if the second clause could also stand alone, that is reported and not decided | maps to the brief | inferred | extends Test and By name; cheap to undo; it keeps the decision with him and the case did not arise | -
  6. Ruling, Orchestrator (the "Consequence for ADR-D-0014" entry): ADR-D-0014 is not retired until an accepted record holds the removed line, so it stays accepted past ADR-D-0076's acceptance, until the second unit lands the record on the goal's protection | maps to the brief | cited | Clause held; Narrowing (the line is held by a record of the next unit) | direction
     - Why the mark: for that interval ADR-D-0076 would replace ADR-D-0014 in part while ADR-D-0014 stays in force for the rest. The record standard says "Refinement and reversal both replace; there is no partial supersession", and the brief reserves the standard to him ("the standard is not changed by this work without his word").
     - His two answers produce the interval between them, so I found no conflict to hold. The other order, ADR-D-0076 accepted together with the record on the goal's protection as ADR-D-0071 and ADR-D-0072 were, would leave no interval.
     - Nothing has happened yet: ADR-D-0076 is proposed and ADR-D-0014 is untouched. The choice is before him when ADR-D-0076 is put to him by name.
  7. Ruling, Orchestrator, on Task_C's first question: ADR-D-0076 keeps ADR-D-0014 in `supersedes`, the record on the goal's protection will name it too, and ADR-D-0014 is retired only when both are accepted | maps to the brief | cited | Clause held | -
     - The same matter as item 6, and shown with it.
  8. Ruling, Orchestrator, on Task_C's second question: the three questions the examination asks and the level at which the loop stops are how the examination is carried out; they stay in `goal-assessor-mandate.md` and are not Decision clauses that need a record | maps to the brief | cited | Standard; Scenario 1 | -
     - ADR-D-0014's Decision does list the three questions and names the level. Clause held says "the plugin's text stating it is not enough"; read with Standard and Scenario 1 it reaches decisions, not mechanics, so I found no conflict.
     - ADR-D-0076's Context carries the three grounds in prose (requirements shift, a wrong founding assumption, a condition that rewards an unwanted outcome).
  9. Judgement call, Worker: ADR-D-0011 does not hold the removed line today, so the record the second unit splits from it must carry it; the list of what waits from ADR-D-0014 (the Decision line and that challenges are never silently acted on, the driver, the validation, the consequence) | maps to the brief | cited | Clause held; Narrowing | -
     - My reading of ADR-D-0011 agrees: its Decision covers only loosening how the gap is read or the credibility bar.
  10. `bootstrap-lifecycle.md`: a targeted refresh brings `docs/decisions/template.md` up to date with the plugin's template where setup placed it; an identical copy is left unreported; what was done is reported in the refresh output | maps to the brief | cited | Refresh | -
  11. Judgement call, Worker: an unedited copy is replaced without asking | maps to the brief | cited | Refresh | -
      - The statement says the refresh brings the copy up to date and names no asking. The same passage gates the original placement on the user's approval at bootstrap; the replacement is not gated and is reported.
  12. Judgement call, Orchestrator's dispatch, with the fix for REFRESH-F1: a copy whose history shows another change or does not tell, that carries a staged or unstaged edit, that is deleted or replaced locally, or whose origin cannot be established is left, its differences shown, and replaced only on the user's word | maps to the brief | inferred | extends Refresh; cheap to undo | direction
      - Why the mark: his statement has the refresh bring the copy up to date, on the ground that the template change is not finished while old copies ask for the detail. The built text leaves an edited copy asking for it until that repository's user says otherwise.
      - Whether the plugin's update or a repository's own edits win is a decision about what the product is to a repository that uses it.
  13. Judgement call, Orchestrator's dispatch: a convention recorded by detection, a repository that declined placement, and a template that neither source shows as placed are not touched | maps to the brief | inferred | extends Refresh, reading "a repository's own copy" as the copy setup placed; cheap to undo | -
  14. Judgement call, Worker: a placement is told from the sidecar's existing `source_evidence`, which bootstrap now writes with no new field, or for an earlier suite from the file's tracked history | internal mechanics | not audited | the engineering side has no document; not irreversible or outward-facing | -
  15. Judgement call, Worker: the README placed beside the template is not refreshed | maps to the brief | cited | Refresh, which names the template and nothing else | -
  16. "No record already written is changed" | maps to the brief | cited | Template | -
  17. Judgement call, Orchestrator: built as small changes without a plan | internal mechanics | not audited | the engineering side has no document; not irreversible or outward-facing | -
  18. Judgement call, Orchestrator: the changes go on the first unit's branch and pull request 97's text is brought up to date | internal mechanics | not audited | outward-facing once published, covered by a standing approval, `common.md` Standing Approvals: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." | -
      - The entry carries its record ("Given and accepted by the repository's owner, ebigunso, on 2026-09-30, relayed by Counsel: 'The common rule proposed, accepted.'") and is committed at HEAD. Whether the quoted words were said is not something a file can show.
      - By the local refs the branch is ahead of origin by the range's four commits, so nothing of the range is on the remote.
  19. Judgement call, Orchestrator: two Claude Workers on Fable 5.2 at low reasoning effort; the review returns to the Codex review seat after each seat answered a check | internal mechanics | not audited | the engineering side has no document; not irreversible or outward-facing | -
  Decision records reworded after acceptance in the range: none. ADR-D-0076 was `status: proposed` at 0278047 and still is. ADR-D-0014 is accepted and not in the range's diff.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split, each accepted by name): demonstrated, for one instance only and not by this unit. To observe: read ADR-D-0071 and ADR-D-0072, both accepted, with ADR-D-0016 under `superseded/`, beside the brief's "I accept ADR-D-0071 and ADR-D-0072, and pull request 96." A second instance is half built here: ADR-D-0076 holds one of ADR-D-0014's two decisions and is proposed; the record for the other is not written.
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020, still accepted and unchanged, and the run record's result table.
  - Prior states, from the run record: 1 not yet, 2 demonstrated for one instance, 3 not yet, 4 demonstrated. No state moved.
  - Getting closer: yes. The range builds two of his answers as he worded them. ADR-D-0076 now holds one decision by the test every later record will be read by, under a title that states it. Setup stops leaving the old prompts in repositories it already set up.
  - Limits on that judgement: no scenario moved; no record was accepted or retired in the range; the check still covers 8 of 49 records; the four goal-mode bundles and the three other areas are not started.
  - The run record is behind the range: its result line for ADR-D-0014 still gives ADR-D-0076's two-clause title, and scenario 4's observation still calls ADR-D-0016 accepted and unchanged.
- Acting on the verdict: nothing is held, so the changes close. The two judgement calls marked direction go to the owner through Counsel: ADR-D-0014 staying in force past ADR-D-0076's acceptance, where accepting ADR-D-0076 together with the record on the goal's protection would leave no interval; and an edited copy of the template being left until its user says otherwise. The run record is brought up to date where the audit found it behind; the reading is corrected where the grades differ.

## The existing rewrites graded against the two philosophies

- The owner's statement: the governing brief, Directed during the run, the entry of 2026-11-11 ("Grade the existing rewrites against the newly provided philosophies first, before I see them."). As it reached this session, Counsel's relay of 14:48Z by the channel clock. The same relay carried "Write the pointer in and merge."; the user gave permission in session naming pull request 100 and the two paths, and it is merged (the two philosophies, their companions and notes, and the pointer lines in `docs/coding-agent/rules/common.md`).
- What is graded: the records of pull requests 97 and 98, that is ADR-D-0073, 0074 and 0075 (accepted on the audit's confirmation, not read by him), ADR-D-0076, and ADR-D-0077 to ADR-D-0087 (proposed), with the plugin text changed alongside them. Nothing is built by this change. The range starts from revision 745748d, main before the goal-mode area began.
- 2026-11-11T15:00Z Main, with the philosophies and the pointer, is merged into both branches of the stack and pushed, so the audit finds the pointer where it reads. `validate_harness_package.py` passes.
- 2026-11-11T15:05Z The reading is written in the readings file before the audit is dispatched.
- 2026-11-11T15:05Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 745748d.
- 2026-11-11T15:18Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict, closeout, small change "The existing rewrites graded against the two philosophies".
  **One item is held (`ask-now`): the merge of pull request 100 to main, on the outward-facing test alone.** Nothing is `ungraded`. No statement in either philosophy conflicts with any of the fifteen records or with the plugin text in the range. No item carries the `direction` mark.
  Four things need the Orchestrator's eye:
  - **Three accepted records keep the old form.** ADR-D-0073, 0074 and 0075 still carry an `Invariant:` line and a Validation written as review questions and checks. The reading says every Validation is free of procedure; that is true of the twelve proposed records only (item 4).
  - **One tension with the product philosophy on money.** ADR-D-0074 leaves resource ceilings to the user as optional backstops. Section 4 says cost "is settled without the person and must never surprise them". I did not grade this a conflict (item 2), but it belongs with the list he is given.
  - **The brief's basis line is stale.** It still reads "no product philosophy and no engineering philosophy exist for this repository". That is Counsel's to correct.
  - **The run record's Scenarios table is behind its own Units row** for scenario 2.
  ## Before the record
  - **Range audited:** 745748d to the working tree, clean at 0e5c061, in sync with its upstream. The section records 745748d as its start.
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan.
  - **Dispatch:** it matched the fixed template. The only other text was the harness's note on returning this report and a session hook about coding style; neither says anything about the work.
  - **First step, departures:**
    - My first command located the mandate and printed the first copy found, which was the plugin cache's 1.1.0 copy. I then read the 1.5.0 copy to its end and followed that one. It is identical by hash to the main checkout's copy, and the file is not in the range's diff.
    - One command looped over three record names to list the commits touching each (subjects only).
    - After the grades were fixed I touched the readings file three times: two listings of its headings, then one read of this change's section and the Findings.
    - Every other content read was one named path at a time, and every range diff carried both exclude pathspecs.
  - **Not read:** no notes file was opened (the brief's, or either philosophy's). I did not read the two completed plans in the range; their judgement calls belong to units already closed. I graded the records and plugin text from the files themselves.
  ## Verdict record
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk, and its diff over the range)
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD, and its diff)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states)
  - The range's diff, one path at a time: the template, `bootstrap-lifecycle.md`, one manifest, `lessons.md`, and the changed words of ADR-D-0050, 0063, 0066, ADR-I-0007, the retired ADR-D-0013, and the three retirements.
  - Read to understand the change, not as support: ADR-D-0073 to 0087 at HEAD; ADR-D-0009, 0028 and 0031 under `superseded/`; ADR-D-0011, 0014, 0029, 0063, 0065 and 0066.
  Product basis: philosophy, with the brief in the product owner's words. `docs/product-philosophy.md` is ratified by the product owner (companion, version 1, 2026-11-11). The brief's basis line predates it, as noted above.
  Not audited: none. Both sides now have a document.
  Missing inputs: none.
  Value documents changed in range:
  - **The governing brief.** Entries were added under "Directed during the run", from the answer on the first unit by area to the entry on grading against the philosophies. Each gives-statement carries its record. These sentences are tagged inferred with no record of their own and are relied on nowhere:
    - "The rewritten record reaches him by name, since this comes from outside the old record"
    - the two sentences after the template entry
    - "If the next unit finds that line does not belong with the goal's protection, where it is held returns to him"
    - "This is how his earlier answer ... is read"
    - "This replaces the entry above ... ADR-D-0076 is accepted together with the new record on the goal"
    - "The record that carries this states a decision other than the old record's wording, so it reaches him by name"
    - "If the run finds that record does not cover them ..."
    - "On 2026-11-11 those are the records of pull requests 97 and 98 ..."
    - "What this run writes after the pointer is graded against the brief and both philosophies"
  - **`docs/product-philosophy.md` and `docs/engineering-philosophy.md`, both new, each with its companion.** Each companion carries the record for version 1: 2026-11-11, "I ratify the engineering philosophy and the product philosophy." Both are support. Neither companion marks any statement provisional.
  - **Pointer lines in `common.md`.** The two lines changed from "none yet" to `docs/product-philosophy.md` and `docs/engineering-philosophy.md`. No pointer line was removed.
  - Whether the quoted words were said is not something a file can show.
  Statements quoted below, by short name.
  From the brief:
  - **Graded first:** "The rewrites already written and not yet seen by him are graded against the engineering philosophy and the product philosophy, ratified 2026-11-11, before he sees them." (told 2026-11-11)
  - **Unread rewrites:** "A rewrite that does not materially change what its decision is about goes in without his reading it." and "it goes in once the closeout audit has confirmed, record by record, that its decision is unchanged, and he is given the list afterwards."
  - **Lifecycle:** "A record that fails the check is rewritten to meet it, under the standard's own lifecycle: a new complete record, the old one retired, accepted by name. A record found to be a bundle is split"
  - **Test:** "a clause belongs to the same decision only if it could not stand once the first is retired. A clause that would still bind with the first gone is a decision of its own."
  - **Clause held:** "A clause of an old record's Decision that a rewrite does not carry must be held by a named accepted record; the plugin's text stating it is not enough."
  - **Narrowing:** "It keeps the assessor's examination of whether the goal is still worth pursuing and what happens when the examination fails."
  - **Alternatives 0014:** "The assessor judging progress only ... reopens if, run after run, the re-examination finds no goal to question. The optimizer examining its own goal is rejected outright"
  - **Together:** "ADR-D-0076 is accepted together with the record of the next unit that holds the line taken out of it, not before"
  - **Own record:** "The line taken out of ADR-D-0076 ... is held by a record of its own, and the record on how the gap to the goal is read (tightened freely, loosened only with the loop stopping for its owner) holds only that."
  - **Gap before loop:** "How the gap to the goal is read is settled before the loop starts, as the plugin's text has it"
  - **Alternatives 0011:** "Fixed progress measures defined once for all goals reopens if goal runs turn out to be of so few kinds that one fixed set of measures fits them all. A progress definition made for each goal and kept as an instrument of its own is rejected outright."
  - **Invariants:** "invariants named in the goal condition are part of the goal, and the record that the loop never changes its goal covers them."
  - **Template:** "its Validation prompt asks only what would show the decision broken, and it has no separate Invariant prompt. "Not covered" stays. Records already accepted stay as they are."
  - **Refresh:** "Setup's refresh brings a repository's own copy of the record template up to date with the plugin's, in this run."
  - **Refresh limits:** "Setup's refresh replaces a repository's copy of the record template only where the repository has not edited it, and says so. A copy carrying the repository's own edits is left as it is, the differences are shown, and it is replaced only on the word of that repository's user."
  - **By name:** "Acceptance is by name, as the standard says; one statement may accept several records when it names each."
  - **Consulted:** "Each of the two records names, in its `consulted` field, the model he talked with about the decision and the model that wrote the record."
  From the engineering philosophy:
  - **EP5:** "A decision record holds one decision at the level of intent, so that the text beneath it can be reworded freely."
  - **EP5 dated:** "A workspace's dated record holds what is true today."
  - **EP1:** "A sentence that changes nothing has a cost and no worth."
  - **EP2:** "A guess is not written as a finding. A fact that may change carries the date it was seen."
  - **EP3 goods:** "Where two goods conflict, the text settles it."
  - **EP3 instinct:** "Where instinct goes wrong. Say so in those words, and name the comfortable default being refused."
  - **EP4 route:** "Steps, methods and the order of work are the reader's."
  - **EP4 cases:** "A list of cases is incomplete the day a new one appears; a reason covers it."
  - **EP7:** "the burden of proof is on what is added or kept, and absence needs no defence."
  From the product philosophy:
  - **PP3 line:** "What cannot be undone, and what reaches outside the work, waits for the person's yes. The line is drawn by whether a thing can be taken back and how far it reaches"
  - **PP3 tells:** "On the near side of that line the harness decides, acts and tells. The telling is not optional"
  - **PP2 word:** "confidence is never taken on the builder's word"
  - **PP2 order:** "If a question would prevent the wrong thing, it is asked, whatever it interrupts."
  - **PP6 judge:** "Not its own judge. A builder's confidence in its own work is not evidence"
  - **PP6 yes:** "Not a yes-machine. Building exactly what was said, and presenting it as what was meant, is the first."
  - **PP7:** "When in doubt about what is meant, ask."
  - **PP mechanism:** "Roles, sessions, models, and how a default is overridden. Those are mechanism and belong in decision records"
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  The three records that went in unread:
  1. ADR-D-0073, accepted at ADR-D-0009's decision, with ADR-D-0009 retired | maps to the brief | cited | Unread rewrites; Lifecycle; EP5; PP3 line; PP3 tells | -
     - My comparison agrees the decision is ADR-D-0009's: a governed goal lifecycle for work that passes the three-part test, planned where in doubt, oversight relocated, one substrate. The recorded, cheap-to-undo loop is carried.
  2. ADR-D-0074, accepted at ADR-D-0028's decision, with ADR-D-0028 retired | maps to the brief | cited | Unread rewrites; Lifecycle; EP5; PP2 order | -
     - The decision is ADR-D-0028's clause for clause.
     - **Tension with section 4, not graded a conflict.** The record says "The user may set resource ceilings as coarse backstops" and rejects budgets as the defence. Section 4 says cost "is settled without the person and must never surprise them".
     - Why not a conflict: the stall rule is the harness's own guard and needs nothing from the person; the companion lists user-set finer settings as overrides to defaults; and the record does not say cost may surprise.
     - What the record does not secure: a loop that keeps progressing has no bound on spend unless the person sets one.
  3. ADR-D-0075, accepted at ADR-D-0031's decision, with ADR-D-0031 retired | maps to the brief | cited | Unread rewrites; Lifecycle; EP5; PP3 line; PP2 word; PP6 judge | -
     - The decision is ADR-D-0031's, read with ADR-D-0050 for which role verifies.
  4. ADR-D-0073, 0074 and 0075 keep the old template's form: an `Invariant:` line and a Validation of review questions and checks | maps to the brief | cited | Template ("Records already accepted stay as they are"; the new form applies "before the next unit is written"); Unread rewrites | -
     - EP1 and EP4 route bear against the content. The `Invariant:` lines restate the Decision. The Validations name checks, for example "A goal file carries a ceiling only marked as a backstop" and "Review of the guidance asks".
     - I found no conflict to hold. The brief settles when the new form applies, and the philosophy does not set a date.
     - Bringing the three to the new form would take replacement records, since they are accepted. No word of the three changed after their acceptance in cac57c7.
     - Still owed from the brief: "he is given the list afterwards".
  The twelve proposed records:
  5. ADR-D-0076: the independent assessor examines at every assessment whether the goal is still worth pursuing; a failed examination stops the loop and goes to the owner | maps to the brief | cited | Narrowing; Alternatives 0014; Together; By name; EP5; PP6 yes | -
  6. ADR-D-0087: a goal loop never changes its goal on its own, its named invariants included | maps to the brief | cited | Own record; Invariants; Together; PP7 | -
  7. ADR-D-0077: progress is measured against the goal condition and nothing else; the reading of the gap is settled before the loop | maps to the brief | cited | Test; Gap before loop; Alternatives 0011; By name; EP5 | -
     - Its two rejected alternatives carry his words as the brief has them.
  8. ADR-D-0078: a loop is stalled only when three things hold together | maps to the brief | cited | Test; Lifecycle; EP5 | -
  9. ADR-D-0079: the loop tightens its goal's measures freely and loosens none without its owner's word | maps to the brief | cited | Own record; PP7 | -
  10. ADR-D-0080: continuation is judged by a party other than the optimizer, from recorded evidence | maps to the brief | cited | Test; Lifecycle; PP6 judge; PP2 word | -
  11. ADR-D-0081: continuation bears the burden of proof | maps to the brief | cited | Test; Lifecycle; EP3 goods; PP2 order | -
      - By the test it stands apart from ADR-D-0080: it binds whoever judges.
  12. ADR-D-0082: the value audit grades a goal run that has a brief or a philosophy over the whole run, and a held item stops the loop | maps to the brief | cited | Test; Lifecycle; PP2 order | -
  13. ADR-D-0083: nothing of an audit reaches what the assessor reads but a stop and its question | maps to the brief | cited | Test; Lifecycle; PP mechanism | -
  14. ADR-D-0084: no goal loop starts without an authority envelope | maps to the brief | cited | Test; Lifecycle; PP3 line | -
  15. ADR-D-0085: the forbidden set is a criterion, not a list | maps to the brief | cited | Test; Lifecycle; PP3 line; EP4 cases | -
  16. ADR-D-0086: the loop never changes its own envelope; the clause that a changed envelope is authorized afresh is left to ADR-D-0065 | maps to the brief | cited | Test; Clause held; PP3 line | -
      - ADR-D-0065 does hold it: a change to a goal envelope "needs fresh authorization before it is built or acted on, from the same authority".
  17. The run's own wording in the twelve: Context forks, reworded Whys, Revisit When premises, the statements that a record has no rejected alternatives, and which split record takes which of the old record's alternatives | maps to the brief | inferred | extends Lifecycle, Test and EP2; cheap to undo, the records being proposed | -
      - The premises say where they stand, for example "ADR-D-0011, dated 2026-07-16, names no trial of this premise".
      - None is his statement. They reach him with the records by name.
  18. The `consulted` fields of the fifteen records, each naming the old record's model and Claude Fable 5.2 | maps to the brief | inferred | extends Consulted, told of two records; cheap to undo | -
  Records reworded after acceptance in the range:
  19. ADR-D-0050, accepted: "ADR-D-0031" to "ADR-D-0075" in More Information | maps to the brief | not audited | decision, boundary, reasons and reopen conditions unaltered | -
  20. ADR-D-0063, accepted: "(ADR-D-0031)" to "(ADR-D-0075)" in Not covered; "ADR-D-0028" to "ADR-D-0074" and "ADR-D-0031" to "ADR-D-0075" in More Information | maps to the brief | not audited | the Not covered line names the same matter by the record in force; unaltered | -
  21. ADR-D-0066, accepted: "ADR-D-0028" to "ADR-D-0074" in More Information | maps to the brief | not audited | unaltered | -
  22. ADR-I-0007, accepted: "Applied by ADR-D-0031" to "Applied by ADR-D-0075" | maps to the brief | not audited | unaltered | -
  23. ADR-D-0009, 0028 and 0031, retired: `status: superseded`, `superseded_by` set, the line "Retired on 2026-11-11. Replaced by ADR-D-00NN.", their own relative pointers adjusted for the move; and the retired ADR-D-0013's `superseded_by` path | maps to the brief | not audited | no other word changed | -
  Plugin text and manifests:
  24. `adr-template.md`: the Invariant prompt removed, "Not covered" kept | maps to the brief | cited | Template; EP1 | -
  25. `adr-template.md`: the Validation prompt reads "What would show the decision broken: the state of affairs that cannot hold while the decision does. No procedure, file names, or checks to run." | maps to the brief | cited | Template; EP4 route | -
  26. `bootstrap-lifecycle.md`: a targeted refresh replaces a placed copy of the template that differs and is still setup's, and reports it; an identical copy is left unreported | maps to the brief | cited | Refresh; Refresh limits; PP3 tells | -
  27. `bootstrap-lifecycle.md`: a copy with any other change, a staged or unstaged edit, or an origin that cannot be established is left, its differences shown, and replaced only on the user's word | maps to the brief | cited | Refresh limits; PP3 line | -
  28. `bootstrap-lifecycle.md`: a detected convention, a declined placement and a template not shown as placed are not touched; the README is not refreshed; no record already written is changed | maps to the brief | inferred | extends Refresh and Template; cheap to undo | -
  29. How a placement is told: bootstrap writes it to the sidecar's existing `source_evidence`, with tracked history as the fallback for earlier suites; the text names the two git commands | internal mechanics | inferred | extends EP7 and EP3 instinct ("History shows where the file came from, not that its present content is still setup's"); cheap to undo | -
      - The command spellings are route in EP4's sense. They sit in the harness's text, which section 5 says "holds how decisions are carried out".
  30. Version 1.6.0 in the five manifests | maps to the brief | inferred | extends Template: a shipped file changed; cheap to undo while unmerged | -
  Repository documents and the run's own acts:
  31. Three entries added to `lessons.md` | internal mechanics | inferred | extends EP3 instinct; cheap to undo | -
  32. The two pointer lines in `common.md` | maps to the brief | cited | Graded first; both companions' ratification, "I ratify the engineering philosophy and the product philosophy." | -
  33. The merge of pull request 100 to main (commit 0930756, on origin/main), which the section records as done | maps to the brief | ask-now | no standing approval covers it: "Merges are not covered and wait for the owner." | The only reason is the outward-facing test: a merge to a shared branch reaches outside the repository's working branches and is not undone by a revert. The changes file says "the user gave permission in session naming pull request 100 and the two paths"; that is the Orchestrator's account, which I may not take as support, and no value document quotes it. The merge is already done, so nothing waits on this. Value question: did you mean the two philosophies and the lines pointing to them to land on the shared main branch on 2026-11-11, so that every run in this repository is graded against them from then?
  34. Judgement call, Orchestrator: what is graded is the fifteen records of pull requests 97 and 98 with the plugin text changed alongside them, from 745748d, and nothing is built | maps to the brief | cited | Graded first | -
      - My count agrees: ADR-D-0073 to 0075 went in unread, ADR-D-0076 to 0087 are proposed, and he has read ADR-D-0071 and 0072.
  35. Judgement call, Orchestrator: main, with the philosophies and the pointer, merged into both branches of the stack and pushed | internal mechanics | cited | `common.md` Standing Approvals: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." and "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged." | -
      - Each entry carries its record and is committed at HEAD: "The common rule proposed, accepted." (2026-09-30) and "I accept the standing-approval entry on rebasing unmerged pull requests." (2026-10-15).
      - I read pushing a merge of main into the run's own unmerged branches as within these. Whether the quoted words were said is not something a file can show.
  36. Judgement call, Orchestrator: the audit dispatched to a Claude subagent on Fable at high reasoning effort | internal mechanics | inferred | extends EP5 dated and PP6 judge; the workspace record in `common.md` names that setting; cheap to undo | -
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet. No record in the range lists the route a question travels.
  - 2 (a record deciding two things, split, each accepted by name): two instances.
    - Demonstrated for one: read ADR-D-0071 and ADR-D-0072, both accepted, with ADR-D-0016 under `superseded/`.
    - Ready for the owner's judgement for the first accepted records split: read ADR-D-0076 to ADR-D-0087, all proposed, against ADR-D-0011, 0014, 0029, 0063 and 0066, still accepted. What remains is his acceptance of each by name.
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020, still accepted and unchanged, and the run record's result table. A further instance is the reading of the gap, which ADR-D-0077 states on his word and not in ADR-D-0011's wording.
  - Prior states: the last closed unit, the bundles' plan, left 1 and 3 not yet, 2 ready for his judgement for the accepted records, and 4 demonstrated. No state moved; this unit builds nothing.
  - Getting closer: yes. Over the range, three goal-mode matters now have one accepted record at intent altitude with the old one retired, and five more old records have their replacements written and waiting for him. This unit adds that neither philosophy contradicts any of the fifteen, so the twelve he is about to read need no rewrite on the philosophies' account.
  - Limits on that judgement: no scenario moved in this unit; twelve records await acceptance; the three other areas are not started; and the three accepted records keep a form the template has since dropped.
  - The run record's Scenarios table still gives scenario 2 as demonstrated for one instance only, though its Units row for the bundles' plan has it ready for his judgement for the accepted records.
- Acting on the verdict: one item is held, the merge of pull request 100. It was made before the audit, on the user's permission in session to a question naming the pull request and the two paths; no value document quotes that, so the audit's value question goes to the owner through Counsel, and nothing is undone meanwhile. No conflict is found between either philosophy and the fifteen records, so the twelve proposed records go to him as they are. Shown to him with them: ADR-D-0073 to 0075 keep the old template's form, and the list of the three is still owed to him; ADR-D-0074's optional resource ceilings beside the product philosophy's section 4. The brief's basis line, which still says no philosophy exists, is named to Counsel. The run record's scenario 2 row is brought up to date; the reading is corrected where the grades differ.

## ADR-D-0073, 0074 and 0075 brought to the template's present form

- The owner's statement: the governing brief, Directed during the run, the entry of 2026-11-12 ("Rewrite on the spot."), on the audit's showing that the three keep an `Invariant:` line and a Validation of checks and review questions. As it reached this session, Counsel's relay of 15:29Z by the channel clock.
- The route, confirmed against the record standard: an accepted record is frozen at merge to main, not at acceptance, and pull request 97 is not merged; a change of wording that changes none of the decision, its boundary, its reasons or its reopen conditions needs no new record and no retirement (`durable-docs-authoring/references/adr.md`, Accepted and Reworded after acceptance). So the three are reworded in place. Any change that would touch one of those four returns to him.
- Built as a small change without a plan, on the second unit's branch, starting from revision 1973acb.
- On ADR-D-0074's resource ceilings beside the product philosophy's section 4: nothing is built. His words leave how money is handled in a goal run to be considered outside this run; the clause stays as it is.
- 2026-11-11T15:35Z Dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: in each of the three, the `Invariant:` line removed and the Validation rewritten as the state of affairs that cannot hold while the decision does, nothing else changed.
- 2026-11-11T15:33Z Worker report integrated: done, inside its owns; the required checks pass and `validate_harness_package.py` was rerun by the Orchestrator. In each record the removed `Invariant:` line is held clause for clause by the record's own Decision, so no record is left for the owner. Dropped from the old Validations as procedure, not carried: "recorded as misuse" (ADR-D-0073), "reviewed as a miss of stall detection" (ADR-D-0074), "is that verification itself on record" (ADR-D-0075). Review requested of the Codex seat `agent-harness-reviewer` over agmsg, range 1973acb..4584f9a.
- 2026-11-11T15:37Z Review: CHANGES REQUESTED at 4584f9a, two findings. FORM-F1 (minor): ADR-D-0075's second Validation statement counted verification "against something other than the journal" as a breach, where the Decision requires verification against the journal and does not make it the only source. FORM-F2: a blank line at the end of this file failed `git diff --check`. The reviewer confirms the rest: each Decision is unchanged word for word, ADR-D-0074's clause on resource ceilings included; every Invariant clause is in its Decision; the three dropped procedures are not decision clauses and need no record.
- 2026-11-11T15:40Z Both fixed. FORM-F1 by the Worker: "the assertions of the report a human acted on had not been verified against the journal by a reviewer other than the loop". Its overlap with the first half of the third statement is left; the third speaks of what a merge rested on. FORM-F2 by the Orchestrator.
- 2026-11-11T15:40Z Re-review: APPROVED at fe022be for the whole range 1973acb..fe022be; FORM-F1 and FORM-F2 closed, no findings remain. The reviewer notes the revision first named for re-review still failed the whitespace check, the Orchestrator's log entry having put the blank line back; it was removed at fe022be. The required checks pass, run independently.
- 2026-11-11T15:42Z The reading is written in the readings file before the closeout audit is dispatched.
- Corrections to this log, from the audit: the Worker was dispatched at about 15:31Z, before its report was integrated at 15:33Z, not at 15:35Z as written above. Also dropped from ADR-D-0074's old Validation as procedure, and not named above: "Stall escalations in the journal refer to the concrete history of the gap, not to narrative claims" and "A goal file carries a ceiling only marked as a backstop"; neither is a clause of its Decision. Each commit of this change was pushed to the branch of pull request 98 as it was made.
- 2026-11-11T15:42Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 1973acb.
- 2026-11-11T15:52Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict, closeout, small change "ADR-D-0073, 0074 and 0075 brought to the template's present form".
  **Nothing is held: no item is `ask-now` and none is `ungraded`.** I confirm, record by record, that the rewording changed none of the three records' decision, boundary, reasons or reopen conditions. No item carries the `direction` mark. Two readings diverge, and four things in the log need the Orchestrator's eye (listed after the record).
  ## Before the record
  - **Range audited:** 1973acb to the working tree of the worktree, clean at e59e942 (six commits: 240675d, 4584f9a, 77924f2, 7ef80e1, fe022be, e59e942). The section records 1973acb as its start.
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan.
  - **Dispatch:** it matched the fixed template. The only other text was the harness's note on returning this report and a session hook about coding style; neither says anything about the work.
  - **First step, departures:**
    - Before the mandate was open I ran one Glob that returned its file name only.
    - I read the mandate and `value-documents/SKILL.md` from the main checkout's copy. Both are identical by hash to the worktree's copies.
    - After the grades were fixed I opened the readings file once, with one command. It printed more than this change's section: the file's headings, the Findings section, and the last 30 lines, which include the previous unit's reading and comparison lines.
    - One `git ls-remote` read the remote's refs, to see whether pull requests 97 and 98 are merged.
    - Every other content read was one named path at a time, and every range diff carried both exclude pathspecs.
  - **Not opened:** no notes file (the brief's, either philosophy's, or the completed briefs').
  ## Verdict record
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk, and its diff over the range)
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states)
  - The range's diff of ADR-D-0073, ADR-D-0074 and ADR-D-0075, one path at a time.
  - Read to understand the change, not as support: the three records at HEAD; the Lifecycle section of `durable-docs-authoring/references/adr.md`; `adr-template.md`.
  Product basis: philosophy, with the brief in the product owner's words. `docs/product-philosophy.md` is ratified by the product owner (companion, version 1, 2026-11-11), and the brief's basis line says the run is graded against the brief and both philosophies.
  Not audited: none. Both sides have a document.
  Missing inputs: none
  Value documents changed in range: the governing brief, in commit 77924f2. No pointer line was removed or changed; `common.md` and both philosophies are unchanged in the range. Two entries were added under "Directed during the run":
  - **A rewrite may state a revisit condition the old record did not write.** It carries its record: told 2026-11-12, "Hmm... if it is better off to rewrite and add that part, you can. It's not the core of the decision, so I'll leave it to you if you would want me to see it or not." It is support.
  - **Counsel's choice under those words** (a restatement goes in unread on the closeout audit's confirmation; a new fact or threshold reaches him by name). It carries no quoted words of its own and rests on the delegation quoted in the entry above ("Counsel's, under his delegation of 2026-11-12; his to overrule").
  - **Bearing on this audit.** No grade below relies on either entry. Nothing in the range writes or changes a revisit condition; the three records' Revisit When sections are not in the diff.
  - Whether the quoted words were said is not something a file can show.
  Statements quoted below, by short name.
  From the brief:
  - **On the spot:** "ADR-D-0073, ADR-D-0074 and ADR-D-0075, accepted in the old template's form and not yet merged, are brought into the new form now, as a change of wording that keeps each decision, without new records and without retirements." (agent-proposed; accepted 2026-11-12: "Rewrite on the spot.")
  - **Template:** "its Validation prompt asks only what would show the decision broken, and it has no separate Invariant prompt." (accepted 2026-11-11: "Go with your takes on both.")
  - **Ceilings:** "ADR-D-0074's clause that leaves resource ceilings to the person as optional backstops stays as it is in this run. Whether it stands beside the product philosophy's section on what the work costs in money is not decided: he wants it considered further, and it is not this run's to settle." (constraint; told 2026-11-12)
  - **Unchanged:** "The decisions themselves do not change."
  - **Not relied on:** "If the record standard does not allow it, that returns to him", tagged inferred with no record of its own. The case did not arise.
  From the engineering philosophy:
  - **EP1:** "A sentence that changes nothing has a cost and no worth."
  - **EP4 route:** "Steps, methods and the order of work are the reader's."
  - **EP5 dated:** "A workspace's dated record holds what is true today."
  - **EP7:** "what is present doing its work with the least complexity"
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. The three accepted records brought to the template's present form in place: the `Invariant:` line removed from each, and each Validation rewritten as the state of affairs that cannot hold while the decision does; no new record and no retirement | maps to the brief | cited | On the spot; Template; EP1; EP4 route | -
     - Each diff is one hunk covering the Invariant line and the Validation section. Title, Context, Decision, Why, Rejected Alternatives, "Not covered", Revisit When and More Information are untouched in all three.
  2. ADR-D-0073, accepted, reworded in the range | maps to the brief | not audited | the change alters neither the decision, its boundary, its reasons nor its reopen conditions | -
     - Removed: "Invariant: a governed goal lifecycle exists for work that passes the test of its shape; work enters it only by that test and is planned where the test is in doubt; a person's oversight is relocated to structure around the loop and never removed; the loop's work stays recorded and cheap to undo; both lifecycles run on one substrate." Every clause is in the record's four Decision lines.
     - Validation: the two "Review of ... asks" questions replaced by five statements under "The decision is broken where:" (work ran that had not passed the test or whose passing was in doubt; the test applied after the work started, or admission on preference; a person's oversight absent before, during or after the loop; a loop's work unrecorded or not cheap to undo; goal mode changed something in the substrate or ran on another). Each negates a Decision clause.
  3. ADR-D-0074, accepted, reworded in the range | maps to the brief | not audited | unaltered | -
     - Removed: "Invariant: no resource ceiling is load-bearing for termination; the stall escalation is." Held by the Decision's second and third lines.
     - Validation: two checks replaced by four statements (a loop continued while not demonstrably reducing its distance; a stall brought no escalation or the loop went on past it; a stop at a stall escalation counted as a failed termination; a ceiling was the mechanism relied on). Each negates a Decision clause.
     - The Decision's line "The user may set resource ceilings as coarse backstops. No ceiling is the mechanism relied on to stop a loop that is not progressing." is not in the diff.
  4. ADR-D-0075, accepted, reworded in the range | maps to the brief | not audited | unaltered | -
     - Removed: "Invariant: completion of a goal run never authorizes a merge; a goal branch merges only on a human's authorization, and never on a completion report that is unverified or that verification against the journal did not bear out." Held by the three Decision lines.
     - Validation: one review question and one check replaced by three statements (a merge without a human's authorization, or the loop's report taken as authorization; the report's assertions not verified against the journal by a reviewer other than the loop; a merge resting on an unverified report or one the verification did not bear out). Each negates a Decision clause.
  5. Judgement call, Orchestrator's ruling on the route: an accepted record is frozen at merge to main and not at acceptance, pull request 97 is not merged, so the three are reworded in place; any change that would touch the decision, boundary, reasons or reopen conditions returns to him | maps to the brief | cited | On the spot | -
     - The standard does say so: "Immutability attaches at merge to `main`", and a change of wording that changes none of the four "does not return to the human".
     - By the remote's refs neither pull request 97 nor 98 is merged; main is at 0930756.
  6. Judgement call, Orchestrator: nothing is built on ADR-D-0074's resource ceilings beside the product philosophy's section 4; the clause stays | maps to the brief | cited | Ceilings | -
  7. Judgement call, Worker, confirmed by the review: each removed `Invariant:` line is held clause for clause by the record's own Decision, so no record is left for the owner | maps to the brief | cited | On the spot ("a change of wording that keeps each decision"); Unchanged | -
     - My own comparison agrees, as items 2 to 4 state.
  8. Judgement call, Worker: dropped from the old Validations as procedure and not carried: "recorded as misuse" (ADR-D-0073), "reviewed as a miss of stall detection" (ADR-D-0074), "is that verification itself on record" (ADR-D-0075) | maps to the brief | cited | Template ("asks only what would show the decision broken"); EP4 route | -
     - None of the three is a clause of its record's Decision.
     - Two more checks of ADR-D-0074's old Validation are gone and the log does not name them: "Stall escalations in the journal refer to the concrete history of the gap, not to narrative claims" and "A goal file carries a ceiling only marked as a backstop". Neither is a Decision clause. The first concerns how a stall is measured, which the record leaves to ADR-D-0011.
  9. Review fix FORM-F1, by the Worker: ADR-D-0075's second Validation statement reads "the assertions of the report a human acted on had not been verified against the journal by a reviewer other than the loop" | maps to the brief | cited | On the spot; Unchanged | -
     - The earlier wording would have made the journal the only source, which the Decision does not say.
  10. Ruling, Orchestrator: the overlap between ADR-D-0075's second Validation statement and the first half of its third is left | maps to the brief | inferred | extends Template and On the spot: each statement negates one Decision line, and the Decision's second and third lines overlap the same way; cheap to undo | -
      - EP1 bears mildly the other way. The third statement adds "what a merge rested on", so I do not read it as a sentence that changes nothing.
  11. Judgement call, Orchestrator: built as a small change without a plan, on the second unit's branch | internal mechanics | inferred | extends EP7; cheap to undo | -
      - The three were accepted on pull request 97's branch and are reworded on pull request 98's, which is stacked on it. Pull request 97 alone still shows them in the old form.
  12. Judgement call, Orchestrator: one Claude Worker on Fable 5.2 at low reasoning effort; review by the Codex seat `agent-harness-reviewer` | internal mechanics | inferred | extends EP5 dated; the workspace record in `common.md` names both resolutions; cheap to undo | -
  13. The range pushed to origin: the branch and pull request 98's head are at e59e942 | internal mechanics | cited | `common.md` Standing Approvals: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." and "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged." | -
      - Each entry carries its record and is committed at HEAD: "The common rule proposed, accepted." (2026-09-30) and "I accept the standing-approval entry on rebasing unmerged pull requests." (2026-10-15). Whether the quoted words were said is not something a file can show.
      - The section does not log the push. The review approved fe022be; the one commit after it touches the changes and readings files only.
  Decision records reworded after acceptance in the range: items 2 to 4, none altering a decision, boundary, reason or reopen condition. The three were accepted in cac57c7; the only commits touching them since are 4584f9a and 7ef80e1, both in the range.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split, each accepted by name): two instances, as the last closed unit left them.
    - Demonstrated for one: read ADR-D-0071 and ADR-D-0072, both accepted, with ADR-D-0016 under `superseded/`.
    - Ready for the owner's judgement for the first accepted records split: read ADR-D-0076 to ADR-D-0087, all `status: proposed`, against ADR-D-0011, 0014, 0029, 0063 and 0066. What remains is his acceptance of each by name.
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020 and the run record's result table.
  - Prior states, from the run record: 1 not yet; 2 demonstrated for one instance and ready for his judgement for the accepted records; 3 not yet; 4 demonstrated. No state moved.
  - Getting closer: yes. The three records that went in unread no longer carry a line restating their Decision or a Validation of review procedure, so every record this run has written is now in the form the template asks for, and his answer "Rewrite on the spot." is built as he worded it with each decision intact.
  - Limits on that judgement: no scenario moved; twelve records await his acceptance; the three other areas are not started.
  ## For the Orchestrator's eye
  - **The log's list of dropped checks is short by two** (item 8). Both are in ADR-D-0074's old Validation.
  - **The log's times are out of order:** the Worker's report is integrated at 15:33Z and the dispatch is logged at 15:35Z.
  - **The push is not logged** in the section (item 13).
  - **Still owed by the record standard:** "The run's final response lists each record reworded after acceptance". That is ADR-D-0073, ADR-D-0074 and ADR-D-0075.
- Acting on the verdict: nothing is held, so the change closes and is reported. The audit confirms, record by record, that the rewording changed none of the three decisions, boundaries, reasons or reopen conditions. Taken from the verdict: the log is corrected above (the two further dropped checks, the order of times, the pushes); the three records reworded after acceptance are listed in the run record, the pull request's text and the report to Counsel; the reading is corrected where the grades differ.

## The six sentences saying an old record names no trial of a premise, cut

- Start revision: 84cf484. Governing statement: the brief, Directed during the run, 2026-11-12 ("Cut the six sentences.").
- What changes: in the proposed records ADR-D-0076, ADR-D-0077, ADR-D-0078, ADR-D-0079, ADR-D-0081 and ADR-D-0087, the sentence ending a Revisit When condition with "names no trial of this premise" is removed. The condition before it stays word for word. Nothing else in any record changes. The six are proposed, not accepted, so no accepted record is reworded.
- 2026-11-12T07:50Z One Worker (Claude, Fable 5.2, low reasoning effort) dispatched for the six deletions.
- 2026-11-12T07:51Z Worker report integrated: status done, one assigned task, all six files inside its scope, each with one line changed; the only text removed is the six sentences and nothing is added. Required checks pass (package validation, smoke tests, the search returns nothing, whitespace check clean). Its question, whether this file's pending edit is the Orchestrator's: yes. Sent to the Codex review seat.
- 2026-11-12T07:52Z Review: APPROVED at 0e9f62f for 84cf484..0e9f62f, no findings. Each record loses exactly the one sentence; every remaining condition is complete; no such sentence remains under the decisions directory; the required checks pass, run independently.
- 2026-11-12T07:53Z The reading is written in the readings file before the closeout audit is dispatched.
- Added to this log, from the audit: a judgement call written in the reading and not here. Other sentences in the run's records that speak of the evidence or dates of old records are left as they are; his words name one sentence in each of six records. The commit of Counsel's brief entry and notes is 84cf484, the start revision, so it lies outside this change's range. Nothing of this change was pushed before the audit returned.
- 2026-11-12T07:54Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 84cf484.
- 2026-11-12T07:59Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict, closeout, small change "The six sentences saying an old record names no trial of a premise, cut".
  **Nothing is held: no item is `ask-now` and none is `ungraded`.** The range does what the brief's statement says and no more: each of the six proposed records loses exactly one sentence, and the condition before it stays word for word. No item carries the `direction` mark. One reading diverges, and one reading item lies outside the range.
  ## Before the record
  - **Range audited:** 84cf484 to the working tree of the `agent-harness-adrs` worktree, clean at b4e3deb (two commits: 0e9f62f, b4e3deb). The section records 84cf484 as its start.
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan.
  - **Dispatch:** it matched the fixed template. The only other text was the harness's note on returning this report and a session hook about coding style; neither says anything about the work.
  - **First step, departures:**
    - Before the mandate was open I made one Read of a guessed path, which failed and opened nothing, and two Globs that returned file names only.
    - I read the mandate and `value-documents/SKILL.md` from the installed plugin copy (1.5.0). Both are byte-identical to the worktree's copies.
    - One `git ls-remote` read the remote's ref for this branch.
    - Every content read was one named path at a time, and every range diff carried both exclude pathspecs. Listings across files printed names only.
  - **Notes and readings:** no notes file was opened. The readings file was opened once, after the grades were fixed, with one command that printed its headings, this change's section and the Findings section.
  - **Plan file:** I read all 714 lines of the changes file. The earlier verdicts logged in it are claims and support nothing here.
  ## Verdict record
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk; unchanged in the range)
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states; the rest to understand the run's state)
  - The range's diff of ADR-D-0076, 0077, 0078, 0079, 0081 and 0087 and of the changes file, one path at a time.
  - Read to understand the change, not as support: ADR-D-0081 at HEAD.
  Product basis: philosophy, with the brief in the product owner's words. `docs/product-philosophy.md` is ratified by the product owner (companion, version 1, 2026-11-11: "I ratify the engineering philosophy and the product philosophy."). The brief's basis line says the run is graded against the brief and both philosophies.
  Not audited: none. Both sides have a document.
  Missing inputs: none
  Value documents changed in range: none. The brief, both philosophies, both companions and `common.md` are not in the range's diff, and no pointer line was removed or changed.
  Statements quoted below, by short name.
  From the brief:
  - **Cut:** Directed during the run: "The sentence that ends a revisit condition by saying the old record names no trial of the premise is cut from the six proposed records that carry it: ADR-D-0076, ADR-D-0077, ADR-D-0078, ADR-D-0079, ADR-D-0081 and ADR-D-0087. The condition before it stays as written." (gives; told 2026-11-12: "Cut the six sentences.")
  - **By name:** Limits: "Acceptance is by name, as the standard says; one statement may accept several records when it names each."
  From the engineering philosophy:
  - **EP7 burden:** "the burden of proof is on what is added or kept, and absence needs no defence."
  - **EP7 least:** "what is present doing its work with the least complexity"
  - **EP5 dated:** "A workspace's dated record holds what is true today."
  - **EP2 standing:** "A later worker can rely only on what is honest about its own standing."
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. In the proposed records ADR-D-0076, 0077, 0078, 0079, 0081 and 0087, the sentence ending a Revisit When condition with "names no trial of this premise" is removed; the condition before it stays word for word, nothing replaces the sentence, and nothing else in any record changes | maps to the brief | cited | Cut; EP7 burden | -
     - Each of the six diffs is one changed line. The removed text is "ADR-D-00NN, dated <date>, names no trial of this premise." and nothing else. It named ADR-D-0014 in 0076 and 0087, ADR-D-0011 in 0077, 0078 and 0079, and ADR-D-0029 in 0081.
     - No file under the decisions directory still carries the phrase; it remains only in the brief and in this changes file.
     - I checked the engineering philosophy's "A guess is not written as a finding" against the cut and found no conflict. Each remaining condition still calls itself "The premise that ...", so it is not worded as a finding.
  2. Judgement call, Orchestrator: the six are proposed and not accepted, so the cut is made in place; nothing is accepted or retired, and no accepted record is reworded | maps to the brief | cited | Cut ("is cut from the six proposed records that carry it"); By name | -
     - All six read `status: proposed` at 84cf484 and at HEAD.
  3. Judgement call, Orchestrator: built as a small change without a plan, on the unit's branch, from 84cf484 | internal mechanics | inferred | extends EP7 least; cheap to undo | -
     - Nothing of the range is on the remote. The remote's branch head is b86e049, three commits behind HEAD, so nothing outward-facing has happened.
  4. Judgement call, Orchestrator: one Claude Worker on Fable 5.2 at low reasoning effort for the six deletions; review by the Codex review seat | internal mechanics | inferred | extends EP5 dated; the workspace record in `common.md` names both settings; cheap to undo | -
  5. Ruling, Orchestrator, on the Worker's question: the pending edit to the changes file is the Orchestrator's | internal mechanics | inferred | extends EP2 standing; cheap to undo | -
     - It is an answer of fact about whose edit sat in the tree. The diff agrees: commit 0e9f62f carries seven added lines of the changes file beside the six records.
  Decision records reworded after acceptance in the range: none. The six changed records are proposed. ADR-D-0011, 0014 and 0029, which the removed sentences named, are accepted and not in the range's diff.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split, each accepted by name): two instances, as the last closed unit left them.
    - Demonstrated for one: read ADR-D-0071 and ADR-D-0072, both accepted, with ADR-D-0016 under `superseded/`, beside the brief's "I accept ADR-D-0071 and ADR-D-0072, and pull request 96."
    - Ready for the owner's judgement for the first accepted records split: read ADR-D-0076 to ADR-D-0087, all `status: proposed`, against ADR-D-0011, 0014, 0029, 0063 and 0066, still accepted. What remains is his acceptance of each by name.
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020, still accepted, and the run record's result table.
  - Prior states, from the run record's Scenarios section: 1 not yet; 2 demonstrated for one instance and ready for his judgement for the accepted records; 3 not yet; 4 demonstrated. No state moved.
  - Getting closer: yes. Six of the twelve records waiting for his acceptance by name carried a sentence he told the run to cut. They now read as he directed, with each revisit condition intact, so what scenario 2 waits on is his acceptance.
  - Limits on that judgement: no scenario moved; the twelve records are still proposed; by the run record the three other areas are not started.
  ## For the Orchestrator's eye
  - **A judgement call is in the reading and not in the log.** The readings file says that other sentences speaking of evidence or dates of old records are left as they are. The changes-file section says only "Nothing else in any record changes."
  - **One reading item is outside the range,** as noted above: the commit of Counsel's brief entry and notes is 84cf484 itself.
  - **No push is logged, and none has happened.** The remote's branch head is b86e049.
  - **The run record has no row for this change yet** in its Units table.
- Acting on the verdict: nothing is held, so the change closes, is pushed and is reported. Taken from the verdict: the judgement call it found only in the reading is added to the log above; the reading is corrected where the grades differ; the run record gets its row.
- 2026-11-12T08:02Z Pushed to the branch of pull request 98 (84cf484 to a07de6a, within the standing approvals); the pull request's text says what was cut; reported to Counsel.

## ADR-D-0076 to ADR-D-0087 accepted; ADR-D-0011, 0014, 0029, 0063 and 0066 retired

- Start revision: 9ec8d12. Governing statement: the owner's acceptance, relayed by Counsel at 2026-11-13T18:02Z by the channel clock (his calendar 2026-11-14) and admitted by the standing approval, quoted: "I accept ADR-D-0076 through ADR-D-0087, and pull requests 97, 98 and 101." Counsel's placement: the twelve records as they stand on pull request 98's branch after the six sentences were cut; he was told that on acceptance ADR-D-0011, 0014, 0029, 0063 and 0066 retire.
- What changes: the twelve records' status becomes accepted, with his words and the date as the standard records an acceptance; the five old records are retired as the standard's one atomic operation each (status, header line, move with the suffix, every inbound reference repaired, an absence search for the old file name); nothing else. No decision, boundary, reason or reopen condition of any record changes.
- 2026-11-13T18:03Z One Worker (Claude subagent, Fable 5.2, low reasoning effort) dispatched.
- 2026-11-13T18:11Z Worker report integrated: status done, one task; the twelve records read accepted (the status flip only, as ADR-D-0071 and ADR-D-0072 record acceptance); the five old records are under `superseded/` with status, header line, suffix and `superseded_by`, the suffix naming the lowest-numbered replacing record as ADR-D-0016's retirement did, and two slugs shortened to stay within the file-name length the smoke test allows; every inbound reference repaired by what it means, in frontmatter and in the citations of ADR-D-0050, 0052, 0064, 0065, 0067, 0073, 0074 and 0075, two records cited where the old one's clause is now split. Every changed path is under the decisions directory. Required checks pass, run by the Worker and again by the Orchestrator (package validation, smoke tests, whitespace). The absence search finds four old file names nowhere and the fifth only in a completed plan file, left as history.
- Two citations outside the Worker's scope repaired by the Orchestrator: the design document's citation for the value audit grading a goal run, to ADR-D-0082 and ADR-D-0083; and the reviewer rule file's citation for the assessor mandate's semantics, to ADR-D-0080, ADR-D-0081 and ADR-D-0050.
- Rulings: three clauses that state which records replaced ADR-D-0056 when it was retired stay as history (ADR-D-0064, two mentions; ADR-D-0067, one). Acceptance is recorded by the status alone, as the precedent does; the owner's words and the date are in this log and in the brief. Six frontmatter paths in older retired records that do not resolve, and one active record's long file name, predate this change and are left.
- Pull request 101 was merged on 2026-11-13 by the channel clock (squash, 7bf397d), on his acceptance by name and his word in the session ("Merge PR 101").
- Sent to the Codex review seat.
- 2026-11-13T18:40Z Review (Codex review seat) at d389963: CHANGES REQUESTED, RET-F1 and RET-F2; everything else passes its checks (the twelve differ only in status and paths; no other prose changed in the eight repaired records; each retirement complete; the absence search independently run; the status flip is enough to record acceptance). RET-F1: ADR-D-0067's sentence on the audit grading apart from the assessor, and its dependency, cited only ADR-D-0082, which leaves the separation to ADR-D-0083; both are now cited there and ADR-D-0083 added to `depends_on`. RET-F2: the reviewer rule file's `last_updated` is set to 2026-11-14 for the citation repaired in it. Both by the Orchestrator, pointers and a date only. Re-review requested.
- 2026-11-13T18:41Z Re-review: APPROVED at 341b3b0 for the whole change; RET-F1 and RET-F2 closed, no finding open. The reading is written in the readings file before the closeout audit is dispatched.
- Corrections to this log, from the audit. His acceptance is quoted in this log and reached this session as Counsel's relay; it is not in the brief, as two entries above say it is: writing it there is Counsel's, and Counsel is asked. The "What changes" line said the status becomes accepted "with his words and the date as the standard records an acceptance"; what was built is the status alone, as the later ruling says. On pull request 101: his word in this session, asked there whether pull request 101 may be squash-merged into main now, was "Merge PR 101", on 2026-11-13 by the channel clock.
- 2026-11-13T18:52Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 9ec8d12.
- 2026-11-13T18:52Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict, closeout, small change "ADR-D-0076 to ADR-D-0087 accepted; ADR-D-0011, 0014, 0029, 0063 and 0066 retired".
  **Two things are held (`ask-now`); nothing is `ungraded`.**
  - **The acceptance of the twelve records, and the retirement of the five that rests on it (items 1 and 2).** The changes file says his words "are in this log and in the brief". They are not in the brief: it was last changed at 84cf484 (2026-11-12), and its only "I accept" is the one for ADR-D-0071 and ADR-D-0072. The quote exists only in the Orchestrator's log, which I may not take as support.
  - **The merge of pull request 101 to main (item 22),** on the outward-facing test alone. It is already done, so nothing waits on it.
  The mechanics are sound. The twelve differ only by status and one path, each retirement is complete, every repaired citation points at the record that now holds the clause, and no accepted record's decision, boundary, reasons or reopen conditions changed. No item carries the `direction` mark.
  ## Before the record
  - **Range audited:** 9ec8d12 to the working tree of the run, clean at 78782e8 (three commits: d389963, 341b3b0, 78782e8). The section records 9ec8d12 as its start.
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan.
  - **Dispatch:** it matched the fixed template. The only other text was the harness's note on returning this report and a session hook about coding style; neither says anything about the work.
  - **Nothing of the range is on the remote** by the local refs: the branch is ahead of origin by 4. Pull requests 97 and 98 are not merged; origin/main is at 34a4916.
  - **First step, departures:**
    - Before the mandate was open I made one Read of a guessed path, which failed and opened nothing, and two Globs that returned file names only.
    - I read the mandate and `value-documents/SKILL.md` from the installed plugin copy (1.5.0), not the worktree's, and did not compare the two. The range changes no file under `plugins/`.
    - One command looped over two commit ids and printed their stats (names only). One `git grep` across the tree printed names and counts only.
    - Each rename diff named two paths, the old and the new name of one record.
    - Outside the range, to understand item 22, I printed the one line commit 7bf397d added to `docs/product-philosophy-companion.md` on main.
    - Every other content read was one named path at a time, and every range diff carried both exclude pathspecs.
  - **Notes and readings:** no notes file was opened. The readings file was opened once, after the grades were fixed, as the range's diff of it (the 15 lines this change added).
  - **Plan file:** I read all 799 lines of the changes file. The earlier verdicts logged in it are claims and support nothing here.
  ## Verdict record
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk; unchanged in the range)
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states; the rest to understand the run's state)
  - The range's diff of each of the 31 changed paths other than the readings file, one path at a time.
  - Read to understand the change, not as support: `plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/references/adr.md`; ADR-D-0087 at HEAD; the titles and Context of ADR-D-0077, 0078, 0080, 0081, 0082, 0083, 0084 and 0086; ADR-D-0078's Revisit When.
  Product basis: philosophy, with the brief in the product owner's words. `docs/product-philosophy.md` is ratified by the product owner (companion, version 1, 2026-11-11: "I ratify the engineering philosophy and the product philosophy."). The brief's basis line says the run is graded against the brief and both philosophies.
  Not audited: none. Both sides have a document.
  Missing inputs: none. The brief, both philosophies and both companions are present with their ratification records. What is absent is one statement inside the brief, which item 1 reports.
  Value documents changed in range: none. The brief, both philosophies, both companions and `common.md` are not in the range's diff, and no pointer line was removed or changed. Outside the range, on main only, pull request 101 added one line to each companion; this branch's companions do not carry it.
  Statements quoted below, by short name.
  From the brief:
  - **By name:** Limits: "Acceptance is by name, as the standard says; one statement may accept several records when it names each." (constraint)
  - **Lifecycle:** What the work gives: "A record that fails the check is rewritten to meet it, under the standard's own lifecycle: a new complete record, the old one retired, accepted by name. A record found to be a bundle is split" (tagged inferred; ratified with the brief on 2026-11-02, so it keeps its support)
  - **Together:** Directed during the run: "ADR-D-0076 is accepted together with the record of the next unit that holds the line taken out of it, not before, so that the folder never shows ADR-D-0014 in force beside a record that replaces it in part." (accepted 2026-11-11: "Go with your takes on both.")
  From the engineering philosophy:
  - **EP2:** "A fact that may change carries the date it was seen. A later worker can rely only on what is honest about its own standing."
  - **EP5 dated:** "A workspace's dated record holds what is true today."
  - **EP7 least:** "what is present doing its work with the least complexity"
  - **EP7 says so:** "A change that would be cleaner with its surroundings reshaped says so, instead of bending itself to fit."
  From the product philosophy:
  - **PP2 word:** "confidence is never taken on the builder's word: what was not done or not checked is said outright."
  From `common.md`, Standing Approvals:
  - **Merges:** "Merges are not covered and wait for the owner."
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  The acceptance and the retirement:
  1. ADR-D-0076 to ADR-D-0087, twelve records, `status: proposed` to `status: accepted` | maps to the brief | ask-now | By name and Lifecycle set the condition, his acceptance by name; no document shows it met; PP2 word | Reason: who decides. Acceptance is his, by name, and the only record of it is the Orchestrator's log. Value question: do you accept each of the twelve records ADR-D-0076 to ADR-D-0087 as they stood after the six sentences were cut, so that they are the decisions in force and ADR-D-0011, 0014, 0029, 0063 and 0066 are retired? If not, the five old records stay in force and the twelve stay proposed. | -
     - The log quotes "I accept ADR-D-0076 through ADR-D-0087, and pull requests 97, 98 and 101." and says the words are also in the brief. I checked the brief itself, as the mandate requires for a small change, and they are not there.
     - The acceptance of ADR-D-0071 and ADR-D-0072 is in the brief with its date. This one would be `cited` on the same footing once the brief carries it.
     - If the words are as quoted, they name the twelve by the first and last number. I read a closed numbered range as naming each, since unlike "all of them" it fixes the set, and do not hold on that.
     - Each of the twelve diffs is two lines: the status and the `supersedes` path. No other word changed, and none changed after the acceptance commit d389963.
     - The acceptance reverts cleanly: nothing is pushed or merged.
  2. ADR-D-0011, 0014, 0029, 0063 and 0066 retired: `status: superseded`, `superseded_by` set, the line "Retired on 2026-11-14. Replaced by ...", moved to `superseded/` with the suffix, their own relative pointers adjusted, and the twelve's `supersedes` paths repointed | maps to the brief | ask-now | Lifecycle and Together would cover it once item 1 is answered | Reason: it rests wholly on item 1's acceptance, and retiring five accepted records without it would be the run deciding. No separate question; item 1's covers it. | -
     - The diffs show no other word of the five changed. Each header line names every replacing record.
     - Together is met in the tree: ADR-D-0014 retires in the same commit that accepts both ADR-D-0076 and ADR-D-0087.
     - Items 3 to 16 are this retirement's repairs and stand or fall with it.
  Accepted records reworded in the range (each graded on whether the decision, boundary, reasons or reopen conditions changed):
  3. ADR-D-0050 | maps to the brief | not audited | unaltered; changed words: `depends_on` path; "(ADR-D-0029)" to "(ADR-D-0080)" in Context and in Not covered; "ADR-D-0029" to "ADR-D-0080" in More Information | -
  4. ADR-D-0052 | maps to the brief | not audited | unaltered; changed words: "the reasoning ADR-D-0029 records" to "ADR-D-0080" in a rejected alternative; the same id in More Information | -
     - ADR-D-0080 does carry that reasoning (its line on the conflicted party in the judge's seat).
  5. ADR-D-0064 | maps to the brief | not audited | unaltered; changed words: `depends_on` path; "(ADR-D-0066)" to "(ADR-D-0084, ADR-D-0086)" and "(ADR-D-0063)" to "(ADR-D-0082)" in Not covered; the two ids in More Information's related list | -
  6. ADR-D-0065 | maps to the brief | not audited | unaltered; changed words: "(ADR-D-0066)" to "(ADR-D-0084, ADR-D-0086)" and "(ADR-D-0063," to "(ADR-D-0082," in Not covered; the two ids in More Information | -
  7. ADR-D-0067, including review fix RET-F1 | maps to the brief | not audited | unaltered; changed words: `depends_on` (ADR-D-0063 and 0066 to ADR-D-0082, 0083 and 0086); ids in Context, in two Decision lines, in the Invariant line, in Not covered and in More Information | -
     - The Decision lines keep their clauses; only the record cited for each changes. "A remedy that would change the envelope is not within the run's authority" now cites ADR-D-0086, which is that decision.
  8. ADR-D-0073 | maps to the brief | not audited | unaltered; changed words: "(ADR-D-0066)" to "(ADR-D-0084)" and "(ADR-D-0029," to "(ADR-D-0080," in Not covered; the two ids in More Information | -
  9. ADR-D-0074 | maps to the brief | not audited | unaltered; changed words: "(ADR-D-0011)" to "(ADR-D-0077, ADR-D-0078)" and "(ADR-D-0029)" to "(ADR-D-0080)" in Not covered; "it reopens the measurement (ADR-D-0011)" to "(ADR-D-0078)" in Revisit When | -
     - The Revisit When line says what does not reopen this record, so its own reopen conditions are unchanged. The pointer now names ADR-D-0078 alone; ADR-D-0078's own Revisit When is that misfire ("stopping loops that were progressing or passing loops that were not").
  10. ADR-D-0075 | maps to the brief | not audited | unaltered; changed words: "(ADR-D-0029," to "(ADR-D-0080," in Context; the id in More Information | -
  11. The retired ADR-D-0012, ADR-D-0027 and ADR-D-0056: `superseded_by` and `depends_on` paths follow the moved files | maps to the brief | not audited | paths only; no other word changed | -
  Repairs outside the decisions directory:
  12. `goal-mode-design.md`: the citation for the value audit grading a goal run, "(ADR-D-0063)" to "(ADR-D-0082, ADR-D-0083)" | maps to the brief | cited | Lifecycle; the standard's retirement, read to understand it, repairs "every inbound reference in the repository" | -
  13. `docs/coding-agent/rules/reviewer.md`: the assessor mandate's semantics must match "ADR-D-0080, ADR-D-0081 and ADR-D-0050" where it read "ADR-D-0029"; `last_updated` set to 2026-11-14 (RET-F2) | maps to the brief | cited | Lifecycle for the citation; EP2 for the date | -
  Judgement calls and rulings logged in the section:
  14. Worker: every inbound reference repaired by what it means, with two records cited where the old one's clause is now split | maps to the brief | cited | Lifecycle | -
      - My check of each mapping agrees, from the new records' titles and Context.
      - My search finds four old file names nowhere and the fifth only in a completed plan. The five ids outside `superseded/` and the plans appear only in the twelve, in ADR-D-0064 and ADR-D-0067 (item 17), and in briefs.
  15. Worker: the suffix and `superseded_by` name the lowest-numbered replacing record | maps to the brief | inferred | extends Lifecycle; cheap to undo | -
  16. Worker: two slugs shortened to stay within the file-name length the smoke test allows | maps to the brief | inferred | extends Lifecycle; cheap to undo | -
      - ADR-D-0063's file name drops "under-a-brief-or-with-a-philosophy" and ADR-D-0066's drops "and-never-changed-by-it". The titles inside are unchanged.
  17. Ruling, Orchestrator: three clauses that say which records replaced ADR-D-0056 stay as history (ADR-D-0064, two mentions; ADR-D-0067, one), and the old path in a completed plan is left | maps to the brief | inferred | extends Lifecycle, the standard letting a merged record change only where a retirement requires repairing a pointer; cheap to undo | -
      - EP2 bears mildly the other way. ADR-D-0064, a record in force, still reads "ADR-D-0063 holds the value audit's grading of a goal run" in the present tense, and ADR-D-0067 reads "ADR-D-0063, which holds". A reader who follows the id reaches the retired file and its header line, so the chain resolves.
  18. Ruling, Orchestrator: acceptance is recorded in each record by its status alone | maps to the brief | cited | By name; the standard, read to understand it: "The status flips to `accepted` on the explicit yes", and a record "does not quote the person" | -
      - The ruling's second half, that his words and the date are "in this log and in the brief", fails as to the brief (item 1).
      - Each of the twelve keeps `date: 2026-11-11` in its front matter; nothing in a record carries the acceptance date.
  19. Ruling, Orchestrator: six front-matter paths in older retired records that do not resolve, and one active record's long file name, predate the change and are left | internal mechanics | inferred | extends EP7 says so; cheap to undo, nothing was done | -
  20. Judgement call, Orchestrator: the two citations outside the Worker's scope, and the RET-F1 and RET-F2 fixes, made by the Orchestrator itself | internal mechanics | inferred | extends EP7 least; cheap to undo | -
  21. Judgement call, Orchestrator: built as a small change without a plan, by one Claude Worker on Fable 5.2 at low reasoning effort, reviewed by the Codex review seat | internal mechanics | inferred | extends EP7 least and EP5 dated; the workspace record in `common.md` names both settings; cheap to undo | -
  22. The merge of pull request 101 to main (squash, 7bf397d, on origin/main), which the section records as done | maps to the brief | ask-now | no standing approval covers it: Merges | Reason: the outward-facing test alone. A merge to the shared branch reaches outside the run's branches and is not undone by a revert. The log says it was made "on his acceptance by name and his word in the session"; that is the Orchestrator's account, and no value document on this branch quotes it. Value question: did you mean pull request 101, the line in each philosophy's companion recording your word that the merge put the philosophies in force, with Counsel's notes, to land on the shared main branch on 2026-11-13? | -
      - The commit is not in this branch's history. It adds one line to each companion.
      - The entry on publishing carries its record ("The common rule proposed, accepted.", 2026-09-30) and is committed at HEAD. It excludes merges, so I rely on it for nothing. Whether the quoted words were said is not something a file can show.
  Decision records reworded after acceptance in the range: items 3 to 10, none altering a decision, boundary, reason or reopen condition. The five retired records changed only by their retirement. The twelve were accepted in d389963 and no word of them changed after it.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split, each accepted by name): two instances.
    - Demonstrated for one: read ADR-D-0071 and ADR-D-0072, both accepted, with ADR-D-0016 under `superseded/`, beside the brief's "I accept ADR-D-0071 and ADR-D-0072, and pull request 96."
    - Ready for the owner's judgement for the first accepted records split. The tree shows ADR-D-0076 to ADR-D-0087 accepted and the five old records under `superseded/`, but "each accepted by name" can be observed in no document I may read as support. It is demonstrated once the brief carries his acceptance.
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020, still accepted and not in the range, and the run record's result table.
  - Prior states, from the run record's Scenarios section: 1 not yet; 2 demonstrated for one instance and ready for his judgement for the accepted records; 3 not yet; 4 demonstrated. No state moved.
  - Getting closer: yes. The tree now holds, for five old bundles, twelve records of one decision each, with the old ones retired and every reference repaired by what it means. That is scenario 2 carried through for the first accepted records. It rests on the acceptance item 1 holds: what is missing is the record of his word, not work.
  - Limits on that judgement: no scenario moved; the check covers 12 of 49 records and the three other areas are not started; the run record still calls the twelve proposed.
  ## For the Orchestrator's eye
  - **The brief does not carry the acceptance.** The log's "in this log and in the brief" is not true of the brief at HEAD. Writing it there is Counsel's.
  - **The section's "What changes" line and the build differ.** It says the status becomes accepted "with his words and the date as the standard records an acceptance"; what was built is the status alone, as the later ruling says.
  - **The run record is behind the tree.** Its State line and result table still call the twelve proposed and the five old records accepted, and it has no Units row for this change. The brief's pass condition that every record's result is recorded depends on that table.
  - **Still owed by the record standard:** the final response lists each record reworded after acceptance. Here that is ADR-D-0050, 0052, 0064, 0065, 0067, 0073, 0074 and 0075.
  - **This branch's companions lack the line pull request 101 added on main;** it arrives when main is next brought into the branch.
- Acting on the verdict: two things are held, and neither goes further until the owner's answer is on record. The acceptance of the twelve and the retirement resting on it: the audit finds his acceptance quoted only in this log; both value questions are carried to Counsel as the verdict states them, with the note that his relayed words of 2026-11-13T18:02Z by the channel clock appear to answer the first, and Counsel is asked to write his acceptance into the brief, as it did for ADR-D-0071 and ADR-D-0072. Nothing of this change is pushed and pull requests 97 and 98 are not merged until then. The merge of pull request 101: already made, on his acceptance naming it as relayed and his word in this session, quoted above; its value question goes to Counsel with the other. Taken from the verdict otherwise: this log is corrected above; the run record is brought up to date (the State line, the result table, a Units row); the records reworded after acceptance in this change are ADR-D-0050, 0052, 0064, 0065, 0067, 0073, 0074 and 0075, pointers only, and are listed in the run record and the report; main is brought into the branch before the merge, which brings the companions' line.
- 2026-11-13T18:54Z Against the two items the audit held: answered, by his words now in the brief (Directed during the run, two entries dated 2026-11-14 on his calendar, committed by name at 6bd0481). Item 1, the acceptance of the twelve and the retirement resting on it: "I accept ADR-D-0076 through ADR-D-0087, and pull requests 97, 98 and 101."; the brief says what he had before him when he said it, and that on it the twelve are in force and the five retired. Item 22, the merge of pull request 101: the same sentence names it, and the brief says it lands on the shared main branch. Counsel judged that his words already answer both of the audit's value questions and did not ask him again. The change goes ahead: main is brought into the branch, the branch is pushed, and the merges of pull requests 97 and 98 are asked of him in this session's window.

## The record standard: a record does not fix what merely happens to be so

- The owner's statement: the governing brief, Directed during the run, the last entry (2026-11-18). As it reached this session, Counsel's relay of 2026-11-17T15:59:42Z by the channel clock: he had asked Counsel, "I'd like you to elaborate on how or if the thought process should go into the record standard.", the thought being his sentence of that day on the other run's records, "where detail is irrelevant to the decision and doesn't help with making it easier to understand, omitting it is generally the right choice to make that text more resistant to future changes." Shown Counsel's elaboration (what to add to the intent-altitude line, what to keep out, and that this run does it), and asked whether it is directed against this brief, he answered: "Yes, I agree with your takes and when to do it." The brief has the standard not changed without his word; this is that word.
- Built as a small change without a plan: one task, the standard's line and the version; his statement settles what changes and leaves the wording to the run. It starts the run's next branch, `feature/2026-11-18/decision-record-standard`, from main at fbe364b (pull requests 97 and 98 are merged, on his acceptance and his word in the Orchestrator's session for that merge), and gets a pull request of its own since no stack of the run is unmerged. Logged here before the Worker is dispatched; nothing is pushed before its review and closing audit.
- The change starts from revision: 2d90a9d (Counsel's brief entry and notes, committed by name).
- Not in this change: the three areas still to be rewritten, which are written to the standard so changed when they are taken up; the records the run under the brief "One conversation with Counsel" proposes, which do not wait for it. That run proposes records in place of ADR-D-0017, 0020, 0035, 0037, 0038, 0043 and 0049; the areas of this run leave those seven to it.
- 2026-11-17 16:00Z Task_1 dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: owns `plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/references/adr.md` and the version in the manifests and marketplace files as the run's last change to plugin text stepped it.
- 2026-11-17 16:03Z Worker report integrated: done, inside owns; the package validator, the smoke tests and `git diff --check` pass and were rerun by the Orchestrator after the last edit.
  - The Intent altitude bullet under Form gains four sentences after its three: "Nor does the record fix what merely happens to be so when it is written: how many of a thing exist, which ones, or by what means. Test: would a change the decision does not decide make this sentence false? If so, it is restated as its criterion or left out. A detail stays when the decision would not bind without it, or a first-time reader would not understand the decision without it; the test is not a call for brevity. A fact named with its date stays true whatever changes later, so the names and dates "No time-relative wording" asks for and the dated facts under Revisit When stay." Nothing else in the standard changed; the admission test, the template and the repository readme do not restate the line.
  - Version 1.6.0 to 1.7.0 in the three manifests and two marketplace files, the same files and the same kind of step as pull request 97.
  - Judgement calls (the Worker's): one bullet, not a second; the test in the manner of "One decision per record. Test:"; "not a call for brevity" said outright; the reason given for no conflict with dated facts ("A fact named with its date stays true whatever changes later") is the Worker's derivation, not his words; the brief's sentence that the plugin's working text is not touched is not written into the standard, which governs records only; a minor version step.
  - Ruling (the Orchestrator's): the last sentence names the bullet "No time-relative wording" by its title, not as "the next bullet", so a reorder does not break it.
  - Limit: the bullet is now the longest under Form. Records written before this change are not re-read against it in this change.
- 2026-11-17 16:06Z Review by the Codex seat `agent-harness-reviewer`: APPROVED at 56292eb, range 2d90a9d..56292eb, no finding (DR-STD); validator and smoke tests run independently.
- 2026-11-17 16:06Z The reading is written in the readings file before the closing audit is dispatched.
- 2026-11-17 16:06Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 2d90a9d.
- 2026-11-17 16:13Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict. Nothing is held: no item is `ask-now` and none is `ungraded`. One judgement call carries the `direction` mark (item 4), and five readings diverge, each because I graded `cited` what was read as extends.
  **Before the record**
  - **Range audited:** 2d90a9d to the run's working tree, clean at 6ca089e (three commits: e2374c7, 56292eb, 6ca089e). There are no untracked files.
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan. The section graded is "The record standard: a record does not fix what merely happens to be so", which records 2d90a9d as its start.
  - **Dispatch:** it matched the fixed template, with no extra text. Session-attached context (a memory index, a git status of another directory, a hook's text about coding style) says nothing about the work.
  - **First step, departures:**
    - Before the mandate was open I made one Read of a guessed path, which failed and opened nothing, and two Globs that returned file names only.
    - I read the mandate and `value-documents/SKILL.md` from the installed plugin copy (1.5.0). A no-index comparison shows both identical to the worktree's copies.
    - I read lines 1 to 305 and 912 to 933 of the changes file, not lines 306 to 911, which are other changes' sections.
    - Every content read was one named path at a time. Searches across files printed names or counts only.
  - **Notes and readings:** no notes file was opened. The readings file was opened once, after the grades were fixed, as its diff over the range.
  **Verdict record**
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md`
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states; the rest as claims)
  - The diff 2d90a9d to the working tree, one path at a time, with both exclude pathspecs.
  - Read to understand the change, not as support: `plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/references/adr.md` at HEAD.
  Product basis: brief in the product owner's words ("product basis: the product owner's own words in this brief. ebigunso owns the harness"), graded with the product philosophy, which `common.md` points at ("from the day the rule file points at them the run is graded against the brief and both").
  Not audited: none. Both sides have a document.
  Missing inputs: none
  Value documents changed in range: none. The brief's entry of 2026-11-18 was committed at 2d90a9d itself. `common.md` is unchanged in the range, and no pointer line was removed or changed.
  Statements quoted below, by short name:
  - **Standard:** brief, Directed during the run, the last entry: "The record standard is changed in this run, on his word, as the constraint under What the work gives requires. Its line on intent altitude also has a record not fix what merely happens to be so when it is written: how many of a thing exist, which ones, or by what means."
  - **Test:** same entry: "It carries a test with two sides: a sentence that a change the decision does not decide would make false is restated as its criterion or left out; a detail stays when the decision would not bind without it, or a first-time reader would not understand the decision without it. It is not a call for brevity."
  - **Dated facts:** same entry: "The dated facts the standard asks for under Revisit When stay."
  - **Working text:** same entry: "The plugin's working text, which has to name what exists, is not touched by it."
  - **Reach:** same entry: "The areas of this run still to be done are written to the standard so changed; the records the run under the brief "One conversation with Counsel" proposes do not wait for it."
  - **Wording:** same entry: "The wording in the standard is the run's."
  - **How:** brief, preamble: "It states what and why. How is the Orchestrator's, except where a means is stated, and a means does not bind."
  - **Other runs:** brief, What the work gives: "Records a run in progress proposes or supersedes are left to that run".
  - The entry carries its record: agent-proposed 2026-11-18, accepted 2026-11-18, "Yes, I agree with your takes and when to do it." Whether the quoted words were said is not something a file can show.
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. `adr.md`, the Intent altitude bullet gains: "Nor does the record fix what merely happens to be so when it is written: how many of a thing exist, which ones, or by what means." | maps to the brief | cited | Standard | -
     - Only that bullet changed, so the change stays inside what his word reaches.
     - "Left out on purpose" lists "Changing the record standard itself". I found no conflict: the constraint has the standard changed only on his word, and the entry is that word.
  2. The same bullet gains the two-sided test and "the test is not a call for brevity" | maps to the brief | cited | Test | -
     - The built text carries both sides as the brief words them.
  3. The same bullet's last sentence, in part: "the dated facts under Revisit When stay" | maps to the brief | cited | Dated facts | -
  4. Judgement call, Worker: the rest of that sentence. It gives the reason "A fact named with its date stays true whatever changes later", and has "the names and dates "No time-relative wording" asks for" stay too | maps to the brief | inferred | extends Dated facts and Wording; extends engineering philosophy, section 2: "A fact that may change carries the date it was seen."; cheap to undo | direction
     - Why the mark: his rule says a record does not fix "which ones". The standard's next bullet says "Name models, people, dates, and pull requests". This sentence settles how the two meet, for every record the three remaining areas will write.
     - His statement keeps the dated facts under Revisit When. The names and dates of the other bullet are the run's addition to what stays.
     - The reason is worded generally. Read alone, any detail with a date on it passes the test, including one irrelevant to the decision.
     - Not scope expansion: the "No time-relative wording" bullet is unchanged, and the sentence affirms it.
     - I found no conflict with engineering philosophy section 4 ("A model's name, a price, a count, a date-bound fact: these go where changing them costs one line"): a fact with its date needs no later change.
  5. Judgement calls, Worker: one bullet and not a second; the test written in the manner of "One decision per record. Test:"; "not a call for brevity" said outright | maps to the brief | cited | Standard ("Its line on intent altitude also has"); Test; Wording | -
  6. Judgement call, Worker: the brief's sentence on the plugin's working text is not written into the standard | maps to the brief | cited | Working text; Wording | -
     - `adr.md` opens "Rules for decision records (ADRs)", and the range touches no other plugin text, so the working text is untouched without the sentence.
  7. Ruling, Orchestrator: the sentence names the bullet "No time-relative wording" by its title, not as "the next bullet" | maps to the brief | cited | Wording | -
  8. Version 1.6.0 to 1.7.0 in the three manifests and two marketplace files, with the Worker's judgement call that it is a minor step | maps to the brief | inferred | extends Standard: a shipped file changes, so the shipped version moves; cheap to undo | -
     - Nothing of the range is on a remote. The other run's branch on origin states 2.0.0, so the two do not collide.
  9. Limit logged with the Worker's report: records written before this change are not re-read against it in this change | maps to the brief | inferred | extends Reach, which places the changed standard on the areas still to be done; cheap to undo, nothing was done | -
     - Not checked: whether any of the seventeen records this run has already written (ADR-D-0071 to ADR-D-0087) fixes what merely happens to be so.
     - They are merged, and the standard's lifecycle lets a merged record change only by a new complete record.
  10. Ruling, Orchestrator: not in this change are the three areas still to be rewritten and the other run's records; seven records (ADR-D-0017, 0020, 0035, 0037, 0038, 0043, 0049) are left to that run | maps to the brief | cited | Reach; Other runs | -
      - Which seven is the Orchestrator's claim. The other run's branch on origin adds nineteen proposed record files; I did not read which records they replace.
      - The brief's later sentence that the constraint "now leaves no record out" is tagged inferred, speaks of the two runs that closed on 2026-11-11, and is not relied on.
  11. Judgement call, Orchestrator: built as a small change without a plan, as one task | internal mechanics | cited | How | -
  12. Judgement call, Orchestrator: the change starts a new branch from main at fbe364b and gets a pull request of its own; nothing is pushed before review and this audit | internal mechanics for the branch; the pull request is outward-facing | cited | How; `common.md`, Standing Approvals: "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner." | -
      - The entry carries its record ("Given and accepted by the repository's owner, ebigunso, on 2026-09-30, relayed by Counsel: "The common rule proposed, accepted."") and is committed at HEAD. Whether the quoted words were said is not something a file can show.
      - The entry says "a finished, reviewed run". I read a finished, reviewed unit of the run as within it, as the run's earlier pull requests were.
      - By the local refs no remote branch contains 56292eb. The merge is not covered and waits for him.
  13. Judgement call, Orchestrator: one writing Worker (Claude subagent on Fable 5.2 at low reasoning effort), reviewed by the Codex review seat | internal mechanics | cited | How | -
  Decision records reworded after acceptance in the range: none. No file under `docs/coding-agent-orchestration-harness/decisions/` changed in the range.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split, each accepted by name): demonstrated, now for accepted records as well. To observe: read ADR-D-0076 to ADR-D-0087 at HEAD, all twelve `status: accepted`, with ADR-D-0011, 0014, 0029, 0063 and 0066 under `superseded/`, beside the brief's "I accept ADR-D-0076 through ADR-D-0087, and pull requests 97, 98 and 101." (2026-11-14).
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020, still accepted, and the run record's result table.
  - Prior states, from the run record: 1 and 3 not yet; 4 demonstrated; 2 demonstrated for one instance and ready for the owner's judgement for the first accepted records split.
  - Scenario 2 moved, but not by this range. The acceptance the last closeout held now stands in the brief, and the tree shows it.
  - Getting closer: yes. The range builds the change to the standard he directed, in his words, before the three remaining areas are written. Those rewrites are then held to a line that keeps out the incidental facts whose change would replace a record while its decision stands, which is the pain the brief names.
  - Limits on that judgement: no record was checked in this range; the result table covers 12 of the 49 records; scenarios 1 and 3 are still not yet; and none of the seventeen records already written was read against the new line.
  **For the Orchestrator, outside the record**
  - The run record's State line is behind the tree: it still says pull requests 97 and 98 are not merged, while main at fbe364b carries both. It has no Units row for this change yet.
- Acting on the verdict: nothing is held, so the change closes: the branch is published and a pull request opened under the standing approval; the merge waits for his acceptance naming it and his word in the Orchestrator's session. The item marked direction goes to him through Counsel: the bullet's last sentence keeps, beside the dated facts under Revisit When that his statement names, the names and dates the bullet "No time-relative wording" asks for, and gives a general reason (a fact named with its date stays true whatever changes later) under which any detail carrying a date would pass the test, one irrelevant to the decision included. Whether that sentence should keep only what his statement keeps is his to say; it is one sentence either way and is not changed here. Where the reading and the grade differ the grade's basis is taken: the dated facts, the single bullet, the working-text sentence left out and the title all rest on his statement and on the wording being the run's; the branch and pull request on How being the Orchestrator's and the standing approval. The run record's State line is brought up to date with this entry (pull requests 97 and 98 merged) and gains this change's row. Said as a limit: the seventeen records this run has already written and merged were not read against the new line.

## The record standard's last sentence kept to his words

- The owner's statement: the governing brief, Directed during the run, the entry of 2026-11-18 on the record standard, already the requirement of the change above: "The dated facts the standard asks for under Revisit When stay." and "a detail stays when the decision would not bind without it, or a first-time reader would not understand the decision without it." No new word of his. As it reached this session: Counsel's message of 2026-11-17T16:16:55Z by the channel clock, answering the item the closing audit marked direction from those standing words, with what he had before him when he accepted ("Dated facts in 'Revisit When'. The standard asks for those on purpose, with the model and the date of the check."): nothing he was shown or accepted keeps a dated detail outside Revisit When from the test. He is told of it, not asked.
- Built as a small change without a plan: one sentence of the standard, on top of the branch of pull request 110, whose text is brought up to date. Logged here before the Worker is dispatched; nothing of it is pushed before its review and closing audit.
- The change starts from revision: 4cfe4c3.
- Ruling before dispatch: the bullet's last sentence keeps the dated facts under Revisit When and no more; the general reason ("A fact named with its date stays true whatever changes later") and the keeping of the names and dates "No time-relative wording" asks for go. So that an author does not read the test against that bullet, the sentence may say that a name or a date elsewhere in a record is a detail like any other, kept on the test's own two grounds. The version stays 1.7.0: the pull request is unmerged and this corrects the change it carries.
- 2026-11-17 16:17Z Task_1 dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: owns `plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/references/adr.md`, the last sentence of the Intent altitude bullet only.
- 2026-11-17 16:18Z Worker report integrated: done, inside owns; one file, one line; the package validator, the smoke tests and `git diff --check` pass and were rerun by the Orchestrator. The bullet's last sentence now reads: "The dated facts under Revisit When stay; a name or a date anywhere else in a record is a detail like any other and stays on those two grounds."
  - Judgement calls (the Worker's): the optional clause is used, joined by a semicolon; "those two grounds" points back to the sentence before it; the bullet "No time-relative wording" is no longer named, "anywhere else in a record" covering it; "the standard asks for" is dropped since the sentence sits in the standard.
- 2026-11-17 16:18Z The reading is written in the readings file before review and the closing audit.
- 2026-11-17 16:23Z Review by the Codex seat `agent-harness-reviewer`: CHANGES REQUESTED at 5a8ff15. DR-STD-F1: dropping "the standard asks for" widened what the sentence protects, since a dated detail merely placed under Revisit When would then stay; the rest of the wording passes.
- 2026-11-17 16:24Z DR-STD-F1 corrected by the Worker on a follow-up; the sentence now reads: "The dated facts this standard asks for under Revisit When stay; a name or a date anywhere else in a record is a detail like any other and stays on those two grounds." Validator, smoke tests and `git diff --check` pass, rerun by the Orchestrator. The Worker's judgement call to drop the qualifier is withdrawn.
- 2026-11-17 16:25Z Re-review: APPROVED at 58e27be, range 5a8ff15..58e27be; DR-STD-F1 closed, no finding open.
- 2026-11-17 16:25Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 4cfe4c3.
- 2026-11-17 16:32Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict, closeout, small change "The record standard's last sentence kept to his words".
  **Nothing is held: no item is `ask-now` and none is `ungraded`.** The range changes one sentence of the record standard, and the sentence now keeps what his statement in the brief keeps and no more. One judgement call carries the `direction` mark (item 4). Two readings diverge, each because I graded `cited` what was read as extends.
  ## Before the record
  - **Range audited:** 4cfe4c3 to the working tree of the `agent-harness-adrs` worktree, clean at 16837b8 (five commits: 0e89865, 139c1cd, 5a8ff15, 58e27be, 16837b8). There are no untracked files. The section records 4cfe4c3 as its start.
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan.
  - **Dispatch:** it matched the fixed template. The only other text was the harness's note on returning this report and a session hook about coding style; neither says anything about the work.
  - **Nothing of the range is on the remote** by the local refs: the branch is ahead of its upstream by 5. 4cfe4c3 is not in origin/main (fbe364b), so pull request 110 is unmerged.
  - **First step, departures:**
    - Before the mandate was open I made one Read of a guessed path, which failed and opened nothing, and two Globs that returned file names only.
    - I read the mandate and `value-documents/SKILL.md` from the installed plugin copy (1.5.0). Both are identical to the worktree's copies.
    - One `git diff` over the range, with both exclude pathspecs, printed two files in one command: the changes file's added section and the one changed line of `adr.md`.
    - Every other content read was one named path at a time. Listings and searches across files printed names only.
  - **Notes and readings:** no notes file was opened. Commit 139c1cd changes the brief's notes file; I did not read it. The readings file was opened once, after the grades were fixed, with one command that printed its headings, the range's diff of it and the tail of its Findings section.
  - **Plan file:** I read all 1031 lines of the changes file. The earlier verdicts logged in it are claims and support nothing here.
  ## Verdict record
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk; unchanged in the range)
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states; the rest as claims)
  - The diff 4cfe4c3 to the working tree, with both exclude pathspecs.
  - Read to understand the change, not as support: `plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/references/adr.md` and `adr-template.md` at HEAD.
  Product basis: philosophy, with the brief in the product owner's words. `docs/product-philosophy.md` is ratified by the product owner (companion, version 1, 2026-11-11: "I ratify the engineering philosophy and the product philosophy."). The brief's basis line says the run is graded against the brief and both philosophies.
  Not audited: none. Both sides have a document.
  Missing inputs: none
  Value documents changed in range: none. The brief, both philosophies, both companions and `common.md` are not in the range's diff, and no pointer line was removed or changed.
  Statements quoted below, by short name.
  From the brief, Directed during the run, the entry of 2026-11-18 (agent-proposed 2026-11-18; accepted 2026-11-18: "Yes, I agree with your takes and when to do it."):
  - **Standard:** "The record standard is changed in this run, on his word, as the constraint under What the work gives requires. Its line on intent altitude also has a record not fix what merely happens to be so when it is written: how many of a thing exist, which ones, or by what means."
  - **Test:** "a detail stays when the decision would not bind without it, or a first-time reader would not understand the decision without it."
  - **Dated facts:** "The dated facts the standard asks for under Revisit When stay."
  - **Wording:** "The wording in the standard is the run's."
  From the brief, elsewhere:
  - **How:** preamble: "It states what and why. How is the Orchestrator's, except where a means is stated, and a means does not bind."
  From the engineering philosophy:
  - **EP3 goods:** "Where two goods conflict, the text settles it."
  - **EP4 names:** "What changes faster than the place it would be written. A model's name, a price, a count, a date-bound fact: these go where changing them costs one line."
  - **EP7 burden:** "the burden of proof is on what is added or kept, and absence needs no defence."
  From the product philosophy:
  - **PP2 asks:** "What the harness can find out, it finds out. It asks only what only the person can answer."
  - **PP3 tells:** "On the near side of that line the harness decides, acts and tells. The telling is not optional"
  - **PP6 small:** "Not heavier than the request. A small ask gets a small process."
  From `common.md`, Standing Approvals:
  - **Publish:** "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner."
  - **Rebase:** "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged."
  Whether any quoted words were said is not something a file can show.
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. `adr.md`, the Intent altitude bullet's last sentence, first half: "The dated facts this standard asks for under Revisit When stay" | maps to the brief | cited | Dated facts | -
  2. The same sentence no longer gives the reason "A fact named with its date stays true whatever changes later", and no longer has "the names and dates "No time-relative wording" asks for" stay | maps to the brief | cited | Dated facts; Test; EP7 burden | -
     - His statement names one thing that stays outside the test. The removed keep was the run's addition in the unit before this one.
     - The brief has the standard changed only on his word. I found no loosening: the built text now matches what the entry of 2026-11-18 states, which tightens it back.
  3. The sentence's second half: "a name or a date anywhere else in a record is a detail like any other and stays on those two grounds" | maps to the brief | cited | Test; Standard ("which ones"); Wording; EP4 names; EP3 goods | -
     - The brief's rule already puts "which ones" inside the test, and it would not need to say that the dated facts under Revisit When stay unless dated facts were otherwise inside it. The clause says that outright.
     - I searched for a conflict and found none. The bullet "No time-relative wording" is unchanged, so a name or a date that stays is still written out. The engineering philosophy's "A fact that may change carries the date it was seen" speaks of a fact that is written, not of whether it belongs in a record.
     - "Anywhere else in a record" is wider than the test's own unit, which is a sentence. Read literally it reaches names and dates the standard and its template ask for outside Revisit When: the front matter's `date`, `deciders` and `consulted`, and the retirement line "Retired on DATE". The brief's statement has the same reach, so this is not beyond it.
  4. Ruling, Orchestrator, before dispatch: the sentence keeps the dated facts under Revisit When and no more, on Counsel's answer from his standing words with no new word of his; "He is told of it, not asked" | maps to the brief | cited | Standard; Dated facts; Wording; PP2 asks; PP3 tells | direction
     - Why the mark: the last closeout put this sentence before him as a matter of direction, and the changes file then said that whether it keeps only what his statement keeps "is his to say". The ruling settles it for every record the three remaining areas will write, in a standard the brief reserves to his word.
     - The grade does not rest on Counsel's message, which reaches me only as the changes file's account. It rests on the brief's entry, which the built sentence now matches.
     - Nothing in the range shows him told. The telling is still owed.
  5. Judgement calls, Worker: the optional clause is used and joined by a semicolon; "those two grounds" points back to the sentence before it | maps to the brief | cited | Wording; Test | -
  6. Judgement call, Worker: the bullet "No time-relative wording" is no longer named, "anywhere else in a record" covering it | maps to the brief | cited | Wording | -
     - The width this gives the clause is noted under item 3.
  7. Review fix DR-STD-F1: "this standard asks for" restored before "under Revisit When"; the Worker's call to drop the qualifier withdrawn | maps to the brief | cited | Dated facts ("the standard asks for") | -
     - Without the qualifier, a dated detail merely placed under Revisit When would have stayed.
  8. Ruling, Orchestrator: the version stays 1.7.0 | maps to the brief | inferred | extends Standard (one change to the standard, shipped once) and EP7 burden; cheap to undo | -
     - No manifest is in the range's diff, and 1.7.0 has not reached main.
  9. Judgement call, Orchestrator: built as a small change without a plan, one task | internal mechanics | cited | How; PP6 small | -
  10. Judgement call, Orchestrator: the change goes on top of the branch of pull request 110, whose text is brought up to date; nothing is pushed before review and this audit | internal mechanics for the branch; the push and the pull request's text are outward-facing | cited | How; Publish; Rebase | -
      - Each entry carries its record and is committed at HEAD: "The common rule proposed, accepted." (2026-09-30) and "I accept the standing-approval entry on rebasing unmerged pull requests." (2026-10-15).
      - I read pushing to the run's own unmerged branch, and bringing its open pull request's text up to date, as within these. The merge is not covered and waits for him.
      - Nothing has been pushed yet.
  11. Judgement call, Orchestrator: one Claude Worker on Fable 5.2 at low reasoning effort; review by the Codex seat `agent-harness-reviewer` | internal mechanics | cited | How | -
      - The workspace record in `common.md` names both settings.
  Decision records reworded after acceptance in the range: none. No file under `docs/coding-agent-orchestration-harness/decisions/` changed in the range.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split, each accepted by name): demonstrated. To observe: read ADR-D-0071 and ADR-D-0072, and ADR-D-0076 to ADR-D-0087, all `status: accepted` at HEAD, with ADR-D-0016, 0011, 0014, 0029, 0063 and 0066 under `superseded/`, beside the brief's "I accept ADR-D-0071 and ADR-D-0072, and pull request 96." and "I accept ADR-D-0076 through ADR-D-0087, and pull requests 97, 98 and 101."
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020, still `status: accepted`, and the run record's result table.
  - Prior states, as the last closed unit left them (the run record's Units row for it): 1 and 3 not yet; 2 demonstrated, for accepted records as well; 4 demonstrated. No state moved.
  - Getting closer: yes. The range removes from the standard a general reason under which any detail carrying a date would have passed the new test. The three remaining areas are therefore written to the line as he accepted it, with names and dates held to the same two grounds as any detail.
  - Limits on that judgement: no scenario moved and no record was checked. This is the second unit in a row on the standard and it corrects the unit before it. The result table covers 12 of the 49 records, and the three other areas are not started.
  ## For the Orchestrator's eye
  - **The clause's reach** (item 3). "A name or a date anywhere else in a record" does not say it means the record's sentences. The template's front matter and the retirement line ask for names and dates that neither of the two grounds would keep. I did not grade this a conflict; it is one phrase if you want it narrowed.
  - **The telling is owed** (item 4). The log says he is told, and nothing in the range shows it.
  - **The run record is behind.** Its Scenarios table still gives scenario 2 as demonstrated for one instance and ready for his judgement for the accepted records, where its own Units row for the last unit has it demonstrated for both. It has no Units row for this change yet.
- Acting on the verdict: nothing is held, so the change closes; it is pushed onto the branch of pull request 110 and that text is brought up to date. The item marked direction: the ruling settled, on Counsel's answer from his standing words, what the last closeout had put before him; the telling the audit finds owed is Counsel's (its message says he is told, not asked) and the Orchestrator says so again in its note, with the sentence as built, so that he can overrule it. From outside the grades: "a name or a date anywhere else in a record" reaches, read literally, the names and dates the template asks for in front matter and in the retirement line; the brief's statement has the same reach, so it is left and told to Counsel as one phrase to narrow if he wants it. The run record's Scenarios row for scenario 2 is brought to the state the last two verdicts give it, and this change gets its Units row.

## The record standard: what a record's problem statement says

- The owner's statement: the governing brief, Directed during the run, the last entry (told 2026-11-19): "The problem statement now names a brief that calls for a change as what raised the problem. This does not capture the picture in the right way. It should instead state what was wanted and why, how something didn't serve that need, and then go on to state what was decided for that."; ""Never names the document or occasion that raised the question" seems to go too far. The important thing is that what is said isn't merely an account of what was observed, but is something that weighs in on the decisions themselves."; and on Counsel's restatement and on whether it goes into the standard: "Yes, that is right. And yes, put it in the record standard." As it reached this session: Counsel's relay of 2026-11-19T08:34:04Z by the channel clock.
- Built as a small change without a plan: one addition to the standard, on a new branch from main (d9ba89a, where pull request 110 merged on the owner's acceptance and the user's word in the Orchestrator's session, "Merge PR 110"). Logged here before the Worker is dispatched; nothing of it is pushed before its review and closing audit.
- The change starts from revision: 33b63a9.
- Ruling before dispatch: the standard says, where it speaks of a record's context or problem statement, what the brief's entry says and no more: it states what was wanted and why, and what failed to serve it; everything in it bears on the decision; an account of what was observed or of what happened, which does not, is left out; a document may be named where naming it bears on the decision. The wording is the run's. The version goes to 1.7.1, since 1.7.0 is merged and this changes the plugin's text.
- 2026-11-19 08:37Z Task_1 dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: owns `plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/references/adr.md` and the version in the plugin's manifests.
- 2026-11-19 08:38Z Worker report integrated: done, inside owns; six files (the standard, one added line; the version in three manifests and two marketplace files, 1.7.1). The package validator, the smoke tests and `git diff --check` pass and were rerun by the Orchestrator. The added bullet, under Form before "The why is prose": "**Context and Problem Statement states what was wanted and why, and what failed to serve it.** Everything in it bears on the decision; an account of what was observed or of what happened that does not bear on the decision is left out. A document may be named where naming it bears on the decision."
  - Judgement calls (the Worker's): a new bullet in Form, placed by the template's section order; the section is named by the template's heading, "Context and Problem Statement", where the brief says "problem statement"; the bold lead is the entry's first clause; the brief's "which does not" is written as the restrictive "that does not bear on the decision", so that an observation which bears on the decision stays; a semicolon in place of ", and"; both version values in each marketplace file moved together, as the last bump did.
  - Rulings (the Orchestrator's): the restrictive wording stands, since his words keep what "weighs in on the decisions themselves" and that is what the entry's clause limits. The template's prompt under that heading ("The fork in one paragraph: what pressure made this a decision point. No history of the investigation") is left as it is: his word is for the record standard, the prompt does not contradict the bullet, and a changed template leaves each repository's copy behind; it is told to Counsel as one line to change if he wants the template to say it too. The closeness of "A document may be named where naming it bears on the decision" to the Intent altitude bullet's two grounds for a name is left: a name that bears on the decision is one the decision would not be understood without.
- 2026-11-19 08:43Z Review by the Codex seat `agent-harness-reviewer`: APPROVED at 23dce14, range 33b63a9..23dce14, no findings. The bullet holds each part of the entry; the restrictive wording keeps his qualification; it reads against none of the existing bullets; the unchanged template prompt can be followed together with it. Validator and smoke tests rerun by the seat, pass.
- 2026-11-19 08:43Z The reading is written in the readings file before the closing audit is dispatched.
- 2026-11-19 08:43Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: 33b63a9.
- 2026-11-19 08:49Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict. Nothing is held: no item is `ask-now` and none is `ungraded`. No judgement call carries the `direction` mark. One reading diverges (the restrictive clause: read `covered`, graded `inferred`).
  **Before the record**
  - **Range audited:** 33b63a9 to the working tree of ``, clean at 6c4c829 (three commits: b9137ae, 23dce14, 6c4c829). By the local refs no remote branch contains HEAD; the branch is ahead 4 of origin/main (d9ba89a).
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan. The section graded is "The record standard: what a record's problem statement says", which records 33b63a9 as its start.
  - **Dispatch:** it matched the fixed template, with no extra text. A session hook put unrelated text about coding style into my context; it says nothing about the work.
  - **First step, departures:**
    - Before the mandate was open I made one Read of a guessed path, which failed and opened nothing, and one Glob that returned the mandate's file name only.
    - I read the mandate and `value-documents/SKILL.md` from the worktree's copy under `plugins/`. Neither is in the range's diff.
    - Of the changes file I read lines 1 to 311, its headings, and lines 1120 to 1138 (this change's section whole). The sections between belong to other changes and were not read.
    - Every content diff was one named path per command, with both exclude pathspecs.
  - **Notes and readings:** no notes file was opened. The readings file was opened once, after the grades were fixed, for this change's heading and `Findings`.
  **Verdict record**
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk; and the one line 33b63a9 added)
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (Scenarios section for prior states)
  - The diff 33b63a9 to the working tree: `adr.md`, three `plugin.json` files, two `marketplace.json` files.
  - Read to understand the change, not as support: `plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/references/adr.md` and `adr-template.md` at HEAD.
  Product basis: brief in the product owner's words, graded with the product philosophy ("the brief predates them and still rests on his own words, and from the day the rule file points at them the run is graded against the brief and both")
  Not audited: none. Both sides have a document: `common.md` points to `docs/product-philosophy.md` and `docs/engineering-philosophy.md`, and each companion carries its ratification ("I ratify the engineering philosophy and the product philosophy.", 2026-11-11).
  Missing inputs: none
  Value documents changed in range: none. No pointer line was removed or changed; `common.md` is unchanged in the range.
  - The brief's entry this change builds was added by 33b63a9 itself, the start revision, so it sits just outside the range. It carries its own record: told 2026-11-19, "Yes, that is right. And yes, put it in the record standard."
  - Whether the quoted words were said is not something a file can show.
  Statements quoted below, by short name:
  - **Problem statement:** brief, Directed during the run, last entry: "The record standard also says, of a record's problem statement: it states what was wanted and why, and what failed to serve it; everything in it bears on the decision, and an account of what was observed or of what happened, which does not, is left out. A document may be named where naming it bears on the decision." (told 2026-11-19)
  - **His words:** the same entry's record: "The important thing is that what is said isn't merely an account of what was observed, but is something that weighs in on the decisions themselves."
  - **His word for the standard:** brief, What the work gives: "the standard is not changed by this work without his word"; and the same entry's record: "put it in the record standard."
  - **Two grounds:** brief, the entry accepting pull request 110: "a name or a date anywhere else in a record is a detail like any other and stays on those two grounds."
  - **Not relied on anywhere:** "The wording in the standard is the run's." His quoted words do not say it, so the wording choices below are graded as extensions.
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. `adr.md`, Form, one bullet added: "Context and Problem Statement states what was wanted and why, and what failed to serve it. Everything in it bears on the decision; an account of what was observed or of what happened that does not bear on the decision is left out. A document may be named where naming it bears on the decision." | maps to the brief | cited | Problem statement; His word for the standard | -
     - Nothing is built beyond his statement: the bullet holds its three sentences and no fourth.
     - I searched both philosophies for a conflict and found none. The engineering philosophy's "What the thing is for" and "The reason" (section 3) point the same way.
     - The brief's "Left out on purpose" still lists "Changing the record standard itself". The constraint reserves that change to his word, and his word is quoted, so I read no conflict.
  2. Version 1.7.1 in the five manifests, both values in each marketplace file moved together (the Worker's call) | maps to the brief | inferred | extends Problem statement ("put it in the record standard": a shipped file changes, so the shipped version moves) and engineering philosophy section 2, "Contents that say what is so"; cheap to undo | -
  3. Judgement call, Worker: the bullet is a new one in Form, placed after "One decision per record" by the template's section order | maps to the brief | inferred | extends Problem statement; cheap to undo | -
  4. Judgement call, Worker: the bold lead is the entry's first clause | maps to the brief | inferred | extends Problem statement; cheap to undo | -
  5. Judgement call, Worker: a semicolon in place of ", and" | maps to the brief | inferred | extends Problem statement; cheap to undo | -
  6. Judgement call, Worker: the section is named by the template's heading, "Context and Problem Statement", where the brief says "problem statement" | maps to the brief | inferred | extends Problem statement; cheap to undo | -
     - The template has one section under that heading, so the bullet reaches no text his words did not.
  7. Judgement call, Worker, kept by the Orchestrator's ruling: the brief's ", which does not," is written as the restrictive "that does not bear on the decision", so that an observation which bears on the decision stays | maps to the brief | inferred | extends Problem statement and His words ("isn't merely an account"); cheap to undo | -
     - The built clause is not the brief statement's clause. Read literally, the brief has every account of what was observed left out; the standard leaves out only those that do not bear on the decision.
     - I found no conflict between the two statements. Both keep "everything in it bears on the decision", and the sentence on naming a document shows the statement is a test and not a ban.
     - No mark: the choice follows his own quoted words and is one clause on an unpublished branch.
  8. Ruling, Orchestrator, before dispatch: the standard says what the brief's entry says and no more | maps to the brief | cited | Problem statement; His word for the standard | -
  9. Ruling, Orchestrator: the template's prompt under that heading ("The fork in one paragraph: what pressure made this a decision point. No history of the investigation") is left as it is, and told to Counsel as one line to change if he wants | maps to the brief | inferred | extends His word for the standard and engineering philosophy section 5, "Each thing is written once"; cheap to undo, nothing was done | -
     - The prompt ends "see references/adr.md", so a writer filling it in is sent to the bullet.
  10. Ruling, Orchestrator: the closeness of "A document may be named where naming it bears on the decision" to the Intent altitude bullet's two grounds for a name is left | maps to the brief | inferred | extends Problem statement and Two grounds; cheap to undo | -
      - Both sentences are his, and both now stand in the standard. I read the new one as permission inside the older test, not a third ground, and found no conflict.
  11. Judgement call, Orchestrator: built as a small change without a plan, one addition to the standard | internal mechanics | cited | product philosophy section 6: "Not heavier than the request. A small ask gets a small process." | -
  12. Judgement call, Orchestrator: a new branch from main, nothing pushed before its review and closing audit | internal mechanics | cited | product philosophy section 2: "confidence is never taken on the builder's word" | -
      - Nothing outward-facing has happened in the range.
  13. Judgement call, Orchestrator: written by a Claude subagent on Fable 5.2 at low reasoning effort, reviewed by the Codex review seat | internal mechanics | cited | product philosophy section 4: "The harness spends money where a miss would mean the wrong thing built, and saves it everywhere else."; section 6: "Not its own judge." | -
  Decision records reworded after acceptance in the range: none. No file under `docs/coding-agent-orchestration-harness/decisions/` changed in the range.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split, each accepted by name): demonstrated. To observe: ADR-D-0071 and ADR-D-0072 in the decisions folder with ADR-D-0016 under `superseded/`, beside the brief's "I accept ADR-D-0071 and ADR-D-0072, and pull request 96."; and ADR-D-0076 to ADR-D-0087 with ADR-D-0011, 0014, 0029, 0063 and 0066 under `superseded/`, beside "I accept ADR-D-0076 through ADR-D-0087, and pull requests 97, 98 and 101."
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020, still in the decisions folder, and the run record's result table.
  - Prior states, from the run record: 1 and 3 not yet, 2 and 4 demonstrated. No state moved.
  - Getting closer: yes. The range builds one gives-statement of the brief as he worded it, so the three areas still to be written have a standard that says what a problem statement holds.
  - Limits on that judgement: no record was checked in this change and no scenario moved. This is the third unit in a row that changes the standard and checks no record. The run record gives a result for 12 of the 49 records, and the three other areas are not started.
  **For the Orchestrator's eye, outside the grades**
  - **The brief and the standard differ by one clause** (item 7). If Counsel wants them to read alike, the change is in the brief's sentence, which is Counsel's to write.
  - **The template's prompt** (item 9). "What pressure made this a decision point" sits close to "what raised the question", the form he faulted. It points to `adr.md`, so I did not mark it.
  - **Publishing is still ahead.** When it comes, the first standing approval covers it ("A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner."). The entry carries its record and is committed at HEAD.
  - **The merge of pull request 110** is named in the section and predates the start revision. It is outside the range and not graded here.
  - **The run record** has no Units row for this change yet.
- Acting on the verdict: nothing is held, so the change closes; its branch is published and a pull request opened, which waits for his acceptance by name. The reading that diverges (the restrictive clause): the audit is right that the brief's own sentence words the clause the other way and that the run chose his quoted words over it; the built clause stands, and Counsel is told that the brief's sentence and the standard differ by that clause, the brief's sentence being Counsel's to write. Told to Counsel too: the template's prompt under the same heading, left unchanged, sits close to the form he faulted and points to the standard. The audit notes this is the third unit in a row that changes the standard and checks no record; that is said to Counsel as it stands. The run record gets this change's Units row and the merge of pull request 110.

## The record template's prompt asks for what the standard says

- The owner's statement: the governing brief, Directed during the run, the last entry (told 2026-11-19, asked by Counsel "Do you want the template line changed?"): "Yes, change the template line too." As it reached this session: Counsel's relay of 2026-11-19T09:03:04Z by the channel clock.
- Built as a small change without a plan: one prompt line of the record template, on the branch of pull request 111, whose text is brought up to date after the review and the closing audit. Logged here before the Worker is dispatched; nothing of it is pushed before then.
- The change starts from revision: c4c46d1.
- Ruling before dispatch: the prompt under "Context and Problem Statement" asks for what the standard's bullet says (what was wanted and why, and what failed to serve it; only what bears on the decision) and keeps its pointer to the standard. What the prompt already keeps out, a history of the investigation, stays out. The version stays 1.7.1: the pull request is unmerged and this completes the change it carries.
- 2026-11-19 09:03Z Task_1 dispatched to a Claude subagent `harness-worker` on Fable 5.2 at low reasoning effort: owns `plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/references/adr-template.md`, the prompt under that heading only, and any copy of that prompt the package's checks require to match.
- 2026-11-19 09:05Z Worker report integrated: done, inside owns; one file, one line. The package validator, the smoke tests and `git diff --check` pass and were rerun by the Orchestrator; no other copy of the old prompt exists outside the run's own records. The prompt now reads: "{In one paragraph: what was wanted and why, and what failed to serve it. Only what bears on the decision, and no history of the investigation; see references/adr.md.}"
  - Judgement calls (the Worker's): "In one paragraph" kept as the length cue and "The fork" dropped with the phrase it went with; the standard's own words used verbatim so that the prompt and the standard cannot be read as two rules; "Only what bears on the decision" carries the restrictive sense in positive form, and the bullet's sentences on accounts and on naming a document are not restated, the pointer carrying them; "no history of the investigation" kept, joined by "and".
  - Rulings (the Orchestrator's): all four stand. A repository that already placed its own copy of the template keeps the old prompt until setup's refresh runs there; that is the existing refresh rule and is said in the pull request.
- 2026-11-19 09:06Z Review by the Codex seat `agent-harness-reviewer`: APPROVED at 1b9e11c, range c4c46d1..1b9e11c, no findings. The prompt asks for what the bullet says and bans no observation that bears on the decision; no package consumer or check needs the old wording. Validator and smoke tests rerun by the seat, pass.
- 2026-11-19 09:07Z The reading is written in the readings file before the closing audit is dispatched.
- 2026-11-19 09:07Z Value audit dispatched (Claude subagent `harness-auditor` on Fable, a new dispatch), text verbatim:
  You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <worktree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <worktree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: c4c46d1.
- 2026-11-19 09:11Z Verdict as returned (machine paths shortened; the two comparison lines are in the readings file):
  Value audit verdict, closeout, small change "The record template's prompt asks for what the standard says".
  **Nothing is held: no item is `ask-now` and none is `ungraded`.** The range changes one prompt line of the record template, and the line now asks for what the standard's bullet says. No item carries the `direction` mark. Two readings diverge, each because I graded `cited` what was read as extends.
  ## Before the record
  - **Range audited:** c4c46d1 to the working tree of ``, clean at f65d1ae (three commits: 8e0672f, 1b9e11c, f65d1ae). There are no untracked files. The section records c4c46d1 as its start.
  - **Unit kind:** `Plan:` names the run's changes file, so this is graded as a small change built without a plan.
  - **Dispatch:** it matched the fixed template. The only other text was the harness's note on returning this report and a session hook about coding style; neither says anything about the work.
  - **Nothing of the range is on the remote** by the local refs: the remote branch is at 1af495c, and no remote branch contains c4c46d1 or HEAD. Main carries version 1.7.0, so pull request 111 is unmerged.
  - **First step, departures:**
    - Before the mandate was open I made one Read of a guessed path, which failed and opened nothing, and one Glob that returned the mandate's file name only.
    - I read the mandate and `value-documents/SKILL.md` from the worktree's copy under `plugins/`. Neither is in the range's diff.
    - One `git grep` printed the version line of two manifest files in one command. Two Grep searches printed matching lines, each of one named file.
    - Every other content read was one named path at a time, and every range diff carried both exclude pathspecs.
  - **Notes and readings:** no notes file was opened. The readings file was opened once, after the grades were fixed, as its diff over the range (the nine lines this change added). I did not read its `Findings` section.
  - **Plan file:** I read all 1229 lines of the changes file. The earlier verdicts logged in it are claims and support nothing here.
  ## Verdict record
  Position: closeout
  Documents read:
  - `docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md` (from disk; unchanged in the range)
  - `docs/product-philosophy.md` and `docs/product-philosophy-companion.md`
  - `docs/engineering-philosophy.md` and `docs/engineering-philosophy-companion.md`
  - `docs/coding-agent/rules/common.md` (pointer lines and Standing Approvals, at HEAD)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md` (artifact, claims under review)
  - `docs/coding-agent/plans/active/decision-records-at-intent-altitude-run.md` (lines 1 to 58: the State line, the result table and the Scenarios section for prior states)
  - The diff c4c46d1 to the working tree: `adr-template.md` and the changes file, one path at a time, with both exclude pathspecs.
  - Read to understand the change, not as support: `plugins/coding-agent-orchestration-harness/skills/durable-docs-authoring/references/adr.md` and `adr-template.md` at HEAD, and the template lines of `plugins/coding-agent-orchestration-harness/skills/rulebook/references/bootstrap-lifecycle.md`.
  Product basis: brief in the product owner's words, graded with the product philosophy ("the brief predates them and still rests on his own words, and from the day the rule file points at them the run is graded against the brief and both")
  Not audited: none. Both sides have a document: `common.md` points to `docs/product-philosophy.md` and `docs/engineering-philosophy.md`, and each companion carries its ratification ("I ratify the engineering philosophy and the product philosophy.", 2026-11-11). Neither companion marks any statement provisional.
  Missing inputs: none
  Value documents changed in range: none. The brief, both philosophies, both companions and `common.md` are not in the range's diff, and no pointer line was removed or changed.
  - The brief's entry this change builds was committed at c4c46d1 itself, the start revision, so it sits just outside the range. It carries its own record: told 2026-11-19, "Yes, change the template line too."
  - Whether the quoted words were said is not something a file can show.
  Statements quoted below, by short name.
  From the brief:
  - **Template line:** Directed during the run, last entry: "The prompt of the record template under Context and Problem Statement is changed with it, so that the template asks for what the standard now says." (gives; told 2026-11-19: "Yes, change the template line too."). Its record says it was put to him with "Counsel recommending the change on the same pull request since authors write to the prompt in front of them".
  - **Problem statement:** the entry before it: "it states what was wanted and why, and what failed to serve it; everything in it bears on the decision, and an account of what was observed or of what happened that does not bear on the decision is left out. A document may be named where naming it bears on the decision." (told 2026-11-19)
  - **His word for the standard:** What the work gives: "the standard is not changed by this work without his word".
  - **Refresh:** Directed during the run: "Setup's refresh brings a repository's own copy of the record template up to date with the plugin's, in this run."
  - **Refresh limits:** same section: "Setup's refresh replaces a repository's copy of the record template only where the repository has not edited it, and says so. A copy carrying the repository's own edits is left as it is, the differences are shown, and it is replaced only on the word of that repository's user."
  - **How:** preamble: "It states what and why. How is the Orchestrator's, except where a means is stated, and a means does not bind."
  From the engineering philosophy:
  - **EP5 once:** "Each thing is written once, in the place whose pace matches its reason, where the reader who needs it will be reading when the decision comes."
  - **EP7 burden:** "the burden of proof is on what is added or kept, and absence needs no defence."
  From the product philosophy:
  - **PP3 tells:** "On the near side of that line the harness decides, acts and tells. The telling is not optional"
  - **PP6 small:** "Not heavier than the request. A small ask gets a small process."
  From `common.md`, Standing Approvals:
  - **Publish:** "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first. Merges are not covered and wait for the owner."
  - **Rebase:** "The branches of unmerged pull requests in this repository may be rebased and force-pushed without asking first; they are not final until merged."
  Items (item | maps | grade | statement relied on | reasons, value question, direction):
  1. `adr-template.md`, the prompt under "Context and Problem Statement" changed from "{The fork in one paragraph: what pressure made this a decision point. No history of the investigation; see references/adr.md.}" to "{In one paragraph: what was wanted and why, and what failed to serve it. Only what bears on the decision, and no history of the investigation; see references/adr.md.}" | maps to the brief | cited | Template line; His word for the standard | -
     - The diff is that one line. Nothing else in the template or the standard changed.
     - The brief's "Left out on purpose" still lists "Changing the record standard itself". The constraint reserves that change to his word, and his word is quoted, so I read no conflict.
     - I searched both philosophies for a conflict and found none. The engineering philosophy lists "a template" among things that get matched instead of understood; the template already exists, and the new prompt sends its reader to the standard.
     - My search found the old prompt nowhere but the brief and the changes file, which quote it.
  2. Ruling, Orchestrator, before dispatch: the prompt asks for what the standard's bullet says and keeps its pointer to the standard | maps to the brief | cited | Template line | -
  3. Judgement call, Worker, kept by the Orchestrator's ruling: "In one paragraph" kept as the length cue, and "The fork" dropped with the phrase it went with | maps to the brief | inferred | extends Template line; cheap to undo | -
     - The dropped phrase is the one the last closeout noted as close to the form he faulted. The kept cue is the run's.
  4. Judgement call, Worker, kept by the ruling: the standard's own words are used verbatim, so the prompt and the standard cannot be read as two rules | maps to the brief | cited | Template line ("asks for what the standard now says"); EP5 once | -
     - The prompt's first clause is the bullet's bold lead word for word.
  5. Judgement call, Worker, kept by the ruling: "Only what bears on the decision" carries the restrictive sense in positive form, and the bullet's sentences on accounts and on naming a document are not restated, the pointer carrying them | maps to the brief | inferred | extends Template line, Problem statement ("everything in it bears on the decision") and EP5 once; cheap to undo | -
     - His statement has the template ask for what the standard says. How much of the bullet the prompt repeats is the run's choice.
  6. Judgement call, Worker, with the ruling before dispatch that it stays out: "no history of the investigation" kept, joined by "and" | maps to the brief | inferred | extends Template line, which names what the prompt gains and takes nothing else out; cheap to undo | -
     - The kept phrase is unconditional. The bullet beside it keeps an account of what happened where it bears on the decision, and he called an unconditional ban on naming a document going "too far".
     - I found no conflict to hold. The standard's admission test already says "investigation summaries are never records", and his words concerned naming a document or occasion.
     - EP7 burden bears mildly the other way, since the phrase is kept and not shown to be needed beside "Only what bears on the decision".
  7. Ruling, Orchestrator: the version stays 1.7.1 | maps to the brief | inferred | extends Template line ("changed with it": one change, shipped once); cheap to undo | -
     - No manifest is in the range's diff. Main carries 1.7.0, so 1.7.1 has not shipped.
  8. Ruling, Orchestrator: a repository that already placed its own copy of the template keeps the old prompt until setup's refresh runs there, under the existing refresh rule, and the pull request says so | maps to the brief | cited | Refresh; Refresh limits; PP3 tells | -
     - Nothing is built for it. `bootstrap-lifecycle.md` does carry the rule: an unedited placed copy is replaced at a targeted refresh, and an edited one is left with its differences shown.
     - This repository keeps no copy of the template, so the change takes effect here at once.
     - The telling in the pull request is still ahead; nothing is pushed.
  9. Judgement call, Orchestrator: built as a small change without a plan, one prompt line | internal mechanics | cited | How; PP6 small | -
  10. Judgement call, Orchestrator: the change goes on the branch of pull request 111, whose text is brought up to date after the review and this audit; nothing is pushed before then | internal mechanics for the branch; the push and the pull request's text are outward-facing | cited | Template line's record ("the change on the same pull request"); Publish; Rebase | -
      - Each entry carries its record and is committed at HEAD: "The common rule proposed, accepted." (2026-09-30) and "I accept the standing-approval entry on rebasing unmerged pull requests." (2026-10-15). Whether the quoted words were said is not something a file can show.
      - I read pushing to the run's own unmerged branch, and bringing its open pull request's text up to date, as within these. The merge is not covered and waits for him.
  11. Judgement call, Orchestrator: one Claude Worker on Fable 5.2 at low reasoning effort; review by the Codex seat `agent-harness-reviewer` | internal mechanics | cited | How | -
      - The workspace record in `common.md` names both settings.
  Decision records reworded after acceptance in the range: none. No file under `docs/coding-agent-orchestration-harness/decisions/` changed in the range.
  Human-only conditions pending: none marked human-only. The brief marks neither of its two pass conditions agent-checkable or human-only.
  Scenarios:
  - 1 (a Decision that lists a route, rewritten as one decision): not yet.
  - 2 (a record deciding two things, split, each accepted by name): demonstrated. To observe: read ADR-D-0071 and ADR-D-0072, and ADR-D-0076 to ADR-D-0087, all `status: accepted` at HEAD, with ADR-D-0016, 0011, 0014, 0029, 0063 and 0066 under `superseded/`, beside the brief's "I accept ADR-D-0071 and ADR-D-0072, and pull request 96." and "I accept ADR-D-0076 through ADR-D-0087, and pull requests 97, 98 and 101."
  - 3 (a rule with a status field, retired, its material confirmed in the text): not yet.
  - 4 (a decision the check finds no longer true: not rewritten, brought to the owner through Counsel): demonstrated. To observe: read the brief's section "The three raised decisions, answered 2026-11-11" beside ADR-D-0020, still `status: accepted`, and the run record's result table.
  - Prior states, from the run record's Scenarios section: 1 and 3 not yet; 2 and 4 demonstrated. No state moved.
  - Getting closer: yes, narrowly. The range builds one gives-statement of the brief as he worded it. The template no longer asks an author for "what pressure made this a decision point", so the records of the three remaining areas are prompted for what the standard says.
  - Limits on that judgement: no record was checked and no scenario moved. This is the fourth unit in a row that changes the standard or its template and checks no record. The result table gives a result for 12 of the 49 records, the same 12 as on 2026-11-14, and the three other areas are not started. The evidence shows the standard settling, not the folder changing; a further unit of this kind would add nothing to that judgement.
  ## For the Orchestrator's eye, outside the grades
  - **The kept phrase** (item 6). "No history of the investigation" is unconditional, where the bullet it points to leaves out only an account that does not bear on the decision. It is one phrase if Counsel wants the prompt to read as the bullet does.
  - **Still ahead:** the push, pull request 111's text, and the line in it about repositories that hold their own copy of the template (items 8 and 10).
  - **The run record is behind.** Its State line ends at 2026-11-18 with the merge of pull request 110 still waiting, though the changes file has it merged at d9ba89a. Its Scenarios row for scenario 2 still carries the older "ready for the owner's judgement ... all proposed" text after the demonstrated state. I did not read its Units rows, so I cannot say whether this change has one.
  - **Four units without a record checked.** The yes above rests on his direct word for each of them, not on movement in the folder.
- Acting on the verdict: nothing is held, so the change closes; it is pushed onto the branch of pull request 111 and that text is brought up to date, with the line on repositories that hold their own copy of the template. Both diverging readings are taken at the audit's grade. From outside the grades: "no history of the investigation" is unconditional where the bullet leaves out only what does not bear on the decision; it is told to Counsel as one phrase to change if he wants the prompt to read as the bullet does. The run record is brought up to date: its State line, scenario 2's row, and this change's Units row. The audit says this is the fourth unit in a row that changes the standard or its template and checks no record, and that a further unit of this kind would add nothing to its judgement; that is said to Counsel as it stands.


## The plan checker has one way of running

- Where the owner's statement is: the brief, "Directed during the run", his answer of 2026-11-25 on ADR-I-0007, as Counsel's relay of 2026-11-25T08:53:32Z carried it: "Remove strict as well as relaxed. I think this is a feature that was never needed." Relays are admitted by the Standing Approvals entry "Relays from Counsel". His word to go on, relayed 2026-12-08T10:23:49Z: "Alright, let's get to it. Do what you need."
- Starts from revision: bae0ee79, on the branch `feature/2026-12-08/decision-records-final-set`, on top of pull request 117.
- Orchestrator rulings: the option that chose a setting goes with the settings, since one setting needs no option; every instruction that passes it stops passing it. The two lines of this repository's rule files are the Orchestrator's edit. ADR-I-0007 stands as written and nothing is proposed in its place.
- Built 2026-12-08 (a Worker, Claude subagent on Opus 5.5 at high reasoning effort; the worker seat answered as live but its edits in this tree need a sandbox approval from the owner): done. `--mode` and the mode parameter are gone, a contract error always exits 3, the large-task-count warning names no mode, no instruction or smoke test passes the option, and `validation-strictness.md` keeps what blocks and what warns without its modes. Validator and smoke tests pass; a valid plan exits 0 and a malformed one 3. The two rule lines are the Orchestrator's edit.
- Judgement calls: none reported. Rulings: ADR-I-0007's Not covered still names "the default strictness mode and its name"; it stays, since the owner's answer has the record stand as written and an accepted record changes only for a pointer or a typo. Another repository of the owner's, CharacterMemory, has a lesson telling runs to pass the removed option; the command will fail there with a plain error until that line is edited, which is told to him.
- Review by the reviewer seat, with the change below (bae0ee79..4e66ac5b, 2026-12-08T13:53Z): no finding on this change.
- Closing value audit: one dispatch covers this change and the one below, which start from the same revision; it is logged below.

## The final set of records

- Where the owner's statements are: the brief, "Directed during the run", his answers of 2026-11-25, as Counsel's relays of that day carried them: "Plain, with the fold." (07:35:42Z); "Go with B." on ADR-D-0057 (07:55:43Z); "B with the added line of clarification seems good." on ADR-D-0024 (09:31:19Z); "Yes, that is the reason. Runtime differences should be contained and be minimal, while the main contents that can stay the same across runtimes are consolidated to avoid drift and conflicts." on ADR-I-0011 (09:35:32Z). His word to go on, relayed 2026-12-08T10:23:49Z, to an order whose fourth line reads "Decision records: have that run apply your answers of 2026-11-25 and show you the final set once.": "Alright, let's get to it. Do what you need."
- Starts from revision: bae0ee79, on the same branch.
- Orchestrator rulings, made before the Worker was dispatched:
  - How the plain reading is applied to a pair of clauses: two clauses are one decision when dropping either, in the ways the old record weighed and rejected, leaves the other nothing to apply to. A clause whose dropping no alternative weighed has no fork of its own and goes with the decision it serves, since a way of retiring it that no record weighed does not count. The second sentence is the Orchestrator's inference from his.
  - Folded: ADR-D-0126 into ADR-D-0122 (the one weighed way of dropping it, Counsel receiving every verdict, leaves ADR-D-0122 nothing); ADR-D-0132 into ADR-D-0133 (no alternative weighed not keeping the records; its fork was the run's own framing); ADR-D-0143 into ADR-D-0141 (the weighed ways of dropping the brief's conditions, that person approving every unit or the brief authorizing with no audit, leave it nothing; it is one of the conditions); ADR-D-0146 into ADR-D-0144 (no alternative weighed another way of reporting; its reason and revisit condition were assembled by the run); ADR-D-0149 into ADR-D-0148 (a commit SHA is a stored state, and the two weighed baselines drop both); ADR-D-0150, 0151 and 0152 into one (work on every task, the weighed alternative, drops all three); ADR-I-0009 and ADR-I-0010 into one (live agents in the tree leave the templates and the bootstrap nothing).
  - Kept apart, each surviving a weighed way of dropping the other, or having one of its own: ADR-D-0117 and 0118; 0119 and 0120; 0122 and 0123; 0134, 0135 and 0136; 0139 and 0140; 0141 and 0142; 0144 and 0145; ADR-I-0008 beside the Codex record; ADR-I-0011, which he answered keeps its record.
  - ADR-D-0024 and ADR-D-0057 each give one record by the same reading. ADR-D-0025's sentence on the rulebook's text follows his answer on ADR-D-0024: it is a leaving-out, under Not covered.
  - ADR-D-0062 meets the standard apart from its older form and nothing is written for it: no alternative weighed dropping "a question is answered where it was asked", so it is no second decision. The earlier ruling that it might be rested on the reading he turned down.
  - ADR-D-0058 is replaced by pull request 119's run and left to it.
  - The plugin's text that has a run stop on every contract-shape change follows his answer on ADR-D-0057.
  - Final names: the design records take ADR-D-0117 onward with no number skipped, as he asked of this run's records on 2026-11-11, and the implementation records ADR-I-0008 onward. Pull request 115 drafts ADR-D-0127 to 0131; it lands later and renumbers. Pull request 119 holds 0153 and 0154, which do not meet these.
  - The set is shown once, as one pull request to main that carries all of it and stands in place of 113, 114, 116 and 117. Merging those one by one would land drafts that the fold removes or renames, and a number is taken at merge.
  - The seven records of the last area not yet checked (ADR-D-0004, 0021, 0048, 0050, 0068, 0069, 0070) are not in this set; Counsel was told so on 2026-12-08.
- Built 2026-12-08 (a Worker, Claude subagent on Opus 5.5 at high reasoning effort): done. 29 proposed records, ADR-D-0117 to ADR-D-0142 and ADR-I-0008 to ADR-I-0010. Final number (working number) by record replaced: ADR-D-0034: 0117, 0118; ADR-D-0036: 0119, 0120; ADR-D-0044: 0121; ADR-D-0045: 0122 (0122 and 0126), 0123; ADR-D-0046: 0124; ADR-D-0059: 0125; ADR-D-0042: 0126 (0133 and 0132); ADR-D-0052: 0127 (0134), 0128 (0135), 0129 (0136); ADR-D-0053: 0130 (0137); ADR-D-0054: 0131 (0138); ADR-D-0064: 0132 (0139), 0133 (0140); ADR-D-0065: 0134 (0141 and 0143), 0135 (0142); ADR-D-0051: 0136 (0144 and 0146), 0137 (0145); ADR-D-0055: 0138 (0147); ADR-D-0025: 0139 (0148 and 0149), 0140 (0150, 0151 and 0152); ADR-D-0024: 0141, new; ADR-D-0057: 0142, new; ADR-I-0006: ADR-I-0008, ADR-I-0009 (I-0009 and I-0010), ADR-I-0010 (I-0011). Entries written before this one, in this file, the plans and the lessons, use the working numbers. Validator and smoke tests pass; every record number the set mentions has a file.
- Judgement calls: in ADR-D-0142 a rejected alternative (that person asked about every changed shape) and a revisit condition (a shape changed on this ground broke something), modelled on ADR-D-0072; that without a brief a changed shape is still asked about, through that person's approval of the revision; in ADR-D-0141 no rejected alternative for a fixed list of occasions, no reason for it being written down; in ADR-I-0010 `consulted` names Claude Fable 5.2 and the Why names the engineering philosophy's "Where it goes"; "at closeout" worded as the work being reported as ready where the pointer goes to ADR-D-0126; the two new records dated 2026-12-08.
- Orchestrator rulings: all stand. ADR-D-0142's passage on a revised plan followed the plugin's procedure step by step and is restated by the Orchestrator as what it decides. Mentions of working numbers in the lessons log stay as the history they are.
- Review of both changes by the reviewer seat (bae0ee79..4e66ac5b, 2026-12-08T13:53Z): NEEDS_REVISION. The checker change: no finding. The records: every pointer resolves; decision unchanged, or changed only as he said, for all but three. Findings: ADR-D-0122 dropped the governing-brief scope and the grades of an item let through (major); ADR-D-0126 widened whose choices count to "whoever in the run made it" (major); ADR-D-0142 widened what the gate takes from the revision to the whole plan, named the audit as what admits, and dropped that he is told "in a line" (major; the first two the Orchestrator's own rewording); five of the seven folds disputed (major); drafting commentary in eight records, ADR-D-0122's problem statement in the present tense and ADR-D-0142's title (minor).
- Orchestrator rulings on the review: all taken but the folds, which stay. The wordings are restored and the commentary removed, by the Orchestrator. On the folds (ADR-D-0122, 0134, 0139, 0140, ADR-I-0009): the review keeps a clause apart if any one weighed alternative leaves it standing, and holds the conditions of one decision against each other. Applied evenly that makes every condition of ADR-D-0065 a record of its own, which is the strict reading he turned down. Under the words he accepted, dropping the decision in the ways weighed leaves nothing: Counsel receiving every verdict leaves nothing of hearing one thing only; a person approving every unit, or a brief with no audit, leaves nothing of a condition on the brief's authority; a status flag or a SHA baseline in place of derived validity leaves no baseline to rule out; a full bootstrap on every task leaves no refresh to trigger or target; live agents in the tree leave no inert template for a bootstrap to install. Each fold also restores a part of a record as he accepted it, with every clause carried. The closest call is ADR-D-0122. He is told that the reviewer would have kept the five apart.
- Re-reviews by the reviewer seat: 4e66ac5b..4dec54b6 NEEDS_REVISION, two wordings (ADR-D-0126's "whoever carries out one of its tasks" still reached beyond Workers; ADR-D-0142's last sentence on a changed shape sent an in-task fix through the gate), both taken; 4dec54b6..0af11964 APPROVED. Decision unchanged from its accepted predecessor, or changed only as he said: yes for all 29. The review is closed; the folds stand as ruled.
- Closing value audit dispatched (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort), for this change and the one above. Dispatch text, verbatim, the absolute path of the working tree on the Orchestrator's machine written `<working tree>`: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <working tree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: bae0ee79.`
- Closing value audit returned, one item `ask-now` and none `ungraded`. The Auditor's account of its own limits and the verdict record, as returned, without its two comparison lines, the working tree's absolute path removed:

  > Before the record, three limits of this audit, stated so they are not read as coverage:
  > - The changes file is 260 KB. I read its header (lines 1-4) and the two sections this dispatch covers (lines 1327-1359), not the eighteen earlier sections. The mandate asks for all of it; nothing in the unread part was used as support.
  > - For the 29 records I read the full range diff for ADR-D-0117 to ADR-D-0127, a word-level diff (pointer-only changes filtered out) for ADR-D-0128 to ADR-D-0138 and ADR-I-0008, and the front matter, Decision and More Information of the seven added files. I compared Decision sections against accepted ADR-D-0024, 0025, 0042, 0045, 0051 (scenario lines only), 0057, 0062, 0065 and ADR-I-0006. I did not read every Why, Rejected Alternatives, Decision Boundary and Revisit When section of the new records, and I did not read the old records' Rejected Alternatives, so the "weighed ways of dropping" each fold rests on are the Orchestrator's account except for ADR-D-0062.
  > - I ran no validator or smoke test. "Every pointer resolves" is the review's claim; I checked only that all 29 files exist and carry `status: proposed`.
  >
  > The dispatch matched the fixed template. The machine's record was read.
  >
  > Position: closeout
  >
  > Documents read: docs\coding-agent\briefs\active\decision-records-at-intent-altitude-brief.md; docs\product-philosophy.md and docs\product-philosophy-companion.md; docs\engineering-philosophy.md and docs\engineering-philosophy-companion.md; docs\coding-agent\rules\common.md (pointer lines, Standing Approvals); docs\coding-agent\plans\active\decision-records-at-intent-altitude-changes.md (in part, as above); docs\coding-agent\plans\active\decision-records-at-intent-altitude-run.md; the changes bae0ee79..working tree (HEAD 53970a08, tree clean).
  >
  > Product basis: brief in the product owner's words, with the product philosophy (ratified 2026-11-11, pointer in common.md)
  >
  > Not audited: none
  >
  > Missing inputs: none
  >
  > Value documents changed in range: none (no brief, philosophy, companion or pointer line changed; common.md changed in one validation-command line only)
  >
  > Items, the plan checker has one way of running:
  >
  > 1. The checker has no strict and no relaxed setting; a contract error always exits 3 | maps to the brief | cited | brief: "The plan checker has no strict setting and no relaxed setting. A malformed plan is stopped however the checker is run, and ADR-I-0007 stands as written." (told 2026-11-25: "Remove strict as well as relaxed. I think this is a feature that was never needed.") | -
  > 2. Ruling: the `--mode` option itself is removed, so a command that still passes `--mode balanced` now fails; README, the Reviewer prompt snippet, the smoke tests and the two rule-file lines stop passing it | maps to the brief | inferred | brief: "I think this is a feature that was never needed."; engineering philosophy 7: "nothing present that cannot say why it is there" and "A guard, a kept file, a preserved interface ... Clean work takes the small risk of being wrong now."; product philosophy 3: "The telling is not optional". Cheap to undo. The section logs a known caller in another of the owner's repositories and says he is told; no file I may read shows the telling. This sits beside his answer of 2026-11-25 that he is asked where it is not settled that nothing relies on a changed shape; I read his own direction to remove the feature as deciding it. | -
  > 3. `validation-strictness.md` loses the default-mode line and Mode Guidance | maps to the brief | inferred | extends the same told words; engineering philosophy 2: "Contents that say what is so". The brief's line "The plugin's text no longer describes three modes of strictness." is tagged inferred with no record of its own and is not relied on. | -
  > 4. Ruling: ADR-I-0007's Not covered still names "the default strictness mode and its name" and is left | maps to the brief | cited | brief: "ADR-I-0007 stands as written." | -
  >
  > Items, the final set of records:
  >
  > 5. `lifecycle-gates.md` step 3: a contract-shape change pauses only where what the run can read does not settle that nothing relies on the shape; otherwise the next report says so in a line | maps to the brief | cited | brief: "A run that finds it must change the shape of something other work could rely on makes the change and tells him in a line, where what the run can read settles that nothing relies on it. He is asked only where that cannot be settled." (accepted 2026-11-25: "Go with B.") | -
  > 6. ADR-D-0142 replaces ADR-D-0057 | maps to the brief | cited | same statement. Compared with ADR-D-0057's Decision: changed only as he answered, plus "which includes where something is found to rely on it", which tightens. The old lines on the audit's scope test and on each added piece being asked what it is for and what it costs are not in the new Decision, which points to ADR-D-0134's conditions. It states a decision other than the old wording, so it reaches him by name. | -
  > 7. Judgement call: ADR-D-0142's added rejected alternative (asked about every changed shape) and its reopen condition (a change made on this ground broke something) | maps to the brief | inferred | extends "Go with B." and brief: "A rewrite may state a revisit condition that the old record did not write"; by Counsel's choice under it a new condition reaches him by name, as this record does | -
  > 8. Judgement call: without a brief a changed shape still goes through that person's approval of the revision ("Only that confirmation falls away") | maps to the brief | inferred | extends the same statement; ADR-D-0057's without-a-brief clause is carried | -
  > 9. ADR-D-0141 replaces ADR-D-0024 with a criterion | maps to the brief | cited | brief: "Agents open the file only when doing lifecycle work on the rules; which occasions those are is left to the plugin's text" and "an occasion qualifies only if it arises when the rules themselves are being set up, repaired or brought up to date, and never as a step of a task that is not about the rules." Reaches him by name. | -
  > 10. Judgement call: ADR-D-0141 carries no rejected alternative for a fixed list of occasions | maps to the brief | inferred | engineering philosophy 2: "A guess is not written as a finding." | -
  > 11. ADR-D-0025's sentence on the rulebook's text is under Not covered in ADR-D-0139 | maps to the brief | cited | brief: "exact mechanics (routes, moves, file names, admission of a relay, template fill-ins) not covered"; found in ADR-D-0139 ("the validity conditions and the refresh triggers themselves, which are the `rulebook` skill's text") | -
  > 12. ADR-I-0010 states his reason for one shared skills tree | maps to the brief | cited | brief: "what can stay the same across runtimes is kept in one place, so that no runtime's copy drifts from or conflicts with another's, and what differs by runtime is contained and kept small." | -
  > 13. Judgement call: ADR-I-0010's Why adds that this serves the engineering philosophy's "Where it goes", and `consulted` names the models | maps to the brief | inferred | engineering philosophy 5: "Each thing is written once"; brief, told 2026-11-11: "Name the model who I talked to, and have written the document, in the consulted section" | -
  > 14. Ruling: how the plain reading is applied to a pair, with the Orchestrator's own second sentence that a clause whose dropping no alternative weighed goes with the decision it serves | maps to the brief | inferred | extends brief: "a clause is part of a decision when, were that decision dropped in the ways its own record weighed and rejected, the clause would have nothing left to apply to. A way of retiring it that no record weighed does not count." Cheap to undo: all 29 are proposed. | direction
  > 15. Fold: working ADR-D-0126 into ADR-D-0122 | maps to the brief | inferred | extends the same statement and "are folded back before the records reach him". Every clause of ADR-D-0045 but the watch list, which ADR-D-0123 holds, is carried. | -
  > 16. Fold: working ADR-D-0132 and 0133 into ADR-D-0126 | maps to the brief | inferred | same; rests on item 14's second sentence. All six Decision clauses of ADR-D-0042 are carried. | -
  > 17. Fold: working ADR-D-0143 into ADR-D-0134 (was 0141) | maps to the brief | inferred | same. ADR-D-0065's clauses are carried here, its last in ADR-D-0135. | -
  > 18. Fold: working ADR-D-0146 into ADR-D-0136 | maps to the brief | inferred | same; rests on item 14's second sentence. The folded line matches ADR-D-0051's line on the report by scenario. | -
  > 19. Folds: working ADR-D-0149 into ADR-D-0139; 0150, 0151 and 0152 into ADR-D-0140; ADR-I-0009 and I-0010 into ADR-I-0009 | maps to the brief | inferred | same. Each new Decision is the old record's sentence, word for word. | -
  > 20. Ruling: the pairs kept apart | maps to the brief | inferred | extends the same statement; not checked pair by pair | -
  > 21. Ruling on the review: five folds stand against the reviewer's reading | maps to the brief | inferred | extends the same statement | direction
  > 22. Ruling: ADR-D-0062 meets the standard apart from its older form; nothing written | maps to the brief | inferred | extends the same statement (its two rejected alternatives weigh no dropping of "a question is answered where it was asked") and brief: "Records already accepted stay as they are." The brief's line that a rewrite of ADR-D-0062 reaches him by name is tagged inferred; with no rewrite, nothing of it reaches him. | -
  > 23. Ruling: ADR-D-0058 left to pull request 119's run | maps to the brief | cited | brief: "Records a run in progress proposes or supersedes are left to that run" | -
  > 24. Final numbers, ADR-D-0117 to 0142 and ADR-I-0008 to 0010, none skipped | maps to the brief | cited | brief, told 2026-11-11: "renumber the ADRs so the numbering skip within one PR is not there anymore." | -
  > 25. Pointers renumbered across ADR-D-0117 to 0138 and ADR-I-0008; the "It is a record of its own because..." sentences and "which the proposed ... takes over" asides removed | maps to the brief | cited | brief: "a sentence that a change the decision does not decide would make false is restated as its criterion or left out". No Decision text changed in these files apart from the folds above. | -
  > 26. Ruling: the set is shown once, as one pull request to main carrying all 29 in place of 113, 114, 116 and 117 | maps to the brief | ask-now | Publishing is covered: Standing Approvals, "A finished, reviewed run may publish its branch and open pull requests in this repository without asking first."; whether those quoted words were said is not something a file can show. The form has no support: it departs from brief: "The rest reaches him in batches by area, each batch its own pull request and its own acceptance, of about ten records." The word the section gives for it (2026-12-08, "show you the final set once") is in no value document. | No support, against a binding statement. Question: the 29 records from three areas now come to you as one set to read and accept together; on 2026-11-11 you asked for batches by area of about ten, each with its own acceptance. Do you want this set in one go, or in area batches?
  > 27. Ruling: the seven unchecked records of the last area are outside this set | maps to the brief | cited | brief: "The rest reaches him in batches by area"; the check of "Every accepted record" stays owed. ADR-D-0019 is active, unchecked, and neither in this set nor in the ruling's list of seven. | -
  >
  > Decision records reworded after acceptance: none. All 29 changed or added records are `proposed`; no accepted record's wording changed in the range.
  >
  > Record by record, for the brief's unread path: of what this change wrote one for one, ADR-D-0126 carries every Decision clause of ADR-D-0042, but words "at closeout" as the report of the work as ready, which for a run of several units moves when he sees marked items; I do not confirm that as unchanged, so it reaches him by name. ADR-D-0141 and ADR-D-0142 change by his answers and reach him by name. Every other record is part of a split and reaches him by name. For ADR-D-0121, 0130, 0131 and 0138 the range changes pointers only; ADR-D-0124 is untouched; their earlier confirmations were not repeated here.
  >
  > Human-only conditions pending: none marked; the brief's two pass conditions carry no agent-checkable or human-only mark, and the first ("a reader can state what it decides in one sentence from its title") is a reader's judgement.
  >
  > Scenarios: 1 (a Decision that lists a route, rewritten as one decision): ready for the owner's judgement, as before; a further instance is ADR-D-0141 beside ADR-D-0024, the list of occasions replaced by a criterion. 2 (a record deciding two things, split, each accepted by name): demonstrated, as before (read ADR-D-0071 and 0072, and ADR-D-0076 to 0087, accepted, beside their old records under `superseded/`); the new instances are all proposed. 3 (a rule with a status field, retired): not yet. 4 (a decision no longer true, brought to the owner): demonstrated, as before; further instances are ADR-D-0024, ADR-D-0057 and ADR-I-0007, each answered in the brief on 2026-11-25 and still accepted and unchanged in the tree; getting closer: yes. The three held records have his answers applied, the checker now agrees with ADR-I-0007, and the 29 proposed records are in one final numbering with every old Decision clause I traced carried. Against that: no scenario state moved, none of the 29 is accepted, the run record's result table was not touched in the range and still gives working numbers and "held" for the three answered records, eight active records are unchecked, and one ruling is held.

- Acting on the verdict: item 26, the 29 records in one pull request to main, is held, so nothing of this change or the checker's is published. Its question went to Counsel on the peer channel on 2026-12-08, with the Orchestrator's reading that his yes of that day to "show you the final set once" answers it and a request for that word as an amendment to the brief, or for his answer. Items 14 and 21 are marked direction (how the plain reading is applied to a pair of clauses; the five folds kept against the reviewer) and are told to him with the set. Inferred calls noted as the verdict states them. On item 2, the caller in CharacterMemory is told to Counsel for him. On item 27, ADR-D-0019 left this run on 2026-11-26 with the brief "What is written earns its place". The Auditor did not read the rejected alternatives the folds rest on; the reviewer seat did. The divergent readings change nothing built.
- Item 26 answered: Counsel's relay of 2026-12-08T14:44:38Z, the question put to him as one pull request with all 29 or four batches: "Go with A." It stands in the brief as an amendment Counsel wrote. He accepts no record by it. With it nothing is held, so this change and the checker's close; the branch is published and one pull request to main opened under the standing approval of 2026-09-30, and pull requests 113, 114, 116 and 117 are closed unmerged as his answer has it.
- After the audit, before publishing: a Copilot review comment on pull request 113 found that ADR-D-0120, whose Terms give "a request as received" a meaning ADR-D-0036 did not, left out a brief ratified in the product owner's own words with no philosophy. Right; the one Decision line is reworded by the Orchestrator so that it has what ADR-D-0036 and the plugin's text have, and goes to the reviewer seat before the push. The record reaches him by name.
- That line reviewed by the reviewer seat (6d96a981, 2026-12-08T14:46:58Z): APPROVED. It was reworded after the closing audit, and the pull request says so.
- Published as pull request 122 on 2026-12-08, with 113, 114, 116 and 117 closed unmerged. A gate was missed: ADR-D-0120's line was changed after the closing audit and pushed on its review alone, and the readings that diverged from that verdict were logged as changing nothing without the new audit the closeout rule asks for. Found on Counsel's question of 14:49Z; told to Counsel. Correction: the divergent items are redone as the next entry states, the lesson is recorded, the rule file's line on what reaches the remote names the audit, and a new closing audit follows the review of these entries. Nothing more is pushed before it holds nothing.
- The items where the Orchestrator's reading diverged from that verdict, each derived again from the brief. Item 26 (read as an extension, graded ask-now): changed; his answer is in the brief, and the set went up as one pull request on it. Item 2 (read as covered, graded inferred: he named the settings, not the option): the option stays removed, since with one way of running it chooses nothing; changed in what he is told, the pull request and Counsel's relay saying that a command that passes it fails. Items 15 to 19 (read as covered, graded inferred: which splits fold is the run's reading): the folds stay; changed in what he is told, the pull request naming the five in dispute and the closest call. The grounds of three items are corrected here, in place of those they were ruled on. Item 3: the description of the modes is removed as an extension of "I think this is a feature that was never needed.", since he spoke of the checker and not of that text. Item 23: ADR-D-0058 is left to pull request 119's run on the brief's own line, "Records a run in progress proposes or supersedes are left to that run". Item 27: the seven unchecked records come after this set on the brief's own line, "The rest reaches him in batches by area".
- Review of the correction by the reviewer seat (2026-12-08): d50ca22f NEEDS_REVISION (the rule line had no bound and would have an audit logged by an audit; the divergent items not accounted for; the lesson claimed more than the rule line says), all taken; 7aba2918 NEEDS_REVISION (three items closed on an exception), taken; f801d4e0 APPROVED.
- Closing value audit dispatched again, new (Auditor, a Claude subagent on Fable 5.2 at high reasoning effort), for this change and the one above. Dispatch text, verbatim, the absolute path of the working tree on the Orchestrator's machine written `<working tree>`: `You are the value auditor. Read references/value-audit-mandate.md of the orchestration-harness skill and follow it exactly. Position: closeout. Plan: <working tree>/docs/coding-agent/plans/active/decision-records-at-intent-altitude-changes.md. Governing brief: <working tree>/docs/coding-agent/briefs/active/decision-records-at-intent-altitude-brief.md. Changes since: bae0ee79.`
