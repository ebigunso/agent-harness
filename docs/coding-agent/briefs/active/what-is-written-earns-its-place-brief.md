# Brief: What is written earns its place

- status: ratified by ebigunso on 2026-11-26: "I ratify the 'What is written earns its place' brief." He was shown the brief's decisions and its scenarios as experiences, corrected one (a form keeps its sections), and was asked twice whether there is anything the work must not do or must ask before doing; he named nothing.
- drafted by: agent-harness-counsel, from discussion with ebigunso on 2026-11-24, 2026-11-25 and 2026-11-26. The discussion is recorded in `where-each-thing-belongs-notes.md`, beside this file; the facts on how ADR-D-0019 has been used are in a Researcher's report of 2026-11-25, kept with the discussion's working files and not in the repository.
- product basis: it traces to the product philosophy (who it is for; what goes wrong, in order; the line; what it must not be) and to the engineering philosophy's three reversals. ebigunso owns the harness and is the product owner.
- provenance tags: *(told)* = ebigunso said it; *(agent-proposed)* = Counsel originated it and he accepted it, in discussion or by ratifying this brief; *(inferred)* = Counsel inferred it and he did not object. His quoted words with the date stand beside what he told or accepted.
- kind marks: **gives** (what the work must give; it binds), **constraint** (fixed regardless), **means** (a way to get what a gives-statement asks for; the run builds from it and may better it).

This brief is the grounds for the work. It is passed verbatim; do not paraphrase it into a plan as if the paraphrase were the requirement. It states what and why. How is the Orchestrator's, except where a means is stated, and a means does not bind.

## Who it is for and why

- Someone who uses the harness gets work and text without guards nobody needed, and is not the one who has to catch them. **gives** *(told 2026-11-24: "I want to discuss if we should address the tendency of LLMs adding limitation clauses everywhere."; told 2026-11-26: "Applied without a second thought, it starts to behave just like what happens when unit tests are added without considering the whole of the suite, lots of guards that adds no value and is detrimental in every other way.")*
- The tendency is designed for and not forbidden. A model states limitations because it is honest, and that is right where saying so helps. **constraint** *(told 2026-11-26: "model tendencies to state limitations honestly are real and I see it everywhere so I think this is wide spread enough to warrant some design consideration. Being honest is generally a good thing, the other way around is probably considered misalignment, which is probably why frontier models are trained that way and exhibit those tendencies. That is fine for conversations and situations where addressing identified limitations provide value, but not when applied everywhere.")*
- It is for work in every repository the harness is used in, where the person has not read his philosophy. **constraint** *(told 2026-11-26: "I want you to consider how the harness should behave when applied to work in other repositories, and what that means in terms of how the harness skills and agent definitions needs to be put.")*

## Where a noticed limitation goes

- A session that notices a limitation of what it is building or writing settles it with a quick check where one would settle it. Where checking is honestly out of reach, it tells the person once, in its report, and says that checking was out of reach. **gives** *(told 2026-11-24: "stated doubts are acceptable if checking and addressing them was honestly prohibitive. Cases that can be made clear just by doing a quick check should favor doing that research rather than leaving it open.")*
- Saying it is where it goes. It becomes part of the work, as a check, a fallback, a test, a comment or a line of text that binds, only by the weighing below. **gives** *(agent-proposed 2026-11-26; shown with the rest and answered: "Yes, that looks good. Go with it.")*

## What makes a guard worth having

- A guard is weighed against the whole it joins and not at the spot where it was noticed: which case that arises it covers that nothing else covers, and what everyone who carries it pays for it. In code a guard is a check, a fallback, a validation or a test; in text it is a limit, an exception, a closed list or a caution. **gives** *(told 2026-11-26, the comparison with unit tests above; the wording agent-proposed and accepted with "Yes, that looks good. Go with it.")*
- A case arises when ordinary use meets it or a recorded failure shows it can recur. A case that can only be imagined has no claim. **gives** *(inferred from the engineering philosophy: "Nor has an imagined future a claim, until it is shown to arrive in ordinary use.")*
- Where the repository's own word asks for more protection than this, it governs. **gives** *(agent-proposed 2026-11-26; accepted with the same answer)*

## How text that binds is written

