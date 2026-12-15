# Craft

[Lab documentation](../../../docs/lab/README.md) · [Craft product thesis](product/PRODUCT-THESIS.md) · [All Craft guides](docs/README.md)

**Craft turns business decisions into software that a team can inspect and test.** You write the behavior in AlchLang, choose how to build it and check the result against examples.

## Start with the 13 backend meta-types

A **meta-type** tells Craft what a part of an application does and how it can connect to other parts. A **Rule** checks a condition. A **Calculation** produces a value. A **Policy** chooses an outcome. An **Operation** can save a change. Those distinctions let Craft catch mistakes like putting a fee calculation where a workflow needs an action.

**[Explore all 13 meta-types in one order](docs/guide/meta-types.md)** · [Read the AlchLang module grammar](docs/reference/alchlang-grammar.md) · [Choose an implementation profile](docs/guide/alchlang-profiles.md)

## See how the parts work together

Consider a renewal review. A customer uses eight of ten licensed seats. An escalation is open. Should the team recommend renewal? Can the person looking at the account save that recommendation?

Those are two separate decisions. The [renewal policy](implementation/cli/examples/technical-profile-source/customer-success-example/business.alch) sends the account to support first. The review also needs a current account, a matching recommendation, evidence, an explicit choice and permission to save it.

## Choose a starting point

| What you want to understand | Start here |
| --- | --- |
| How a business decision becomes an application | [Follow a renewal from input to saved review](COMPLETE-GUIDE.md). No setup needed to read it. |
| What AlchLang looks like | [Run a small Rule](docs/guide/alchlang.md#start-with-one-rule), then change it and test all four input combinations. |
| How applications share data safely | [Trace a cited answer from a document to a support reply](docs/guide/connected-applications.md). |
| How to choose a technical implementation | [Compare profiles and learn when to create one](docs/guide/alchlang-profiles.md). |
| How to build or check the source | [Check your setup](docs/guide/current-usage.md) and [inspect the implementation](implementation/README.md). |

## What goes where?

| Concern | Example | Where to look |
| --- | --- | --- |
| Meaning | An escalation takes priority over seat usage. | [AlchLang business source](implementation/cli/examples/technical-profile-source/customer-success-example/business.alch) |
| Implementation | The application needs a protected HTTP route and a transaction. | [Application selection](implementation/cli/examples/technical-profile-source/customer-success-example/example-project.json) |
| Running instance | A host supplies the actual identity and store. | [Local test setup](implementation/verification/portfolio-business-applications.test.mjs) |
| Evidence | A stale review should be rejected. | [Expected cases](implementation/cli/examples/technical-profile-source/customer-success-example/fixtures/business-cases.json) and the results of running them. |

The [Lab](../../../product/lab/THESIS.md) keeps the reasons, evidence and decisions behind the work. Craft applies that idea to software construction. You may see **DomainSpec** in package and command names. The [Craft thesis](product/PRODUCT-THESIS.md#product-identity) explains the naming history.

## What has been demonstrated?

Craft is in development. The [capability catalog](product/capabilities/README.md) describes proposals. The [broader verification report](work/outcomes/current-verification/broader-qualification.json) records results including failures and pending cases. A passing example covers the inputs and environment it exercised. Live integrations, production readiness and deployment require separate evidence and decisions.

## Workspace map

Use the [workspace profile](WORKSPACE.json) and [model binding](authority/workspace-model-binding.json) to find the owner of a change.

- [Product](product/README.md), [Project](project/README.md) and [Work](work/README.md) cover product direction, coordination and [current tasks](work/CURRENT.json).
- [Authority](authority/README.md), [Ontology](ontology/README.md) and [Architecture](architecture/README.md) describe contracts, meanings and design constraints.
- [Implementation](implementation/README.md) contains the [compiler](implementation/cli/README.md), [AlchLang tools](implementation/alchlang/README.md), [runtime selection](implementation/configuration/RUNTIME.json) and [local commands](implementation/run.mjs).
- [Documentation](docs/README.md) connects the examples to the language reference. The [HTML edition](COMPLETE-GUIDE.html) can be opened locally in a browser.

Shared Lab operations live at the repository root. See [source reconciliation](ontology/sources/reconciliation.json) for the reviewed source selections and [Body War](work/experiments/body-war-reference/README.md) for a separate reference application.
