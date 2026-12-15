# CyberAlchemy Lab product thesis

[Lab product](README.md) · [Documentation](../../docs/lab/README.md) · [Original thesis record](../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/artifacts/product-thesis.json)

**A team should be able to pick up work after a handoff and still know what was decided, why, and who can change it.** The Lab tests whether keeping that information together in the repository saves more effort than it costs to maintain.

## Who has this problem?

Repository owners, researchers and engineering teams share work with people and AI agents who come and go. A ticket may describe a change, a test may show that it works, and a conversation may mention approval. When those disagree, the next person has to reconstruct the decision.

## What would change?

Imagine a customer reports missing rows in a data export. A new agent joins the investigation after the original session ends.

| The next person asks | What the Lab should let them find |
| --- | --- |
| Which rows count as missing? | The agreed meaning of a complete export and the scope it covers. |
| How do we know any rows are missing? | The comparison, the inputs it used and the observations it supports. |
| May the agent repair customer data? | The assigned task, its limits and who can authorize a repair. |
| Can we close the incident? | The repair result and the owner's decision about closure. |

The [incident walkthrough](../../docs/lab/tutorials/incident-walkthrough.md) develops this fictional example. For a real repository example, [trace the decision behind this thesis](../../docs/lab/quickstart.md).

## How the Lab is meant to help

- **Keep the handoff durable.** Store decisions and evidence in project records so the next session can start without the previous chat.
- **Make each connection explicit.** A test can support a claim about a result. An owner decision records what was approved and for which version.
- **Limit what an agent receives.** Give each session the context relevant to its task. Permission to act must be established separately. People retain responsibility for consequential decisions.

## What would change our minds?

The [original hypothesis](../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/artifacts/product-thesis.json) is **untested**. Two useful checks are whether a new participant can find the applicable decision and whether a fresh agent can resume within the assigned limits.

Revisit the approach if people still cannot find the controlling record, if maintaining the links adds work without improving decisions, or if a simpler method gives the same traceability.

## What has been decided?

[Decision 0071](../../docs/decisions/0071-cyberalchemy-lab-operational-foundation-admission/DECISION.md) admitted the exact thesis record as part of the operational foundation. Its [admission entry](../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/artifact-instance-admission.json) records that decision. The thesis itself remains a **draft**. Product value still needs evidence.

This page explains that record. For its context, read the [intent](../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/artifacts/intent.json), [product](../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/artifacts/product.json) and [capability](../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/artifacts/product-capability.json). For the general term, see [what a product thesis means](../../docs/lab/reference/records/def-cal-definition-product-thesis.md).
