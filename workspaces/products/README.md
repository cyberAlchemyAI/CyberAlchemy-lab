# Find a product by the question you need to answer

[Repository](../../README.md) · [Lab product thesis](../../product/lab/THESIS.md) · [Lab documentation](../../docs/lab/README.md)

The Lab uses the [root workspace](../../WORKSPACE.json). Each product below has its own home. A workspace can contain a working implementation, a model or a proposal. The last column tells you what you can try.

| Question | Product | First exercise |
| --- | --- | --- |
| What does a complete export mean? | [Define](define/README.md) | [Find a missing row](../../docs/lab/how-to/use-define.md) with Python 3. |
| Why does a capability exist? | [Ontology](ontology/README.md) | [Trace a connection to the Lab thesis](ontology/docs/README.md) on GitHub or with Python 3. |
| Who can authorize a repair? | [People and Teams](people-and-teams/README.md) | [Evaluate a fictional handoff](people-and-teams/docs/README.md) using the retained model. |
| When can a dataset be published? | [Trusted Dataset Materialization](trusted-dataset-materialization/README.md) | [Review a proposed recovery scenario](trusted-dataset-materialization/docs/README.md). |
| How do we turn a business rule into software? | [Craft](craft/README.md) | [Change an AlchLang Rule](craft/docs/guide/alchlang.md) in a prepared checkout. |
| How is assessment work organized? | [Engineer Assessment](engineer-assessment/WORKSPACE.json) | [Find projects, goals and tasks](engineer-assessment/docs/CONTRIBUTING.md). |
| Where do I fix a documentation page? | [Lab website](lab-website/README.md) | [Find the source of a GitHub or website page](lab-website/docs/README.md). |

## Follow one problem across products

[Open the architecture guide](../../docs/lab/architecture.md) for a diagram of the software connections and the evidence behind each one.

Suppose a customer reports a missing export row. **Define** helps make the expected result precise. **People and Teams** helps identify the responsibilities involved. **Trusted Dataset Materialization** describes what a failed check should mean for publication. These are complementary questions. The guides use separate examples and do not assume an integrated runtime.

For an example with explicit application connections, follow [Craft's permissioned RAG walkthrough](craft/docs/guide/connected-applications.md).

## Locate a workspace

The [catalog](../../implementation/lab-workspaces/v2/catalog.json) lists the profiles selected in your checkout. Use a key from its `profiles` field. From the repository root, run the following with [Python and the runtime dependencies](../../docs/lab/runtime/quickstart.md#set-up-python).

```bash
python3 implementation/lab-runtime/lab.py workspace resolve product/craft
```

For the Lab itself, use `product/cyberalchemy-lab`. Some checkouts also include [Agent Reasoning Engine (ARE)](../../docs/lab/guide/agent-reasoning-engine.md). Look for `product/agent-reasoning-engine` before running the local receipt and recovery exercises.

[Workspace model](../../implementation/lab-workspaces/v2/README.md) · [Repository walkthrough](../../docs/lab/quickstart.md)
