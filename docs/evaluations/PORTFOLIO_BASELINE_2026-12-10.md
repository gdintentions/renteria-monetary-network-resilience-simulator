# Portfolio bounded simulation baseline — 2026-12-10

**22 completed GitHub Actions workflows succeeded across all nine repositories.** The seven nested portfolio components have bounded coverage, with JEV limited to its current policy gate. The evidence package retained 32 job logs and 28 artifact ZIPs whose SHA-256 digests matched GitHub's recorded digests. This is an execution baseline, not a measured general-accuracy score or a production-readiness certification.

## Repository coverage

| Project | Bounded status | Verified checks | Evidence access |
|---|---|---|---|
| Governed RAG | SYNTHETIC_PASS | 157 tests passed in each Python 3.11/3.12 job; dependency audit and container smoke passed. The separate loopback drill passed 16/16 checks and 40/40 bounded synthetic requests. | Private receipts retained for authorized review. |
| Polyglot Relay | SYNTHETIC_PASS | 4 Node tests passed; build and dependency audit passed; 4 bounded engineering checks passed. | Private receipts retained for authorized review. |
| Governed RAG demo | SYNTHETIC_PASS | 6 tests passed; 4 bounded recovery/process checks passed. | Private receipts retained for authorized review. |
| Governed RAG comparison lab | SYNTHETIC_PASS | 6 tests passed; 4 bounded recovery/process checks passed. | Private receipts retained for authorized review. |
| Monetary Network Resilience Simulator | SYNTHETIC_PASS | 47 root tests passed. The seven-target bounded engineering matrix passed four process/replay/restore checks per target. | Public receipts below. |
| Context Atlas | SYNTHETIC_PASS | 15 unit tests, 8 bounded checks and 7 browser checks passed. | Private receipts retained for authorized review. |
| Local Model Workbench | SYNTHETIC_PASS | 16 unit tests, 8 bounded checks and 4 browser checks passed. | Private receipts retained for authorized review. |
| Notes Evidence RAG | SYNTHETIC_PASS | 15 unit tests, 8 bounded checks and 7 browser checks passed. | Private receipts retained for authorized review. |
| Personal Assistant Ledger | SYNTHETIC_PASS | 19 unit tests, 8 bounded checks and 6 browser checks passed. | Private receipts retained for authorized review. |

## Nested project coverage

| Component | Verified scope | Remaining limit |
|---|---|---|
| [EvidenceWeave](../../portfolio_projects/renteria-evidenceweave/README.md) | Passed shared source-lifecycle checks and bounded engineering checks. | Independent conflict/answer-support judgments remain open. |
| [SourceGate](../../portfolio_projects/renteria-sourcegate/README.md) | Passed shared source-lifecycle, Python/browser reliability and bounded engineering checks. | Independent missing-evidence and policy-admission evaluation remains open. |
| [TraceLens](../../portfolio_projects/renteria-tracelens/README.md) | Passed shared source-lifecycle, Python/browser reliability and bounded engineering checks. | Independent retrieval/claim-support validation remains open. |
| [ContinuityRouter](../../portfolio_projects/renteria-continuity-router/README.md) | Passed Python/browser reliability and bounded engineering checks. | Representative host/operator failover and acceptance targets remain open. |
| [ArgusLoop](../../portfolio_projects/renteria-argusloop/README.md) | Passed four bounded process/replay/restore checks; the preserved controlled policy report passed 21/21 cases. | Dry-run policy behavior only; no real desktop, vision or external-account actions were tested. |
| [QRCN](../../portfolio_projects/qrcn/README.md) | 9 tests passed per Python version (3.11 and 3.12), with six recorded scenario outputs; bounded engineering checks also passed. | This classical protocol simulation is not quantum-hardware or real network validation. |
| [JEV Routed GenAI Support Desk](../../portfolio_projects/jev-routed-genai-support-desk/README.md) | The current policy_gate.py component is exercised by the shared source-lifecycle walkthrough, including stale, withdrawn and wrong-account evidence cases. | Full historical support-desk implementation recovery and end-to-end evaluation remain open; a component pass does not establish the whole app. |

## Public receipts and exact scope

Measured public source revision: `96ce4745f4bb4be46ee17cdb9891c7f143585641`. The later documentation and runner configuration update is not the measured revision of these receipts.

