# CyberAlchemy Lab

CyberAlchemy Lab helps people and AI agents pick up work where someone else left off. It connects the terms a team agreed on, the work it did, the evidence it gathered and the decisions its owners made.

**[Read the product thesis](product/lab/THESIS.md)** · **[Explore the documentation](docs/lab/README.md)** · **[Explore Craft](workspaces/products/craft/README.md)** · **[Trace a real decision](docs/lab/quickstart.md)**

## What does that look like?

A customer reports missing rows in a data export. Before someone changes the code, the team needs to agree on which rows belong in the export. An agent can compare those rows with the result. The owner can then review the evidence and decide whether to approve a repair.

[Follow the fictional investigation](docs/lab/tutorials/incident-walkthrough.md) or [see how the records fit together](docs/lab/guide/system-map.md). Both open directly on GitHub.

## Find your way around

| I want to… | Start here |
| --- | --- |
| Understand the product and its limits | [Thesis](product/lab/THESIS.md) · [Proposed user journeys](product/lab/design/journeys/project-lifecycle.md) · [Acceptance criteria](product/lab/release-candidates/v1/PRODUCT-ACCEPTANCE.md) |
| See how the products work together | [Architecture overview](docs/lab/architecture.md) · [Check the code connections](docs/lab/tutorials/trace-product-connections.md) · [Agent Reasoning Engine](docs/lab/guide/agent-reasoning-engine.md) |
| Learn the model | [Short introduction](docs/lab/start-here.md) · [Complete guide](docs/lab/guide/README.md) · [Reference library](docs/lab/reference/README.md) |
| Find a decision or check what applies | [Documentation map](docs/README.md) · [Current Project State](authority/project-state-transitions/current.json) |
| Work on a product | [Product workspaces](workspaces/products/README.md) · [Craft meta-types](workspaces/products/craft/docs/guide/meta-types.md) · [Application guide](workspaces/products/craft/COMPLETE-GUIDE.md) · [Define walkthrough](docs/lab/how-to/use-define.md) |
| Inspect the implementation | [Workspace model](implementation/lab-workspaces/v2/README.md) · [Runtime handbook](docs/lab/runtime/README.md) · [API contracts](docs/lab/runtime/reference/api/README.md) |

## Inspect a checkout

These read-only checks need Python 3 and `jsonschema`. Follow the [runtime setup and examples](docs/lab/runtime/quickstart.md) for an isolated environment, or run these from the repository root with the dependencies installed.

```bash
python3 implementation/lab-runtime/lab.py workspace verify
python3 implementation/lab-runtime/lab.py workspace resolve product/cyberalchemy-lab
```

The first command checks the workspace layout. The second identifies the Lab's own workspace. The [walkthrough](docs/lab/quickstart.md) shows how to read the output and verify a record against its decision.

## Repository layout

- [product/lab](product/lab/README.md) explains the Lab's design and release criteria. The Lab itself uses the [root workspace](WORKSPACE.json).
- [workspaces/products](workspaces/products/README.md) holds other products, including [Craft](workspaces/products/craft/README.md) and [Define](workspaces/products/define/README.md).
- [docs](docs/README.md) separates reader guides, owner decisions and plans. [authority](authority/) holds the formal records those guides explain.
- [implementation](implementation/) contains shared operations. The [folder map](architecture/workspace-model-mapping/FOLDER-STRUCTURE.md) and [migration report](docs/migration-plans/0009-complete-workspace-migration-20261108/REPORT.md) explain the layout.

## Research projects

The [research agenda](docs/lab/research/README.md) asks whether better handoffs, context retrieval, reusable lessons and explicit application rules justify their cost. Try the [reader worksheet](docs/lab/research/worksheet.md) or see how each study informs the [product roadmap](docs/ROADMAP.md).

- **Reinforcement Learning for Chat Context and Collaboration** studies memory retrieval, context ranking, and adaptation to how a user writes and works across chat sessions. The local project notes are in `project/chat-context-rl/README.md`.

## Status and scope

The first stable release target is **v1.0.0**. [Decision 0071](docs/decisions/0071-cyberalchemy-lab-operational-foundation-admission/DECISION.md) covers the operational foundation. [Decision 0075](docs/decisions/0075-lab-operational-runtime-v1-admission/DECISION.md) covers an exact earlier local runtime. Later changes require their own review. The [roadmap](docs/ROADMAP.md) describes proposed work.

A stable release requires accepted product and architecture boundaries, an authority model and source policy, a private/public review, deterministic checks and an owner decision for the exact release files. Preparing a candidate gives no permission to publish or deploy it.

## Working on this repository

- [Maintain the GitHub documentation](docs/lab/MAINTENANCE.md) or [build the website](workspaces/products/lab-website/implementation/site/README.md). [Deployment](workspaces/products/lab-website/implementation/site/DEPLOYMENT.md) is a separate step.
- For local search, run `python3 tooling/inventory/build_inventory.py` followed by `python3 tooling/inventory/build_content_map.py`. The [local index](.arcanum/inventory/README.md) stays outside Git.
- For layout changes, run `python3 tooling/verify_workspace_migration.py` to check ownership and shared dependencies. Keep external source identities intact. Imports from `cyberAlchemy-v2` and other sources require an explicit boundary, exact file inventory, validation and an owner decision.
