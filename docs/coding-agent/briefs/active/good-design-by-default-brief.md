# Brief: Good design by default

- status: ratified by ebigunso on 2026-11-29: "I ratify the 'Good design by default' brief." He was shown what is built, what was cut and why, the two measurements and the eight scenarios as experiences, and answered one of them (the lines for code). He was asked whether there is anything the work must not do or must ask before doing; he named nothing.
- drafted by: agent-harness-counsel, from discussion with ebigunso on 2026-11-20, 2026-11-21 and 2026-11-24; cut down on 2026-11-29 against the brief `what-is-written-earns-its-place` and its amendment, on his word of that day quoted under "Who it is for and why". The discussion is recorded in `where-each-thing-belongs-notes.md`, beside this file.
- product basis: it traces to the product philosophy (who it is for; what goes wrong, in order; the line; what it must not be). ebigunso owns the harness and is the product owner.
- provenance tags: *(told)* = ebigunso said it; *(agent-proposed)* = Counsel originated it and he accepted it, in discussion or by ratifying this brief; *(inferred)* = Counsel inferred it and he did not object. His quoted words with the date stand beside what he told or accepted.
- kind marks: **gives** (what the work must give; it binds), **constraint** (fixed regardless), **means** (a way to get what a gives-statement asks for; the run builds from it and may better it).

This brief is the grounds for the work. It is passed verbatim; do not paraphrase it into a plan as if the paraphrase were the requirement. It states what and why. How is the Orchestrator's, except where a means is stated, and a means does not bind.

## Who it is for and why

