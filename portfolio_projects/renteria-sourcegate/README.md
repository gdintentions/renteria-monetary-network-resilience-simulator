# Renteria SourceGate

**v0.2.0 · Python core + browser portfolio release · Corrective retrieval & governed help desks**

A corrective workflow retrieves local evidence, evaluates it, optionally invokes a search adapter for missing claims, checks source allowlists and expiry, detects conflicts in structured claims, and returns cited extracts or a review-required result.


## Current bounded VM evidence — 2026-12-10

Passed shared source-lifecycle, Python/browser reliability and bounded engineering checks. Independent missing-evidence and policy-admission evaluation remains open.

[Portfolio run receipts, precise scope and VM launch instructions](../../docs/evaluations/PORTFOLIO_BASELINE_2026-12-10.md). The shared workflow counts overlap across components and Python versions; they are not independent accuracy samples.

## Original contribution

Correction is constrained by explicit source permissions, fact coverage, expiry and conflict checks. Web fallback is opt-in. Every output excerpt retains an exact evidence ID and URL. Conflicting evidence blocks the answer rather than being blended into fluent text.

## Run

Python 3.11 or newer; standard library only. From this project directory:

```bash
python sourcegate.py --mode complete
python -m unittest discover -v
```

See [sample results](DEMO_RESULTS.json) and [executed tests](TEST_RESULTS.txt).
Tests were run in the development environment on October 10, 2026 UTC.
These are authored synthetic contract tests, not independent real-world validation.

## Architecture and formulas

Coverage = required claim keys ⊆ union of accepted evidence keys. A conflict exists when a required key has more than one distinct serialized value. Sources require HTTPS and exact hostname membership; expired evidence is rejected. All required claims must be covered without conflicts before returning extracts.

The architecture uses explicit control flow. A free-running agent is unnecessary
for these bounded tasks. Provider, evaluator and search adapters can be replaced
without moving policy decisions into prompts.

## Correction by missing claim

The CRAG tutorial's refinement step motivates a narrower fallback. When callers supply `search_missing` and permit fallback, SourceGate sends an ordered tuple of missing claim keys to that adapter. Use predefined, non-sensitive keys. The existing `search(question)` adapter remains available for integrations that use it.

If local evidence already covers the requested claims or has a conflict, the claim-based path skips fallback. Returned evidence must have web provenance and pass the existing source and expiry checks. A result outside the requested claims is excluded. A result that fills a gap and contradicts another required claim still triggers review. Accepted extracts retain their evidence IDs and URLs.

In the browser, choose **Search for the missing claim only** and run with fallback disabled, then enabled. The fictional access example already has an approver. With permission, it requests only `duration`, excludes a vendor-training result, and cites the two extracts that cover the question. This example uses a fixture adapter.

## Boundaries and next validation

The runnable demo uses invented enterprise-access policies, authored claim metadata and fixture grades. No live search, trained evaluator or generative answer model is bundled. The core accepts injected adapters; it does not prove semantic correctness of their labels or claims. Contradiction detection compares supplied structured values, not arbitrary natural language. Domain approval and expiry do not prove truth. Adapters need their own timeouts and input controls. The caller must authorize any external transfer of a question. Human verification remains necessary.

Before broader release, run independently labeled cases, record failures and
compare against a simple baseline. Live integrations and production deployment
are **not validated** by this release. The original tutorial's timing, dependency
versions, and claimed outputs are not adopted as measured results.

## Attribution

Conceptual starting point: @datasciencebrain, “Build a CRAG Help Desk That Checks Its Own Retrieval,”
from screenshots supplied by the portfolio owner. Architecture selection was also
informed by their “AI Agent Architectures — And When to Choose Which” guide.
Source creator: https://www.instagram.com/datasciencebrain/

Implementation, enterprise fixtures, interfaces, tests and documentation in this
project were written for the Renteria portfolio. This is an adaptation of established
patterns, not a claim to have invented RAG, circuit breakers or corrective retrieval.
Tutorial screenshots and original code are not redistributed here.

## Portfolio placement

This standalone project sits in `portfolio_projects/renteria-sourcegate` in the existing
public portfolio repository. It has its own manifest and tests and can later be
extracted into a separate repository. It does not alter the private Governed RAG
service. [Portfolio index](../../START_HERE.md).

## Browser release v0.2.0

[Run SourceGate in your browser](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/reliability/#sourcegate).
This executes this repository's Python core inside a Web Worker with Pyodide 0.27.7;
it is not a separate JavaScript imitation. No account, local installation or API key is required.
The hosted runtime and bundled Python are rebuilt and tested before Pages deployment.

[Project-specific completion gates](COMPLETION.md) ·
[Shared release evidence and reproduced failures](../../docs/RELIABILITY_RELEASE.md) ·
[Observed synthetic scenario outputs](../../artifacts/reliability/scenario_outputs.json).

The v0.2.0 scope is a complete, inspectable synthetic portfolio demonstration.
Independent real-world labels, live providers and production acceptance remain separate gates.


## Source version admission November 29 2026

The [source lifecycle tutorial](../../docs/SOURCE_LIFECYCLE_TUTORIAL.md) adds an
opt-in registry check to `run`. Supply `source_registry`, `as_of`, trusted
`account_scope`, and source ID/version fields on each Evidence record. The gate
rejects superseded, withdrawn, unapproved, expired or unbound evidence even when
its original expiry date is still in the future. Existing callers retain the
unversioned path. This mechanical check does not independently validate claims.

Run `python -m scripts.source_lifecycle_demo` from the repository root for the
shared 17-check synthetic walkthrough. Local verification passed 63 affected
project and lifecycle tests. Earlier evidence and remaining acceptance gates are
unchanged.
