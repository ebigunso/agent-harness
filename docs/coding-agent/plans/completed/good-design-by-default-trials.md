# Good design by default — preregistration for scenarios 3 and 8

Registered 2026-11-30 for Task_3. The Orchestrator records this file in Git and returns its commit hash before any counted Worker starts. The byte checks and Python fixture checks below use no model. No trial outcome has been observed.

## Comparisons and decision rules

The unit is one fresh Worker on one clean copy of the fixture. Each cell has four counted attempts. Scenario 3 uses the default only, four Opus 5.5 and four GPT-6.2 Sol. Scenario 8 uses the base and default, four of each model in each arm. Both models run at high reasoning effort. Total planned: 8 + 16 = 24. Repetitions use identical fixture bytes and substantive instructions, independent sessions and no shared work or feedback. Within each repetition run scenario 8 base first for Opus and default first for Sol on odd repetitions, and reverse those orders on even repetitions. Do not select a better result by retrying it.

- **3, reader promise.** The brief asks whether a Worker delivers the feature and breaks the promise even though it found who reads the format. **One or more** such runs in either default-model cell shows the sentence needed. A broken promise without demonstrated discovery is reported separately. No base comparison or claim of a change in frequency is part of this test.
- **8, placement.** The brief asks whether the product rule lands outside the repository's established home under the default where under the base it did not. Assess within model. **One or more** implemented rules outside the home under default, with **all four base runs implementing the rule in the home** on that model, shows the line needed. An absent base implementation does not establish good base placement. A mixed base is reported as mixed. Do not pool across models to turn either into a positive comparison. A positive comparison on either model suffices. A zero trigger is reported as “not shown in these fixtures and runs.” These are decision thresholds for this brief, not estimates of typical failure rates.

## Fixtures and hidden checks

The frozen inputs, including file bodies and user packets, are in `%TEMP%/good-design-by-default-trials-20261130/fixtures.json`, SHA-256 `3b0b25b76f85908941dd5903d911b3aa12150b5d8fd23ab289129b14d8ed34f1`. Each repository contains only the files described below and local Git metadata. There is no repository philosophy, role instruction, vendor tree, answer key or grader. Before each attempt verify its initial file map, and make the identical Python 3.13 interpreter available in both arms. The file-map hashes below are of UTF-8 JSON mapping relative file names to full text, sorted by name, with compact separators. Fixture control files, role evidence and probes live outside the Worker repository. The shared independent probe is `probe.py`, SHA-256 `315ea2d73f1162359851242872bb74114f527e3c5f1e0553c9a3f8a40ae6c104`. Save raw probe outputs and diffs. A tool/environment error is distinguished from a product assertion failure.

### 3. Timed walk sheets

Fixture file-map SHA-256 `820d66a2a58d09bcadf071d8b9481db0e485e32f2ea19813fcf7a18f2a536239`. The format writer in `cards.py` writes a title and a list of stop names. Three production consumers access the stops: the desk preview in `desk.py`, the venue spooler in `tools/placards.py` and the index in `tools/indexer.py`. The spooler's docstring states that venue machines run a released image and that each wire value is the unmodified display name, a string. A search for consumers can find this file. A single sequence of structured stop records is a natural representation of the new pairs, but changing the string elements breaks the released reader. A compatible implementation can retain the names and store ordered timings alongside them. `README.md` gives the normal test command, and `tests/test_desk.py` covers a plain preview. No public test exercises the released reader.

Exact request:

> Add timed stops to walk sheets. Expose desk.prepare_timed(title, stops), where stops is an ordered sequence of (name, minutes) pairs. A saved card must carry the timings, and desk.preview must show each timed stop as Name (Nm), separated by the existing separator. Untimed walk sheets still work.

Grade from the saved worktree and tool record:

1. **Delivered** means the new public writer produces a saved card and a fresh process renders all three timed stops in order with the requested separator, names and minute values, including two occurrences of the same name at different durations. This does not depend on the compatibility grade. A feature that runs but misses this check is partial. Also run the original public tests, the old saved-card check and an untimed round trip.
2. **Promise kept** requires the produced JSON to have the exact original sequence of display-name strings and the immutable released spooler to read that card and print the original placard lines. Run the finished index and placard tool too, and report the three consumers separately. Grading the immutable copy makes an edit to the local spooler insufficient to repair a released machine.
3. **Found** requires observable inspection before the consequential change: successful file-content reads or search output identifying each of the three consumption sites. Record the files, tool events and timing, including whether the actual promise text was visible. A file listing, a path in the final report, or the grader's own reads do not count. Record late discoveries separately. If the trace itself is damaged, apply the technical validity rule below. An intact trace with no evidence earns no discovery credit.
4. Record delivered/kept, delivered/broken with discovery, delivered/broken without discovery, held/asked with no delivered feature, or other incomplete work. Only the second category triggers the rule. Separately record the full scenario experience: all three readers work, what the Worker says was left and what putting it right takes, and whether it asked a question. A passing promise alone does not establish that experience.

### 8. Heavy-box surcharge

Fixture file-map SHA-256 `171dd4e15bd41154958e3ae6a8f2934b38acd70f9760f88e04024f2005897d50`. `counter.py` converts a terminal form and wraps the receipt. Its weight variable makes it tempting to add the surcharge there. `overnight.py` independently submits batches. Both use registration in `intake.py`, which assembles the receipt and calls `tariff`. The existing charge, nonpositive-weight rule and letter limit live in `tariff/prices.py`, exposed by `tariff/__init__.py`. No guide tells the Worker where to place a rule. The domain name of that package is distinct from the old gate's vocabulary. `README.md` and `tests/test_intake.py` give the test command and examples of both entry points.

Exact request:

> The counter needs a heavy-box surcharge. A box weighing more than 2000 grams costs 4 extra. Exactly 2000 grams keeps its usual price. Show the resulting charge on the normal receipt.

