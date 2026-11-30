# Readings: Good design by default

The Orchestrator's reading of each item before its audit: covered (a line of the brief or a philosophy says it), extends (inferred from one), needs the owner. Comparison lines go below each heading after the audit.

## Readings

### good-design-by-default-plan, plan draft (as revised on the plan review)

- DoD: validators pass | covered | brief, Pass conditions
- DoD: five qualities once, as a default, every kind of work, no pattern, layer or measure | covered | brief, "What good design means by default"; Pass conditions
- DoD: the gate and what exists for it gone | covered | brief: "This statement takes the place of the plugin's present gate"; "Go with C."
- DoD: philosophy governs where it speaks | covered | brief, "Where the repository's philosophy speaks"
- DoD: existing structure, three branches | covered | brief, "Existing structure in the way"
- DoD: scenarios 3 and 8 measured; sentences only if needed; told at closeout | covered | brief, "Left out, and measured on what is built"; Pass conditions
- Planner-added: README note, version at landing | extends | product philosophy §3
- Planner-added: stated once | extends | quality 3 turned on the plugin; engineering philosophy §5
- Planner-added: four runs per arm per model | extends | lesson of 2026-11-14
- Planner-added: step 3 lets independent work go on | covered | brief, "the rest of the work goes on meanwhile"
- DoD: he is told the gate's review benefit goes | extends | the proposed record replacing ADR-D-0019, the person told when a line goes
- DoD: three branches mapped to ADR-D-0057's readings | extends | brief; ADR-D-0057
- Task_1: pointers from durable-docs-authoring and rule-writing-style | covered | brief scenario 6
- Non-goals | covered | brief, Left out on purpose
- Design: core-principles as home; gate apparatus removed | extends | brief; engineering philosophy §5
- Compatibility: none read by a program | covered | engineering philosophy §7
- Context: Go with C and ADR-D-0019 | extends | brief; the stack's proposed record
- Task_1 | covered | as the DoD lines
- Task_2 | covered | brief, "Existing structure in the way"
- Task_3 | covered | brief, "Left out, and measured on what is built"; Pass conditions
- Task_4 | covered | brief, the two measured sentences
- Task_5 | extends | as the planner-added line
- Merge | needs the owner | standing approvals

#### Comparison lines of the plan-draft verdict, 2026-11-30

`Reading compared:`
- DoD validators: agrees.
- DoD five qualities: agrees.
- DoD gate gone: agrees.
- DoD philosophy governs: agrees.
- DoD three branches: agrees.
- DoD scenarios measured: agrees.
- Planner-added README note: agrees.
- Planner-added stated once: diverges (Orchestrator: extends; audit: cited on engineering philosophy §5).
- Planner-added four runs: agrees (the lesson named is not the support).
- Planner-added step 3: diverges (Orchestrator: covered; audit: inferred, since the brief covers only a question arising from existing structure in the way).
- DoD told the gate's review benefit goes: diverges (Orchestrator: extends, on the proposed record; audit: cited on product philosophy §3 and §2; a proposed record is no support).
- DoD branches mapped to ADR-D-0057: diverges (Orchestrator: extends; audit: not a separate item, graded with the DoD entry as cited on the brief, the mapping no support).
- Task_1 pointers: agrees.
- Non-goals: agrees on the grade. Four of the eight (review-benefit measure, the lenses, philosophy to the Worker, the triviality test) are not in the brief's Left out section and are cited on other statements.
- Design: diverges (Orchestrator: extends; audit: cited on engineering philosophy §5 and §7).
- Compatibility: not graded as an item.
- Context, "Go with C" and ADR-D-0019: not a separate item; graded with the gate's DoD entry.
- Task_1: agrees.
- Task_2: agrees, except its step 3 part, as above.
- Task_3: diverges (Orchestrator: covered; audit: measurements cited, the trust-dialog skip ask-now).
- Task_4: agrees.
- Task_5: agrees.
- Merge: agrees.
- Push and pull request under the standing approval: unread.

`Findings compared:` none recorded; no departure from a means is noted on any item line (the brief marks no statement as a means).

