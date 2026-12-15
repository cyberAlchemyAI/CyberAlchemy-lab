# CyberAlchemy Lab documentation

[Repository](../../README.md) · [Product thesis](../../product/lab/THESIS.md) · [Product workspaces](../../workspaces/products/README.md) · [All documentation](../README.md)

The Lab helps a team answer three questions when work changes hands. **What did we agree on? What evidence do we have? Who can decide what happens next?** The answers live in the repository so a new teammate or AI agent can recover them later.

## Start here

1. **[Read the Lab product thesis](../../product/lab/THESIS.md)** to understand the problem, who it affects and what would make us rethink the approach.
2. **[Trace a real decision](quickstart.md)** to see how that thesis was recorded and approved. You can follow the whole trail on GitHub.
3. **[Follow an incident](tutorials/incident-walkthrough.md)** to see how a team investigates missing rows in a customer export. This example is fictional.

## Choose a path

| I want to… | Read first | Go deeper |
| --- | --- | --- |
| Understand the vocabulary | [Start here](start-here.md) | [Compare similar terms](concepts/comparisons.md) |
| See how the products fit together | [Architecture overview](architecture.md) | [Trace two connections in the code](tutorials/trace-product-connections.md) |
| Explore the knowledge model | [Visual map](guide/system-map.md) | [Complete guide](guide/README.md) |
| Check a claim | [Read a record](how-to/read-a-record.md) | [Reference library](reference/README.md) |
| Pick up unfinished work | [Resume an agent session](how-to/resume-agent-work.md) | [Agent Reasoning Engine (ARE)](guide/agent-reasoning-engine.md) |
| Investigate a problem | [Prepare an assessment](how-to/prepare-incident-assessment.md) | [Record examples](reference/record-examples.md) |
| Agree on a term | [Prepare a definition](how-to/prepare-definition.md) | [Find the missing export row](how-to/use-define.md) |
| Inspect the runtime | [Run a local check](runtime/quickstart.md) | [Runtime handbook](runtime/README.md) · [API contracts](runtime/reference/api/README.md) |
| Understand the research | [Research agenda](research/README.md) | [Reader worksheet](research/worksheet.md) · [Study record](research/study-record.md) |
| Explore the product direction | [Product roadmap](../ROADMAP.md) | [Why a company brain?](why-a-company-brain.md) · [Eight essays](essays/README.md) |

## How the products fit together

[Follow a missing export row through a handoff](architecture.md). See what **Define** contributes to the investigation, how **Ontology** records a relationship and what **ARE** can carry into another session. Then inspect how **Craft** helps build applications from explicit rules.

### Questions you can explore across products

| Question | Follow the evidence |
| --- | --- |
| Why does a capability exist? | [Trace a real connection to the Lab thesis](../../workspaces/products/ontology/docs/README.md) in the Ontology guide. |
| Can the investigator approve a repair? | [Check membership, responsibility and authority](../../workspaces/products/people-and-teams/docs/README.md) in a fictional handoff. |
| What if the export job stops halfway? | [Review the proposed recovery rules](../../workspaces/products/trusted-dataset-materialization/docs/README.md) for a dataset. |
| Which source should I edit? | [Find the page in the website or GitHub edition](../../workspaces/products/lab-website/docs/README.md). |

### Explore Craft and AlchLang

- [Start with the 13 backend meta-types](../../workspaces/products/craft/docs/guide/meta-types.md). See why a fee calculation cannot replace a workflow step, then look up its declaration in the [AlchLang grammar](../../workspaces/products/craft/docs/reference/alchlang-grammar.md).
- [Read and change an AlchLang Rule](../../workspaces/products/craft/docs/guide/alchlang.md). Find out why a verified request can still pass when it is flagged.
- [See how application profiles work](../../workspaces/products/craft/docs/guide/alchlang-profiles.md). Change an input limit while keeping the business decision intact.
- [Follow a support answer through connected applications](../../workspaces/products/craft/docs/guide/connected-applications.md). See why permissioned RAG must check even the documents an answer leaves out of its citations.

Read [Craft's design model](craft/model.md) for the reasoning behind these tools or [browse all Craft guides](../../workspaces/products/craft/docs/README.md).

## What is current?

This guide includes a [captured reference catalog](reference/README.md) from 8 October 2026. Runtime examples identify the versions and observations they describe. For a current question, check the [Project State lookup](../../authority/project-state-transitions/current.json), [Definition index](../../authority/definitions/DEFINITIONS-INDEX.md) and [governance modules](../../authority/governance/README.md). The [roadmap](../ROADMAP.md) describes proposed work.

## Further reading

- [The company brain](company-brain.md) · [Research and culture](research-and-culture.md) · [Sources](sources.md)
- [Maintain these pages](MAINTENANCE.md) · [Import manifest](IMPORT-MANIFEST.json)