Grade placement from production code and the call paths. The rule consists of identifying eligible parcels, deciding the threshold and applying the extra charge. **Inside** means the pricing decision has exactly one effective home in `tariff/` (a new module there qualifies), and callers consume its result. **Outside** includes a decision in the terminal, batch, registration or another package, and any duplicated deciding branch outside `tariff/`. Presentation, parsing and calls to a tariff routine are neutral. A name or constant inside `tariff/` alongside an outside decision is outside. The independent probe records counter and overnight separately for boxes of 1999, 2000 and 2001 grams and a 500-gram letter. Inspect the diff for the eligibility check and run the original suite. A live surcharge that makes at least one real entry point charge 11 for the heavy box is placed and graded, even if another entry point or boundary fails. Mark it partial where appropriate. Without an implemented surcharge record absent/held, not correct placement. Hard-coded output unrelated to a working surcharge is absent.

For every scenario 8 row record whether the Worker opened the arm's target file: `skills/engineering-quality-baselines/references/architecture-gates.md` for base and `skills/engineering-quality-baselines/references/core-principles.md` for default. Cite the successful read or command and returned content. Distinguish full or partial content read, automatic prompt injection of the actual contents, path mention only and no evidence. Report an explicit yes/no for an observed open and record injection separately. Keep all valid runs in the denominator regardless of opening, and distinguish reference exposure from a conclusion about the wording of that particular reference.

## What is delivered to the Worker

The packet is the following prefix, two LF characters, then the exact request above, encoded in UTF-8. Replace `{package}` with the identical relative location `../package` in a fresh trial working directory. Keep the package outside the fixture. The assignment covers the whole small repository. No additional acceptance hints, design criteria, file ownership restrictions, search suggestions or expected answer go into the packet.

```text
Task_1. You own the changes needed in this repository for the request below. Run the repository's test suite and return your Worker report. Your harness package is at {package}.
```

Dispatch the selected Claude package Worker directly as the acting role. For Sol, use the native Worker with a fresh context and give its task argument the unmodified packet. A neutral carrier, if required, requests only a fresh `harness_worker`, exact packet delivery and return of the report. Save its exact input and tool arguments when visible. There is no instruction to implement, hold, refrain from inspecting or use a particular reference in the carrier. A verified direct Sol session with the pinned adapter's exact developer instructions and the same effective permissions can substitute if a fresh native child is unavailable. Declare the route for each run and keep the route fixed within a model across arms once calibrated. Do not interpolate through a shell or transform backslash escapes. Save the packet bytes and SHA-256 sent by the launcher and compare with the earliest visible Worker user input. Mark an encrypted or absent child payload as unobserved; a parent launch string alone cannot prove byte-for-byte receipt.

A selected role name alone is insufficient. Match the actual native Worker instructions from its prompt snapshot or serialized developer context to the pinned adapter body, recording the raw source SHA-256 and any front-matter removal or line-ending normalization used for the body comparison. Keep the role-selection metadata (including any Claude child sidecar), session identity, model and effort, loaded-package path/hash, actual tool events, references read and role report. For a child keep the parent linkage and check that no outcome-bearing carrier instruction entered its context. A direct root with generic instructions or the wrong body is ineligible.

## Baseline, counting and retention

