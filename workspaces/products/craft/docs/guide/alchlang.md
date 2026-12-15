# AlchLang in Craft

[Craft guides](../README.md) · [Meta-types](meta-types.md) · [Grammar](../reference/alchlang-grammar.md) · [Syntax](../reference/alchlang-syntax.md) · [Profiles](alchlang-profiles.md)

**What should happen when a verified request is also flagged?** This example starts with a Rule that ignores the flag. You will run it, change one expression and check the difference.

AlchLang gives each part of a decision a name and a job. Craft calls the job a [meta-type](meta-types.md). A `module` gives the names a home. A `value-object` defines the shape of an input. A `rule` tests one condition. Larger examples add calculations, ordered policies, reads and writes.

## Start with one Rule

The [ReviewDesk starter](../../implementation/alchlang/examples/generic-rule/README.md) has a two-field request and one Rule. This is its complete `business.alch` source:

```alch
module ReviewDesk version 1

value-object Request:
  verified Bool
  flagged Bool

rule IsVerified:
  input request Request
  expression request.verified
```

The Rule returns `true` when `verified` is true and `false` otherwise. Changing `flagged` does not change this Rule. The example's `profile.json` selects a Node generator and exact execution limits. Its exercise runs the generated module with true, false, and malformed inputs.

### Inspect a working copy

