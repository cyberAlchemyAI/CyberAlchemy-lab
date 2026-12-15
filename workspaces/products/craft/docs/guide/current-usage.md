# Use Craft today: application examples and source checks

Craft has working local components, but it is not yet one command that turns any idea into a finished application. Start with the behavior you want to describe, then choose the component and profile that support that behavior.

## Before you run an example

You can read the [renewal walkthrough](../../COMPLETE-GUIDE.md) and [compare the RAG cases](connected-applications.md) in a fresh checkout. Running generated code needs additional tools.

| What you have | What to do |
| --- | --- |
| Source files only | Follow the examples on GitHub. The repository excludes local dependency installations and generated build output. |
| A prepared Linux checkout with built Core and AlchLang | Run the [small Rule](alchlang.md#start-with-one-rule) directly. No full application stack is needed. |
| Matching installed CLI archives | Follow the [installed starter](../../implementation/alchlang/examples/generic-rule/README.md) in a new project. Use the versions named there. |
| A contributor build environment | Check the [launcher](../../implementation/run.mjs) and [source bindings](../../implementation/source-bindings.mjs) before rebuilding. The launcher selects its own Node runtime from a sibling `cyberAlchemy-v2` checkout. |

From the Lab root in Bash, check what is available before picking the checkout route.

```bash
node --version
impl=workspaces/products/craft/implementation
for file in alchlang/dist/generic-composition-cli.js cli/dist/index.js; do
  if test -f "$impl/$file"; then echo "Found $file"; else echo "Missing $file"; fi
done
```

Finding both files is a first check. The starter's `inspect` command checks whether the selected tools can actually read the source and profile.

### If the example stops early

- **`node: command not found`** means the Linux shell cannot find Node. Check the selected toolchain and your shell's `PATH`.
- **Missing `dist` files** mean the working source CLI or Core is unavailable. Use a prepared build or the matching installed pair.
- **`ERR_MODULE_NOT_FOUND` for `@cyberalchemy/are-model-transports`** can occur before the Customer Success test starts. The portfolio suite imports the [AI transport](../../implementation/profiles/ai/native/model/transport.mjs) even when you select one test by name. Check the configured dependencies. The smaller Rule exercise uses a separate path.
- **Output directory already exists** means the generation step needs a new destination. Keep the previous output for comparison.

## 1. Describe the decision or behavior

Write a small expected outcome before choosing a tool. In the Customer Success example, an account with 8 active seats out of 10 and two recorded activity values gets a score of 95. With no open escalation, the authored policy suggests `Renew`. Specify who owns that policy, which account edition is being reviewed, and what result should be saved. A model can check the declared structure, but it cannot decide whether this is the right policy for a real business.

Read the [plain-language concepts](../reference/concepts.md) if Product, Rule, Operation, or evidence are unfamiliar. The [capability catalog](../../product/capabilities/README.md) records what each area proposes and its limits.

## 2. Choose a supported source path

AlchLang is the language used to author the business behavior in the Customer Success application. Its `.alch` source and the selected implementation profiles have separate jobs; [AlchLang in Craft](alchlang.md) shows the exact files and a short policy excerpt.

| Path | Use it for | Read first |
| --- | --- | --- |
| Typed model (JSON graph) | Concepts, relationships, and model checks. | [Modeling capability](../../product/capabilities/modeling/README.md) |
| AlchLang application source | Supported business declarations with separately selected generation profiles. | [AlchLang overview](../../implementation/alchlang/README.md) and [generic applications](../../implementation/alchlang/docs/GENERIC-APPLICATIONS.md) |

These paths have different source formats and commands. A profile selects an implementation route for supported meaning; it does not decide business facts or make an unsupported feature work. If the capability or profile does not cover the behavior, record the gap rather than changing the intended meaning to make a check pass.

The [Customer Success business source](../../implementation/cli/examples/technical-profile-source/customer-success-example/business.alch) and [application selection](../../implementation/cli/examples/technical-profile-source/customer-success-example/example-project.json) show one concrete AlchLang path. The [Craft guide](../../COMPLETE-GUIDE.md) follows that application. The [example directory](../README.md#explore-another-application) links to Contract Workbench and ReviewDesk.

## 3. Build and check the local workspace

This is a **repository contributor workflow**. It builds and checks the relocated Craft source and ontology. It does not generate or run the Customer Success or ReviewDesk application. For the small application exercise, use the [ReviewDesk Rule starter](alchlang.md#start-with-one-rule) through either its checkout-local or installed-package path.

From the Lab repository root on the configured Linux environment, use the canonical Product path:

```sh
node workspaces/products/craft/implementation/run.mjs build
node workspaces/products/craft/implementation/run.mjs check
```

`build` prepares the imported local source. `check` runs the focused relocation and ontology checks described in the [implementation guide](../../implementation/README.md). For the wider set, `node workspaces/products/craft/implementation/run.mjs verify` writes a report and currently includes known failures and pending cases in the test derivation suite. Consult the [current report](../../work/outcomes/current-verification/broader-qualification.json) before interpreting its result.

## 4. Read the result at its actual scope

A valid source file means its declared form passed a check. Generated code needs its own verification. A local runtime test says something about the tested inputs and environment. None of these alone establishes live provider behavior, production readiness, or approval to deploy.

The [ontology application](../../ontology/application/README.md) can read the prepared native source model and produce local views. Named Craft consumer views still need their qualified reading adapter. Use the component's own CLI or API for a specific journey, and check its acceptance and exclusions before depending on the result.

[Back to the Craft overview](../README.md)

