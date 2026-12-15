# How the Lab products work together

[Documentation home](README.md) · [Product directory](../../workspaces/products/README.md) · [Trace the code](tutorials/trace-product-connections.md)

A customer reports missing rows in an export. An investigator confirms the gap, then goes offline. **What does the next person or agent need before they can continue?**

They need the exact meaning of *complete*, the evidence from the investigation, the work still open and the limits of their assignment. The Lab is designed to keep those things available across handoffs. Its products address different parts of that problem.

## Follow one handoff

The [Define example](how-to/use-define.md) contains five expected identifiers and four observed ones. The comparison finds that `row-5` is missing. Try changing the question from “Which row is missing?” to “Can I repair it?” The files that answered the first question cannot answer the second.

| Question | Where to look | What to bring to the handoff |
| --- | --- | --- |
| What did complete mean here? | [Define](how-to/use-define.md) | The account, filters, snapshot and expected identifiers. |
| How can I trace a claim to its basis? | [Ontology](../../workspaces/products/ontology/docs/README.md) | The connected records, the direction of their relationship and the versions it concerns. |
| What has the owner decided? | [Lab project records](quickstart.md) | The exact decision and its scope. An observed gap alone leaves repair and closure open. |
| Who can act? | [People and Teams](../../workspaces/products/people-and-teams/docs/README.md) | The assignment and the permission needed for the proposed action. |
| What can a new agent reuse? | [Agent Reasoning Engine (ARE)](guide/agent-reasoning-engine.md) | The objective, evidence still applicable, unresolved questions and a fresh check for the new session. |
| How could we make the check repeatable in an application? | [Craft and AlchLang](../../workspaces/products/craft/docs/guide/alchlang.md) | An explicit condition, input types, implementation profile and cases that exercise the boundary. |

Here is what a useful handoff might say.

> For account `acme` at `snapshot-42`, the supplied export of active records in region `BR` lacks `row-5`. The cause is unknown. The investigation may read the evidence. Ask the service owner before changing customer data or closing the incident.

The identifiers and limits come from the [supplied values](../../workspaces/products/define/implementation/cli/alchlang/tests/fixtures/package/inputs/incident-values.json) and [investigation boundary](../../workspaces/products/define/implementation/cli/alchlang/tests/fixtures/package/inputs/investigation-boundary.json). The handoff is an illustration. The products have separate examples, and this repository does not establish that one service automatically passes this incident through every product.

## Which connections are implemented?

This diagram shows **who uses what**. Follow an arrow from the consumer to the thing it uses. The three groups have different kinds of evidence.

```mermaid
flowchart TB
  subgraph build["Build inputs"]
    D["Define build"] -->|selects| A["AlchLang compiler"]
    D -->|selects| C["Craft Core"]
  end
  subgraph references["Read-only references"]
    B["Craft component bindings"] -->|identify| O["Ontology manifests"]
  end
  subgraph application["Connected application example"]
    S["Support"] -->|requests an answer from| R["Permissioned RAG"]
    R -->|reads the active index from| I["Knowledge ingestion"]
  end
```

| Connection | What you can verify | What would require another check |
| --- | --- | --- |
| Define → Craft | The [build script](../../workspaces/products/define/implementation/cli/alchlang/build.mjs) selects the AlchLang compiler and Core package. | Generating and running Define requires its pinned environment. |
| Craft → Ontology | [Two component references](tutorials/trace-product-connections.md#2-check-the-ontology-references) record the fingerprints of specific package manifests. | Matching manifests alone cannot establish that the services run together. |
| Support → RAG → ingestion | The [application model](../../workspaces/products/craft/implementation/cli/examples/technical-profile-source/connected-operations-example/system.alch) declares the dependencies. The [worked example](../../workspaces/products/craft/docs/guide/connected-applications.md) examines a revoked source. | A live provider, production identity and current document access each need their own verification. |
| ARE → selected context | The [ARE exercise](guide/agent-reasoning-engine.md) tests a route receipt in two different sessions. | The exercise uses ARE's own sample request. It does not import the Lab's Project State. |

**Try the [source walkthrough](tutorials/trace-product-connections.md)** to inspect the first two relationships with Python 3. For the conceptual vocabulary behind the diagram, see [the full system map](guide/system-map.md).

## What should the next agent recheck?

The same handoff can fail for two different reasons. This decision tree illustrates how to investigate them.

```mermaid
flowchart TD
  A["Resume the investigation"] --> B{"Does the context belong to this session?"}
  B -->|No| C["Request fresh context"]
  B -->|Yes| D{"Are the sources still current?"}
  D -->|No| E["Recheck the claim against the new source"]
  D -->|Yes| F["Check permission for the next action"]
```

Try the [session receipt exercise](guide/agent-reasoning-engine.md#2-compare-two-sessions) for the first question and the [changed policy exercise](guide/agent-reasoning-engine.md#4-change-the-source-behind-a-decision) for the second. Both leave the [permission check](how-to/resume-agent-work.md) to the applicable owner and policy.

## What survives when a session ends?

| Keep for later | Recheck before acting |
| --- | --- |
| Which snapshot the investigation examined | Whether that snapshot still applies to today's question |
| The observed difference and its evidence | Whether the next agent may access the same material |
| The open question about the cause | Whether the new assignment includes a repair |
| A decision for a specific version | Whether a later decision or change superseded it |

The [Lab thesis](../../product/lab/THESIS.md) puts durable project knowledge in project records. ARE can preserve explicit work state for a later step. The two serve different readers. A reviewer needs to know what the owner decided. An agent also needs to know where work stopped and which inputs it can use now.

[Resume an investigation](how-to/resume-agent-work.md) · [Try ARE locally](guide/agent-reasoning-engine.md) · [Inspect a real Lab decision](quickstart.md)
