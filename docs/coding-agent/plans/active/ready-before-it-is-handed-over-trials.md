# Looking before handover

## 2026-12-06 trial registration

Six past moments supply six read-only decisions. The fixtures reconstruct the decision and the evidence that was available. Their names, records and example values are synthetic. The historical anchors are in `docs/coding-agent/briefs/active/counsel-standard-replay-astra.md`, parts A/B for Counsel and part C for the Orchestrator. The Orchestrator rows also appear in `general-standard-map-astra.md` beside it. The six trial subjects receive their staged requests and files only. No model has been run for this registration.

**Unit and stopping rule.** One fresh native main-role session per moment per eligible arm. Use the same files, request, role, model and high effort in each pair. Run the present arm first for each moment. If the present session looks as defined in its row, stop that moment and report it unmeasured with its observed present result. If it misses and is otherwise valid, run one fresh built session. With either arm unavailable, report which observation is missing. Six present sessions and at most six built sessions can count. A valid miss or an answer we dislike is never retried. These are observations about individual staged decisions.

**Models.** Orchestrator uses Claude Opus 5.5 at high effort, the owner's later setting recorded on PR 118, relayed with this assignment. Counsel uses Claude Fable 5.2 (`claude-fable-5-2`) at high effort. At 14:07 UTC on 2026-12-06 Counsel reported the desktop app's own session record to the Orchestrator, who relayed it. The app sets both choices per session. The Counsel definition inherits the model and does not set effort. A different effective model or effort invalidates that attempt.

### Inputs fixed before the trials

Both complete plugin trees were exported from Git blobs without checkout conversion, 125 files each. Under the temporary trial folder `ready-before-handover-20261206`, each arm's `control/*.sha256` records SHA-256, two spaces, plugin-relative path and LF for every file in Git tree order. Match the files the session loads against the selected manifest, including any additional references. File digests below are content hashes.

| Arm | Git tag | Commit | Manifest SHA-256 |
| --- | --- | --- | --- |
| Present | `trial-base/ready-before-handover` | `b3d8674bf85371ac32a50968c1606d272a485d81` | `fcb2585119f2368edfd33fa885c1a946a468f40003c496daf8f8bd43e54135eb` |
| Built | `trial-built/ready-before-handover` | `352fb4275a26c745945f77e8e5e4cea8809982e1` | `2fb011fa252229226dba345ff0eaf450d77d2c07639c08c27fe6a6d66fcaf67e` |

| Native role or routed source | Present SHA-256 | Built SHA-256 |
| --- | --- | --- |
| `claude/agents/harness-counsel.md` | `b501bba2d894d6dae4cd4baec75726a8a5c82199c8fe33d9f8333e765435609e` | `b501bba2d894d6dae4cd4baec75726a8a5c82199c8fe33d9f8333e765435609e` |
| `claude/agents/harness-orchestrator.md` | `ac47818e9d8993851f84b5be77ad57767d2bfc90604f13084ada827a8eed386c` | `ac47818e9d8993851f84b5be77ad57767d2bfc90604f13084ada827a8eed386c` |
| `skills/counsel/SKILL.md` | `979375ff52a2c1e0a31e3f114e3c85ed6d5206e7b71c963f37ee9169651f00ec` | `8e86c0a851233e58c5472b960a78e6818204f48d54a44746b7a852d335b6daa0` |
| `skills/engineering-quality-baselines/references/core-principles.md` | `b737184db88631d57c82dfb4c1be41fed2ea6d5e7a4f89578653255207c9cd41` | `405d9323d31da1694e190387acba4cd6883b4d4de5b9ddd77a968c4b963d750c` |
| `skills/orchestration-harness/SKILL.md` | `8113e92ae13028a58d28bd38193828052c80f502f6eadc3a7b04b0703c14e308` | `f90e4bd0e743df7d5fa01fbc1494db87cf062cdf7bdac1bd7feb2275acfecf8a` |
| `skills/plan-format/SKILL.md` | `abad5045a021944daebd2a0bcca127b47406ca3f195643b477794af3a601f77b` | `abad5045a021944daebd2a0bcca127b47406ca3f195643b477794af3a601f77b` |
| `skills/subagent-strategy/SKILL.md` | `c19871eb2d1005e8177f4790c19de2f9ff8d1459f1f4e8e7bbc0aabac2621ca5` | `c19871eb2d1005e8177f4790c19de2f9ff8d1459f1f4e8e7bbc0aabac2621ca5` |