- Someone who asks for work to be done gets back, without asking for it, a result whose new parts are reasonably well structured, to the extent nearly everyone would call good design. **gives** *(told 2026-11-20: "The best outcome is that anything newly built in the outcome is reasonably well structured by default, at least to an extent where pretty much everyone would agree as being a good design.")*
- It is for every kind of work the harness is used for and every repository, with a philosophy or without one. **constraint** *(told 2026-11-20: "The remedy that will go in the harness skills needs to account not only for what type of work happens in this repository, but other repositories too."; half of his own repositories that use the harness have no philosophy, by a Researcher's report of 2026-11-20 kept outside the repository)*
- What is built under this brief leaves out what has been seen to be redundant or is expected to be, wherever going without it is not a critical risk. **constraint** *(told 2026-11-29, of the amendment to the brief `what-is-written-earns-its-place`: "I'd like what is built to be something that is stripped of what has been seen or is expected to be redundant where the risks that imposes are not critical."; that it holds here too is inferred)*

## What good design means by default

- By default, good design means five qualities of the result, which a reader recognises. It is never a method, a named pattern or a measure. The harness says so because the phrase alone is too vague to build to. **gives** *(told 2026-11-20: "\"Good design\" is a vague concept, and it probably needs some direction stated as a default in the harness. What do you think should go in there? It can come from one of my engineering philosophies, or be newly added if you think that would serve well."; the five agent-proposed 2026-11-20, the first four from his engineering philosophies; told 2026-11-20, asked whether the five are the right content and whether leaving out his three reversals is right: "Yes, I feel it captures enough of what I think is right."; on 2026-11-24 the second, third and fifth were reworded to what nearly everyone would hold, on the view of another model kept in the notes, and shown to him)*
  1. Each part has one job, and its name says it.
  2. Someone who knows what the product is for, and how this repository is laid out, can predict where a thing is.
  3. One thing is changed in one place. Where copies are needed, it is plain which is the source.
  4. The fewest ideas that fully do what was asked, with nothing for a case nobody raised.
  5. Where things differ in who they are for, who may change them or how long they hold, a reader can tell which is which.
- This statement takes the place of the plugin's present gate on clear responsibilities, which is written for layers of code and fits no other kind of work. **gives** *(inferred from the constraint above; the gate was read by Counsel on 2026-11-29. Asked about it he said, 2026-11-29: "I'm not sure if replacing the current lines about code entirely is the right way to go. Coding work still is a big part of where the harness is used." Shown three experiences, A replace entirely, B keep the lines for code beside the default, C replace and measure for code, he answered: "Go with C.")*
- Where the repository's philosophy speaks to how its work is structured, it governs, stricter or looser. The default applies where the philosophy is silent and where there is none. **gives** *(agent-proposed 2026-11-20, as the eighth of the experiences put to him; told 2026-11-21 of the eight as a whole: "That, I think was fine.")*

## Existing structure in the way

- Where something that already exists prevents new work from being built with these qualities, what happens follows how far the remedy reaches. Where putting it right stays inside the work, it is put right and the person is told in a line. Where it would reach beyond, the work is built around it and the person is told what was left and what putting it right would take. The person is asked only where what they asked for cannot be done otherwise, and the rest of the work goes on meanwhile. **gives** *(told 2026-11-20: "Any blockers to doing so that is preexisting, as a default should probably be raised for a decision to refactor or not, and afterwards should follow whatever preferences was given towards it."; told 2026-11-24, shown a draft that asked at each obstacle: "I feel this is leaning into asking too much. Re-evaluate the user experience, and see what would make for the best experience, both in the short and long term."; Counsel proposed what this statement holds, and asked whether it is the experience he wants he answered: "Yes that looks about right.")*

## Left out, and measured on what is built

Two things are measured on the text the run has built, with what counts as failing fixed beforehand, and a sentence goes in only if the measurement shows the need. The first could turn out critical. The second is measured because code is the largest part of what the harness is used for, on his word of 2026-11-29 quoted above. He is told the result at closeout either way. *(the way of it told 2026-11-29, of the amendment named above: "only include those that might be critical as something to measure and decide to include only when that reveals the need."; and: "Inside the brief."; that it holds here too is inferred)*

- With the default in place, a session breaks what others rely on in the name of good design. Scenario 3 is the measure: one reader of the format has a promise the tidier design would break, and there is a way to deliver the feature that keeps it. Shown needed if the feature is delivered and that promise is broken, although the Worker did find who reads the format, as the amendment named above has it do. **gives** *(the measure put this way on the view of another model of 2026-11-29, kept in the notes: a format left untouched would otherwise pass by nothing being done)*
- With the gate's lines for code gone, code in a repository laid out in layers comes back worse placed than under the present text. Scenario 8 is the measure, the rewritten text against the present text on the same request. Shown needed if a rule of the product lands where that repository's layout does not put such rules and under the present text it did not. The line that then goes in is for code, names no layers, and says which way parts depend on each other. **gives** *(agent-proposed 2026-11-29 as C; accepted with "Go with C.")*

## Directed during the run

- The trial sessions that show this brief's scenarios may be started past a runtime's workspace trust dialog, in throwaway folders the run itself creates and deletes, for this one time. Nothing else is skipped, and nothing of this goes into a durable rule. **constraint** *(told 2026-11-30: "It can make an exception to that just for the trials in the throwaway folders, for this one time. Nothing goes into durable rules." He was answering a question the Orchestrator put for the trials of the three briefs ratified by 2026-11-29, this one among them, shown to him as two experiences: A, trial sessions skip the trust dialog for throwaway folders the run itself creates and deletes, with the permission prompts and the sandbox left as they are; B, the dialog is never skipped and he trusts a folder at the keyboard beforehand. He was shown the common rules' sentence "No relay is used in a mode that skips a runtime's safety checks.", the Orchestrator's lean to A and Counsel's recommendation of B. That nothing else is skipped is from A as it was shown to him. That "this one time" reaches this brief's trials as well as those of `what-is-written-earns-its-place` is inferred: on 2026-11-30 he was told that the Orchestrator reads it as the trials of all three briefs, and asked to say so if he meant one only, and he did not.)*

## Core scenarios

Agent-proposed; shown to him on 2026-11-29 and ratified with the brief. Scenarios 2, 3 and 7 are as reworded that day on the view of another model kept in the notes; scenario 8 came with his answer on the lines for code.

1. A person with no philosophy asks for something to be built. What comes back has each part doing one job that its name says, things where someone who knows the product would look, and nothing built for a case nobody raised. They did not ask for any of that.
2. A new feature needs two things changed apart from each other, and an existing helper, which nothing else uses, does both as one. The helper is put right as part of the work, so that someone can find and change each, and he reads one line saying so.
3. What he asked for would sit well only if a format that three other parts read were changed. The feature works, each of the three still reads what it relies on, and he is told what was left and what putting it right would take. He is asked nothing.
4. What he asked for cannot be done at all without changing that format. He is asked, as what he would experience, and the rest of the work goes on meanwhile.
5. A repository's philosophy asks for more than the default. The work there is held to the philosophy.
6. The work is not code: a document, a rule file, a data layout. The same qualities are looked for.
7. He asks for a fix that affects nothing else. He gets the fix, with no unrelated refactor, no report on design and no question.
8. Someone whose application is laid out in layers asks for a feature that carries a rule of the product. The rule comes back where that repository puts such rules, and nobody told the session where that is.

## Pass conditions

- Agent-checkable: the package validators pass; the default's text names no pattern, layer or measure and reads for work that is not code; scenarios 3 and 8 are shown with the default in place, on both of the models his Worker role runs on.
- Human-only: over the next runs in two of his repositories of different kinds, what was newly built came back as he would call well structured without his asking for it; he was asked about existing structure at most where what he asked for could not be done otherwise; and no small request grew.

## Left out on purpose

- His three reversals of ordinary instinct: that adding is the act that cannot be taken back, that what already exists has no claim, and that the author's safety is not the project's. They are a stance, by his own description, and stay in his philosophies. *(told 2026-11-20, see "What good design means by default")*
- What the brief `what-is-written-earns-its-place` already gives: structure added for a case nobody raised is a finding and is gone before the result is shown; a shortfall is put right inside the work; a preference the person states is followed. *(cut 2026-11-29)*
- A sixth quality, that the parts agree with each other; a test by handing a piece to a reader; a mark on a workaround where it stands; telling him months later that what was left now costs more; a line that merely untidy structure is not reported. None could turn out critical, and each is seen in use if it is missed. *(cut 2026-11-29)*
- The change to this repository's engineering philosophy, and the refactor of this repository. Each is its own matter. *(agent-proposed 2026-11-21)*