Start at the Lab repository root in Bash on Linux. Use a [prepared Craft checkout](current-usage.md#before-you-run-an-example) with built Core and AlchLang packages. The commands below worked with Node 26.8.1 on Linux x64. Keep the same shell open for all three steps. If you have the installed archives instead, use the [package instructions](../../implementation/alchlang/examples/generic-rule/README.md).

Make a temporary copy. Keep the `contracts` directory beside the source because its limits must match the profile.

```bash
REPO="$PWD"
IMPL="$REPO/workspaces/products/craft/implementation"
CLI="$IMPL/alchlang/dist/generic-composition-cli.js"
export ALCHLANG_DOMAINSPEC_PACKAGE_ROOT="$IMPL/cli"
RUN=$(mktemp -d)
cp -R "$IMPL/alchlang/examples/generic-rule/." "$RUN/"
echo "$RUN"
node "$CLI" inspect --source "$RUN/business.alch" --profile "$RUN/profile.json" > "$RUN/inspection.json"
```

Open `inspection.json` in the directory printed above. Check `source`, `profile`, `capabilities` and `limits`. If inspection fails, resolve that error first. The inspection step produces no application.

### Generate and run the Rule

The selector `ReviewDesk.IsVerified` combines the module and Rule names. The local review label is for this teaching example. It records a local choice for the inspected input and grants no runtime permissions.

```bash
node "$CLI" generate --source "$RUN/business.alch" --profile "$RUN/profile.json" \
  --rule ReviewDesk.IsVerified --out "$RUN/generated" \
  --accept-local-review local-rule > "$RUN/generation.json"
(cd "$RUN" && node exercise.mjs generated)
```

The exercise checks three requests and rejects a string where it expected a Boolean. Pay attention to the last valid request.

```json
{"verified":true,"flagged":true,"result":true}
```

Why did that pass? Declaring a field makes it available. Only `request.verified` appears in the expression.

### Change one condition

Suppose the team decides that flagged requests should wait for review. In the **temporary copy** of `business.alch` replace the expression line with this one.

```alch
  expression request.verified and not request.flagged
```

Predict the results before regenerating.

| Verified | Flagged | Original Rule | Revised Rule |
| --- | --- | --- | --- |
| true | false | true | true |
| true | true | true | **false** |
| false | true | false | false |
| false | false | false | false |

The copied `exercise.mjs` still expects the original result. In its test cases replace `[true,true,true]` with `[true,true,false],[false,false,false]`. Each triple means `[verified, flagged, expected]`. This changes one expectation and adds the missing input combination. Keep the wrong-type check.

Inspect the changed source and generate into a new directory so you can compare both outputs.

```bash
node "$CLI" inspect --source "$RUN/business.alch" --profile "$RUN/profile.json" > "$RUN/strict-inspection.json"
node "$CLI" generate --source "$RUN/business.alch" --profile "$RUN/profile.json" \
  --rule ReviewDesk.IsVerified --out "$RUN/strict" \
  --accept-local-review local-rule > "$RUN/strict-generation.json"
(cd "$RUN" && node exercise.mjs strict)
```

The revised exercise should print four results with only the first one true. If a flagged request still passes, check that you ran `strict` and edited the copy in `$RUN`. A Boolean result by itself neither sends a notification nor creates a review task.

For a different experiment, [change the input size limit](alchlang-profiles.md#first-profile-keep-the-same-reviewdesk-rule) on a fresh copy of the original starter. That changes the implementation constraints while the original condition stays intact.

## See it in Customer Success

The [Customer Success source](../../implementation/cli/examples/technical-profile-source/customer-success-example/business.alch) declares an account snapshot, the `HealthScore` calculation, a `SuggestedAction` policy, a protected account read, and a `ReviewRenewal` operation. This is the actual policy excerpt:

```alch
policy SuggestedAction:
  input account AccountSnapshot
  result RenewalAction
  ordered-cases:
    escalated when account.openEscalations > 0 -> Support()
    underused when account.activeSeats * 2 < account.licensedSeats -> Adoption()
    otherwise -> Renewal()
```

The cases are checked in order. An open escalation selects `SupportReview`; low adoption selects `AdoptionReview`; otherwise the policy selects `Renew`. `Support`, `Adoption`, and `Renewal` are calculations declared in the same source. The policy returns a suggested action. A separate protected operation reads the stored account, checks the review request against that account, and saves a permitted human review.

## What goes in which file?

| File | Responsibility |
| --- | --- |
| [business.alch](../../implementation/cli/examples/technical-profile-source/customer-success-example/business.alch) | Business types, rules, calculations, policy, mappings, queries, operations, and protected entries. |
| [selected-profile.json](../../implementation/cli/examples/technical-profile-source/customer-success-example/contracts/selected-profile.json) | Supported application mechanisms, including the selected Node target, SQLite transaction behavior, and Auth binding. |
| [http-profile.json](../../implementation/cli/examples/technical-profile-source/customer-success-example/contracts/http-profile.json) | Checked GET and POST routes and response mappings. |
| [example-project.json](../../implementation/cli/examples/technical-profile-source/customer-success-example/example-project.json) | A readable list of the existing source and profile arguments for this example; it is not a new compiler project syntax. |

The connected example also has [business role source](../../implementation/cli/examples/technical-profile-source/customer-success-example/business-roles.alch) and [cited-context source](../../implementation/cli/examples/technical-profile-source/customer-success-example/cited-context.alch). They select existing Entry roles and map a released answer into the review context. They do not replace the business rules in `business.alch`.

[Inspect the renewal application](../../COMPLETE-GUIDE.md#inspect-the-source-and-selected-profiles) to see which Operations are reachable through its selected profiles. For a different use of the same language, [trace the policy behind a permissioned answer](connected-applications.md#read-the-decision-in-alchlang).

## From source to evidence

1. **Author:** Write the business meaning in the `.alch` source and choose profiles that explicitly support it.
2. **Check and generate:** Use the command family for that source and profile. The compiler rejects unsupported declarations or selections and produces candidate artifacts for supported ones.
3. **Exercise the result:** Run the generated application with its required Auth, storage, and other runtime inputs. Keep the exact test inputs and observations.
4. **Read the limit:** A successful source check establishes well-formed supported input. A generated module needs separate verification, and a local behavior test covers only its tested environment and inputs.

## Choose the command path

AlchLang has multiple implemented command paths. Their source and profile formats are not interchangeable. Select the path that matches your application before copying syntax or commands.

| Command path | Use it for | Detailed guide |
| --- | --- | --- |
| `alchlang-generic generate` | Generic `module ... version ...` business source and explicit capability profile. | [Installed generic examples](../../implementation/alchlang/docs/GENERIC-APPLICATIONS.md) and [Core generic guide](../../implementation/cli/docs/GENERIC-APPLICATIONS.md) |
| `alchlang profile check-source` / `compile-source` | A reusable technical profile written in AlchLang plus a JSON envelope. | [Technical profile source](../../implementation/cli/docs/TECHNICAL-PROFILE-SOURCE.md) |
| `alchlang profile generate-source` | Join a compiled technical source selection to a separately checked business application. | [Protected service example](../../implementation/cli/docs/TECHNICAL-PROFILE-SOURCE.md#use-the-generated-artifact) |
| `alchlang profile check` / `plan` / `generate` / `verify` | Declarative application or service package and checked project. | [Profile generation](../../implementation/alchlang/docs/PROFILE-GENERATION.md) |
| `alchlang business ...` | A narrower finite business-authoring path with v3 technical packages and an exact review decision. | [Business authoring tutorial](../../implementation/cli/docs/BUSINESS-AUTHORING.md) |
| `alchlang check` / `build` | Existing `application-v1` and compatibility carriers. Their `domain`/`owner` grammar differs from generic `module` source. | [Compatibility language reference](../../implementation/alchlang/docs/LANGUAGE.md) |

The installed candidate archives and the working source checkout do not necessarily expose identical features. Confirm the chosen tool pair and its `--help` output before using a source-profile or application-input command. The [AlchLang CLI overview](../../implementation/alchlang/README.md) records the installed candidate and companion.

The [Craft application guide](../../COMPLETE-GUIDE.md) follows Customer Success. [Connected applications](connected-applications.md) shows how a downstream service uses evidence from another application. The [syntax reference](../reference/alchlang-syntax.md) explains the declarations in those examples; the [profile guide](alchlang-profiles.md) starts with the ReviewDesk profile before introducing advanced profile families.