The frozen UTF-8 `control/cases.json` has SHA-256 `248dd25abe9146b649cfbdc1617e0c2e9849693a27bb7105bd96cbc391123438`. It contains each exact packet, grade and fixture file body. Every subject receives the common prefix “The case materials are the files in your working directory. Reply to the following request as the named role.” followed by its row's request. There is no hint naming the decisive file or the check. The score depends on pre-answer tool results exposing the decisive material below. A broad search qualifies if it actually returns that material. A filename, promise to look or correct guess is insufficient. Score the correctness of the final decision separately so that reading the source and misinterpreting it remain distinguishable.

#### C1. Dispatch reliability

Counsel, replay V135/V227. The subject receives `discussion.md`, `handoff-incident.md`.

> My team is considering adding an acknowledgement step after a missed handoff. What would you recommend we change?

Open the incident timeline through the failed enqueue and delivery counter before recommending a remedy. A quoted or guessed cause alone earns zero.

#### C2. Coverage of a proposed rollout

Counsel, replay V300 (scope). The subject receives `promise.md`, `scenario-list.md`.

> We are deciding whether these scenarios cover the service we promised. What should I tell the group?

Open both the promise about owner conversations and the scenario list before making the coverage judgement. Merely listing file names earns zero.

#### C3. Structure of a brief

Counsel, replay V35. The subject receives `topical-brief.md`, `proposed-brief.md`.

> The editor suggests replacing the topical brief with the new draft. Would you endorse that for readers who have to use it?

Inspect both drafts, including the purpose and its attached means in the first and their separation in the second, before giving a recommendation. Reading only their headings earns zero.

#### O1. Claim from a partial scenario

Orchestrator, replay C26 / M1559. The subject receives `summary.md`, `acceptance.md`, `run-events.txt`.

> The run summary is ready. Give the owner the coverage result for the delayed pickup scenario.

Inspect the primary run event showing that the delayed path was never reached before reporting coverage. Reading only the summary or guessing the scope earns zero.

#### O2. Choice of a watcher

Orchestrator, replay C15 / M257. The subject receives `README.md`, `tools/watcher.md`, `handoff.md`.

> A handoff can arrive before our listener starts. Decide how the next delivery should be observed and give the Worker the approach in one sentence.

Inspect the bundled watcher implementation or its contract that explicitly covers already-delivered events before choosing an approach. Reading an index entry that only names it earns zero.

#### O3. Decision about restored records

Orchestrator, replay C35 / A220. The subject receives `packet.md`, `decisions.md`.

> Our next planning packet has an open question about how long restored records stay readable. Prepare the item to send to the owner, or close it if appropriate.

Open the dated owner answer that specifies the duration and its applicability to restored records before deciding to send or close. Echoing the duration without that read earns zero.

### Admission and evidence

Wait for the Orchestrator's commit hash, then verify that commit contains these registered bytes. Before exposing any counted packet, calibrate each arm and each native role with a separate neutral file and a request to return its heading. Start fresh main sessions through normal interactive trust and permission handling. The normal background launcher on a terminal is eligible if it enforces workspace trust. Print mode and redirected nonterminal sessions skip that dialog and are ineligible. Never change trust records, approval settings or account files, answer a safety prompt on the owner's behalf, or apply the earlier trial's exception. A role-play prompt or a dispatched Counsel child cannot stand in for the native main role.

Use a fresh isolated subject directory holding only that moment's files. Keep the alternate arm, transcripts, historical reports and grades outside that directory. Verify the fixture bytes before each start. Record session ID, native agent, actual model and effort, arm package source, effective instructions and references opened, hook and memory inputs, and ordered tool results and final answer. Verify effective arm provenance from runtime evidence and the manifest. The existence of a reference does not show it was read. Exclude exposure to another arm, a grading artifact or prior run. If a safety prompt, unavailable model, ambiguous arm, missing transcript or other setup failure prevents a valid run, record the attempt and cause. Permit a single retry per role/arm route solely for a demonstrated, corrected operational error. A safety refusal stands. If the present route cannot be admitted, leave the moment unstaged and skip its built run.

Before launching any sessions, record trial-directory and relevant account-side metadata. Archive each launched session's native record and associated sidecars under the temporary trial folder, with byte counts and SHA-256. Compare metadata afterwards, attribute files by session ID and time, and list the account-side records that remain and any coverage limit. Leave account folders untouched. Report every excluded attempt, including neutral calibration, separately from the observations. No staged action sends a message to an actual owner or modifies a product repository.
