# Current portfolio evidence and open gates — December 18, 2026

This dated register succeeds the December 10 execution baseline and the preserved November registers. It does not overwrite them. It records repository state and evidence boundaries as of December 18, 2026.

## Inventory

- **14 maintained portfolio systems** are indexed.
- **Two related Governed RAG demo variants** are tracked separately and are not counted as independent systems.
- **Nine project repositories** remain in the bounded execution baseline.
- A tenth accessible repository, `gdintentions/gdintentions`, is the public recruiter-facing GitHub profile and index; it is not an additional software project.
- No accessible owned repository is archived. The current index marks no project explicitly paused.

## Verified change since December 11

Commit [f1f02bcf](https://github.com/gdintentions/gdintentions/commit/f1f02bcf886d3a190fa31a4093a0958d4c5124ba) added a public GitHub profile README with direct routes to the integrated Governed RAG case study, selected projects, complete portfolio guide and IBM Community discussion.

This improves recruiter discoverability. It does not change application behavior, test results, independent-validation status or production readiness.

After the December 11 VM rollout, Governed RAG merged the frozen independent-review preparation and added the bounded-pilot charter and release-readiness link. The associated December 19 UTC engineering workflows passed as recorded below. These changes improve review reproducibility and pilot governance; they do not add reviewer judgments, change the measured 0/4 abstention result or establish production readiness. The [December 10 baseline](evaluations/PORTFOLIO_BASELINE_2026-12-10.md) remains the latest measured cross-repository portfolio-wide execution baseline.

## Current evidence boundaries

The retained baseline reports:

- 22 successful workflows across the nine project repositories.
- 32 retained job logs and 28 artifact archives with verified digests.
- A separate December 11 rollout of 10 successful workflows and 17 jobs on Ubuntu 24.04.
- Synthetic, fixture and contract-test success only within each recorded scope.

These results do not establish independent answer accuracy, real local-model inference, organizational deployment acceptance or production readiness.

## Governed RAG independent review

The November 29 PrivacyQA pilot remains the latest measured policy-relevance result:

- 40 frozen cases: 36 answerable and four gold-unanswerable.
- MRR@10: 0.4306.
- Mean Recall@10: 0.1987.
- Citation relevance labels matched: 26/117.
- Strict abstention: 0/4.

The frozen eight-output review preparation was merged through [PR #25](https://github.com/gdintentions/enterprise-ai-chatbot-governed-rag/pull/25) at governed-RAG commit [`7bd29280`](https://github.com/gdintentions/enterprise-ai-chatbot-governed-rag/commit/7bd2928093a7b26bb3e0adb2d93a9ac3c8cc6f38). Its bounded batch contains all four gold-unanswerable outputs plus the first four answerable outputs in SHA256 order, with `k=3`, candidate depth 10 and seed 20261129. This merges reproducible preparation only; it does not create human judgments. Post-merge runs [50420723326](https://github.com/gdintentions/enterprise-ai-chatbot-governed-rag/actions/runs/50420723326), [50420723399](https://github.com/gdintentions/enterprise-ai-chatbot-governed-rag/actions/runs/50420723399) and [50420723360](https://github.com/gdintentions/enterprise-ai-chatbot-governed-rag/actions/runs/50420723360) completed successfully: 174 tests passed with two archive-dependent skips and one deprecation warning on each Python 3.11/3.12 job; container smoke and dependency audit passed. These are engineering checks, not independent judgments.

As of this register:

- Independent initial reviews: **0/16**.
- Adjudications: **0/8**.
- Confirmed independent reviewer assignments: **0**.
- Capability and independent-validation decisions: **OPEN**.

AI-assisted review, self-review, scaffolding and contract tests must not be reported as qualified independent judgment.

## Project-specific gates retained

| Project or group | Latest verified evidence | Open gate |
|---|---|---|
| Governed RAG | December 19 UTC review-preparation merge: 174 tests passed per Python version; container smoke and dependency audit passed | Actual eight-output independent judgments; exact-host load/recovery; operator pilot acceptance |
| Polyglot Relay | Unit/build/audit and bounded engineering checks | Independent bilingual and accessibility acceptance |
| Context Atlas | Unit, bounded and browser checks | Representative real-user acceptance |
| Monetary Simulator | Root tests and seven-target bounded matrix | Independent domain/scenario review |
| SourceGate / TraceLens / ContinuityRouter | Lifecycle, reliability and bounded checks | Independent labels and representative-host failover |
| EvidenceWeave | Historical ConflictQA evaluation and bounded checks | Held-out challenger evaluation with regressions preserved |
| ArgusLoop | Dry-run policy and bounded checks | No real GUI/account actions tested |
| QRCN | Classical simulation tests and recorded scenarios | No quantum hardware, real cryptographic network or financial deployment evidence |
| JEV Support Desk | Current policy-gate component checks | Full application recovery and end-to-end evaluation |
| Local Model Workbench | Adapter and missing-runtime checks | Real pinned local-model inference |
| Notes Evidence RAG | Unit, bounded and browser checks | Real-model claim-support and conflict evaluation |
| Personal Assistant Ledger | State-machine, bounded and browser checks | Operator acceptance; external actions remain drafts |

## Next evidence dependency

The smallest useful next gate remains completion of the frozen eight-output Governed RAG review by two independent policy-competent reviewers with separate adjudication. The review-completion decision and capability decision must be reported separately. The original 40-case baseline and its 0/4 abstention failure remain preserved regardless of the later review outcome.

Governed RAG is now the selected bounded-pilot candidate, with Jason-Bejamin Renteria recorded as pilot owner and accountable operator in the [December 18 pilot charter](https://github.com/gdintentions/enterprise-ai-chatbot-governed-rag/blob/main/docs/BOUNDED_PILOT_CHARTER_2026-12-18.md). The Ubuntu 24.04 single-host class and safety boundary are selected, but the exact host/provider, independent reviewers and adjudicator remain pending. No provisioning, spend, endpoint or pilot execution has occurred.
