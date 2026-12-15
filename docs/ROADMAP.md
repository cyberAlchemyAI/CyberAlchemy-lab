# CyberAlchemy Lab product roadmap

[Product thesis](../product/lab/THESIS.md) · [Research agenda](lab/research/README.md) · [Try the runtime](lab/runtime/quickstart.md) · [October proposal](ROADMAP-2026-10-07.md)

**Proposed priorities as of 15 December 2026.** The next product question is whether a repository owner can stop work, return in a fresh session and make the right decision from the records alone. This roadmap proposes how to test that. It sets no release date or permissions.

## Destination

A customer reports missing rows in an export. One person checks the source, records the discrepancy and leaves. A second person should be able to reproduce the finding, see what is still uncertain and determine who can authorize a repair. If a repair fails, the next investigation should benefit from that evidence.

That is the [product thesis](../product/lab/THESIS.md) in one case. Keeping records takes time. We need to measure whether a better handoff saves enough effort to justify it.

## Where we are

| Evidence you can inspect | What it establishes | What still needs work |
| --- | --- | --- |
| [Trace the thesis decision](lab/quickstart.md) | A reader can compare a real file with the exact version covered by a decision. | Check whether new readers reach the right conclusion unaided. |
| [Run the local Work example](lab/runtime/quickstart.md) | A temporary store can reject an altered proposal, accept the original and replay it in another process. | Recover a real owner's work after a restart on a configured host. |
| [Shared workflow](../implementation/lab-runtime/shared-workflow.json) and [verification report](../work/plans/shared-definitions-records-r5/REPORT.md) | A specific definitions and records workflow has checks for generation, replay and recovery. | Identify which guarantees carry over to each proposed owner task. |
| [Historical lookup experiment](lab/experiments/strattum-project-state-timeline-20261027.md) | One local experiment tested time-based selection and a denied request. | Repeat across independent cases, including changed permissions and stale evidence. |

The October plan used D75 as its baseline. Later work includes [Decision 0076](decisions/0076-shared-definitions-records-activation/DECISION.md) and the [Definition migration under Decision 0077](decisions/0077-definition-v2-canonical-migration/decision.json). The shared workflow selects 0077. For a live question, start with the [Project State lookup](../authority/project-state-transitions/current.json) and check the exact decision for that operation.

## What to do next

1. **Now — make the handoff measurable.** Choose one repository revision and an export case. Prepare the expected answer from the source records. Record which files, permissions and tools the next person gets. Use the [reader worksheet](lab/research/worksheet.md) to find navigation problems early.
2. **Next — repeat on an owner’s installation.** Close the first session, start a new one and recover the state. Repeat with a changed source or expired permission. Keep the failed attempts, recovery steps and elapsed time. Stop if the second session relies on private notes or takes an unauthorized action.
3. **Then — try a second case.** Test whether a reviewed lesson helps another investigator, including a case where its assumptions no longer hold. Compare total authoring and investigation time with a plain handoff using the [study record](lab/research/study-record.md).

The reader study can begin independently. The [owner pilot](../product/lab/release-candidates/v1/PRODUCT-ACCEPTANCE.md#three-owner-journeys) requires a person responsible for a real repository.

## Five milestones

The labels follow the [integrated plan](plans/0009-lab-integrated-roadmap/PLAN.md). Each row describes the evidence to seek before moving on. Work on later milestones can provide useful examples without closing earlier ones.

| Milestone | Outcome | Evidence to advance |
| --- | --- | --- |
| **L0 · Foundation and controlled proof** | Reviewers can identify the exact scope of a decision. | Reconcile the [foundation](decisions/0071-cyberalchemy-lab-operational-foundation-admission/DECISION.md) and [v1 runtime](decisions/0075-lab-operational-runtime-v1-admission/DECISION.md) decisions with the versions under test. |
| **L1 · Repeatable real local operation** | An owner can stop and resume safely. | Reproduce an authorized change, refusal, retry, restart and recovery on the selected installation. Record what persists and what expires. |
| **L2 · Integrated work and learning** | A later task can use an earlier result and detect when it no longer applies. | Trace one failure through review to a later outcome. Include a case where reuse would be wrong. |
| **L3 · Coherent ontology and controlled migration** | A reader can trace imported concepts to their original meaning. | For each selected input, show its origin, mapping and disposition. Expose unresolved relationships and test rollback. |
| **L4 · Usable product and stable release** | An owner can perform the three journeys below. | Evaluate the full acceptance contract, resolve gaps and obtain the release decision for the exact reviewed version. |

## What would justify v1.0.0?

The [proposed acceptance contract](../product/lab/release-candidates/v1/PRODUCT-ACCEPTANCE.md) specifies 13 conditions and 34 operations for the local candidate. It asks a human owner to complete three journeys.

- **Check a definition.** Distinguish current, historical and unapproved examples using their exact records.
- **Trace a project to its product.** Explain the value, work, decisions and connections. Flag missing links.
- **Resume after a session closes.** Reconstruct the evidence and trace a change through a failure, a lesson and a later outcome.

Record wrong answers, help needed, attempts and time alongside successes. Candidate review, observed operation and a stable release decision each require their own evidence. A migration or a passing example alone cannot establish product value.

[Six proposed product journeys](../product/lab/design/journeys/project-lifecycle.md) · [Local release criteria](../product/lab/release-candidates/v1/PRODUCT-ACCEPTANCE.md#acceptance-conditions) · [Original milestone details](ROADMAP-2026-10-07.md#five-milestones)
