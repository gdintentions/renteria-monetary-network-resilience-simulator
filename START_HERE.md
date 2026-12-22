# Renteria AI Systems Portfolio — Start Here

**Featured case study: [Governed policy Q&A — SourceGate + Governed RAG + TraceLens](docs/GOVERNED_RAG_CASE_STUDY.md).** Start here for one integrated engineering story, executable synthetic evidence, a frozen external-relevance pilot and published failures. Other projects remain supporting labs and research.


[![Portfolio](https://img.shields.io/badge/Renteria%20AI%20Systems%20Portfolio-Growing-1f3a5f?style=for-the-badge)](https://github.com/gdintentions)
[![Focus](https://img.shields.io/badge/Focus-AI%20Systems%20%7C%20Governance%20%7C%20Simulation-2f5d8c?style=for-the-badge)](https://github.com/gdintentions)
[![Recruiter](https://img.shields.io/badge/Recruiter-Public%20Evidence%20Index-2ea44f?style=for-the-badge)](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md)

A growing portfolio of working AI systems, governance controls, simulation models, local-first prototypes, and recruiter-safe demonstrations. The projects are designed to show not only what a system can do, but how its evidence, uncertainty, controls, limitations, and test results can be inspected.

**[Open the connected browser portfolio](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/portfolio.html)** · **[Try the interactive demos](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/)** · **[See the latest test results](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/portfolio.html#evidence)**

The browser portfolio uses shared navigation across the showcase, case study and specialist labs. Each demo leads back to this project guide and to its scoped evidence.

- [Portfolio validation matrix — external benchmarks, failures, next engineering responses](docs/VALIDATION_MATRIX.md)
- **[Source update and withdrawal tutorial — November 29, 2026](docs/SOURCE_LIFECYCLE_TUTORIAL.md)** — runnable source-version checks across SourceGate, TraceLens, EvidenceWeave and an offline JEV approval guard, with a Governed RAG companion and recorded synthetic results.
- **[November 2, 2026 portfolio engineering work log — Governed RAG NLI comparison and monetary stress-test plan](docs/PORTFOLIO_WORK_LOG_2026-11-02.md)**
- [Portfolio evidence review and test results](EVIDENCE_REVIEW_2026-09-25.md)
- [Public recruiter snapshots for private-source projects](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md)
- **[Current portfolio evidence and open questions — December 21, 2026](docs/CURRENT_EVIDENCE_2026-12-21.md)** — 15 systems including the new [HumanityLoop research pilot](portfolio_projects/humanityloop/README.md), plus two related demo variants.
- **[Preserved evidence register — December 18, 2026](docs/CURRENT_EVIDENCE_2026-12-18.md)** — prior inventory, recruiter-profile change, retained execution evidence, independent-review counts and next dependency.
- **[Preserved evidence and acceptance-gate snapshot — November 20, 2026](docs/CURRENT_EVIDENCE_2026-11-20.md)** — 14 systems plus two related RAG demo variants; measured results, current audit status, and mainline versus draft boundaries for that date.
- [Preserved November 7 evidence register](docs/CURRENT_EVIDENCE_2026-11-07.md) — historical inventory and results for that date.
- [Live browser demo-safe showcase](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/)
- **[Recruiter source guide: four inspected public projects, actual code, tests, demos and safety boundaries](PUBLIC_SOURCE_GUIDE.md)**
- [Runnable demo-safe source showcase](demo_safe/README.md)


## Current VM evidence — 2026-12-10

**22 successful workflows across all nine repositories**, with bounded coverage for the seven nested components. [Verified counts, public receipts, limitations and VM launch instructions](docs/evaluations/PORTFOLIO_BASELINE_2026-12-10.md). This successor register updates older execution-status statements while preserving historical evaluations and failures.

GitHub Actions standard Ubuntu 24.04 is the selected VM backend. Baseline workflows now support manual launch. Real local-model inference, full JEV end-to-end recovery and independent domain/answer-support validation remain open. Passing synthetic checks do not establish general accuracy or production readiness.

## Portfolio thesis

The portfolio is organized around five recurring questions:

1. **Can the system produce useful output?**
2. **Can the evidence behind that output be inspected?**
3. **Can risk and uncertainty be measured instead of hidden?**
4. **Can the system be stress-tested under changing conditions?**
5. **Can the architecture be extended without discarding its governance layer?**

That design philosophy connects document intelligence, multilingual interaction, local-model experimentation, personal knowledge systems, task-state machines, agent safety, network analysis, and scenario simulation.

## How the projects fit together

```mermaid
flowchart LR
    A[Governed RAG Core] --> B[Governed RAG Demo]
    A --> C[Recruiter Demo v2]
    A --> D[Notes Evidence RAG]
    E[Polyglot Relay] --> F[Governed Interaction]
    G[Context Atlas] --> H[Explainable Knowledge]
    I[Local Model Workbench] --> J[Model Experimentation]
    K[Personal Assistant Ledger] --> L[State + Approval Controls]
    M[ArgusLoop] --> N[Governed Agent Execution]
    O[EvidenceWeave] --> P[Evidence Intelligence]
    Q[Monetary Resilience Simulator] --> R[Simulation + Resilience]

    B --> S[Evidence + Governance]
    C --> S
    D --> S
    F --> S
    H --> T[Inspectable Local Systems]
    J --> T
    L --> T
    N --> U[Governed Agents]
    P --> U

    S --> V[AI Systems Portfolio]
    T --> V
    U --> V
    R --> V
```

## Project map

| Project | Access | Portfolio role | What it demonstrates |
|---|---|---|---|
| **Monetary Network Resilience Simulator** | Public source | Scenario modeling & resilience | Monte Carlo simulation, settlement-network agents, network graphs, illustrative calibration inputs, uncertainty bands |
| **Enterprise AI Chatbot — Governed RAG** | [Public miniature source](demo_safe/governed-rag/demo.py) · [Browser demo](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/#governed-rag) · [snapshot](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md#enterprise-ai-chatbot--governed-rag) · [Guardrails lab](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/guardrails-lab/) · private source | Governance & evidence foundation | TF-IDF/cosine retrieval, citations, heuristic confidence, safe/review/block routing, FastAPI, human review |
| **Governed RAG Demo** | [Safe demo](demo_safe/governed-rag/README.md) · [snapshot](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md#governed-rag-demo) · private source | Recruiter-safe operational demo | Compact policy Q&A, evidence ranking, abstention, governance simulation |
| **Governed RAG Recruiter Demo v2** | [Safe demo](demo_safe/governed-rag-model-lab/README.md) · [snapshot](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md#governed-rag-recruiter-demo-v2) · private source | Retrieval evaluation lab | Jaccard, TF-IDF, trigram and hybrid retrieval; MRR, Hit@3, robustness tests |
| **JEV-Routed GenAI Support Desk** | [Browser demo](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/jev-support-desk/) · [Public specification](portfolio_projects/jev-routed-genai-support-desk/README.md) | Governed support operations | Offline synthetic prototype for typed ticket routing, evidence-bound drafts, clarification, and agent review. Live-provider, independent, and organizational validation remain open. |
| **HumanityLoop Research** | [Public audit and tests](portfolio_projects/humanityloop/README.md) · private 3D lab | Responsible AI simulation | A transit assistant matched policy on 96% of test rows yet missed 6 of 12 required gate openings. Recalculate both measures. |
| **Renteria Polyglot Relay** | [Safe demo](demo_safe/polyglot-relay/README.md) · [snapshot](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md#renteria-polyglot-relay) · private source | Governed multilingual interaction | Voice/text workflows, accessibility, risk/quality routing, transcript observability |
| **Renteria Context Atlas** | [Safe demo](demo_safe/context-atlas/README.md) · [snapshot](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md#renteria-context-atlas) · private source | Explainable knowledge mapping | Wikilinks, broken-link visibility, lexical graph suggestions, source hashes |
| **Renteria Local Model Workbench** | [Safe demo](demo_safe/local-model-workbench/README.md) · [snapshot](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md#renteria-local-model-workbench) · private source | Local-model experimentation | Ollama model comparison, runtime/error ledger, opt-in experiment storage |
| **Renteria Notes Evidence RAG** | [Safe demo](demo_safe/notes-evidence-rag/README.md) · [snapshot](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md#renteria-notes-evidence-rag) · private source | Source-first local Q&A | Line-level excerpts, content hashes, abstention, citation-ID gating |
| **Renteria Personal Assistant Ledger** | [Safe demo](demo_safe/personal-assistant-ledger/README.md) · [snapshot](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md#renteria-personal-assistant-ledger) · private source | Memory & task governance | Editable memory, reminder state machine, approval states, audit trail |
| **Renteria ArgusLoop** | [Public source](portfolio_projects/renteria-argusloop/README.md) | Governed vision-driven automation | Typed computer-use actions, policy gating, normalized coordinates, audit logs, dry-run safeguards |
| **Renteria EvidenceWeave** | [Public source](portfolio_projects/renteria-evidenceweave/README.md) | Multimodal evidence intelligence | Provenance records, conflict detection, cross-modal agreement, explainable integrity scoring |
| **Renteria TraceLens** | [Browser demo](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/reliability/#tracelens) · [Public source](portfolio_projects/renteria-tracelens/README.md) | Retrieval diagnosis & evaluation | Stage-specific misses, judge disagreement, top-k replay |
| **Renteria ContinuityRouter** | [Browser demo](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/reliability/#continuity-router) · [Public source](portfolio_projects/renteria-continuity-router/README.md) | AI infrastructure & resilience | Authorized failover, request deadlines, circuit recovery |
| **Renteria SourceGate** | [Browser demo](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/reliability/#sourcegate) · [Public source](portfolio_projects/renteria-sourcegate/README.md) | Corrective retrieval & evidence governance | Source allowlists, expiry, fact coverage, conflict abstention |

## QRCN — Dedicated project archive and development record

- **[Open the QRCN project folder](QRCN/README.md)** — central access point for Phase 1–4 architecture, code, tests, results, failure reports, open gates, and research branches.
- **[QRCN complete development history](QRCN/PROJECT_RECORD.md)** — chronology, verified test evidence, historical limitations, and next experiments.

## November 2, 2026 — QRCN transaction-integrity research miniature

- **[QRCN — Quantum-Resilient Clearing Network](portfolio_projects/qrcn/README.md)** — runnable standard-library Python simulator of per-hop HMAC integrity, key-epoch changes, replay rejection, node outage failover and a one-process settlement journal. **No actual QKD/PQC, distributed consensus or production payment capability.**
- [Interactive QRCN browser demonstration](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/qrcn/) — synthetic transaction attack and recovery scenarios, explicitly independent of the Python backend.
- [QRCN tests and known failure gates](portfolio_projects/qrcn/docs/VALIDATION.md)

## Recommended recruiter review path — 10 minutes

1. **Read the [integrated Governed RAG case study](docs/GOVERNED_RAG_CASE_STUDY.md).** Follow SourceGate admission, the actual extractive engine, TraceLens observations and the held draft.
2. **Inspect the evidence.** Compare 32/32 synthetic workflow checks with the frozen external-relevance pilot: 26/117 relevant citations and 0/4 strict abstentions. Read the limitations and next gate before interpreting the numbers.
3. **Try the [public browser miniature](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/#governed-rag).** Its simulated review is separate from the Python integration and authenticated service.
4. **Explore supporting labs selectively.** TraceLens and SourceGate are components of the lead case study. JEV is an extension; the Monetary Simulator, EvidenceWeave and other projects retain their own research evidence and open gates.

## Shared engineering standards

Across the portfolio, projects increasingly follow the same standards:

- separation between core logic and recruiter-facing presentation
- deterministic or seeded simulations where reproducibility matters
- explicit formulas and model assumptions
- source/evidence visibility instead of opaque confidence claims
- safe/review/block, approval-state, or equivalent governance controls where relevant
- automated tests and GitHub Actions CI
- recruiter-safe sample data and public evidence summaries
- architecture diagrams and runtime screenshots where practical
- honest limitations and model boundaries
- extensible interfaces for future providers, models, datasets, and agents
- no claim of production readiness solely from synthetic or unit-test evidence

## Evidence standard

A green test suite establishes only that the checked-in tests passed for the checked-in code. Synthetic benchmarks establish behavior on their fixtures, not external accuracy. Heuristic confidence values are not described as calibrated probabilities unless calibration has actually been performed. Local security controls are documented as prototype controls rather than production authentication.

That distinction is deliberate: the portfolio is intended to demonstrate engineering judgment as well as implementation.

## Growing portfolio direction

This is intentionally not a static collection of finished artifacts. Each project is a foundation for follow-on work. New projects can reuse the same patterns—evaluation, governance, uncertainty, simulation, observability, resilience, and recruiter-safe demonstration—while exploring new technical questions.

The long-term direction is to make the portfolio progressively more connected: individual applications become reusable components, reusable components become system patterns, and those patterns become larger AI operations and governance architectures.

## Public entry points

- [Monetary Network Resilience Simulator](https://github.com/gdintentions/renteria-monetary-network-resilience-simulator)
- [Runnable demo-safe showcase](demo_safe/README.md)
- [Recruiter snapshots for private-source projects](docs/PORTFOLIO_PROJECT_SNAPSHOTS.md)
- [Renteria ArgusLoop](portfolio_projects/renteria-argusloop/README.md)
- [Renteria EvidenceWeave](portfolio_projects/renteria-evidenceweave/README.md)

Private source repositories remain private unless explicitly released. The public evidence index is the recruiter-safe view of those projects.

## Production rollout and release gates

[Shared completion model and project-specific remaining gates](docs/PRODUCTION_ROLLOUT.md) records the Governed RAG hardening baseline without converting prototype or benchmark results into production certification.



## Portfolio engineering update — November 6, 2026

[Runtime-specific bounded checks, recovery evidence, and independent-review handoff](docs/PORTFOLIO_ENGINEERING_2026-11-06.md) cover the 14 components beyond Governed RAG. Synthetic engineering results do not close independent validation or production gates.


Next phase: [personal technical ownership, independent validation, and organizational acceptance queue](docs/VALIDATION_NEXT_SESSION_2026-11-06.md). These gates remain open; the first ownership exercise awaits the participant’s explanation.

