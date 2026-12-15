# Define

[Product directory](../README.md) · [Define guides](docs/README.md) · [Product record and thesis](product/README.md)

**Define helps a team agree on what a term means before it uses that term to judge a result.** For example, an investigator needs the account, filters and source snapshot before deciding whether an export is complete.

## Start here

1. [Find the missing row](../../../docs/lab/how-to/use-define.md) in a synthetic export. This comparison uses Python 3 and the files in this repository.
2. [Prepare a definition](../../../docs/lab/how-to/prepare-definition.md) with its purpose, evidence and limits.
3. [Explore the implementation](implementation/README.md) for the CLI and review process. The CLI expects a pinned Node executable from the sibling `cyberAlchemy-v2` checkout, including for `--help`.

## How the CLI fits into the Lab

Define is maintained once, in `implementation/cli/alchlang`. The default `./define` and explicit `./define-alch` execute the same current AlchLang implementation. Package preparation, inspection, observed confirmation, materialization, reconstruction and replay use generated native policies and projections. There is no Python Define engine or predecessor CLI fallback.

Shared operations remain in the Lab: `implementation/artifact-runtime` supplies generic bounded JSON/schema, original-byte, hashing, publication and generation mechanics; `authority/artifact-types/definition/v2` owns the one Definition renderer; the existing shared Lab workspace runtime owns actual review, authorization and apply. The imported Craft 1.3.0 / AlchLang 0.7.0-candidate.0 compiler is unchanged.

Run `./define --help`, `./define doctor`, or `./define lab workspace resolve product/define`. `./define lab workspace verify` checks actual profile bindings and runtime placement. The Lab bridge forwards explicit arguments, creates no Project or Goal, installs no runtime, grants no permission, and provisions no store.

`./define example --output NEW_DIRECTORY` creates a request and source evidence for the actual User Journey Definition. Select real Project/Work context explicitly before `import-request`; the example supplies no migration Project or invented context. Then use `request`, `prepare`, `inspect`, `confirm`, `materialize`, `reconstruct`, and `show`. Outputs are candidates with no owner admission. Confirmation records the inspected package/request bindings and complete observation for durable replay.

## Compatibility and source history

Current journals use `cal.define.alch-session-event/v2` for ordinary commands and `cal.define.alch-session-event/v3` for source-bound semantic-preparation notes and the exact current source epoch. Older epochs are explicitly refused, not silently migrated. Retirement found no noncache Define journals. Portable v3 packages remain data and can be inspected/reconstructed; obsolete Pack v2 and the old standalone API/implicit Lab commands are retired.

The construction chain and coverage are recorded in `work/development/alchlang-only`: selected existing definitions, artifact contracts, business ontology projections, business/system bridge, system ontology, authored AlchLang, and generated verification. The three meanings described as unadmitted in that historical selection are now admitted current versions. See docs/CURRENT-AUTHORITY.json for exact current bodies and owner dispositions. Historical design selections retain their original as-of standing; implementation alone creates no semantic admission.

## Contributor checks

From this product directory, run the checks with the pinned Node executable. The main commands are `node implementation/cli/alchlang/verify-cli-workflow.mjs`, `node --test implementation/cli/alchlang/runtime/tests/define.test.mjs`, and the other `verify-*.mjs` drivers. Durable service/auth tests explicitly use isolated fixture credentials. Ordinary CLI execution does not use those fixtures. Latest retained proof is in `work/development/alchlang-only`.

The Define-only design is integrated through the same CLI and journal. See [semantic preparation](implementation/cli/alchlang/preparation/README.md) for Product-only sessions, context questions, catalog discovery, field contributions, selective revision, scoped readiness and observed handoff. Business rules execute from checked AlchLang selections. `verify-preparation-workflow.mjs` exercises the active workflow; `preparation/verify.mjs` separately checks the protected Entry contracts with isolated fixture credentials.
