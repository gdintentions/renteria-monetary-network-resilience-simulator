# Renteria EvidenceWeave

> Conflict-aware multimodal evidence intelligence with explainable provenance scoring.

EvidenceWeave turns document content into an inspectable claim ledger. It preserves whether evidence
came from text, a chart, table, equation, or image; connects claims to their exact source blocks;
detects competing values; and scores answer integrity without hiding the inputs behind one opaque
confidence number.

This is a ground-up portfolio product inspired by multimodal GraphRAG architecture. Its original
contribution is a **provenance-first conflict layer** and the transparent **Evidence Integrity Score**.


## Current bounded VM evidence — 2026-12-10

Passed shared source-lifecycle checks and bounded engineering checks. Independent conflict/answer-support judgments remain open.

[Portfolio run receipts, precise scope and VM launch instructions](../../docs/evaluations/PORTFOLIO_BASELINE_2026-12-10.md). The shared workflow counts overlap across components and Python versions; they are not independent accuracy samples.

## Product thesis

Most document-chat systems optimize for a fluent answer. EvidenceWeave optimizes for a defensible
answer—or an explicit abstention when the record does not support one.

## What makes it different

- typed provenance records for text, tables, charts, equations, and images (sample fixtures)
- claim ledger connecting every answer statement to evidence blocks
- rule-based competing-value detection in the synthetic demo
- explainable integrity score with positive and negative components
- configured source reliability, freshness, extraction-confidence, and modality fields; weights are illustrative
- deterministic, key-free recruiter demonstration
- modular contracts for later vision, parsing, embedding, and LLM adapters
- tests, model card, equations, architecture, CI, and responsible-use limits

## Architecture

```mermaid
flowchart LR
    D[Multimodal documents] --> B[Typed evidence blocks]
    B --> C[Claims + provenance]
    C --> G[Evidence graph]
    G --> R[Query retrieval]
    R --> K[Conflict analysis]
    K --> E[Integrity score]
    E --> A[Audited answer]
```

## Evidence Integrity Score

```text
EIS = σ(1.50S + 1.20G + 1.10X + 1.00R + 0.60F - 1.80K - 0.90A - 1.40)
```

`S` semantic relevance, `G` graph support, `X` cross-modal agreement, `R` source reliability,
`F` freshness, `K` contradiction, and `A` ambiguity. See [the equations](docs/equations.md).

## Run the app

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"
python -m pytest
streamlit run app.py
```

The bundled dataset is synthetic and requires no API key. Ask about the selected embedding model or
its accuracy; the dashboard will surface the intentionally planted `0.91` versus `0.88` conflict.

## Repository structure

```text
app.py                         Streamlit recruiter demo
src/evidenceweave/             evidence graph, scoring, pipeline, demo data
tests/                         deterministic unit tests
docs/                          architecture, equations, model card
data/demo_manifest.json        synthetic-data disclosure
.github/workflows/ci.yml       automated quality checks
```

## Production evolution

1. Add MinerU or equivalent typed-layout parsing behind an adapter.
2. Add a vision-description adapter that preserves image hashes and prompts.
3. Add dense embeddings while retaining deterministic lexical fallback.
4. Add LLM claim extraction constrained by a typed schema.
5. Calibrate the Evidence Integrity Score on labeled contradictions and citations.
6. Add signed evidence manifests and document-version lineage.

## Responsible-use boundary

This application supports human review. It does not establish truth and must not make autonomous
medical, legal, employment, credit, insurance, policing, or financial decisions.

## License

MIT.


## Evidence and user validation status

The sample conflict is planted in a synthetic fixture. The score weights are design choices, not a calibrated probability of truth. The intended user is an analyst checking conflicting claims in a document set. Before claiming production value, test with independently labeled documents and analysts, measuring citation accuracy, missed contradictions, false alerts, and time to resolve a claim.


## External labeled conflict evaluation

EvidenceWeave now runs against **ConflictQA COMP/TripleConf**, using the benchmark's positive-only counterpart as a non-conflict control and its conflicting-triple version as the known-conflict case.

Measured results across **430 paired items**:

- precision: **0.9773**
- recall: **0.4000**
- F1: **0.5677**
- true positives: **172**
- false positives: **4**
- true negatives: **426**
- missed known conflicts: **258**

Every failure ID is published in [the ConflictQA evaluation report](docs/CONFLICTQA_EXTERNAL_EVAL.md), with machine-readable results in `artifacts/conflictqa-external-eval.json`.

The result is revealing: the current exact subject/predicate graph rule is highly precise when it flags a conflict, but it misses many benchmark conflicts that are indirect, multi-hop, or structurally different. This test evaluates conflict surfacing **after structured triples are normalized into claims**; it does not evaluate free-text contradiction extraction or LLM reasoning.

**What the failures tell us to build next:** distinguish legitimate multi-valued relations from mutually exclusive facts, add relation/entity normalization, add multi-hop conflict reasoning, then add a separate text-level contradiction layer.



## Current policy snapshots November 29 2026

The [source lifecycle tutorial](../../docs/SOURCE_LIFECYCLE_TUTORIAL.md) adds
`EvidenceWeave.from_policy_registry`. It builds a fresh graph from eligible
source versions and authored claims under an explicit shared subject. Rebuilding
after a revision removes historical versions from current conflict comparisons.
Disagreements between distinct current sources remain visible. Rebuild at every
new query/cutoff; this constructor is a snapshot, not a live subscription or
authority resolver. Published external evaluation results remain unchanged.

The shared local walkthrough passed 17 synthetic checks, and 63 affected project
and lifecycle tests passed on Python 3.12.14. Read the tutorial for evidence and
limits.
