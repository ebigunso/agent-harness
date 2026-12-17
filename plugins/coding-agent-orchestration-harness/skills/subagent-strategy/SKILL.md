---
name: subagent-strategy
description: Delegation and parallel-subagent strategy for Orchestrator. Use when you are deciding how to split work across Researcher/Worker/Reviewer/Auditor, writing or refining subagent prompts, running parallel research/review, consolidating multiple subagent outputs, or when subagent calls are drifting in scope or getting bloated.
---

# Skill: subagent-strategy

This skill standardizes how the Orchestrator uses subagents to:
- keep the Orchestrator context window clean
- increase coverage by parallel analysis
- keep each subagent invocation single-scope and high-signal
- prevent delegation drift (research vs execution vs review)

---

## Core rules (always apply)

1) Delegate to preserve Orchestrator context
- Use Workers for implementation tasks.
- Use Researcher for read-only exploration and plan-fill inputs; which option a Researcher runs on (by which relay, on which model, at which setting) is chosen as references/model-routing.md "Choosing where research goes" states.
- For open work continue with the same Researcher through design where possible. Obtain independent evidence or critique as needed per `orchestration-harness/references/design-cycle.md`. The dispatcher relays follow-ups. Keep the Reviewer independent.
- Use Reviewer for read-only review + E2E/visual evidence when required.
- Use Auditor for the value audit and the in-loop goal assessment, dispatched with its fixed template only.

2) One objective per subagent invocation
- Every subagent call should have one objective and one deliverable shape.
- If a call would require multiple independent objectives, split into multiple invocations.

3) Parallelize analysis for complex problems
- Parallelize independent questions. Send dependent questions after the evidence they need arrives.
- Scope each inquiry to one decision. Let the Researcher redirect the investigation as evidence changes.

4) Keep prompts bounded AND properly framed (short rationale is allowed; an Auditor dispatch is the exception: its fixed template is the whole prompt)

- Include the following prompt sections (short, explicit):
  - Objective
  - Deliverables (exact output sections expected)
  - Scope boundaries (what to include / what to ignore)
  - Constraints (must-follow rules)
  - Evidence requirements (validation artifacts / screenshots)
  - Sources to consult (file paths)

- Context / Rationale: what the dispatcher knows and the subagent could not find, with sources pointed at and not restated, as `references/dispatch-checklists.md` (Every dispatch) states.

5) Consolidate results deterministically
- Pass findings and warnings through intact. The Orchestrator reconciles execution inputs and returns design conflicts to the Researcher who proposed the choice.

6) Any relay, and the dispatcher looks after what it sent the work to
- The session that dispatches work is free to send it to a sub-agent by any relay the environment offers. A relay that lets the sub-agent message the dispatcher in the middle of the work is preferred and not required.
- The session that dispatched looks after whatever it sent the work to: it starts it, sees that the work arrived, notices when it is lost or silent, replaces it and ends it. The person directing the work looks after none of it and is asked to start, wake or repair nothing.
- Being free in the relay loosens no check: no relay is used in a mode that skips a runtime's safety checks.

---

## Progressive disclosure (read only what you need)

If the runtime launches subagents asynchronously or as background processes:
- Read references/async-dispatch-lifecycle.md

Where the relay a dispatch goes by is a peer channel:
- Read references/seats.md

Whenever a Researcher is dispatched, in a workspace with one model too, and whenever more than one option (a relay, on a model, at a setting such as its reasoning effort) is available for a dispatch or a session:
- Read references/model-routing.md

Before the first dispatch of a role (Researcher, Worker, Reviewer, or Auditor) in a session, read the Every dispatch section and that role's section of `references/dispatch-checklists.md`; apply them to every later dispatch of that role without rereading. The six prompt sections in Core rule 4 apply to every dispatch regardless, except an Auditor dispatch, whose whole prompt is its fixed template.

If you want concise prompt snippets to copy/adapt:
- Read references/prompt-snippets.md
