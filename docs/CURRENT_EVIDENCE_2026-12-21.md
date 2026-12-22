# Portfolio evidence and open questions | December 21, 2026

[Project map](../START_HERE.md#project-map) · [Release checklist](RELEASE_GATES.json) · [Previous register](CURRENT_EVIDENCE_2026-12-18.md)

## Inventory

The portfolio tracks **15 systems**, including [HumanityLoop Research](../portfolio_projects/humanityloop/README.md) as a maintained research pilot. Two Governed RAG presentation variants share a separate gate group. There are 10 project repositories plus one profile repository. The public audit and the private HumanityLoop simulator represent one project.

The [December 10 execution baseline](evaluations/PORTFOLIO_BASELINE_2026-12-10.md) still covers nine repositories. Its 22 workflow runs and the separate December 11 rollout predate this addition. The new verification below is a local run.

## What changed

| Check | Observed | Evidence boundary |
| --- | --- | --- |
| Public audit | 6 Python tests passed | [Recalculate the paper’s task totals](../portfolio_projects/humanityloop/VERIFICATION.md) from five aggregate rows |
| Private pilot | 11 Python and 3 viewer tests passed, 8 regenerated files matched | Synthetic decisions and text-mode controls. No physical headset or external service |
| Policy comparison | 174/200 matches for text alone and 192/200 with rules and structured facts | 50 distinct situations. All 18 corrections came from five situations |
| Remaining failures | 6 missed gate openings and 2 missed departure confirmations | The checks alone matched 200/200 on complete facts. The policy also defined the targets |
| Human assessment | 0 of 49 replies independently rated | Reviewer assignment and validation remain open |

Jason-Bejamin Renteria maintains the research entry. The project is listed for inspection and further testing. All five release gates are pending. The study offers no independent finding on empathy, fairness, real-world safety or general reasoning.

## What stays open

Governed RAG remains the featured case study and bounded-pilot candidate. This release does not change any earlier project's source implementation, evaluations, pilot selection or acceptance decisions. The prior register preserves the 0/4 abstention result, 0/16 initial independent judgments and 0/8 adjudications. No new judgments are supplied here.

For HumanityLoop, collect independently written cases with a fresh labeling protocol. Compare a learner with a simple parser on identical inputs, and measure both premature approvals and withheld assistance.
