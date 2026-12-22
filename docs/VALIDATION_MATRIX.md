# Portfolio Validation Matrix

**December 21 research addition** · [HumanityLoop](../portfolio_projects/humanityloop/VERIFICATION.md) measures policy agreement in 50 synthetic situations. The eight misses, paired-test limitations and need for independent validation are tracked separately from the four historical benchmarks.

**Original benchmark table:** October 3, 2026. Evidence navigation refreshed October 27, 2026 Pacific.

The table below preserves the original benchmark rather than silently replacing historical failures. For current follow-up results, read the [October 9 report](evaluations/VALIDATION_FOLLOWUP_2026-10-09.md): Monetary covers four retrospective windows (2/4 wins against persistence), ArgusLoop has a 5/5 actual scripted GUI run with the earlier 3/5 failure retained, and EvidenceWeave normalization changed zero outcomes. For Governed RAG, the [October 14 comparison](https://github.com/gdintentions/enterprise-ai-chatbot-governed-rag/blob/main/docs/evaluations/RETRIEVAL_COMPARISON_2026-10-14.md) adds lexical fusion/reranking on the previously inspected NFCorpus set. See the [refreshed recruiter snapshot](PORTFOLIO_PROJECT_SNAPSHOTS.md#enterprise-ai-chatbot--governed-rag) for current core tests and dependency remediation. These follow-ups do not close independent production gates.

This page is the evidence index for four flagship Renteria AI Systems projects. It deliberately records failures alongside successes.

A passing test means only that the tested behavior passed under the stated conditions. External benchmark results are not converted into broader production claims.

| Project | External / controlled evaluation | Measured result | Published failure signal | What it does not prove | Next engineering response |
|---|---|---|---|---|---|
| **Governed RAG** | Zero-shot BEIR/NFCorpus held-out retrieval: 323 independently labeled queries, 3,633 documents | MRR@10 **0.4830**; nDCG@10 **0.2943**; mean Recall@10 **0.1464** | **108/323 (33.4%)** queries had no labeled relevant document in top 10 | Enterprise-policy answer accuracy, calibrated confidence, medical suitability, production RAG quality | Compare stronger lexical baselines; add hybrid semantic retrieval and reranking; repeat on unchanged labels |
| **Monetary Network Resilience Simulator** | 25-run seed/calibration sensitivity grid + BIS 2022→2025 three-currency proxy sanity check | Backtest direction accuracy **33.3% (1/3)**; MAE **1.001 pp**; BRICS leads 18/25 sensitivity runs | USD direction **FAIL**; EUR direction **FAIL**; BRICS final share range **15.83 pp** | Forecasting skill, causal economic inference, equivalence between CNY and a BRICS settlement network | Separate historical observables from scenario variables; add more historical windows/targets; parameter-identifiability analysis |
| **ArgusLoop** | 21 deterministic controls in disposable GitHub Actions VM: policy gating, coordinates, fake adapter dispatch | **21/21 PASS** | No fixed-case failures; real-GUI failure categories remain explicitly untested | Vision-planner accuracy, live desktop task completion, unexpected UI/dialog handling, consequential-action safety | Supervised disposable GUI benchmark with synthetic accounts; record task completion and false approval/block rates |
| **EvidenceWeave** | ConflictQA COMP/TripleConf structured conflict benchmark, 430 paired items | Precision **0.9773**; recall **0.4000**; F1 **0.5677** | **258 missed known conflicts**; **4 false positives** | Free-text NLI/contradiction extraction, LLM reasoning quality, production evidence adjudication | Entity/relation normalization; distinguish multi-valued facts; multi-hop conflict reasoning; text-level contradiction layer |


## Current VM evidence — 2026-12-10

**22 successful workflows across all nine repositories**, with bounded coverage for the seven nested components. [Verified counts, public receipts, limitations and VM launch instructions](evaluations/PORTFOLIO_BASELINE_2026-12-10.md). This successor register updates older execution-status statements while preserving historical evaluations and failures.

GitHub Actions standard Ubuntu 24.04 is the selected VM backend. Baseline workflows now support manual launch. Real local-model inference, full JEV end-to-end recovery and independent domain/answer-support validation remain open. Passing synthetic checks do not establish general accuracy or production readiness.

## Public failure evidence

### Governed RAG

[Full recruiter-safe NFCorpus failure report](evaluations/GOVERNED_RAG_NFCORPUS_EXTERNAL_EVAL.md)

The report contains every top-10 miss ID. It intentionally omits copied query text; the source benchmark contains the independently authored queries and relevance labels.

### Monetary Simulator

[Full sensitivity and historical proxy report](evaluations/MONETARY_VALIDATION.md)

Both wrong-direction historical proxy cases are published rather than tuned away.

### ArgusLoop

[Controlled benchmark report](../portfolio_projects/renteria-argusloop/docs/CONTROLLED_BENCHMARK.md)

The current fixed benchmark has no failures, so the report separately publishes the real-world failure categories that remain untested.

### EvidenceWeave

[Full ConflictQA report](../portfolio_projects/renteria-evidenceweave/docs/CONFLICTQA_EXTERNAL_EVAL.md)

The report publishes every false-positive and missed-conflict ID generated by the evaluation harness.

## Why these evaluations are deliberately different

The four projects solve different problems, so a single score would be misleading.

- Governed RAG is evaluated as **information retrieval** on held-out relevance judgments.
- The monetary simulator is evaluated through **sensitivity** and a narrowly defined historical proxy replay.
- ArgusLoop is evaluated first as a **control/safety state machine** in a disposable environment.
- EvidenceWeave is evaluated as **structured conflict surfacing** on externally labeled conflict cases.

The portfolio avoids turning these unlike measurements into an overall “AI score.”

## Failure-first engineering rule

When a benchmark exposes a weakness:

1. preserve the original labels and evaluation definition;
2. publish the failure IDs or categories;
3. change the model/system rather than moving the goalposts;
4. rerun the same evaluation;
5. compare the before/after metrics;
6. keep the boundary between synthetic, controlled, external, and production evidence explicit.

That process is now part of the portfolio's engineering standard.

## October 9, 2026 UTC follow-up

[Measured retrieval improvement, expanded historical comparisons, conflict-coverage audit and disposable GUI integration](evaluations/VALIDATION_FOLLOWUP_2026-10-09.md). Original evaluation results remain preserved; new regression evidence does not close independent production gates.
