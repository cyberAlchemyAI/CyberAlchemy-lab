# Define implementation

Start with the [example inputs and report](../../../../docs/lab/how-to/use-define.md) if you want to understand the output before building anything.

- [define](../define) forwards to [define-alch](../define-alch). Both select the [AlchLang implementation](cli/alchlang/README.md).
- [Runtime build settings](cli/alchlang/runtime/build.mjs) select the compiler and pinned Node executable. [CLI startup](cli/alchlang/runtime/cli.mjs) checks the selected runtime.
- [Semantic preparation](cli/alchlang/preparation/README.md) covers the questions and evidence behind a candidate.
- [Lab integration](../docs/INTEGRATION.md) explains how actual review and authorization are handled separately.