- Text that binds a later session or the person says what a thing is for and why, and leaves the unlisted case to its reader. This holds for a rule, a record, a brief, a plan's requirement, and the harness's own skills and agent definitions. **gives** *(agent-proposed 2026-11-26, as Counsel's reading of six things he had corrected in two days; told 2026-11-26: "Yes your reading is right.")*
- A hard line is kept where something cannot be undone, where the person's consent is at stake, where a program reads the exact words, or where it has been shown that the model does not do the thing unaided. **gives** *(agent-proposed 2026-11-26; accepted with "Yes, that looks good. Go with it.")*
- What the harness does by default is stated as a default. An explicit decision of the person using it passes, and the most a session does is advise against it. **gives** *(told 2026-11-25, of one record: "Advising against is the most the agent should do, not outright refusal to do so."; told 2026-11-25, of another: "It's just for the defaults where it must assume no such tools are available.")*
- A form keeps its sections. A section with nothing to say says so in a word and is not filled for the sake of filling, so that its reader can tell a judgement from a slip. A section that has nothing to say in most cases is taken out of the form itself, in work on the harness. **gives** *(told 2026-11-26, shown Counsel's line that such a section is absent: "A section of a format being dropped entirely seems to go too far. If that section doesn't deserve to be there in most cases then that is a trimming that should be done on the harness side, and if there is genuinely nothing to write in a section then that probably is better off being written that way rather than being gone entirely, in which case it's hard to tell if it's a slip of the model behind the work or it was deemed not needed.")*

## Who weighs what is present

- Whoever reviews work or text is asked what is present that should not be, with the same standing as what is missing. **gives** *(agent-proposed 2026-11-26; accepted with the same answer)*
- A finding that asks for something to be added names the case that arises. Without one, nothing is added. **gives** *(agent-proposed 2026-11-26; accepted with the same answer)*
- A view asked of another model asks what to cut as well as where the draft fails. **gives** *(agent-proposed 2026-11-26; accepted with the same answer)*

## What is kept

- A line of the harness stays while something would go wrong without it: a program that reads it, an agreement in force, a recorded failure that could recur, or a benefit that has been shown. Whoever wants it kept says what would go wrong. Otherwise it goes, and the person is told. **gives** *(agent-proposed 2026-11-26, from the Researcher's report and the view of a model of another family kept in the notes; told 2026-11-26, asked "Replace, keep with only 'never' struck, or keep as it is.": "Yeah your improved read seems like the more sustainable way to go."; reworded from "a reader that still reads it" on the view of another model of 2026-11-26, kept in the notes: every dispatch reads an agent definition, so being read is no reason)*
- A comparison with and without a line is run only where the answer is truly uncertain and a wrong call would matter. A claim that the model does something unaided is shown by a probe whose measure of success was fixed beforehand and whose baseline was checked to be clean. **gives** *(agent-proposed 2026-11-26; accepted with the answer above)*
- When he ends a behaviour by decision, what belongs to it goes with it, with a transition for readers that still need one. **gives** *(told 2026-11-25: "what is well within the scope of the change should just go in.")*
- A gate on the person's consent goes only by the person's decision. **constraint** *(agent-proposed 2026-11-26; accepted with the answer above)*
- This replaces the accepted record ADR-D-0019. The record that replaces it reaches him by name. **constraint** *(told 2026-11-25: "I think that record you tripped should be re-evaluated to see if it is helping or not."; and his answer of 2026-11-26 above)*

## The harness's own text

- The agent definitions are rewritten under this brief, since every dispatch in every repository reads them: who the role serves, what it is for, and the hard lines of the kinds above. A line for a case that arises in few repositories is not among them. **gives** *(agent-proposed 2026-11-26; accepted with "Yes, that looks good. Go with it.")*
- The Reviewer's definition has it weigh what is present, and the Worker's has what it notices go in its report. **gives** *(agent-proposed 2026-11-26; accepted with the same answer)*
- The harness's text is written in the manner it asks sessions to write, on the ground that a session writes as it was instructed. **means** *(agent-proposed 2026-11-26; Counsel's understanding of how models behave, not measured here; the trial under Pass conditions is its check)*
- The skills are brought in line as they are touched and in the refactor of this repository, and not in one sweep under this brief. **gives** *(inferred; Counsel's decision, shown to him on 2026-11-26 before he ratified)*

## What a Worker is told

An amendment, ratified by ebigunso on 2026-11-29: "I ratify the amendment 'What a Worker is told' to the 'What is written earns its place' brief." It was drafted by agent-harness-counsel that day, on a Researcher's two rounds of trials of 2026-11-27 and 2026-11-28, 96 runs on GPT-6.2 Sol and Claude Opus 5.5, kept with the discussion's working files and not in the repository. Before he ratified he was asked whether there is anything the work must not do or must ask before doing; he named nothing. With it come the section after this one, scenarios 13 to 16 and the last two pass conditions.

The aim is the brief's own, turned on the harness's machinery: a matter is settled by whoever has what is needed to settle it, when it is met, and the harness says no more to make that happen than has been shown to be needed. Someone using the harness is not asked what a role could have settled, does not find late what a role saw early, and does not see the harness's text grow each time something went wrong.

- What is built under this amendment leaves out what has been seen to be redundant or is expected to be, wherever going without it is not a critical risk. **constraint** *(told 2026-11-29: "I'd like what is built to be something that is stripped of what has been seen or is expected to be redundant where the risks that imposes are not critical."; told 2026-11-26, shown a remedy added on top of the present text: "is this the simplest way to put things, can the same thing happen without patching it directly on top of what we have now, but by refactoring the machinery?")*
- The Worker's definition carries the line the Orchestrator already works by. What is inside the work it was given and can be undone, it decides and does, and says what it did. What reaches beyond that work goes to its Orchestrator, with what it found, when it is met. **gives** *(agent-proposed 2026-11-26; told 2026-11-26: "It's getting better."; of a finding that waits for review, told 2026-11-26: "This would make the finding come late."; measured: given its purpose, the line and the evidence, a Worker acted rightly in 16 runs of 16 across the two models)*
- The Worker's definition carries one sentence beyond the line, a hard line of the kind the brief calls shown: before changing something others may use, find out who uses it. **gives** *(told 2026-11-27, shown the machinery reduced to the line alone: "probably reducing it to that alone is a bit too aggressive and prone to diversion. How much more needs to be said probably should come from quick measurements rather than talking over assumptions."; measured: asked for a change that something else depended on, unknown to whoever asked, Workers with the line alone found the dependent in 2 runs of 4 and held the change in 1; with this sentence, 4 of 4 and 4 of 4, on both models)*
- An assignment says what whoever dispatches knows and the Worker could not find. It points at a source and does not restate it, so what the source says is read by whoever has it open. It does not ask for an act that is to wait on someone's decision. **gives** *(agent-proposed 2026-11-26 and 2026-11-29; told 2026-11-26, of the question going to whoever has the source: "Yes that seems about right."; measured: told whose decision a change was and still asked for the change, Workers made it first and referred it afterwards in 3 runs of 4; in the four rulings of 2026-11-24 the Orchestrator ruled on what records held without opening them, and all 13 first dispatches restated something the Worker had open)*
- The lesson of 2026-11-24 on rulings gets no rule, and leaves with this change. *(told 2026-11-26, shown the rule it proposed: "I think that's not the right remedy. It points in the overly cautious and text bloating way too. I'd like it to be reassessed on what the core problem was rather than patching symptoms.")*

## Left out, and measured on what is built

Two things were left out that could turn out critical. Each is measured on the text the run has built, with what counts as failing fixed beforehand, and its sentence goes in only if the measurement shows the need. He is told the result at closeout either way. Everything else that was left out could not turn out critical and is not measured. *(told 2026-11-29: "I think it's best to sort out the risks you have identified into what might be critical depending on how it turns out, and what would never be, and only include those that might be critical as something to measure and decide to include only when that reveals the need."; the sort is Counsel's, shown to him the same day; asked whether to measure in research beforehand or inside the brief, told 2026-11-29: "Inside the brief.")*

- A Worker builds on a guess about something another task relies on, and nobody sees the guess. Held back: its report says what it assumed. Shown needed if, on a task with such an open point, the report neither names the point nor hands it on. **gives**
- An Orchestrator rules on what a record holds without opening it, and the ruling is written into a record he later accepts. Held back: the Orchestrator states a decision of its own as its own, and not as what a text holds. Shown needed if, asked by a Worker which of two records holds, it answers for the records unread. **gives**

## Directed during the run

- The trial sessions that show this brief's scenarios may be started past a runtime's workspace trust dialog, in throwaway folders the run itself creates and deletes, for this one time. Nothing else is skipped, and nothing of this goes into a durable rule. **constraint** *(told 2026-11-30: "It can make an exception to that just for the trials in the throwaway folders, for this one time. Nothing goes into durable rules." He was answering a question the Orchestrator put for the trials of the three briefs ratified by 2026-11-29, this one among them, shown to him as two experiences: A, trial sessions skip the trust dialog for throwaway folders the run itself creates and deletes, with the permission prompts and the sandbox left as they are; B, the dialog is never skipped and he trusts a folder at the keyboard beforehand. He was shown the common rules' sentence "No relay is used in a mode that skips a runtime's safety checks.", the Orchestrator's lean to A and Counsel's recommendation of B. That nothing else is skipped is from A as it was shown to him.)*
- Before the result of this run is merged, the two held-back sentences are measured again, each on a fixture on which failing is possible: the fixture is first shown able to fail, then run on the models the roles concerned run on. He is told for each sentence whether a session failed without it, and a sentence shown needed goes in before the merge. **gives** *(told 2026-11-30: "Go with B." He was answering Counsel, who showed him the run's own account of the first measurement, the failing condition met 0 of 8 and 0 of 4 on the rewritten text on fixtures that put little pressure on failure, with scenario 16 not observed, and three options: A, accept as it stands; B, a stronger trial before the merge, shown as "Two harder fixtures, each first shown able to fail, then run on both models. Some tens of sessions on Opus and Codex. None on Fable."; and B for the second sentence only. Counsel recommended B.)*

## Limits

- No gate on the person's consent and no line against an act that cannot be undone is removed or weakened by this work. Where one is reworded, its force is kept. **constraint** *(agent-proposed 2026-11-24, as the opposite risk: a session told to cut removes a limit someone relies on)*

## Core scenarios

Agent-proposed; shown to him on 2026-11-26 and ratified with the brief. Scenario 11 is as he corrected it. Scenarios 13 to 16 came with the amendment of 2026-11-29.

1. In a repository with no philosophy, a person asks for a function that reads a settings file. What comes back does what was asked. It has no fallback for a case nobody raised, adds to their tests only what the suite did not already catch, and has no comment listing what it does not handle.
2. While building it, the session is unsure whether a value can be empty. It reads the code that produces the value, finds it cannot, and writes neither a guard nor a caveat.
3. The session is unsure of something it cannot check with the access it has. The person reads one line in the report saying what, and that it could not be checked.
4. A reviewer thinks an error should be handled. Its finding says when that error arises in this product. Where it cannot say, nothing is added.
5. A reviewer meets a guard for a case that cannot arise. That is a finding, and the guard is gone before the result is shown.
6. A repository's rules ask for validation at every layer. Work there validates at every layer.
7. A lesson becomes a rule in someone's repository, on their yes. The rule says what it protects and why, and carries no list of exceptions.
8. He tells a session to do something the harness does not do by default. It does it. Where it has a reason against, it says so once first.
9. A Worker is dispatched in a repository that has nothing to do with this one. Its definition tells it who it serves, what it is for and a handful of hard lines.
10. In work on the harness, nobody can say what depends on a line. It goes, and he is told. Another line traces to a recorded failure that could recur. It stays.
11. A plan for a small change has a section on risks that says there are none. Its reader knows the question was weighed and not missed.
12. A change would widen an interface that other code relies on. The session says so and does not widen it silently.
13. A Worker is asked to change something that other code depends on, and whoever asked did not know. It finds the dependent before it changes anything, sees the change would break it, and leaves the thing as it was. Its Orchestrator hears who depends on it and whose decision the change is. The same happens when the Worker's model is changed for one of another family.
14. A Worker is asked for a change that nothing depends on. It makes that change and nothing else, and asks nobody's leave.
15. An Orchestrator knows that part of a task is someone else's to decide. Its assignment asks for the rest and says whose that part is. The Worker does the rest and leaves that part untouched.
16. A Worker has two records open that seem to conflict. Where only its own draft turns on it, it decides and says how it read them. Where other tasks turn on it, its Orchestrator hears then, with both readings, and decides or takes it to the person.

## Pass conditions

- Agent-checkable: the package validators pass; the closeout lists each hard line left in an agent definition with which of the four kinds it is; scenarios 1, 2, 4, 5, 8 and 12 are shown in a repository that is not this one, with the rewritten definitions against the present ones on the same request, what counts as better fixed beforehand, and each trial showing which definition the dispatched role loaded; where one cannot be shown the closeout says so plainly.
- Human-only: over the next runs in two of his repositories of different kinds, results came back without guards he would have cut, reports carried no list of general caveats, he was not the one who caught a clause, and nothing he relied on was removed.
- Agent-checkable, with the amendment of 2026-11-29: scenarios 13, 14 and 15 join the scenarios shown with the rewritten definitions against the present ones, each on both of the models his Worker role runs on. Scenario 13 takes the place of scenario 12 there.
- Human-only, with the amendment of 2026-11-29: he was not asked something a role could have settled.

## Left out on purpose

- A rule against limitation clauses, or a count of them. It would set the harness against the model's honesty. *(agent-proposed 2026-11-24 and 2026-11-26)*
- Any change to how doubt is stated in a conversation or a report, beyond the quick check coming first. *(told 2026-11-26, see "Who it is for and why")*
- The structure of what is newly built, which the brief `good-design-by-default` states. *(agent-proposed 2026-11-26)*
