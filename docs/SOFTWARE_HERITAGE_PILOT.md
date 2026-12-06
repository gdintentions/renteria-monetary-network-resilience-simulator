# Traceable software references with a private implementation

Renteria AI Systems Portfolio · December 5, 2026 (America/Los_Angeles)

Independent portfolio prototype using Software Heritage's public API. Software Heritage is an existing Inria-led archive, publicly unveiled on June 30, 2016. This portfolio is not affiliated with, sponsored by, or endorsed by Software Heritage, Inria or UNESCO. No claim is made to have invented universal software archiving, SWHIDs, or the Software Heritage infrastructure.

[Software Heritage's original launch announcement](https://www.softwareheritage.org/2016/06/30/unveiling/) establishes that earlier work. The contribution demonstrated here is a bounded application workflow for storing and citing archive metadata within a private project.

## Engineering problem and observed result

Intended users are developers and portfolio reviewers who need to revisit technical evidence after an upstream project changes. This bounded provenance pilot retrieves Software Heritage archive metadata for three established public software projects, saves it in a local evidence store, reads it back, and returns a pinned snapshot citation.

The first live run completed **3/3 public lookups, 3/3 database save/readbacks, and 3/3 pinned citations**, using three GET requests. **17 automated pilot tests passed locally.** These are separate observations: the live run checks pointwise archive access; the tests exercise bounded egress, failure handling and evidence persistence. See the [frozen public receipt](SOFTWARE_HERITAGE_PILOT_RECEIPT_2026-12-05.json).

The connector implementation remains in private development. This public case study contains only its high-level behavior, observed results and public-source references. The working database and private implementation are excluded.

## Frozen source references

Observation time: December 5, 2026, approximately 8:58 p.m. Pacific (December 6, 04:58 UTC). These are archival observations, not a continuously updating feed.

| Public project | Archive-reported visit date (UTC) | Pinned snapshot |
|---|---|---|
| [Python](https://github.com/python/cpython) | November 28, 2026 | [8d86a0fb8b42…](https://archive.softwareheritage.org/browse/snapshot/8d86a0fb8b42e0afcc4adf4102d57859f925286d/) |
| [NumPy](https://github.com/numpy/numpy) | November 30, 2026 | [70418e38e0ee…](https://archive.softwareheritage.org/browse/snapshot/70418e38e0ee3932f26891d184e664e139dc4d00/) |
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) | December 4, 2026 | [0e1130d33822…](https://archive.softwareheritage.org/browse/snapshot/0e1130d33822544ace29f40a1793d36e4b582529/) |

The full SWHIDs and citation URLs appear in the receipt. Software Heritage reported all three visits as full. This pilot did not independently reconstruct the archived graph to recalculate these identifiers, and the snapshots need not contain the newest upstream release.

## What the pilot demonstrates

- A fixed list of three public software origins and GET-only archive requests with no request body or credential header.
- Local persistence and retrieval of origin, observation time, latest attempt, selected archived snapshot and citation.
- Explicit failure handling for redirects, bot-challenge HTML, invalid metadata, excessive response size, missing results and rate limits.
- Separate reporting of the latest failed visit and an older full snapshot when that fallback is used.
- No citation when the current lookup cannot establish a full snapshot; no silent substitution of a previously cached success after a failed refresh.
- Separate evidence storage and checks for record integrity and citation consistency.

The local database uses owner-only file permissions on the test host. Those permissions are not encryption or a security certification. Deployment access controls, encrypted storage, backups and operator acceptance need validation on a selected host.


A tested failure example used a synthetic HTTP 200 response containing an HTML bot challenge. The connector rejected it as `non_json_response` and returned no citation. This was an automated fixture, not a failure observed during the successful three-project live run.

## Portfolio relevance and review path

This work extends the portfolio's emphasis on evidence, reproducibility and observable failure. It may support future source references in Governed RAG, SourceGate, TraceLens and EvidenceWeave after bounded content and integration tests. Those integrations are not implemented by this metadata pilot.

1. Inspect the three pinned archive references and compare their identifiers with the frozen receipt.
2. Read the [integrated Governed RAG case study](GOVERNED_RAG_CASE_STUDY.md) for the existing policy-evidence workflow and its published limitations.
3. Try the [existing public browser miniature](https://gdintentions.github.io/renteria-monetary-network-resilience-simulator/#governed-rag). Its invented scenarios remain separate from this archive pilot and the authenticated service.

![Existing Governed RAG recruiter demo](screenshots/recruiter-demo.png)

*Related portfolio context: the existing Governed RAG recruiter demo. This is not a screenshot of an archive-lookup interface; the pilot is a command-line metadata workflow.*

## Open development gate

The next bounded step is to select one specific third-party file and version, review its license and relevance, verify the retrieved content, then measure ingestion and citation behavior in a separate experimental corpus. Existing policy benchmarks and independent-review gates remain open.

No private project was submitted to Software Heritage. No source file was imported, executed or used for model training. This is a standalone metadata pilot, not a live production-service integration. Archive preservation does not establish software correctness, security, relevance or license clearance.

## Author contribution and assistance

The portfolio author set the provenance, privacy and publication goals. Implementation, tests and documentation were prepared with AI assistance from ChatGPT/Codex, and the reported commands were executed in the development environment. Independent human review remains pending.

## Primary documentation

- [Software Heritage features and API](https://www.softwareheritage.org/software-heritage-features/)
- [Software Heritage API terms](https://www.softwareheritage.org/legal/api-terms-of-use/)
- [SWHID specification](https://www.swhid.org/)
