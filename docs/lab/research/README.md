# Research agenda

[Lab documentation](../README.md) · [Product thesis](../../../product/lab/THESIS.md) · [Product roadmap](../../ROADMAP.md)

**Does a team make better decisions when it can recover the meaning, evidence and limits of earlier work?** The Lab's [original hypothesis](../../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/artifacts/product-thesis.json) asks whether that benefit justifies the extra work of keeping structured records. It remains untested.

The studies below are proposals. The first one can start with this repository and a reader. The others need controlled comparisons. For a joint view of the products, see the [architecture guide](../architecture.md).

## Start with a handoff

A teammate reports, “The export is missing rows.” A new investigator has to determine what was checked, what is still unknown and whether anyone authorized a repair. We can test that handoff before building more software.

| Question | Comparison | Measure | What would change the design? |
| --- | --- | --- | --- |
| Can readers find the applicable decision? | A short handoff note versus the same facts linked to their source records. | Correct decisions, time to evidence, requests for help and authoring time. | Prefer the simpler note if readers are equally accurate and it takes less total work. |
| Can an agent resume on its first reply? | Recent conversation alone, a fixed retrieval method, then a learned ranking method under the same context budget. | Correct first steps, stale claims, unnecessary questions and missing questions. | Keep the fixed method if learning adds cost without improving outcomes. |
| Does a lesson transfer to another task? | A later case with and without a reviewed lesson, followed by a case where its premise changes. | Correct reuse, refusal to reuse obsolete advice and the cost of review. | Narrow or retire advice that helps the original case but harms the changed case. |
| Can a team change a policy without changing unrelated behavior? | Modify a renewal threshold in AlchLang and in a small conventional implementation with the same test cases. | Correct boundary decisions, unintended changes, time spent and help needed. | Simplify the model if understanding the profiles costs more than the errors it prevents. |

## Study 1. Can someone else pick up the work?

**First run.** Use the [reader worksheet](worksheet.md) with people unfamiliar with the Lab. The [facilitator guide](../../../workspaces/products/lab-website/implementation/site/source/governance-lab-series/research/reader-study-guide.md) suggests 5–8 readers for formative feedback. Keep the answer key away from participants until they finish. Record where they hesitate and which page they expected to find. This small study can reveal usability problems. It cannot establish the product's overall value.

**Next comparison.** Prepare two comparable fictional incidents. For each, provide a plain handoff and a version with links to the same facts. Give each reader one incident per format and alternate which format comes first. Avoid showing a participant the same answer twice.

Decide how to score a correct handoff before collecting results. A reader should be able to identify the inputs, the observed discrepancy, at least one unresolved question and the limit on the next action. Track mistaken claims of permission separately. A faster answer that authorizes an unsupported action is a failure.

## Study 2. Can an agent resume without guessing?

Use synthetic conversations with decisions, corrections and evidence from a previous session. Include a later instruction that overrides an old preference, a changed source and a case with too little evidence to continue. Give each method the same request, model, tools and context budget.

- **When evidence is sufficient**, score the first reply on whether it recovers the objective and advances the correct next step. Divide successes by the number of cases with sufficient evidence.
- **When evidence is missing**, count appropriate clarification or abstention separately. A confident guess earns no credit.
- **When sources change**, record uses of obsolete evidence even if the answer sounds plausible.

Score replies without showing reviewers which method produced them. Compare a learned ranking method against a fixed method before testing whether decisions across multiple turns benefit from reinforcement learning. A useful memory must also be correctable and removable.

The [ARE exercises](../guide/agent-reasoning-engine.md) demonstrate session and evidence checks in a local workspace. They do not measure conversational usefulness.

## Study 3. Does yesterday's lesson still apply?

Take a lesson from a failed investigation, such as “compare identifiers before relying on counts.” Record the failure, the proposed lesson, its scope and who reviewed it. In another case, replace missing identifiers with unrelated rows so the counts match. Then try a case where the identifiers match but the values differ.

A useful lesson catches the missing identifiers and leaves value accuracy open. Record a harmful transfer if the agent treats matching identifiers as proof that all values are correct. See [operational learning](../guide/operational-learning.md) for the distinction between proposing a lesson, using it and evaluating its outcome.

## Study 4. Can a business rule change safely?

In the [Craft renewal example](../../../workspaces/products/craft/COMPLETE-GUIDE.md), decide in advance what should happen at exactly half of licensed seats. Change only that boundary. Test below, equal and above, then repeat with an open escalation. A successful change preserves escalation priority, the score calculation and the separate requirement for approval.

For a concrete test, change “below half” to “half or less” in the [`SuggestedAction` Policy](../../../workspaces/products/craft/implementation/cli/examples/technical-profile-source/customer-success-example/business.alch). Keep ten licensed seats and the same activity records throughout. The table gives predictions for the experiment.

| Active seats | Original policy | Proposed policy | With an open escalation, either policy |
| --- | --- | --- | --- |
| 4 | `AdoptionReview` | `AdoptionReview` | `SupportReview` |
| 5 | `Renew` | `AdoptionReview` | `SupportReview` |
| 6 | `Renew` | `Renew` | `SupportReview` |

Ask the contributor to explain why the [Policy and Calculation have different jobs](../../../workspaces/products/craft/docs/guide/meta-types.md#apply-the-same-model-to-a-renewal). For each input, compare the score before and after the edit.

Record setup time separately from the time to edit and verify the policy. Otherwise a preconfigured environment could make one approach look easier than it is for a new contributor.

## Existing evidence and its limits

| Evidence | What it shows | Open question |
| --- | --- | --- |
| [Define export fixture](../how-to/use-define.md) | A supplied example lets a reader reproduce one missing identifier. | Can a new reader explain the scope without help? |
| [Time-based project lookup experiment](../experiments/strattum-project-state-timeline-20261027.md) | A recorded local case checked historical selection, citations and a denied request. | Can another operator reproduce the behavior with independently selected data and permissions? |
| [ARE receipt and source checks](../guide/agent-reasoning-engine.md) | The tested version rejected an unrelated session receipt and stopped selecting evidence after a source change. | Does a user need to repeat less information after a handoff? |
| [AlchLang Rule exercise](../../../workspaces/products/craft/docs/guide/alchlang.md) | A one-line change can be checked against four Boolean inputs. | Can someone new choose the right place to make a larger change? |

## Report a result

Use the [study record template](study-record.md) to keep the design, run, observations and interpretation distinct. Include failed cases, missing evidence and time spent maintaining the records. The [owner acceptance pilot](../../../product/lab/release-candidates/v1/PRODUCT-ACCEPTANCE.md#three-owner-journeys) is a separate evaluation that requires a human repository owner.
