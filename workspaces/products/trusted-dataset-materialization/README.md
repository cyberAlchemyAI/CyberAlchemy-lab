# Trusted Dataset Materialization

[All products](../README.md) · [Lab documentation](../../../docs/lab/README.md)

A reporting job stops halfway through an export. Which rows were validated, what was published, and where should a retry begin? This product proposal describes how to turn a fixed set of inputs into a dataset version with a traceable history.

## Start here

[Review a failed export and a safe retry](docs/README.md). Compare the proposed checks with the evidence in the repository.

The [product reference](product/product-source.ref.json) identifies an imported candidate. This workspace contains its design and migration evidence. The proposal does not demonstrate a running publication service.

## Workspace map

- [Product](product/README.md) describes the purpose and boundaries. [Implementation](implementation/README.md) explains what is available to run or inspect.
- [Project](project/) and [Work](work/) hold coordination and task records.
- [Authority](authority/), [Ontology](ontology/) and [Architecture](architecture/) hold local references, model material and design notes.

The [workspace profile](WORKSPACE.json) and [model binding](authority/workspace-model-binding.json) describe how this product uses shared Lab operations.
