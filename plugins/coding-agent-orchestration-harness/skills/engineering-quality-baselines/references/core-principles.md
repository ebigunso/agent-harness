# Core Principles

## Contents

- [How to Use](#how-to-use)
- [Good Design by Default](#good-design-by-default)
- [Core Building and Review Principles](#core-building-and-review-principles)
- [Common Anti-Patterns](#common-anti-patterns)
- [Durable-Code Hygiene](#durable-code-hygiene)
- [Quick Review Pass (Minimal)](#quick-review-pass-minimal)
- [Non-Goals](#non-goals)

Universal baseline principles for building and reviewing any kind of work, code or not (a document, a rule file, a data layout), that preserve behavior, reduce risk, and improve long-term maintainability.

These principles are intentionally repository-agnostic and language-neutral.

## How to Use

1. Select only applicable companion references (testing and validation, test authoring, review rubric, latent-risk routing, long-horizon audit).
2. Apply each principle as both a build-time and review-time check.
3. Prefer the smallest change that satisfies correctness, clarity, and evidence requirements.
4. If trade-offs are required, document the chosen trade-off; a limitation noticed along the way goes as [principle 4](#4-check-first-guard-only-a-case-that-arises) says.

## Good Design by Default

The phrase "good design" alone is too vague to build to. By default it means five qualities of the result, which a reader recognises; it is never a method, a named pattern, or a measure. The new parts of any work have them without anyone asking, whether the work is code or not.

1. Each part has one job, and its name says it.
2. Someone who knows what the product is for, and how the repository is laid out, can predict where a thing is.
3. One thing is changed in one place. Where copies are needed, it is plain which is the source.
4. The fewest ideas that fully do what was asked, with nothing for a case nobody raised.
5. Where things differ in who they are for, who may change them, or how long they hold, a reader can tell which is which.

Where the repository's philosophy or rules speak to how its work is structured, they govern ([SKILL.md](../SKILL.md#precedence)). Where something that already exists stands in the way, how far putting it right reaches decides what happens, as `orchestration-harness/references/lifecycle-gates.md` (Replan Procedure) states.

## Core Building and Review Principles

### 1) Preserve Intended Behavior

- Keep externally observable behavior stable unless a behavior change is explicitly intended; do not break consumers by accident.
- For intended behavior changes, make scope and impact explicit.
- Stability is owed to consumers that exist. Preserving a surface with no locatable consumer is scope creep, not safety.
- A consumer counts only if it is **locatable**: you can point at a call site, a dependent repo, a documented contract, or persisted data. Conceivable or categorical consumers ("downstream users", "external scripts may call this") do not count.
- The artifact being justified cannot be its own consumer (a shim is not justified by its own docs; a test is not justified by the test suite).
- **Reach**: a locatable consumer the work can migrate without reaching beyond it is within reach, and is migrated as part of the change. One whose migration would reach beyond the work is out of reach, and the work is built around it, as `orchestration-harness/references/lifecycle-gates.md` (Replan Procedure) states. Only locatable consumers out of reach justify a compatibility layer.
- **Where no consumer is shown** for the surface actually being changed (not the repo as a whole), what decides is whether the sources the run can read with the access it has settle whether one exists, not where the surface sits:
  - The sources settle that there is none: absence of found consumers is real evidence where the sources searched would show a consumer if there were one, as a search of the repository does for a surface nothing outside it can reach, and as a dependent repository or a registry's list of dependents the run can read may for a surface that crosses the repository's boundary. Default to migrate or break. The change goes ahead without asking and is reported to the person directing the work, whatever kind of run made it: under a plan the Compatibility stance is that report; otherwise the run's closing report names the surface as changed with no consumer found.
  - No accessible source settles it (for example a published package API, network API, persisted or wire format, or externally invoked CLI whose users nothing the run can read would show): neither silently preserve nor silently break — put the question to the person directing the work, under a plan as the `ask-user` stance.

Review checks:
- Are behavior changes intentional and clearly bounded?
- Are interface and contract impacts explicit?
- Does each preserved surface or compatibility layer map to a locatable, out-of-reach consumer?
- For a changed surface whose consumers no accessible source settles, was the question put to the person directing the work rather than defaulted?
- For a surface changed on evidence that it has no consumer, does the Compatibility stance or the closing report say so?

### 2) Keep Changes Small, Cohesive, and Reversible

One cohesive goal; separate unrelated refactors. Limit rollback scope; require safe revert without collateral.

### 3) Build for Testability and Verifiability

Test decisions via deterministic seams, not globals. Avoid fragile setup; match evidence to risk/surface.

### 4) Check First; Guard Only a Case That Arises

- A session in any role does not vouch for what it has not looked at. Before it hands something over to be acted on or decided on, in work or in conversation, it finds what the thing rests on, the assumptions that would change it if they were wrong, and looks at those. What it could not look at, it says, once, is an assumption.
- Looking means putting what the thing rests on against what could show it wrong: reading the source, running the check, searching for the consumer, trying a proposal on a case other than the one that prompted it, tracing a remedy back to its cause.
- For a model, looking takes minutes and can run behind the conversation or the work, so it is the default, used far more than a person would use it. It stays inside what the role may open, and it reads: it does not act, and it does not call on the person directing the work. Scrutiny ends where it could no longer change what is done or decided.
- In open conversation a first thought is not a handover. It is given at once where that is all that is needed or where it moves the discussion on, and it is said to be a first thought. Where it would steer what is decided next and looking could settle it, the looking is started behind it, and what it showed is said.
- What only the person directing the work can give, which outcome they value and what they permit, is not researched. What can be looked at is looked at, and the choice that remains is put to them so that they can make it.
- A check counts only where it could have come out otherwise, and what is claimed after it is no wider than what was looked at.
- For a limitation noticed along the way, saying it is where it goes: it becomes part of the work, as a check, a fallback, a test, a comment, or a line of text that binds, only when it passes the weighing below.
- A guard is weighed against the whole it joins, not at the spot where it was noticed: which case that arises it covers that nothing else covers, and what everyone who carries it pays for it. In code a guard is a check, a fallback, a validation, or a test; in text it is a limit, an exception, a closed list, or a caution.
- A case arises when ordinary use meets it or a recorded failure shows it can recur. As with consumers under principle 1, a case that can only be imagined has no claim.
- A guard that passes states what it is for ([Durable-Code Hygiene](#durable-code-hygiene)). Where the repository's own text asks for more protection than this, it governs ([SKILL.md](../SKILL.md#precedence)).

Review checks:
- Is anything present that should not be: a guard for a case that does not arise, or one that something else already covers? This weighs the same as what is missing.
- Does a finding that asks for something to be added name the case that arises? Without one, nothing is added.

## Common Anti-Patterns

- Mixed-purpose diffs: combining behavior changes, refactors, and formatting into one opaque change.
- Implicit behavior shifts: changing defaults or contracts without explicit acknowledgment.
- Validation theater: broad but low-signal checks that do not cover the risky paths.
- Defensive duplication: copy-pasted guards instead of restoring boundary invariants.
- Silent failure handling: catching and suppressing errors without observability or correction path.
- Hidden coupling: introducing cross-module dependencies that obscure ownership and change impact.
- Review by surface area: approving based on file count or size instead of risk and semantics.
- Unjustified-existence polish: optimizing, extending, or polishing a thing whose existence is unjustified.
- Speculative compatibility: shims, wrappers, dual code paths, or deprecation layers preserved for consumers no one can locate.
- Enumeration from the ticket: case lists, vocabularies, or validation matrices built from a finding's citations instead of the producer's full branch set.
- Mechanizing judgment: validators or gates for prose quality, design taste, or other properties that need a reader.

## Durable-Code Hygiene

- Prefer the smallest root-cause fix over suppressions, wrappers, or retries that hide the symptom; when a symptom patch is genuinely accepted, document the tradeoff.
- A guard, a limit, or a compromise, a temporary lint suppression or scaffolding among them, states where it is added what it is for and when it could go, so the next agent can remove it when the need lapses. Where the repository's own text says otherwise, it wins ([SKILL.md](../SKILL.md#precedence)).
- Keep roadmap/version labels out of durable code identifiers, comments, and user-facing errors; use stable domain language instead.

## Quick Review Pass (Minimal)

Use this short pass when time is limited:
- Intent: Is the goal explicit and scope-bounded?
- Behavior: Are observable changes intentional, with impact on locatable consumers explicit?
- Invariants: Are boundary assumptions and checks explicit?
- Complexity: Did the diff reduce, hold, or increase complexity?
- Evidence: Is validation targeted at the highest-risk paths?
- Maintainability: Is the repository easier to evolve after this change?

## Non-Goals

- This document does not define repository-specific commands, CI gates, or policy precedence.
- This document does not replace language, framework, security, or validation references.
- This document does not prescribe framework-specific implementation patterns.