| Run | Workflow | Attempt | Conclusion |
|---|---|---|---|
| [48734918517](https://github.com/gdintentions/renteria-monetary-network-resilience-simulator/actions/runs/48734918517) | `qrcn-tests.yml` | 1 | success |
| [48734919581](https://github.com/gdintentions/renteria-monetary-network-resilience-simulator/actions/runs/48734919581) | `source-lifecycle.yml` | 1 | success |
| [48734929824](https://github.com/gdintentions/renteria-monetary-network-resilience-simulator/actions/runs/48734929824) | `reliability-projects.yml` | 1 | success |
| [47611941574](https://github.com/gdintentions/renteria-monetary-network-resilience-simulator/actions/runs/47611941574) | `bounded-engineering.yml` | 2 | success |
| [47611941502](https://github.com/gdintentions/renteria-monetary-network-resilience-simulator/actions/runs/47611941502) | `demo-tests.yml` | 2 | success |

- Root demo tests: **47 passed**, followed by compilation checks.
- Bounded engineering: **four process/replay/restore checks per each of seven targets**; ArgusLoop's retained controlled policy report includes **21/21 cases**. No real desktop/account actions were executed.
- QRCN: **9 tests per Python version** (3.11/3.12) and six scenario outputs: normal acceptance, tamper rejection, stale-tag rejection, primary-outage alternate route, all-routes unavailable and lost-ack retry/duplicate handling.
- Source lifecycle: **63 tests and 17/17 walkthrough checks per Python version**, including current JEV policy-gate cases.
- Reliability: **62 Python tests and 42 browser checks per environment**. These cover TraceLens, ContinuityRouter, SourceGate and shared integration behavior.

Public artifact records:

- Run 48734918517: `qrcn-scenario-evidence` — sha256:cd995faa467007a75409bdff4540c8af168409814d4b64da755ea0be17f84d26
- Run 48734919581: `source-lifecycle-python-3.12` — sha256:fcb63ca2f59d19e0444782a23133f2bfdc5f8f3550f237245e67bfdd8e45cdd1
- Run 48734919581: `source-lifecycle-python-3.11` — sha256:39d5e988198ce6f0582967f01f0a699ba145e661a852cd08fbdadc0d65fe4fc0
- Run 48734929824: `reliability-acceptance-python-3.12` — sha256:9ed5cf21fd5a6751e73b48fbba9082255ecdce126f119799ac69f32438eb7853
- Run 48734929824: `reliability-acceptance-python-3.11` — sha256:39857f65b7049de63dda126ad06c940b8e8a2e17169438b48cb2f6ee31d54613
- Run 47611941574: `engineering-continuity-router` — sha256:8bf0c7bb73833f665ae2ccbe2f3c5f0772a449c295bdc8a38ce4467a8153f3dd
- Run 47611941574: `engineering-tracelens` — sha256:d12c3a8a624091860c961d04aaeb6f8ef9440258e3b651969f02cc16fef1d319
- Run 47611941574: `engineering-qrcn` — sha256:facc0cd88b233c7ee8a6810f7a4dd3d1c7a72280294a730104f45f7f5a619565
- Run 47611941574: `engineering-evidenceweave` — sha256:a5ccccb6930d3fc261653204342e55d2a98037e3c9ce9e7cb3cacd9dc4e6445f
- Run 47611941574: `engineering-argusloop` — sha256:6def3992c5f8a8f93455e87e1cd1d2a3c5dc38ad12ba829008bc3b6f387466ec
- Run 47611941574: `engineering-monetary-simulator` — sha256:83dbae462f7ff65326aa5911469ad5026870b2287700b1119b43a5f56ab78f8b
- Run 47611941574: `engineering-sourcegate` — sha256:46de864e39f267332fa75cedd8ea15b67a3f0f828f0034da700ec08d1e3d1a37

Private source, private run links, private artifact contents and raw private logs are excluded from this public register. Authorized reviewers can use the corresponding private repository's dated evaluation record. Existing historical benchmarks and published failures remain evidence and are not replaced by these synthetic passes.

## Manual VM configuration verification

**All 10 newly dispatchable workflow runs passed across the nine repositories (17 jobs).** These rollout checks ran from 2026-12-11T08:06:29Z through 2026-12-11T08:16:51Z and are separate from the 22-workflow baseline above. They verify the new manual-launch/runner configuration against the unchanged application and test commands; they are not new independent quality studies. Browser, lifecycle and additional recovery results remain identified by their original baseline receipts.

| Project | New rollout scope | Conclusion | Receipt access |
|---|---|---|---|
| Governed RAG | 157 tests per Python 3.11/3.12 job | success | Private receipts retained for authorized review. |
| Polyglot Relay | 4 Node tests, build/audit and 4 bounded checks | success | Private receipts retained for authorized review. |
| Governed RAG demo | 6 tests | success | Private receipts retained for authorized review. |
| Governed RAG comparison lab | 6 tests | success | Private receipts retained for authorized review. |
| Monetary Network Resilience Simulator | 47 root tests plus 4 bounded checks per each of 7 matrix targets | success | [48742825757](https://github.com/gdintentions/renteria-monetary-network-resilience-simulator/actions/runs/48742825757); [48742675064](https://github.com/gdintentions/renteria-monetary-network-resilience-simulator/actions/runs/48742675064) |
| Context Atlas | 15 unit tests and 8 bounded checks | success | Private receipts retained for authorized review. |
| Local Model Workbench | 16 unit tests and 8 bounded checks; adapter/missing-runtime only | success | Private receipts retained for authorized review. |
| Notes Evidence RAG | 15 unit tests and 8 bounded checks | success | Private receipts retained for authorized review. |
| Personal Assistant Ledger | 19 unit tests and 8 bounded checks | success | Private receipts retained for authorized review. |

Private measured commits, job IDs, run URLs and logs remain in the authorized private records.

All 17 job logs report `ubuntu-24.04` (runner image `20261129.29.1`), `Contents: read`, `persist-credentials: false` and action downloads by commit SHA. The observed maximum was **2 simultaneous jobs**, within the two-job limit. Configured job timeouts remain 8–10 minutes. The new jobs use approximately **17 rounded runner-minutes**; with the earlier 33, the session estimate is **50/120**. This rounds each job's elapsed runtime up to a minute and is not a billing statement. No billing or connector permission settings were changed.

The machine-readable record includes the public rollout receipts and a safe project summary.

This verification does not close real model inference, independent answer/translation/domain accuracy, full JEV end-to-end recovery or the additional outbound-network/privilege isolation gates.

## Repeatable VM execution

Recommended backend: **standard GitHub Actions `ubuntu-24.04`**, using the existing GitHub connection. Grok coordinates dispatch and results review; its own conversational container is not the VM runner. [GitHub's runner specifications](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) document the standard Ubuntu VM labels and included usage for private repositories.

The **Demo test suite** and **Bounded engineering recovery** workflows now support manual launch: Actions → select the workflow → Run workflow → main. The eight private baseline test workflows use the same manual-launch pattern. The configuration update adds explicit Ubuntu 24.04, read-only repository job permissions, checkout credential persistence disabled, verified action commit SHAs, 8–10 minute per-job timeouts and maximum matrix parallelism of two. Its manual execution was verified in the separate rollout recorded above. Ubuntu's OS label is not a frozen image digest; retain the exact runner-image version and resolved environment for each run.

Grok's authorized private-code connector access is separate from each runner's repository-scoped job token. Read-only job permissions do not remove connector access. A results-only coordinator is possible with a separate connector restriction, but the owner has selected continued authorized private-code access. Only approved summaries belong in this public portfolio.

Launch one repository at a time, keep at most two matrix jobs active, and retain actual failures. Use existing included usage and the zero-dollar incremental-charge constraint; do not add larger runners, paid model calls or change spend limits. Inspect steps before dispatching: Pages/release/auto-publishing workflows are outside this baseline launch path. The public engineering matrix covers seven targets; JEV's component is additionally covered by the existing manual source-lifecycle workflow.

## What these passes do not establish

- Passing authored fixtures and bounded synthetic drills do not establish general accuracy, independent review or production readiness.
- Repeated Python versions, related demo copies and overlapping suites are not independent samples; do not combine their counts into an accuracy percentage.
- Real local-model inference, full JEV end-to-end recovery and independently labeled domain/answer-support evaluation remain open.
- Standard hosted VMs are ephemeral execution environments. Network egress denial and removal of runner sudo privileges have not been verified; loopback binding is not outbound-network isolation.
- Independent reviewer judgments, fixed representative holdouts, real translation/model providers, monetary predictive calibration and operator acceptance still require project-specific evidence.

## Reuse the evaluation method

Freeze a source/data revision, define the expected cases before execution, run unchanged project-specific commands in the VM, preserve exit statuses and hashes, review both passes and failures, and publish a scoped summary. Reuse this procedure across projects; do not transfer one project's accuracy claims or thresholds to another domain. Define each project's success criteria and independent labels before tuning it.
