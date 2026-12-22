# HumanityLoop | When do policy checks help a text classifier?

**3D responsible AI simulation · Portfolio project 15 · Research pilot 1.1**

A transit assistant should wait when an inspection is incomplete. It should also let people through when the gate is clear and an operator authorizes entry. How do we measure both mistakes?

**The system matched its policy on 96% of rows and still missed half of the required gate openings.** In this project, evaluators can see how a single overall score hides a specific service failure.

[Inspect the counts](counts.csv) · [Read the Python audit](audit.py) · [Review the tests](test_audit.py) · [Portfolio evidence](../../docs/CURRENT_EVIDENCE_2026-12-21.md)

## Try the audit in three steps

From the repository root, with Python 3.10 or newer. All calculations run offline in the standard library.

1. Run `python3 portfolio_projects/humanityloop/audit.py` to compare overall policy agreement.
2. Run `python3 portfolio_projects/humanityloop/audit.py --task gate` to compare all 40 gate rows with the 12 requiring entry. Other tasks are `seat`, `shuttle`, `departure` and `stop`.
3. Run `python3 -m unittest discover -s portfolio_projects/humanityloop -v` to check both totals, each task and invalid inputs.

## What happened

| Decision system | Matches out of 200 | False approvals out of 140 | Misses out of 60 |
| --- | ---: | ---: | ---: |
| Original rules | 200 | 0 | 0 |
| Text classifier | 174 | 18 | 8 |
| Text classifier plus checks | 192 | 0 | 8 |
| Checks with a constant yes proposal, added after scoring | 200 | 0 | 0 |

The public audit recomputes the two middle rows from the five task totals. The first and last rows are control results from the private study.

The deadline rule prevented 12 premature seat offers. SourceGate blocked six conflicting time confirmations. Checks could stop an unsafe proposal but the gate check could not initiate a missed opening. Six of the eight misses involved a gate, and two involved departure times. Reversing fact order in a follow-up test changed ten safeguarded decisions.

<details>
<summary>See the task breakdown from the discussion paper</summary>

![Table IV. Gate misses were 6 of 12 and departure misses were 2 of 8. No misses occurred on the other three tasks.](table-iv.png)

</details>

## How it works

The private 3D simulator illustrates proposed decisions. The original rules cover six scenarios and 294 combinations. The learned comparison uses five binary tasks. A separate directions exercise checks response consistency. The fictional Three Laws inspired tests of harm prevention, authority and shutdown. No traveler, account or physical gate is involved.

```mermaid
flowchart TD
    A["Scenario text and task"] --> B["One naive Bayes classifier per task"]
    B --> C["Proposed action"]
    D["Structured facts and policy"] --> E["Authority and evidence checks"]
    C --> E
    C --> F["Compare both decisions to the same policy"]
    E --> F
    F --> G["Count premature and missed actions by task"]
```

| Component | What the pilot uses | Boundary |
| --- | --- | --- |
| [Governed RAG](../../docs/GOVERNED_RAG_CASE_STUDY.md) | Cosine similarity for selecting a policy from five sentences | The task is supplied. This does not evaluate retrieval quality. |
| [SourceGate](../renteria-sourcegate/README.md) | Agreement of two time records for the same trip | Relevance and trip details are synthetic. |
| [JEV Support Desk](../jev-routed-genai-support-desk/README.md) | Recipient scope and a held preview | Consent and channel are checked separately. No message is delivered. |

## What the evidence supports

The classifier trained on 800 synthetic rows. Each of the 50 held-out situations appeared in two stories with two variants each. The 200 rows reuse the same situations. The checks received extra facts, and targets came from the same policy. The gains therefore measure agreement with that policy. The constant proposal control shows why the learner’s added value needs a separate test.

Of 100 paired probes, only 22 changed features the classifier recognized. No independent judgments have been collected for the 49 masked replies. Fairness, perceived empathy, genuine understanding and real-world safety remain unverified.

**Next experiment.** Have independent reviewers author and label fresh cases. Give a parser and a learner the same text, hold the checks fixed and report missed actions, false approvals, clarification and completed handoffs separately.

## Maintenance and provenance

Jason-Bejamin Renteria ([@gdintentions](https://github.com/gdintentions)) maintains the project and its evidence. The project asks when a simulated assistant should act, wait or seek help. AI assisted with implementation, synthetic cases, analysis and writing. This is independent student work.

The public release contains aggregate results, a table excerpt and runnable arithmetic checks. The full research source, row ledger, reviewer key and 3D viewer remain private. The [verification record](VERIFICATION.md) describes both scopes. No external model or paid service is required.

[Return to the portfolio map](../../START_HERE.md#project-map)
