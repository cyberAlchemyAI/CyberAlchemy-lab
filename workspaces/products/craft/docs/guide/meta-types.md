# Craft starts with meta-types

[Craft home](../../README.md) · [AlchLang starter](alchlang.md) · [Grammar](../reference/alchlang-grammar.md) · [Profiles](alchlang-profiles.md)

**What kind of thing is this, and what can it connect to?** A meta-type gives Craft an answer it can check. In an ordering system, `Order` is an **Entity**, `SubmitOrder` is an **Operation** and `OrderSubmitted` is an **Event**. They describe the thing, the action and what happened. They play different roles even though all three names refer to the same order.

This distinction is the foundation of Craft's application model. AlchLang gives you a way to write the parts down. Craft checks how they fit together. A [profile](alchlang-profiles.md) selects how a supported model becomes software.

## Read one connection

These two excerpts come from the [Commerce model](../../implementation/alchlang/examples/meta-types/model.alch), which uses the `application-v1` language profile.

```alch
operation SubmitOrder:
  input Order
  output Order
  reads Order
  writes Order
  produces OrderSubmitted
  requires EligibleOrder
```

Read it as a contract. Submitting an order requires the `EligibleOrder` Rule. The Operation declares which Entity it can read and write and which Event it can produce. The declaration itself submits nothing.

```alch
workflow SubmitFlow:
  scope intra-feature
  steps SubmitOrder, ConfirmOrder
```

What if the second step were `Fee`? The name exists and the model knows how to compute the fee. But this Workflow expects Operations, and `Fee` is a Calculation. Craft can catch the mistake before an application runs. The [formation test](../../implementation/alchlang/examples/meta-types/formation.mjs) checks this exact substitution.

## The 13 backend meta-types

Use the questions to choose a role. Every name in the last column comes from the same Commerce file. The groups follow the [definition cards](../../authority/definitions/meta-types/meta-types.md).

### Structure

| Question | Meta-type | Commerce example |
| --- | --- | --- |
| What stays the same thing as its fields change? | **Entity** | `Order` has a stable `id`. |
| What is described entirely by its contents? | **Value Object** | `Money` carries an amount. |
| Which named choices are available? | **Enum** | `Status` lists `Pending` and `Submitted`. |

### Behavior

| Question | Meta-type | Commerce example |
| --- | --- | --- |
| Is a condition satisfied? | **Rule** | `EligibleOrder` refers to an eligibility claim. |
| What value follows from the inputs? | **Calculation** | `Fee` adds five to the amount. |
| Which case applies? | **Policy** | `DispatchOrder` declares a case and a default. |
| What information should we read? | **Query** | `FindOrders` selects orders using the Rule. |
| What action can change state or produce an effect? | **Operation** | `SubmitOrder` declares a write and an Event. |
| In what order should actions run? | **Workflow** | `SubmitFlow` puts submission before confirmation. |

### Connections and lifecycle

| Question | Meta-type | Commerce example |
| --- | --- | --- |
| What can a caller request and receive? | **Interface** | `OrderApi` exposes `SubmitOrder` with request and result contracts. |
| What happened? | **Event** | `OrderSubmitted` carries an occurrence ID and an order reference. |
| How do we translate one shape into another? | **Mapping** | `OrderToMoney` copies the order amount into `Money`. |
| Which transitions are allowed? | **State Machine** | `OrderLifecycle` permits a guarded transition from pending to submitted. |

A Workflow describes a sequence of actions. A State Machine describes how the allowed next move depends on the current state. A team can need both.

The [registry](../../authority/definitions/meta-types/meta-types.yml) also records UI candidates and deferred entries. The 13 above are the active backend set. [Implementation records](../../authority/definitions/meta-types/current-implementation.json) track which versions and targets have been selected. Check the chosen profile before assuming a particular declaration can execute.

## Apply the same model to a renewal

The [Customer Success source](../../implementation/cli/examples/technical-profile-source/customer-success-example/business.alch) uses the generic `module` syntax. Its declarations look different from the `domain` syntax in Commerce. The same distinctions help you decide what to change.

| Requested change | Start with | What to keep independent |
| --- | --- | --- |
| Include new activity points in the score | `HealthScore`, a Calculation | Which action gets recommended |
| Send escalated accounts to support first | `SuggestedAction`, a Policy | The score calculation |
| Look up a saved review | `ReadRenewalReview`, a Query | Writing another review |
| Save an approved review | `ReviewRenewal`, an Operation | The caller's permission to invoke it |

An **Entry** names a callable Query or Operation and declares access requirements. For example, `ReviewRenewalEntry` requires `renewal.review`. An Entry and a technical profile each have a purpose outside the 13 backend meta-types. The [renewal walkthrough](../../COMPLETE-GUIDE.md) shows how the application combines them.

## Check the model yourself

On GitHub, compare the [source](../../implementation/alchlang/examples/meta-types/model.alch) with the expected names and roles in the [test](../../implementation/alchlang/examples/meta-types/formation.mjs). Find `Fee` and look for the test that puts it in `SubmitFlow`.

With a [prepared checkout](current-usage.md#before-you-run-an-example), built AlchLang and Craft Core, and Node.js 26.8.1 or later, run this from the Lab root in Bash.

```bash
node --input-type=module - <<'JS'
import {runFormation} from './workspaces/products/craft/implementation/alchlang/examples/meta-types/formation.mjs';
import * as craftModule from './workspaces/products/craft/implementation/cli/dist/index.js';
console.log(JSON.stringify(runFormation({craftModule}), null, 2));
JS
```

Expect `result` to be `pass`, all 13 names under `meta_types`, one positive case and seven negative cases. These checks cover how Craft builds a graph of declarations and relationships from synthetic inputs. They include an invalid identity reference, a wrong step type and a stale source digest. They leave the eligibility claim unproved. To see executable behavior, try the [Rule exercise](alchlang.md#start-with-one-rule).

[Read the module grammar](../reference/alchlang-grammar.md) · [Read the Commerce document grammar](../../implementation/alchlang/docs/LANGUAGE.md#grammar-notation-and-top-level-productions) · [Explore application connections and permissioned retrieval](connected-applications.md)