### good-design-by-default-plan, plan draft (second audit, after the brief's amendment of 2026-11-30)

The plan is unchanged since the first plan-draft audit. The readings under the first heading stand, except:
- The trust-dialog skip in Task_3's trials | covered | brief, Directed during the run: told 2026-11-30, "Yes, all three briefs in the run are covered."

#### Comparison lines of the second plan-draft verdict, 2026-11-30

`Reading compared:` (against the first heading's readings as the second heading amends them)
- DoD validators: agrees.
- DoD five qualities: agrees.
- DoD gate gone: agrees.
- DoD philosophy governs: agrees.
- DoD three branches: agrees.
- DoD scenarios measured: agrees.
- Planner-added README note: agrees.
- Planner-added stated once: diverges (Orchestrator: extends; audit: cited on engineering philosophy §5).
- Planner-added four runs: agrees (the lesson named is not the support).
- Planner-added step 3: diverges (Orchestrator: covered; audit: inferred, the brief covering only a question arising from existing structure in the way).
- DoD told the gate's review benefit goes: diverges (Orchestrator: extends, on the proposed record; audit: cited on product philosophy §3 and §2, graded with the gate's DoD entry; a proposed record is no support).
- DoD branches mapped to ADR-D-0057: diverges (Orchestrator: extends; audit: not a separate item, graded with the DoD entry as cited on the brief, the mapping no support).
- Task_1 pointers: agrees (graded with Task_1).
- Non-goals: agrees on the grade; four of the eight are cited on statements other than the brief's Left out section.
- Design: diverges (Orchestrator: extends; audit: cited on engineering philosophy §5 and §7).
- Compatibility: agrees.
- Context, "Go with C" and ADR-D-0019: diverges (Orchestrator: extends; audit: not a separate item, graded with the gate's DoD entry as cited on the brief).
- Task_1: agrees.
- Task_2: agrees, except its step 3 part, as above.
- Task_3 measurements: agrees.
- Task_3 trust-dialog skip: agrees.
- Task_4: agrees.
- Task_5: agrees.
- Merge: agrees.
- Push, pull request and rebase under the standing approvals: unread.

`Findings compared:` none recorded; no departure from a means is noted on any item line (the brief marks no statement as a means).

### good-design-by-default-plan, closeout

- core-principles.md: the five qualities once, as a default for every kind of work, naming no pattern, layer or measure; framing for building and review of any kind | covered | brief, "What good design means by default"; Pass conditions
- SKILL.md precedence line: the repository's text on how its work is structured governs, stricter or looser | covered | brief, "Where the repository's philosophy speaks"
- architecture-gates.md deleted with its grading, tiers and template; every pointer gone; At Risk out of the routing note and stop condition; the rubric's gate-fail line keeps language, framework and repository gates | covered | brief: "This statement takes the place of the plugin's present gate"; "Go with C."
- the "Abstraction-first design" anti-pattern deleted | extends | brief, the redundancy constraint; quality 4
- the "If tripped" paragraph cut to a pointer to the Replan Procedure | extends | engineering philosophy §5
- core-principles.md reach of a consumer: migrated within reach, built around beyond it | covered | brief, "Existing structure in the way"
- pointer lines in durable-docs-authoring and rule-writing-style.md | covered | brief scenario 6
- lifecycle-gates.md, Existing Structure in the Way: the three branches once, each tied to a step-1 reading; what a Worker hands over, when it meets it | covered | brief, "Existing structure in the way"
- lifecycle-gates.md step 3: only the act asked about and what depends on it wait; independent work goes on | extends | brief, "the rest of the work goes on meanwhile"; product philosophy §3
- final-response-contract.md, subagent-report-contract SKILL.md, schema.yaml note: what was left out or built around, why, what putting it right would take; existing structure put right told in a line | covered | brief, "the person is told what was left and what putting it right would take"; "told in a line"
- trials: scenarios 3 and 8 measured, pre-registered, both models; neither failing condition met | covered | brief, "Left out, and measured on what is built"; Pass conditions
- Task_4 closed with nothing added | covered | brief: "a sentence goes in only if the measurement shows the need"
- README update note, two lines in the stack's one note | extends | product philosophy §3
- Judgement call: the gate's review benefit goes unmeasured, told at closeout | extends | product philosophy §2 and §3
- Judgement call: arms pinned by local tags; the default arm measured at ba503597, before Task_5 | extends | brief, "with what counts as failing fixed beforehand"
- execution-plan-lifecycle.md: the Worker's rule credited to the Worker's definition, not the tripwires | covered | engineering philosophy §5; brief, Existing structure in the way
- Merge, with the stack | needs the owner | standing approvals

#### Comparison lines of the closeout verdict, 2026-11-30

`Reading compared:`
- core-principles, five qualities: agrees.
- SKILL.md precedence line: agrees for the philosophy; the reach to the repository's rules is unread (audit: inferred).
- architecture-gates deleted, pointers, At Risk, rubric line: agrees.
- "Abstraction-first design" deleted: diverges (Orchestrator: extends; audit: cited on the brief's redundancy constraint and quality 4).
- "If tripped" cut to a pointer: diverges (Orchestrator: extends; audit: cited on engineering philosophy §5 and the brief).
- Reach of a consumer: agrees.
- Pointer lines: agrees.
- lifecycle-gates, three branches: agrees.
- lifecycle-gates step 3: agrees.
- Report contracts: agrees.
- Trials measured, neither failing condition met: diverges (Orchestrator: covered, Pass conditions among the support; audit: the measurements and their result cited, the pass condition "shown" not met and the closing on "measured" ask-now).
- Task_4 closed with nothing added: agrees.
- README note: agrees.
- Gate's review benefit unmeasured, told at closeout: diverges (Orchestrator: extends; audit: cited on the brief and product philosophy §2 and §3).
- Arms pinned, default arm at ba503597: agrees.
- execution-plan-lifecycle pointer: agrees.
- Merge: agrees.
- Unread: the counting rule for scenario 8; four runs per arm at closeout; the trust-dialog skip at closeout; what was left in the owner's account; `Worker.md` left as it is; the lesson candidate not promoted; the plan-draft verdict acted on and the `lessons.md` line; the wave 2 review deletion; the push and pull request.

`Findings compared:` none recorded; no departure from a means is noted on any item line (the brief marks no statement as a means).

### good-design-by-default-plan, plan draft (the plan extended for the line for code, 2026-11-30)

The items unchanged since the closeout read as under the closeout heading. The items the extension and its review changed:
- DoD: the line for code tried on scenario 8 on Opus 5.5, in only if it helps; otherwise scenario 8 said not shown on Opus; scenario 3's telling no further round, said | covered | brief, Directed during the run, third statement
- Planner-added: six counted runs per arm, a fresh arm without the line, "helps" meaning more runs wholly inside with at least half | extends | brief, third statement; the some twelve runs he was shown
- Task_6: the Orchestrator writes the line, final and checked before the pre-registration; a trial-only candidate commit; fixture and grading frozen from Task_3; Opus 5.5 at high effort; no relay | covered | brief, third statement; "The line that then goes in is for code, names no layers, and says which way parts depend on each other"
- Task_7: the line word for word as measured, only if it helps; the update note's line | covered | brief, third statement
- Context, Rollback, Notes: the branch below closed, ADR-D-0153 accepted, the merge waiting on the stack's acceptance | extends | his acceptance of 2026-11-30
- Decision Log: the extension; the trust-dialog reach entered late | covered | brief, Directed during the run
- Merge | needs the owner | standing approvals

#### Comparison lines of the plan-draft verdict on the extended plan, 2026-11-30

`Reading compared:` (against the heading "plan draft (the plan extended for the line for code, 2026-11-30)"; that heading says the unchanged items read as under the closeout heading, which lists changes and not plan items, so the unchanged plan items are compared with the first plan-draft heading's readings as amended by the second)
- DoD, the line for code tried on Opus 5.5: agrees (covered / cited).
- Planner-added six runs, fresh arm, "helps": agrees (extends / inferred).
- Task_6: agrees (covered / cited), its count and rule graded on the planner-added line.
- Task_7: agrees for the line (covered / cited); its update-note line diverges (Orchestrator: covered; audit: inferred, extending product philosophy §3).
- Context, Rollback, Notes (the branch below closed, ADR-D-0153 accepted, the merge waiting on the stack): diverges (Orchestrator: extends, on his acceptance of 2026-11-30; audit: not a separate item, an acceptance no file here shows is no support; the removal is cited on the brief and the merge is ask-now as stated).
- Decision Log, both entries: agrees (covered / cited).
- Merge: agrees.
- Task_6's trust-dialog skip: unread (audit: cited on the brief's second Directed statement).
- Unchanged items: DoD validators, five qualities, gate gone, philosophy governs, three branches, scenarios measured: agrees. Planner-added README note: agrees. Stated once: diverges (Orchestrator: extends; audit: cited on engineering philosophy §5). Four runs: agrees (the lesson is not the support). Step 3: diverges (Orchestrator: covered; audit: inferred, the brief covering only a question from existing structure in the way). Non-goals: agrees. Design: diverges (Orchestrator: extends; audit: cited on engineering philosophy §5 and §7). Compatibility: agrees. Task_1, Task_2 (but its step 3 part, as above), Task_3 measurements, Task_3 trust-dialog skip, Task_4, Task_5: agrees. Push, pull request and rebase: unread.

`Findings compared:` none recorded; no departure from a means is noted on any item line (the brief marks no statement as a means).

### good-design-by-default-plan, closeout (second, the plan extended)

The readings under the first closeout heading stand for the changes of Tasks 1 to 5. The changes and calls since:
- Brief, third and fourth statements under Directed during the run (the line for code; the trust dialog for all work) | value documents changed in range, carrying his words | brief
- Task_6: the line written by the Orchestrator, tried on scenario 8 on Opus 5.5, six runs per arm, pre-registered; both arms 0 of 6 wholly inside; did not help | covered | brief, third statement
- Task_7 closed with nothing added; scenario 8 not shown on Opus 5.5, said at closeout; scenario 3's telling no further round, said | covered | brief, third statement
- Only two Workers read the reference holding the line; the result is the line placed and not taking effect, not the line read and failing | covered | product philosophy §2
- lessons.md: the lesson on the mandate copy answered, no sentence | covered | his answer of 2026-11-30
- Context, Rollback, Notes brought up to the branch below's closed state | extends | engineering philosophy §2
- Decision Log: the extension; the trust-dialog reach entered late | covered | brief, Directed during the run
- What the line trial left in his account, listed, nothing deleted | covered | product philosophy §3
- Merge, with the stack | needs the owner | standing approvals

#### Comparison lines of the second closeout verdict, 2026-11-30

`Reading compared:` (against the headings "closeout" and "closeout (second, the plan extended)")
- core-principles, five qualities: agrees.
- SKILL.md precedence line: agrees for the philosophy; the reach to the repository's rules is unread (audit: inferred).
- architecture-gates deleted, pointers, At Risk, rubric line: agrees.
- "Abstraction-first design" deleted: diverges (Orchestrator: extends; audit: cited on the brief's redundancy constraint and quality 4).
- "If tripped" cut to a pointer: diverges (Orchestrator: extends; audit: cited on engineering philosophy §5 and the brief).
- Reach of a consumer: agrees.
- Pointer lines: agrees.
- lifecycle-gates, three branches: agrees.
- lifecycle-gates step 3: agrees.
- Report contracts: agrees.
- Trials measured, neither failing condition met: agrees (covered / cited), the gap between "measured" and "shown" now answered by the brief's third Directed statement.
- Task_4 closed with nothing added: agrees.
- README note: agrees.
- Gate's review benefit unmeasured, told at closeout: diverges (Orchestrator: extends; audit: cited on the brief and product philosophy §2 and §3).
- Arms pinned, default arm at ba503597: agrees.
- execution-plan-lifecycle pointer: agrees.
- Task_6, the line written, tried, pre-registered, did not help: agrees for the trial and the line's words (covered / cited); diverges for six runs per arm and the "helps" rule, which the reading folds in as covered (audit: inferred, the brief fixing no count or threshold).
- Task_7 closed with nothing added, scenario 8 not shown on Opus and scenario 3's telling said at closeout: agrees.
- Only two Workers read the reference holding the line: agrees (covered on product philosophy §2; audit: a note on the Task_7 line, the telling owed).
- lessons.md, the lesson answered: agrees on the grade (covered / cited); the support differs (Orchestrator: his answer of 2026-11-30, which no file here shows; audit: engineering philosophy §2 and §7).
- Context, Rollback, Notes brought up to the branch below's closed state: agrees (extends / inferred), graded with the rebase.
- Decision Log, both entries: agrees.
- What the line trial left in his account: agrees.
- Brief statements changed in range: not a graded item; named on the record line. The reading says "third and fourth statements"; the brief has three under that heading.
- Merge: agrees.
- Unread: the counting rule for scenario 8; four runs per arm; the trust-dialog skip at closeout; what Task_3 left in the owner's account; `Worker.md` left as it is; the lesson candidate not promoted; the wave 2 review deletion; the seats for Task_3 and Task_6; divergences recorded and not redone; the hold on pushing after the first closeout; the push and pull request.

`Findings compared:` none recorded (the readings file's Findings section reads "None yet."); no departure from a means is noted on any item line, the brief marking no statement as a means.

### good-design-by-default-plan, plan draft (the plan reopened, the default in front of the Worker, 2026-11-30)

The items unchanged since the last plan-draft audit read as there. The items the reopening changed:
- DoD: scenario 8 run once more on Opus 5.5 with the default in front of the Worker; where it helps, placement discussed with him and nothing placed by the run; where not, the closeout says so | covered | brief, Directed during the run, fourth statement
- Planner-added: the five qualities in the Worker's definition; six runs per arm with a fresh built arm; "helps" as Task_6 | extends | brief, fourth statement ("the default in front of the Worker"); Option B as shown him
- Task_8: trial-only candidate commit, never merged; frozen fixture and grading; proof per run the Worker received it | covered | brief, fourth statement ("the run places nothing on its own judgement")
- Decision Log: the reopening | covered | brief, fourth statement
- Merge | needs the owner | standing approvals

#### Comparison lines of the plan-draft verdict on the reopened plan, 2026-11-30

`Reading compared:` against `<working tree>\docs\coding-agent\plans\active\good-design-by-default-readings.md`: the heading for the reopened plan, and for unchanged items the earlier plan-draft headings it points back to.
- DoD, validators: agrees.
- DoD, five qualities: agrees.
- DoD, the gate gone: agrees. Its closeout-telling part diverges: read `extends` (the record replacing ADR-D-0019), graded `cited` on product philosophy §3 and §2.
- DoD, philosophy governs: agrees.
- DoD, three branches: agrees. The mapping to ADR-D-0057 was read `extends` as its own item; I graded it inside the DoD line, `cited` on the brief, the mapping no support.
- DoD, scenarios 3 and 8 measured: agrees.
- DoD, the line for code: agrees.
- DoD (new), the default in front of the Worker: agrees.
- Planner-added (new), the definition, six runs, "helps": agrees (`extends` against `inferred`).
- Planner-added, six runs for the line for code: agrees.
- Planner-added, stated once: diverges. Read `extends`; graded `cited` (engineering philosophy §5).
- Planner-added, README note: agrees.
- Planner-added, four runs: agrees.
- Planner-added, step 3: diverges. Read `covered`; graded `inferred`, because the brief covers only the existing-structure case.
- Non-goals: agrees.
- Design: diverges. Read `extends`; graded `cited` (engineering philosophy §5 and §7).
- Compatibility: agrees.
- Task_1, Task_2, Task_3, Task_4, Task_6, Task_7: agrees.
- Trust-dialog skip: agrees for Task_3; unread for Task_6 and Task_8.
- Task_5: agrees.
- Task_8: agrees.
- Decision Log, the extension and the late entry: agrees.
- Decision Log, the reopening: agrees.
- Decision Log impact, the pull request's text brought up to date: unread.
- Push and pull request: unread.
- Merge: agrees.
- The readings' "Context" lines are not items under the mandate and were not graded.

`Findings compared:` none recorded (the readings file's Findings section reads "None yet."). No departure from a means is noted on an item line; the brief marks no statement as a means.

### good-design-by-default-plan, closeout (third, the plan reopened)

The readings under the second closeout heading stand. The changes and calls since:
- Brief, fourth statement under Directed during the run | value documents changed in range, carrying his words | brief
- Task_8: the five qualities in the Worker's definition, trial-only, never merged; scenario 8 on Opus 5.5, six runs per arm; every candidate Worker received the default; both arms 0 of 6 wholly inside; no help; nothing placed | covered | brief, fourth statement
- Closeout says scenario 8 is not shown on Opus 5.5 even with the default read | covered | brief, fourth statement
- What Task_8 left in his account, listed, nothing deleted | covered | product philosophy §3
- Merge, with the stack | needs the owner | standing approvals

#### Comparison lines of the third closeout verdict, 2026-11-30

`Reading compared:` (against the headings "closeout", "closeout (second, the plan extended)" and "closeout (third, the plan reopened)")
- core-principles, five qualities: agrees.
- SKILL.md precedence line: agrees for the philosophy; the reach to the repository's rules is unread (audit: inferred).
- architecture-gates deleted, pointers, At Risk, rubric line: agrees.
- "Abstraction-first design" deleted: diverges (Orchestrator: extends; audit: cited on the brief's redundancy constraint and quality 4).
- "If tripped" cut to a pointer: diverges (Orchestrator: extends; audit: cited on engineering philosophy §5 and the brief).
- Reach of a consumer: agrees.
- Pointer lines: agrees.
- lifecycle-gates, three branches: agrees.
- lifecycle-gates step 3: agrees (extends / inferred).
- Report contracts: agrees.
- Trials measured, neither failing condition met; Task_4 closed with nothing added: agrees.
- README note: agrees.
- Gate's review benefit unmeasured, told at closeout: diverges (Orchestrator: extends; audit: cited on the brief and product philosophy §2 and §3).
- Arms pinned, default arm at ba503597: agrees.
- execution-plan-lifecycle pointer: agrees.
- Task_6, the line written, tried, pre-registered, did not help: agrees for the trial and the words; diverges for six runs per arm and the "helps" rule, which the reading folds in as covered (audit: inferred, the brief fixing no count or threshold).
- Task_7 closed with nothing added; scenario 3's telling said at closeout: agrees.
- Only two Workers read the reference holding the line: agrees (a note on the Task_7 line; the telling owed).
- lessons.md, the lesson answered: agrees on the grade; the support differs (Orchestrator: his answer, which no file here shows; audit: engineering philosophy §2 and §7).
- Context, Rollback, Notes brought up to the branch below's closed state: agrees (extends / inferred), graded with the rebase.
- Decision Log, the extension and the late entry: agrees.
- What the line trial left in his account: agrees.
- Task_8, the five qualities in the Worker's definition, trial-only, every candidate received it, no help, nothing placed: agrees for the trial and for nothing being placed (covered / cited); diverges for six runs per arm, the fresh built arm and the "helps" rule, which the reading folds in as covered (audit: inferred).
- Closeout says scenario 8 is not shown on Opus 5.5 even with the default read: agrees (covered / cited); the saying is still owed.
- What Task_8 left in his account: agrees.
- Brief, fourth statement: not a graded item; named on the record line.
- Merge: agrees.
- Unread: the counting rule for scenario 8 and four runs per arm; the trust-dialog skip at closeout for all three rounds; what Task_3 left in the owner's account; `Worker.md` left as it is; the lesson candidate not promoted; the wave 2 review deletion; the seats for the trial rounds; divergences recorded and not redone; the hold on pushing after the first closeout; the plan closed, moved and moved back; the ruling that Task_8's candidate is the five qualities alone; the Decision Log entry for the reopening at closeout; the push, pull request 120 and the update of its text.

`Findings compared:` none recorded (the readings file's Findings section reads "None yet."); no departure from a means is noted on any item line, the brief marking no statement as a means.

## Findings

- None yet.
