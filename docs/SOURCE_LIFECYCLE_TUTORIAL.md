# Source lifecycle portfolio tutorial

November 29, 2026 Pacific

## Implemented exercise

This tutorial adds version admission to SourceGate, source-version observations
to TraceLens, current-policy graph construction to EvidenceWeave, and a separate
offline JEV preview guard that rechecks a policy before approval. It uses fictional
baggage policies and preserves the projects' existing results and default paths.

Local Python 3.12.14 verification passed **63 affected tests**: 41 existing project
tests, 12 shared lifecycle controls and 10 cross-project integration controls. The
walkthrough passed **17/17 synthetic checks**. See the complete
[local receipt](../artifacts/source_lifecycle_2026-11-29/local-results.json).
Its null `source_revision` identifies a local working-tree run; input hashes pin
the executed modules and fixture. CI adds receipts with actual commit IDs for
Python 3.11 and 3.12. These counts are not independent semantic validation or
production performance.

## Run and inspect

From the repository root:

```bash
python -m scripts.source_lifecycle_demo --json artifacts/source-lifecycle-run.json
python -m pytest -q tests/test_policy_lifecycle.py tests/test_source_lifecycle_integrations.py portfolio_projects/renteria-sourcegate portfolio_projects/renteria-tracelens portfolio_projects/renteria-evidenceweave/tests
```

The new paths use the standard library. The test command also requires pytest.
No live model or external data service is called. All policy amounts, identifiers,
claims, approval contexts and timestamps are authored fixtures.

## Shared source event contract

`portfolio_projects/policy_lifecycle.py` contains the bounded in-memory registry.
Events in `portfolio_projects/source_lifecycle_demo/events.json` publish a $25
fee, revise it to $40, and withdraw the policy.

| Field | Meaning |
| --- | --- |
| `event_id` | Identity for an exact idempotent replay; conflicting reuse is rejected. |
| `source_id` and `version` | Stable source identity and increasing revision number. |
| `operation` | Publication or withdrawal. A withdrawal is a new revision. |
| `received_at` | When the application received the event. |
| `effective_at` | When that version becomes applicable. |
| `account_scope` | Trusted application scope; it must not be selected by model output. |
| `approved` and `valid_until` | Admission and optional expiry controls. |
| `text` and `claims` | Source text and authored structured facts for the exercise. |

An event is eligible only after both its receipt and effective times. An expired,
unapproved, or withdrawn current version does not resurrect a previous policy.
The registry rejects lower versions, scope changes, and regressing receipt or
effective times. It detaches mutable input and output claims from stored state.
Monotonic event handling is a bounded development choice; retroactive corrections
and a general distributed ordering protocol remain future work.

## Study 1 SourceGate admission

Read Confluent pages 8 to 11. Add `source_id` and `source_version` to an Evidence
record, then call `run` with `source_registry`, `as_of`, and trusted
`account_scope`. Existing callers without a registry retain their default behavior.

The optional gate first retains the existing host, expiry, origin and text checks.
It then rejects missing version metadata, superseded or withdrawn evidence, and
out-of-scope or otherwise unavailable sources. Admitted excerpts must occur in
the current source text, and supplied claim values must match the source's
authored claim metadata. This is a mechanical binding check, not semantic proof.

Exercise: keep the Evidence expiry in 2099, revise its source to version 2, and
observe that version 1 is still rejected. Inspect the lifecycle reason instead
of relying on the document's expiry date alone.

## Study 2 TraceLens observations

Read page 11. Supply `source_versions` for each observed retrieval candidate and
call `diagnose_lifecycle(trace, registry, as_of=..., account_scope=...)`.

The new function reports whether an ineligible source was selected or used, and
retains only identifiers, versions and reason codes. It does not repair traces
or claim answer correctness. Missing, extra, or text-bearing source bindings are
rejected. Existing `diagnose`, replay and scoring behavior remains available.

Exercise: diagnose the version 1 trace at its original time and again against the
version 2 cutoff. The latter reports eligibility at the supplied cutoff; it does
not retroactively make an answer given before the revision incorrect.

## Study 3 EvidenceWeave snapshots and conflicts

Read pages 8 to 9 and 14 to 17. Use `EvidenceWeave.from_policy_registry` with an
explicit subject/applicability context, time and account scope. It constructs a
new graph from eligible versions and authored claims; sources carry versions.

Exercise: revise one source and rebuild the graph. The superseded version no
longer creates an apparent simultaneous conflict. Then add a distinct current
source with a $35 fee for the same supplied subject. Its disagreement with the
$40 source remains visible. Withdraw both sources and verify the new graph has
no evidence to support an answer.

This is an immutable point-in-time construction, not a live subscription. Rebuild
for each new query or cutoff. It does not infer applicability, extract claims or
resolve authority. Its authority/freshness scores remain heuristics.

## Study 4 JEV approval holds

Read pages 14 to 17. `portfolio_projects/jev-routed-genai-support-desk/policy_gate.py`
adds an executable offline extension to the existing specification. It does not
restore or replace the archived router, its provider adapters, or its guard.

Prepare a policy-bound preview under trusted synthetic account context. Hold it
for review. At approval, check the reviewer role and scope, current source
version, approval and expiry state, preparation time, and exact policy text.

Exercise: approve the current extract to obtain an `APPROVAL_SIMULATED` receipt.
Prepare another preview, revise or withdraw its policy, and observe
`APPROVAL_DENIED`. Try a requester role, a different account, and a tampered
preview. No path delivers a customer message, executes an action, or promises
a refund. Real authentication, durable review state, conflict integration and
claim validation for generated text remain separate work.

## Governed RAG companion

The private Governed RAG repository adds an opt-in wrapper around its existing
Python engine. It revalidates a warm answer cache against the active source
snapshot and returns a blocked abstention after withdrawal. Its separate report
records 11 synthetic walkthrough checks and the full service regression suite.
No private engine source or operational data is copied into this public change.

The registry and event fixture are mirrored in that repository. Keep both copies
in sync; the local verification compared them byte for byte.

## Evidence and remaining gates

Preserve fixture checksums, expected and observed decisions, run environment,
input hashes and failures. An in-memory replay is not a restore drill. The
exercise does not authenticate source publishers, calibrate a model, establish
independent policy accuracy, validate a selected host, or obtain operator
acceptance. Existing historical benchmark results remain unchanged.

Primary reference: Confluent, *The Developer's Guide to RAG with Data Streaming*,
2025, pages 8 to 17. [Read the ebook](https://assets.confluent.io/m/64c8de1279a46da3/original/20250121-EB-Developers_Guide_to_RAG.pdf).
These detailed tests and lifecycle rules are portfolio extensions. The guide's
100% accuracy illustration on page 17 is not an established result.
