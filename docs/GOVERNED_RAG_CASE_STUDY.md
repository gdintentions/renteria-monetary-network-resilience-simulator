# Featured case study: governed policy Q&A

**SourceGate + Governed RAG + TraceLens** form one engineering story: admit
current evidence, create an inspectable draft, explain its evidence path and
hold it for review. This is the lead portfolio case study. Other projects are
supporting labs and research; their records remain available in [Start Here](../START_HERE.md).

## Problem and resulting behavior

A policy assistant can retrieve familiar words from an outdated or irrelevant
source and still produce a misleading answer. The case study makes that failure
visible instead of treating a fluent draft or a passing synthetic demo as proof.

In the offline integration, a fictional vendor-access policy changes from 14 to
7 days. The new revision supplies the draft; an old revision, withdrawal,
wrong-account excerpt, missing claim or conflicting claim withholds the draft.
A question injection is blocked by the actual extractive engine. Every resulting
draft remains held. No customer action or release is connected to this exercise.

```mermaid
flowchart TD
    A[Versioned policy evidence] --> B{SourceGate admission}
    B -->|admitted excerpts| C[Governed RAG draft]
    B -->|missing or ineligible| D[Hold without draft]
    C --> E[TraceLens observations]
    E --> F[Hold for review]
```

## Components and disclosure

| Component | Responsibility | Reviewable code and boundary |
|---|---|---|
| SourceGate | Host/expiry/version admission, supplied claim coverage and conflict checks | [Public code](../portfolio_projects/renteria-sourcegate/sourcegate.py); fixture evaluator/claim metadata is not semantic truth |
| Governed RAG | Actual TF-IDF/cosine engine, extractive draft, citations and governance decisions | [Private repository](https://github.com/gdintentions/enterprise-ai-chatbot-governed-rag); optional `app/flagship.py` and `scripts/flagship_demo.py` compose the components |
| TraceLens | Diagnose observed IDs, retrieval stages and lifecycle eligibility | [Public code](../portfolio_projects/renteria-tracelens/tracelens.py); does not judge answer correctness |
| Public browser miniature | Accessible introduction to evidence and simulated review | [Try it](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/#governed-rag); separate reduced JavaScript engine, no authenticated approval |

The integration pins public companion revision
`305f509f2f2d528adbacd2bac57eae9de86731a9` and checks module hashes before import.
Only admitted excerpts enter the engine. TraceLens observes candidate bindings;
it does not repair an answer or supply missing truth. Trusted scope/time arguments
are offline inputs, not authentication. Existing service authorization and durable
review records are separate from this command-line exercise.

## Two different kinds of evidence

| Evidence | Result | What it supports |
|---|---:|---|
| Actual three-component integration, eight invented scenarios | **32 / 32 checks** | Bounded wiring and control behavior, not real-world answer quality |
| Complete private Python suite | **157 passed** locally | Regression/contract checks; CI repeats on Python 3.11 and 3.12 |
| Frozen PrivacyQA sample | **40 questions, 0 execution errors** | External sentence-relevance test of the unchanged engine component |
| Relevant emitted citations | **26 / 117 (22.2%)** | Author-provided sentence relevance, not semantic citation support |
| Strict abstention on gold-unanswerable questions | **0 / 4** | Published failure: all four received substantive extracts |
| Withheld answers on gold-answerable questions | **1 / 36** | A small descriptive measure of unnecessary withholding |
| MRR@10 / mean Recall@10 | **0.4306 / 0.1987**, 36 answerable questions | Candidate retrieval under a fixed configuration |
| Fresh independent human answer review | **Pending; 0 judgments** | Unsupported-answer rate and semantic citation support stay unknown |

[Synthetic integration receipt](../artifacts/flagship_2026-11-29/local-results.json)
· [Frozen selection](../artifacts/privacyqa_2026-11-29/frozen-manifest.json)
· [ID-only external results, including failures](../artifacts/privacyqa_2026-11-29/local-results.json)

The external pilot used the authors' PrivacyQA test split at revision
`5178ff3eaf61cbdaea03d85ff23b676b3fea451f`. Forty questions were selected by a
published SHA256 ordering before running the engine. Protocol, harness and
selection were committed before execution in private commit
`edf97024a7d1a7f2193577d73df868737ec27184`; the code/config/sample were not tuned
on these outcomes. Gold labels never entered retrieval or draft generation.

PrivacyQA's expert annotations predate and are independent of this portfolio.
They label sentence relevance, not our answers. This is **reuse of independent
annotations**, not a new independent audit. Source: Ravichander et al. (2019),
[official paper](https://aclanthology.org/D19-1500/) and
[authors' data/README](https://github.com/AbhilashaRavichander/PrivacyQA_EMNLP/tree/5178ff3eaf61cbdaea03d85ff23b676b3fea451f).
No question, policy or answer text from the dataset is published here.

## What the failures change

Lexical overlap and a confidence heuristic are insufficient evidence of an
answerable question. Holding a draft protects delivery but does not make that
draft useful. The next development experiment should improve evidence sufficiency
and citation selection, then use a separately frozen holdout; this 40-case result
must remain intact. A four-question unanswerable subset is too small for a broad
reliability claim. Historical policy snapshots do not establish current policy.

A blinded reviewer packet, complete supplied sentence candidates, blank judgment
intake and private mapping are prepared. Fresh human answer/citation judgments,
adjudication and measured reviewer effort are **not yet collected**. Conflict and
injection coverage is synthetic. Deployment/load/recovery, observed user workflow,
organization-owned validation and operator acceptance remain open gates.

## Related experiment in transit decisions

[HumanityLoop](../portfolio_projects/humanityloop/README.md) uses the public miniature’s cosine function to match a known task to a policy. Two records can match the same departure policy and disagree about the time. In the pilot, SourceGate blocked six such confirmations. This measures behavior with supplied evidence and leaves the retrieval and abstention results above unchanged.

## Reproduce or inspect

- Public component workflow: [source update and withdrawal tutorial](SOURCE_LIFECYCLE_TUTORIAL.md).
- Private source access: run `python -m scripts.flagship_demo --portfolio-root /path/to/pinned/public/checkout --json /tmp/flagship.json`.
- Private pilot: `python -m scripts.privacyqa_pilot prepare --dataset /path/to/pinned/test/file --directory /tmp/new-pilot`, then replace `prepare --dataset ...` with `run` using the same directory. See the private `docs/evaluations/PRIVACYQA_PILOT_PROTOCOL.md` for exact source hashes and definitions.
- Existing [public source guide](../PUBLIC_SOURCE_GUIDE.md) and [validation matrix](VALIDATION_MATRIX.md) retain the broader project evidence.
