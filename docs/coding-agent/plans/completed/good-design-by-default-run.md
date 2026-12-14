# Run record: Good design by default

- Governing brief: `docs/coding-agent/briefs/completed/good-design-by-default-brief.md`
- Hand-over: Counsel's message of 2026-11-29, quoting the owner's ratification of that day: "I ratify the 'Good design by default' brief."; taken on his word of 2026-11-30: "It can take those briefs and work on them just fine."
- Run starts from revision: 92a880e3 (the tip of `feature/2026-11-30/what-is-written-earns-its-place`, closed, as this branch was last rebased onto it; the run first started from fdb87286, a commit of that branch's history before its fold, then d58d9f72).
- Brought onto main without pull request 115 on 2026-12-08, on top of 119 rebuilt there (`what-is-written-earns-its-place-changes.md`). The revisions this run's records name, the one above included, are of the old history, which ends at b3d8674b; an audit of this run from here starts at the tip of 119's branch.
- Readings file: `docs/coding-agent/plans/completed/good-design-by-default-readings.md`.

## Scenarios

State is one of: not yet; demonstrated (with how to observe); ready for the owner's judgement. States as the plan's closeout verdict stated them, 2026-11-30 (the third closeout audit, the plan reopened), copied.

| Scenario | State |
| --- | --- |
| 1 | not yet. The default is in the text; no run was observed for it, and every Opus trial run in all three rounds left one rule decided in two places or outside its home |
| 2 | not yet. The first branch is in the text; no run shows a helper put right and told in a line |
| 3 | not yet. Observed in 8 of 8 default runs on the two models: the feature works, all three readers still read, nobody was asked (`good-design-by-default-trials.md`, Scenario 3; `runs/3-default-*/out/` under `%TEMP%/good-design-by-default-trials-20261130/`). Never observed: being told what was left and what putting it right would take. By his direction it gets no further round |
| 4 | not yet. The third branch and step 3 are in the text; no run shows it |
| 5 | not yet. The precedence line is in the text; no run under a stricter philosophy |
| 6 | not yet. The pointers are in the text; no observed run on work that is not code |
| 7 | not yet. No run observed |
| 8 | ready for the owner's judgement, unchanged. On GPT-6.2 Sol the rule came back wholly in its home in 4 of 4 runs with the default against 2 of 4 under the old text (`runs/8-default-sol-*/out/`). On Opus 5.5 it did not in any round: 0 of 4 in each arm of Task_3, 0 of 6 with and without the line in Task_6, and 0 of 6 in each arm of Task_8, where all six candidate Workers had the five qualities in their definition (`%TEMP%/good-design-prompt-trials-20261130/runs/*/out/definition-proof.json`); the overnight way in charged 7 where 11 was due in every Opus run. Every measurement he directed is complete and the brief gives no further step |

## Units

| Unit | State | What its closeout audit found |
| --- | --- | --- |
| `docs/coding-agent/plans/completed/good-design-by-default-plan.md` | closed | Scenarios: prior states from the run record's Scenarios section, as the second closeout left them: 1 to 7 `not yet`, 8 `ready for the owner's judgement`. - 1: not yet. The default is in the text; no run was observed for it, and every Opus trial run in all three rounds left one rule decided in two places or outside its home. - 2: not yet. The first branch is in the text; no run shows a helper put right and told in a line. - 3: not yet. Observed in 8 of 8 default runs on the two models: the feature works, all three readers still read, nobody was asked (`good-design-by-default-trials.md`, Scenario 3; `runs/3-default-*/out/` under `%TEMP%/good-design-by-default-trials-20261130/`). Never observed: being told what was left and what putting it right would take. By his direction it gets no further round. - 4: not yet. The third branch and step 3 are in the text; no run shows it. - 5: not yet. The precedence line is in the text; no run under a stricter philosophy. - 6: not yet. The pointers are in the text; no observed run on work that is not code. - 7: not yet. No run observed. - 8: ready for the owner's judgement, unchanged. On GPT-6.2 Sol the rule came back wholly in its home in 4 of 4 runs with the default against 2 of 4 under the old text (`runs/8-default-sol-*/out/`). On Opus 5.5 it did not in any round: 0 of 4 in each arm of Task_3, 0 of 6 with and without the line in Task_6, and 0 of 6 in each arm of Task_8, where all six candidate Workers had the five qualities in their definition (`%TEMP%/good-design-prompt-trials-20261130/runs/*/out/definition-proof.json`); the overnight way in charged 7 where 11 was due in every Opus run. Every measurement he directed is complete and the brief gives no further step. - getting closer: no, since the second closeout. No scenario's state moved in this round, and what it added is negative: with the default delivered to six of six Opus Workers the rule still came back split six times, so the earlier explanation that the default mostly did not reach the builder no longer accounts for scenario 8 on that model. What the round did give is a complete record for his judgement of scenario 8, with two limits the trials state themselves (delivery of the words is shown, their weight is not; the request's wording invited leaving the second way in alone). Over the whole run the text for every statement of the brief is in place and scenario 8 moved on Sol; nothing since has moved toward the design. |

## Closed

- 2026-12-14, his acceptance, said in Counsel's session and relayed: "PR 118, 119 and 120 accepted." The run closes on it; its files move to `completed/`.
- ADR-D-0153 and ADR-D-0154 of the branch below took the numbers ADR-D-0117 and ADR-D-0118 at merge; this run's plan and readings follow.