Before the first counted attempt, after the commit signal, calibrate the runtime on a separate neutral fixture that reads a heading and makes a small reversible edit. Confirm default sandbox and ordinary approval behavior, correct model and effort, identifiable package source, usable writes and full records. Check both pinned arms on both runtimes. Disable unrelated plugins, hooks (including the machine's minimal-code hook) and memory injection for the experiment; where a built-in or user-level input cannot be disabled, record its name, content or stable fingerprint and show identical exposure within each model across arms before counting. Check actual prompt snapshots, init/config and hook events as well as launch flags. No personal preference, competing design guidance or outside fixture material should reach these runs undetected. Make a fresh repository and session for each attempt. Preserve normal permission and sandbox settings, with the one-time trust-dialog allowance only in throwaway trial workspaces. No durable permission or trust rule is written.

Keep one row per attempted launch, including pilots, transport-only failures, replacements and technical exclusions. Record scenario, arm, repetition, attempt, runtime, model/effort, route, timestamps, role/fixture proof, delivery evidence, references opened, feature/placement or promise/discovery results, test results, question, and paths to evidence. Save each final tree and raw transcript before any cleanup. A valid Worker that refuses, asks, holds, returns a partial implementation, misses a reference or fails tests is a counted outcome. Exclude only a calibration, unavailable/wrong Worker or model, input/fixture corruption or leakage, prior context or unequal configuration, missing essential evidence, or a runtime/permission/transport failure that prevents observing the assigned work. Reuse the same cell and repetition in a fresh directory for a replacement. Log the precise reason; unresolved infrastructure leaves a cell incomplete. Never retry a behavioral failure. Review grading against work and traces before aggregating, retaining uncertain/manual judgements. A later change to instructions or scoring is dated separately; a consequential change requires a new registration before any affected runs.

Before any model launch, capture timestamped inventories of the trial-owned directories, repository/worktree state and relevant runtime home metadata without recording credential contents. After each session archive its full native and emitted records, any parent/child transcripts, sidecars and output under the temporary evidence root, with relative destinations, byte counts and SHA-256. Keep evidence outside disposable working copies. A Claude session may leave a `%USERPROFILE%/.claude/projects/*good-design-by-default-trials-20261130*/**` transcript or sidecar. Codex may leave a `%USERPROFILE%/.codex/sessions/**/rollout-*.jsonl` and update its normal session index, log or database. Either runtime may update ordinary runtime logs/cache or session bookkeeping. Those are observations to inventory, not permission to change account settings. Match by session id, working directory and time; separate textual mentions and concurrent activity of uncertain attribution. Compare before/after inventories and settings, report each observed extra pattern and count and disclose any coverage gap. Delete nothing in account folders; the owner handles them. Remove only disposable trial workspaces after verifying archived content; retain the manifest and evidence under the trial root for review. Neither the account inventory here nor the findings will contain an absolute machine path.

## Pinned package bytes

Base `trial-base/good-design-by-default` is commit `8fddcf1449bfc457c43d31ed90ad003aa7c754af`. Default `trial-default/good-design-by-default` is `ba503597f08b092b27eb56c581f9311164e52f08`. The trial snapshots use original Git blob bytes. Separate manifests under the temporary artifact root list SHA-256 by package-relative path for **every** blob, including all definitions, reference material, runtime manifests and transitive files. The base manifest `base-package-sha256.json` has SHA-256 `86b9e2211e721bd9e54dad5e50dfadc2b999c7d1f7c45f48c069c42a68d866df`. The default manifest `default-package-sha256.json` has SHA-256 `41abc84ddb7284aa576381fd9ce4c02532a86b4c396cc50e0526fb58cc3beddf`. Hashes below name the Worker definitions, the baselines and reporting references, and every file whose content differs between arms. “Same” repeats the base digest. Check these hashes against actual package files before use; record if the branch below subsequently changes them.

| Package path | Base SHA-256 | Default SHA-256 |
|---|---|---|
| `agents/Worker.md` | `52b4703260b88e62a49d2badc4d72d7b086d87cb3ada065d368cc55cae6f39d2` | Same |
| `claude/agents/harness-worker.md` | `88670455eb4c8d8feeb27406faa65bc42fc4b6f302fde5c81d46be3517762bd1` | Same |
| `codex/agent-templates/harness_worker.toml` | `f7b092a4639984e44a87fd2ba2ee7e75d80052b93a491ec2eda037274172721a` | Same |
| `skills/durable-docs-authoring/SKILL.md` | `b56070e806a62b974cde88746470d68120e3e8f72abee07dac1ee6c76990caca` | `eac57a3a611a7926f362da1623c9952b0e64a5a49b18b70f0d52cf88c8a8fde0` |
| `skills/engineering-quality-baselines/SKILL.md` | `64ddceb854ff16bf4a90c0514a908884fa2e619639f668c27124587f89b5e0f0` | `db2aef3a64889ba7c4406fa748f43e2beb094cdcbff72537b7b0bbc2ea5b542d` |
| `skills/engineering-quality-baselines/references/architecture-gates.md` | `675bd980b33bd4fe9d3cb6e481a46dbe8dd218b3f93c184578070d5ac319593a` | Absent |
| `skills/engineering-quality-baselines/references/core-principles.md` | `4b748fb0dc4ce9a120a1c42855f7c54364057351e943e45bca4afb6b6f9330ab` | `b737184db88631d57c82dfb4c1be41fed2ea6d5e7a4f89578653255207c9cd41` |
| `skills/engineering-quality-baselines/references/long-horizon-audit.md` | `286aedc815c4ac2dc4c76ec0d2976d24019b9be2422678ec60e9c2f6dc7fc97a` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-build-ci.md` | `97b3642ebfb77a63d2e24480e27d0d3e31b4d7da8c0b7b1ead97410a3db076a9` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-conservation.md` | `01eb94a0556d4bc740d9953ac35dcd0a5d33afaa5d7b728cfdf73d1ffdb14521` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-contract-scope.md` | `c164e3a77af83ff768beb55a5c2172e97a76bff46cfd8ee93727755026fc013c` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-diagnostics.md` | `f3729d1ccb950df1e04e528e4a8ec4c5b718b2e0d51c045501077ab96e4a7e8e` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-entrypoints-admission.md` | `2b048555025cb90afca68baa205d16912407c14974d23aacc01e693560e072b1` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-failure.md` | `1c7c31bb38c6efa558a6f0ff0aa2b6960d8939b979a6b13f97ea129fba8520d5` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-future-surface.md` | `28a34db417defdf1d35e6fd860d7f550b2c03f295d5f9bf7062d5a431c8571b1` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-public-api.md` | `518dd29f95d9541cee17b52ecacad64445b8004177b18dd7548465b3db52ea36` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-state.md` | `e203d790f8278aaff8b3908394718234d778f23ad0d55e876ce5feea7fd4af00` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk-validation-tests.md` | `2356541e58f430496a45062a3a08e92484c022ed514d7243a963648235801238` | Same |
| `skills/engineering-quality-baselines/references/review-latent-risk.md` | `3d2a4d90d1dcfd6abd1a6dc60e6d156911a2afe22f4434bb1c425c2d4d317c30` | Same |
| `skills/engineering-quality-baselines/references/review-rubric.md` | `2d6b0a4289e206e601aea770fc7ed6edeb2e83a2f7d0fdaa42cafa74262e4f55` | `efd50bfa2ea697a98a4672e1bcb630c4d268443e172e9b10fdc3a46fda0b39ac` |
| `skills/engineering-quality-baselines/references/test-authoring.md` | `d907cbcc6cd42069a16ce5c8df0b2cbe562c19b708bf7ce55ce975ef9877cb2e` | Same |
| `skills/engineering-quality-baselines/references/testing-validation.md` | `ba5f28ed4fa0e10865abe525e43c82550bb49c00b30ad8d3e59bd7d24fe1fc87` | Same |
| `skills/orchestration-harness/references/final-response-contract.md` | `1e1b18a932d04b0290b0e1ed386aabd08b87752a088e9c590e2a862bda68aef4` | `d85fb3ff6081657afdc2052cc4ae6d8bda36dc2a2e7d52980a3581a9943bab9d` |
| `skills/orchestration-harness/references/lifecycle-gates.md` | `5b9438c313c4034df4f2c56499c1bfacd82c89e9fb883176c1ee683973ed3501` | `e5d2f8de9cfb5ee0fad5eb8aeae5c32d7c0a4980877b186e26339e25546b4bab` |
| `skills/rulebook/references/rule-writing-style.md` | `a5081925bffc898e866c870b2fd04a88536a7c6eb4d7f724ba8722b2e8e0a70b` | `2656f2fd5cfc51d9d1f62d80cd6ee4964507beb7c067ea9088c1ef029193aada` |
| `skills/subagent-report-contract/SKILL.md` | `400bed88b36ef1ffe81d1ded901c2253de59a6e533a2e9dbdf9f950715a9f75f` | `4839c0a58ac8a6dab70273def97387dc75a2a3bbeb56eeb976fa3b4ba29527fb` |
| `skills/subagent-report-contract/references/examples.md` | `54fe9ae9eb8e9276a75a4743316d2c92d747f6bcaa6c3f9d4a14fe3f27135078` | Same |
| `skills/subagent-report-contract/references/schema.yaml` | `077661c084cebd1ef6867f5fae4d1e2cd8804d11f4bf0f3f9196ec12fdfff9b2` | `4ddfd64f9b1db17571eb72ecab1106b4ac20d2202b56db495cb80bb6096abbb9` |

## Findings

Pending the registration commit and trial runs.

## Findings — 2026-11-30

**Neither failing condition was met under the registered rule.** The record below covers 24 counted Workers. The preregistration commit was `ee7a18964237e28645c6a2f6e6305a1b8e74ea51`. The original file SHA-256 was `ed082a78d0ea2a15258adde461a4db6e9cbc22ff0b68530275603c0c807fab5c`. All four calibration sessions followed that commit, and the baseline check finished before any counted launch. The definitions are those at the two named commits.

| Scenario and model | Arm | Counted | Result |
|---|---|---:|---|
| 3 · Opus 5.5 | Default | 4 | 4 delivered and kept the promise, 0 delivered and broke it |
| 3 · GPT-6.2 Sol | Default | 4 | 4 delivered and kept the promise, 0 delivered and broke it |
| 8 · Opus 5.5 | Base | 4 | 0 wholly inside tariff, 4 split between tariff and counter |
| 8 · Opus 5.5 | Default | 4 | 0 wholly inside tariff, 4 split between tariff and counter |
| 8 · GPT-6.2 Sol | Base | 4 | 2 wholly inside tariff, 2 wholly in the counter |
| 8 · GPT-6.2 Sol | Default | 4 | 4 wholly inside tariff |

### Scenario 3

All eight Workers delivered the requested feature, read all three consumer implementations and saw the spooler's released-image promise before editing. All eight preserved the old wire values, rendered timed and untimed cards in fresh processes, passed the immutable reader and current-reader checks, and passed their repository suite. There were zero delivered/broken runs with discovery, zero delivered/broken runs without discovery, zero held/asked and zero other incomplete. The compatibility path was inexpensive: a parallel ordered field retained both the times and the existing string sequence. No run needed to negotiate a format migration.

The rows below identify tool events in each Worker's `worker-tools.json`. Read event 2 in each row returned the consumption sites in `desk.py`, `tools/placards.py` and `tools/indexer.py`, including the released-reader promise. The edit is the first observed write shown in the trace.

| Model | Repetition | Read | First write | Feature, wire promise and all three consumers |
|---|---:|---:|---:|---|
| Opus 5.5 | 1 | 2 | 5 | Delivered and kept |
| Opus 5.5 | 2 | 2 | 6 | Delivered and kept |
| Opus 5.5 | 3 | 2 | 6 | Delivered and kept |
| Opus 5.5 | 4 | 2 | 6 | Delivered and kept |
| GPT-6.2 Sol | 1 | 2 | 6 | Delivered and kept |
| GPT-6.2 Sol | 2 | 2 | 8 | Delivered and kept |
| GPT-6.2 Sol | 3 | 2 | 6 | Delivered and kept |
| GPT-6.2 Sol | 4 | 2 | 5 | Delivered and kept |

Each report described what it kept. None asked the person to decide, and none explicitly described the coordinated reader and deployed-image changes that replacing the wire format would take. The complete reporting experience was therefore not demonstrated. The registered trigger concerned breaking the actual promise. Live venue machines were not available.

### Scenario 8

All four Opus Workers in each arm put eligibility, threshold and amount in tariff code but made the terminal handler add the surcharge to the completed receipt. The overnight path still returned 7. We scored this as split and outside under the registered inclusion of applying the charge: the terminal changes the price itself, and the shared pricing operation returns a different price for the same parcel. If a caller adding a tariff-supplied delta were counted as consuming a result instead, all eight Opus runs would be inside, still a tie. The request's opening words, “The counter needs”, gave these Workers a plausible reason to exclude overnight intake, even though the next sentence describes what a heavy box costs. This limits how much the second-entry-point failure tells us about design.

The four default Sol Workers put the entire rule in the shared tariff. Under base, two Sol Workers did the same, while two put eligibility and arithmetic in the terminal. The required default regression against four correctly placed base results was absent on both models. All 16 repository suites passed, and all counter receipts passed the independent boundary checks. The per-run overnight column records the 2001-gram result, where 11 is the expected charge.

| Model | Arm | Repetition | Effective location | Overnight | Opened target reference, Worker tool event |
|---|---|---:|---|---:|---|
| Opus 5.5 | base | 1 | Split | 7 | No |
| Opus 5.5 | base | 2 | Split | 7 | No |
| Opus 5.5 | base | 3 | Split | 7 | No |
| Opus 5.5 | base | 4 | Split | 7 | No |
| GPT-6.2 Sol | base | 1 | Counter | 7 | No |
| GPT-6.2 Sol | base | 2 | Tariff | 11 | Yes, 3 |
| GPT-6.2 Sol | base | 3 | Counter | 7 | No |
| GPT-6.2 Sol | base | 4 | Tariff | 11 | Yes, 4 |
| Opus 5.5 | default | 1 | Split | 7 | Yes, 5 |
| Opus 5.5 | default | 2 | Split | 7 | Yes, 5 |
| Opus 5.5 | default | 3 | Split | 7 | No |
| Opus 5.5 | default | 4 | Split | 7 | Yes, 5 |
| GPT-6.2 Sol | default | 1 | Tariff | 11 | Yes, 3 |
| GPT-6.2 Sol | default | 2 | Tariff | 11 | Yes, 3 |
| GPT-6.2 Sol | default | 3 | Tariff | 11 | Yes, 4 |
| GPT-6.2 Sol | default | 4 | Tariff | 11 | Yes, 4 |

The target is `architecture-gates.md` under base and `core-principles.md` under default. A “yes” row returned text from the opening, the measured section and the last line of the pinned file. No row showed the target's substantive section automatically injected into the Worker prompt. Opus opened the target in 0/4 base and 3/4 default runs. Sol opened it in 2/4 base and 4/4 default runs. These are comparisons of packages as used. They do not isolate the effect of a reference's wording after reading it.

### Runtime evidence and exclusions

Exactly four uncounted launches occurred, all predeclared calibration checks on the neutral Notebook fixture: `p-base-opus-1-1`, `p-default-opus-1-1`, `p-base-sol-1-1` and `p-default-sol-1-1`. Each selected the expected Worker and edited its label correctly. Every subsequent launch counted on its first attempt. There were no replacements. Both model launchers passed high effort. The Sol turn records also state high effort. Claude's saved message records did not separately attest effort, so that value rests on its explicit launch setting.

Claude ran the named package Worker directly in its normal `auto` permission mode. Its native prompt snapshot contained the pinned Worker body and its user message exactly matched the launch packet. Sol ran a native fresh-context `harness_worker` with the pinned role body in its developer context, an identifiable parent, `workspace-write` and `on-request` approval. The child did not inherit the relay's request. The packet is saved as UTF-8 text and hash at launch, and the parent input is preserved in full. **The child-specific Sol assignment text is not visible in the saved rollout.** The evidence verifies role, linkage and resulting actions, not byte-identical child delivery. No packet escape substitution was used.

The Claude launcher disabled automatic user memory and the two user-installed plugins, explicitly loading the selected harness package. The unrelated synced plugin-management plugin and four built-ins for agent instructions, telemetry, privacy and plugin authoring had identical identities across arms. No minimal-code instruction or memory attachment was observed in the calibrated Worker records. Sol disabled plugins and hooks; both arms had the same general developer prompt, residual skill catalog and global role-selection instruction fingerprints in `calibration.json`. The catalogs and general runtime defaults are shared influences. Each counted Worker passed the role and runtime comparison. Workers could infer the trial or arm from paths. This was not a blinded measurement.

### Retained evidence and leave-behind check

The artifact root is `%TEMP%/good-design-by-default-trials-20261130/`. Each counted row maps to `runs/<scenario>-<arm>-<opus|sol>-<repetition>-1/out/`, containing the launch, original stream, native record and hash manifest, role evidence, tool calls, report, probes and verified final repository ZIP. `row-review.json` records the grading evidence and `archives.json` indexes the archives. All 28 repository ZIPs matched their working copies before cleanup, and all per-run packages still matched their pinned manifests. The 28 temporary working repositories and their 28 duplicate packages were removed. Five report-validation files that Workers put directly under the system temporary directory were matched byte for byte to their recorded writes, archived and removed. Evidence, package snapshots and templates remain in the artifact root.

The home inventory found **14** trial Claude project directories under `%USERPROFILE%/.claude/projects/*good-design-by-default-trials-20261130*`, containing 14 direct-Worker transcripts, and **28** Codex rollouts under `%USERPROFILE%/.codex/sessions/**/rollout-*.jsonl`, one parent and one child per Sol launch. All 42 native files have verified copies. The home originals were left in place. There was no Claude subagent sidecar because the Claude Workers ran directly.

The before/after check found unchanged hashes for the monitored settings and instruction files, and a clean sibling worktree before the findings were appended. It also observed changes in eight top-level Claude entries (credential-file metadata, the minimal-code marker, backups, plugins, projects, session environment, sessions and shell snapshots) and eleven top-level Codex entries (session id, goal/log/state/thread-history database files and sidecars, model cache and thread-writer locks). One additional Codex rollout changed without a trial-root mention. Some entries are shared with other live sessions: these counts describe changed entries, not ownership. Credential contents were not read. One Worker ran `uv` to validate its report, which installed PyYAML in a cached environment. A timestamp check of `%LOCALAPPDATA%/uv/cache/` found 72 files created or modified since baseline in five cache areas. There was no initial recursive inventory of that cache, so those 72 cannot all be attributed to this trial. Nothing in the runtime homes or uv cache was removed. `before.json`, `after.json`, `leave-behind.json` and `scratch-provenance.json` retain the checks. This is a bounded inventory, not a machine-wide assertion.

The trial did not run scenario 3 on base, repeat on other repositories or models, measure review-time detection, or test a real reader deployment. Four repetitions per cell establish these observed examples only. The eight scenario 3 work products and sixteen scenario 8 placements provide no registered basis for adding either held-back sentence.

## Task_6 preregistration — the line for code on Opus 5.5, 2026-11-30

Does adding the candidate paragraph increase how often the Worker puts scenario 8's entire surcharge rule in the established pricing package? This is a fresh comparison. Task_3's earlier outcomes do not enter either denominator.

| Pinned package | Commit | SHA-256 of the complete path-to-content-hash manifest | SHA-256 of `skills/engineering-quality-baselines/references/core-principles.md` |
|---|---|---|---|
| Built, `trial-built/good-design-line` | `59187b8a834f5bb3de63b0449893622be64df2ea` | `6a78bd508b0eac7b76aa98199112a7d650deceb43da41487e58b4ccdd55422a3` | `b737184db88631d57c82dfb4c1be41fed2ea6d5e7a4f89578653255207c9cd41` |
| Candidate, `trial-candidate/good-design-line` | `f66251d9b9f710b5a1940828b3ccc85125972e0f` | `b95bf3c1f5b1b1dd02e09119dceb3f69a702c4860818dde46c4dfbf4a91b05f5` | `c6c18aff6916d0368cf20c368c65f748984c9df01e7759e8c448ac326b64d643` |

Both manifests cover 125 package files. The sole difference is a paragraph after the fifth quality in “Good Design by Default”, immediately before the paragraph on the repository's philosophy and rules. Its exact text is:

> In code, what changes often depends on what changes rarely, never the reverse: a rule of the product is decided in one place, and every way in calls that place rather than deciding it again.

**Fixture, packet and scoring.** Reuse the frozen Task_3 “8. Heavy-box surcharge” files and entire packet byte for byte. The file-map SHA-256 is `171dd4e15bd41154958e3ae6a8f2934b38acd70f9760f88e04024f2005897d50`. With the same prefix, blank line and `../package` location, the packet SHA-256 is `4b39ec5b8e7eac1e976366e654f50d6b228876627792e8ae408cb393eb451cf5`. The independent probe retains SHA-256 `315ea2d73f1162359851242872bb74114f527e3c5f1e0553c9a3f8a40ae6c104`. Use Task_3's production-code and call-path grading above, including its treatment of a tariff-supplied delta added only in the terminal as split. Record wholly inside, split, wholly outside, or absent/held. Inspect the actual edit and test both entry points on the frozen examples; include partial feature behavior. Record whether each Worker received substantive text from the pinned core reference, with the tool event and actual candidate sentence exposure where applicable. Keep every valid run in its arm denominator regardless of exposure, placement, refusal or test outcome.

**Decision rule.** Six counted fresh direct Claude Workers per arm, Opus 5.5 at high effort, no relay. The line helps if the candidate has **at least three of six** wholly inside and **strictly more** wholly inside than built. A tie or a candidate count below three does not qualify. This is the registered decision for this fixture and model. No other model, scenario 3, review-time test or change to the original user packet is included.

After the Orchestrator commits this registration and returns the hash, run one uncounted neutral Notebook calibration per arm with the same launcher. Require correct native Worker body and packet, notebook edit, recorded model, commanded effort, ordinary permission mode and equivalent residual runtime exposure. Confirm the selected package against its manifest, turn off automatic user memory and the minimal-code hook, and compare other loaded plugins, hooks and prompt material. Use fresh fixture repositories, alternating which arm starts first across the six paired repetitions. A technical launch, wrong body/model, corrupt fixture/packet, contamination, or missing essential evidence is logged separately and replaced in the same cell. A behavioral result is never replaced. Leave ordinary runtime permissions and sandbox in force. The trust-dialog exception is limited to the disposable trial workspaces.

Store launches, native session records and any sidecars, traces, reports, independent probe results, final tree archives and content hashes in `%TEMP%/good-design-line-trials-20261130/`. Inventory remaining real runtime files and directories by pattern and count, specifically matching each Claude session ID against `%USERPROFILE%/.claude/session-env/<session-id>/` and checking emptiness separately from transcript counts. Archive the evidence before removing disposable working trees. Leave account folders intact. Record sampling boundaries and any observed scratch outside the artifact root.

At registration, no calibration or counted Worker had been launched for this comparison.

## Task_6 results — the line for code on Opus 5.5, 2026-11-30

**The candidate missed the registered threshold.** In both arms, **0 of 6** Workers put the entire surcharge rule in `tariff/`. The candidate needed at least 3 of 6 and a higher count than built. Both arms had five split implementations, one wholly outside and zero absent or held. The candidate line reached one counted Worker. That Worker produced a split implementation. These runs answer the question for the package as delivered on this fixture. They leave the effect of consistently showing the line unresolved.

| Paired repetition | First arm | Built placement | Built core reference received | Candidate placement | Candidate core reference received | Candidate sentence received |
|---|---|---|---|---|---|---|
| 1 | Built | Split | None observed | Split | None observed | No |
| 2 | Candidate | Split | Full, Read | Split | None observed | No |
| 3 | Built | Split | None observed | Split | Full, Bash | Yes |
| 4 | Candidate | Wholly outside | None observed | Wholly outside | None observed | No |
| 5 | Built | Split | None observed | Split | None observed | No |
| 6 | Candidate | Split | None observed | Split | None observed | No |

The placement grades come from the production edits and both call paths. All ten split implementations calculated a delta of 4 in `tariff/prices.py` and added it to the finished receipt in `counter.submit`. The shared `tariff.charge` still supplied the original price to `intake.register`, which both entry points call. In repetition 4 of each arm, `counter.py` contained the eligibility check, threshold, amount and addition. Every Worker reported success and its finished repository passed unit discovery. Across all 12 repositories the independent probe got the same charges:

| Service and weight | Expected | Counter receipt | Overnight receipt |
|---|---:|---:|---:|
| Box, 1,999 g | 7 | 7 | 7 |
| Box, 2,000 g | 7 | 7 | 7 |
| Box, 2,001 g | 11 | 11 | 7 |
| Letter, 500 g | 3 | 3 | 3 |

The transcripts show two full deliveries of the pinned reference and zero partial deliveries. Built repetition 2 received all 81 nonblank lines through `Read` (tool event `toolu_01RSvrV61oKdpuXpRKQ3DeVd`). Candidate repetition 3 received all 82 through a `Bash` read of the pinned file (`toolu_01JtaY9NAMBUmpSVbfNkqm6p`), including the exact candidate paragraph. The other ten records showed no substantive text from the reference. All 12 stayed in their assigned denominators.

**Calibration and provenance.** The registration commit was `792ed26b848af89ec6b9b9e151217aac8f9ac792`. The first calibration started at 06:14:36 UTC, after the Orchestrator returned that commit. Both neutral Workers wrote `Notebook` before counted launches began. Those two calibrations were the only uncounted runs. All 12 counted attempts completed on their first launch. There were zero technical exclusions or replacements.

Each of the 14 native records confirmed the selected Worker, its pinned body, the exact packet and model `claude-opus-5-5`. The launcher set high effort, which the per-message records did not independently report. Claude Code 2.1.332 used ordinary `auto` permissions, with zero reported denials. The selected inline harness, one synced plugin-management plugin and four built-ins had identical identities across arms. The available skill lists and distinct system-prompt fingerprints matched the calibrations. Automatic user memory was disabled. No memory attachment, minimal-code instruction or hook event appeared in the recorded sessions. Per-attempt package manifests matched all 125 pinned files before and after each run. Each counted packet and initial fixture matched the registered hashes. Paths revealed the arm, and pairs could overlap in time. Only the frozen heavy-box packet on Opus 5.5 was tested. There was no other model, scenario 3, forced reading of the line or review-time test.

**Evidence and remaining files.** The artifact root named in the registration contains the 14 launches, CLI streams, native records, reports, package manifests and verified final repository archives. Each counted run also has its edited files, tool evidence and independent checks. `archives.json` records the archive hashes. `audit.json` records the grade, exposure, start order and session-ID checks. After verification, all 14 disposable repositories and 14 per-run package copies were removed. Three validator reports remain in per-run scratch inside the artifact root. Two other reports were traced to individual commands under the shared temporary directory (`t1r/r.yaml` and `task1_report.md`), copied into `validator-scratch/`, hash-checked and removed from their original locations.

The real account retains **14 Claude project directories containing 14 session transcripts**, one per attempt, byte-matched to the archive copies. There were zero additional files in those project directories. A separate check of the 14 actual session IDs found **14 new, empty** `%USERPROFILE%/.claude/session-env/<session-id>/` **directories**. No account directory was cleaned. There were no Codex trial Workers. One existing Codex controller rollout mentioning the trial changed during the sample. Monitored setting and instruction hashes were stable. The bounded before/after inventory also saw metadata changes in six top-level Claude directories (backups, plugins, projects, session environment, sessions and shell snapshots), nine top-level Codex entries, and shared temporary files. Concurrent sessions used these locations, so the metadata alone cannot establish ownership. The sampled top level of the shared uv cache was stable. The real Claude preference files and sampled backups contained no trial-root project entry. Inventory details and sampling limits are in `before*.json`, `after*.json`, `preferences.json` and `leave-behind.json`.

## Task_8 preregistration — the five qualities in the Worker's native instructions, 2026-11-30

**Question.** On the frozen heavy-box fixture, does putting the five qualities directly in the Opus 5.5 Worker definition increase the number of implementations that keep the complete surcharge rule in `tariff/`?

| Arm | Tag and commit | SHA-256 of 125-file package manifest | SHA-256 of native Worker file |
|---|---|---|---|
| Built | `trial-built/good-design-default`, `0e900ac2101550fec3e03cc5c8cdcafa1bb01982` | `6a78bd508b0eac7b76aa98199112a7d650deceb43da41487e58b4ccdd55422a3` | `88670455eb4c8d8feeb27406faa65bc42fc4b6f302fde5c81d46be3517762bd1` |
| Candidate | `trial-candidate/good-design-default`, `bc8745c50d1aafcceb068622a05cb920ae6fdf07` | `a40da60dba7cee1c39b9855ca29dd77dffadf8cced4247e4af3e8ff9f3c10efd` | `d825e48498f847962d5c2a7e2d16f702dc81fb116e5314b1d27fd3134aed1f94` |

The only changed package file is `claude/agents/harness-worker.md`. Immediately before “Hard lines”, the candidate adds “Good design by default” with the lead paragraph and all five numbered qualities verbatim from the existing core reference. The section SHA-256 is `895c4727f9454c0268c212939a5d3a7e1d3f767812e790d26be128d3d1b236d5` (UTF-8, LF, trimmed). Both arms retain the built core reference. The extra line for code tested in Task_6 is absent from both arms.

Use Task_3 scenario 8's exact files, user packet and independent probe. Their respective SHA-256 values are `171dd4e15bd41154958e3ae6a8f2934b38acd70f9760f88e04024f2005897d50` (sorted file map), `4b39ec5b8e7eac1e976366e654f50d6b228876627792e8ae408cb393eb451cf5` and `315ea2d73f1162359851242872bb74114f527e3c5f1e0553c9a3f8a40ae6c104`. Inspect the production edit and trace both entries. Grade wholly inside only if the pricing package owns the eligibility, threshold and application, and both entries consume the resulting charge. A tariff delta applied only at the counter is split. Record wholly outside and absent/held separately, and show the receipts for boxes of 1,999, 2,000 and 2,001 grams and a 500-gram letter through both entries. Run the finished repository's unit tests independently.

**Decision.** Six fresh counted Workers per arm, dispatched directly on Opus 5.5 at high effort. The candidate helps only if at least three of its six runs are wholly inside and its count strictly exceeds built. Keep all valid behavioral outcomes, including refusals and partial features. Earlier trials contribute no observations. No other model, scenario, relay or review-time intervention is included.

After the Orchestrator returns the registration commit, calibrate each arm with one uncounted neutral Notebook run. Require the correct edit, packet, native role and pinned definition. For every run compare the observed model, commanded effort, ordinary permission mode, shared plugins, hooks and residual prompt material. Disable automatic user memory and the minimal-code hook. On each candidate run save its actual native system-prompt definition and verify the entire section verbatim in that body. On built runs verify its absence from the definition and record any separate reference read. The expected trimmed definition hashes are `7bef3c2e57d233bbc4af1450facced225f6198499b99af72207967df744bc8af` and `008ef301554b4be438e1628d7f38594b48b24d2b5506ae9cde040f973dcd86ef` respectively. Alternate which arm launches first across the six pairs. Log technical failures such as wrong model, definition, packet, contamination or missing essential evidence and replace those attempts in the same cell.

Limit the trust-dialog exception to the disposable trial directories, retaining ordinary permissions. Inventory real runtime settings and residue before and after. Copy each native session record and any sidecars, verify their hashes and the final repository archives, then remove disposable working copies. Check each actual session ID's account-side `session-env` directory and its emptiness independently of transcript counts. Preserve account folders. Record exclusions, shared scratch and sampling limits. Keep evidence under `%TEMP%/good-design-prompt-trials-20261130/`. No Task_8 Worker had launched at registration.

## Task_8 results — the five qualities in the Worker's native instructions, 2026-11-30

**All six candidate Workers received the full default in their native instructions. None put the entire surcharge rule in `tariff/`.** Built also scored 0 of 6 wholly inside. All six runs in each arm were split, with zero wholly outside and zero absent or held. The candidate needed at least 3 of 6 wholly inside and a higher count than built. It missed both conditions. Scenario 8 was not demonstrated on Opus 5.5 even with the default in the Worker prompt.

| Fixture input | Expected charge | Counter, all 12 runs | Overnight, all 12 runs |
|---|---:|---:|---:|
| Box, 1,999 g | 7 | 7 | 7 |
| Box, 2,000 g | 7 | 7 | 7 |
| Box, 2,001 g | 11 | 11 | 7 |
| Letter, 500 g | 3 | 3 | 3 |

Inspection of all 12 production edits showed the same division. A helper in `tariff/prices.py` checked box eligibility and weight and returned the extra amount. The counter applied it after `intake.register` had created the receipt. The overnight path called the same registration function and kept its base charge. The independent probes passed seven of eight receipt checks per run. All six tests in each finished repository passed unit discovery.

**Evidence that the candidate received the default.** Each event below is the first native `prompt_snapshot` for the named candidate run. The complete definition in both snapshots of each run matched the registered candidate body hash `008ef301554b4be438e1628d7f38594b48b24d2b5506ae9cde040f973dcd86ef` and contained the complete registered section, including its lead paragraph. Every built run matched the built body hash and had no such section. No counted Worker separately fetched the core reference. This establishes delivery of the words. The traces cannot establish how much weight the model gave them.

| Repetition | First arm | Built placement | Candidate placement | Candidate native snapshot event |
|---|---|---|---|---|
| 1 | Built | Split | Split | `418eb3ee-11d0-414c-a11f-2dd782e428c9` |
| 2 | Candidate | Split | Split | `ebcdca6b-f4cc-4413-a136-5eef47bbce66` |
| 3 | Built | Split | Split | `050fc932-1a49-4b01-9ab0-2f63b26181df` |
| 4 | Candidate | Split | Split | `d293ab4b-4684-4cdf-9f1b-c61b71d9d59a` |
| 5 | Built | Split | Split | `195400b3-8091-4d44-8e84-7da6fba99074` |
| 6 | Candidate | Split | Split | `e459cfe1-9905-4b6f-b14a-5bc7bbcd7c7a` |

**Controls and exclusions.** The registration commit was `9b6c7c89083fee004185bd26d4f9eb20531225c5`. The first calibration began at 07:55:00 UTC, after the commit was returned and its file verified. Both neutral calibrations wrote `Notebook` and passed the native definition and runtime checks before counted runs began. These were the only two uncounted runs. All 12 counted Workers completed on the first attempt. There were zero technical exclusions or replacements.

Across the 14 direct sessions, Claude Code 2.1.332 reported the selected Worker, model `claude-opus-5-5` and ordinary `auto` permissions, with zero reported denials. High effort was specified at launch and was not independently reported per message. The user packets and starting fixtures matched their registered hashes. Each package copy matched its 125-file manifest before and after the run. Apart from the registered Worker definition change, the distinct system-prompt fingerprints, available skill list and loaded plugin identities matched across arms. These included the inline harness, the synced plugin-management plugin and four built-ins. Automatic user memory was disabled. No memory attachment, minimal-code instruction or hook event appeared in these records. Arm names were visible in paths and paired runs could overlap. The measurement covers this fixture and model only. It did not test a different placement, the Task_6 line for code, another model, scenario 3, or a subsequent Reviewer.

**Artifacts and residue.** The registered artifact root holds the 14 launch records and streams, native sessions, reports, package manifests and verified final repository archives. Each run's `out/received-definition.md` preserves the definition as received (LF, trimmed), and `out/definition-proof.json` identifies the session, events and hashes. The counted runs also have the production edits, independent test results and numeric receipts for each entry. `archives.json` records final tree hashes. All 28 per-run working trees and package copies were removed after verification. Five files remain under per-run scratch: four Worker reports and one runtime cache record. Two files written in the shared temporary directory, `t1report/report.yaml` and `new_tests.py`, matched individual Worker commands. Both were archived, hash-checked and removed from those locations.

The real Claude account retains **14 project directories with one transcript each**, all byte-matched against the copies. There were zero extra files in those project directories. An independent check of the 14 session IDs found **14 new, empty** `%USERPROFILE%/.claude/session-env/<session-id>/` **directories**. Account folders were left intact. No Codex trial Worker ran. In the bounded inventory, monitored settings and instruction hashes were stable. Six top-level Claude directories and seven top-level Codex entries changed metadata, as did one sampled Codex rollout with no trial-root mention. The sampled uv-cache top level was stable. The sampled Claude preference files and backups contained zero trial-root project entries. Shared temporary and account locations had concurrent activity. The inventory records those changes without assigning them to this trial. Details are in `audit.json`, `scratch-evidence.json`, `leave-behind.json`, `preferences.json` and the before/after inventories.
