# Learn Craft and AlchLang

[Craft home](../README.md) · [Product thesis](../product/PRODUCT-THESIS.md) · [Lab documentation](../../../../docs/lab/README.md)

**[Start with Craft’s 13 backend meta-types](guide/meta-types.md).** Follow an order from an Entity through an Operation to an Event. See which connections Craft can check before an application runs.

**AlchLang is the language. Craft is the set of tools that checks what you wrote and builds supported applications from it.** A profile tells those tools which implementation to use. The host supplies the resources that a running application needs.

## Learn by following a decision

| Start with a question | What you will learn | Setup |
| --- | --- | --- |
| [Should this account renew?](../COMPLETE-GUIDE.md) | How a calculation, a recommendation and a saved review differ. | Read the example on GitHub. |
| [Does a verified request pass if it is flagged?](guide/alchlang.md#start-with-one-rule) | How to read, change and test a Boolean Rule. | Read the source or run it with prepared tools. |
| [Can support use a cited answer after access changes?](guide/connected-applications.md) | How application connections, permissions and source versions affect a reply. | Read the case or inspect the fixtures with Python 3. |
| [What changes if I choose a different profile?](guide/alchlang-profiles.md) | Which choices belong to a profile, the source or the running environment. | Read the comparison before trying the exercises. |

## Look something up

- [AlchLang grammar](reference/alchlang-grammar.md) gives the language rules and their source.
- [AlchLang syntax](reference/alchlang-syntax.md) covers declarations, expressions and examples for the generic application path.
- [Concepts in plain language](reference/concepts.md) explains the vocabulary.
- [Choosing a command](guide/alchlang.md#choose-the-command-path) distinguishes generic modules, profile packages and older source formats.
- [Setup and source checks](guide/current-usage.md) explains what comes with the repository and what a configured environment supplies.

## Explore another application

- [ReviewDesk](../implementation/alchlang/examples/generic-http/README.md) exposes a protected approval API.
- [Contract Workbench](../implementation/cli/examples/technical-profile-source/contract-workbench-example/README.md) compares two contract editions.
- [Connected operations](../implementation/cli/examples/technical-profile-source/connected-operations-example/README.md) links six applications through three declared dependencies.

## See where Craft fits in the Lab

[Follow Define into Craft](../../../../docs/lab/tutorials/trace-product-connections.md) to see how another product selects AlchLang and Core. The [architecture guide](../../../../docs/lab/architecture.md) distinguishes build dependencies from runtime behavior.

## Contribute or assess readiness

Start with the [implementation guide](../implementation/README.md). Compare the [proposed capabilities](../product/capabilities/README.md) with the [recorded verification results](../work/outcomes/current-verification/broader-qualification.json). Some wider checks have failed or remain pending. A fixture shows the expected behavior for one case. A test run tells you whether a particular build met it.
