# Product workspaces

[Repository](../../README.md) · [Lab product thesis](../../product/lab/THESIS.md) · [Workspace model](../../implementation/lab-workspaces/v2/README.md)

CyberAlchemy Lab owns the [root workspace](../../WORKSPACE.json). Start here when your question is about a product that uses the Lab. Each workspace keeps its own product design, project work and implementation together.

| Product | Where to start |
| --- | --- |
| [Craft](craft/README.md) | [Follow a business decision into an application](craft/COMPLETE-GUIDE.md). |
| [Define](define/README.md) | [Prepare a meaning for owner review](../../docs/lab/how-to/use-define.md). |
| [Engineer Assessment](engineer-assessment/WORKSPACE.json) | Find the assessment workspace and its project records. |
| [Ontology](ontology/README.md) | Find the workspace for representing concepts and their connections. |
| [People and Teams](people-and-teams/README.md) | Find the workspace for participants and teams. |
| [Trusted Dataset Materialization](trusted-dataset-materialization/README.md) | Find the dataset workspace and its project records. |
| [Lab website](lab-website/implementation/site/README.md) | Build and maintain the documentation site. |

Some checkouts also include Agent Reasoning Engine (ARE) for agent tooling, the desktop companion and gateway integrations. Look for `product/agent-reasoning-engine` in the catalog before following local ARE instructions.

## Locate a workspace

The [catalog](../../implementation/lab-workspaces/v2/catalog.json) lists the profiles selected in this checkout. From the repository root, use a key from its `profiles` field.

```bash
python3 implementation/lab-runtime/lab.py workspace resolve product/craft
```

For the Lab itself, use `product/cyberalchemy-lab`. Shared operations live in the [Lab runtime](../../implementation/lab-runtime/). For help reading the results, see the [repository walkthrough](../../docs/lab/quickstart.md).
