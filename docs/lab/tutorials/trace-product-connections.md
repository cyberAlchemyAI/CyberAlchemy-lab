# Trace two product connections in the repository

[Architecture overview](../architecture.md) · [Walkthroughs](README.md)

A product name in a diagram can mean several things. In this walkthrough you will find one **build dependency** and two **read-only references**. All three are visible on GitHub. The optional check needs Python 3 and a repository checkout.

## 1. Follow Define into Craft

Start with [Define's source selection](../../../workspaces/products/define/implementation/cli/alchlang/sources.json). It names `define.alch` as the primary file, lists additional modules and selects `Define.ExecuteEntry`.

In [define.alch](../../../workspaces/products/define/implementation/cli/alchlang/define.alch), search for `entry Define.ExecuteEntry`. It invokes `Define.Execute` and requires `define.author`. The business source tells us what the operation is called and what access it requires. To find out how the application gets built, open [build.mjs](../../../workspaces/products/define/implementation/cli/alchlang/build.mjs).

| Search for | What it tells you |
| --- | --- |
| `implementationRoot as craftRoot` | The builder locates Craft through [its source bindings](../../../workspaces/products/craft/implementation/source-bindings.mjs). |
| `imported-toolchain-identity-mismatch` | The builder checks the names and versions of [AlchLang](../../../workspaces/products/craft/implementation/alchlang/package.json) and [Core](../../../workspaces/products/craft/implementation/cli/package.json). |
| `generic-composition-cli.js` | The builder passes the source files, selected profile and Entry to the generator. |
| `ALCHLANG_DOMAINSPEC_PACKAGE_ROOT` | The generator is pointed at the selected Core package. |

This answers a practical question. If the build reports a toolchain identity mismatch, first compare the selected package versions with those the builder expects. Editing the business Rule would leave that mismatch in place.

## 2. Check the Ontology references

Craft also records references to two components in the Ontology workspace. Read the `access` and `copy_files` fields in each binding. The original path strings predate the current workspace layout. Compare the recorded fingerprints with the following files.

| Craft binding | Manifest in the Ontology workspace |
| --- | --- |
| [Lifecycle](../../../workspaces/products/craft/implementation/lab-integration/ontology-lifecycle/component.json) | [Lifecycle runtime](../../../workspaces/products/ontology/implementation/ontology-lifecycle/runtime/Cargo.toml) |
| [Source consumer](../../../workspaces/products/craft/implementation/lab-integration/ontology-source-consumer/component.json) | [Event runtime v4](../../../workspaces/products/ontology/implementation/bindings/event-runtime/v4/Cargo.toml) |

## 3. Reproduce the comparison

Run this in Bash from the Lab repository root. It reads the declared source files and package metadata and compares the SHA-256 fingerprints of the two Rust manifests. It performs no build or installation.

```bash
python3 - <<'PY'
from pathlib import Path
from hashlib import sha256
import json

products = Path("workspaces/products")
source = products / "define/implementation/cli/alchlang"
inputs = json.loads((source / "sources.json").read_text())
for name in [inputs["primary"], *inputs["additional"]]:
    if not (source / name).is_file():
        raise SystemExit(f"Missing Define input: {name}")
print("Define", inputs["primary"], inputs["entry"])

craft = products / "craft/implementation"
for package in ("alchlang", "cli"):
    info = json.loads((craft / package / "package.json").read_text())
    print(info["name"], info["version"])

ontology = products / "ontology/implementation"
for name, path in [
    ("ontology-lifecycle", "ontology-lifecycle/runtime/Cargo.toml"),
    ("ontology-source-consumer", "bindings/event-runtime/v4/Cargo.toml"),
]:
    binding = json.loads((craft / "lab-integration" / name / "component.json").read_text())
    if sha256((ontology / path).read_bytes()).hexdigest() != binding["manifest_sha256"]:
        raise SystemExit(f"Manifest differs for {name}")
    print(name, binding["access"], "manifest matches")
PY
```

Expected output for the documented versions follows.

```text
Define define.alch Define.ExecuteEntry
@cyberalchemy/alchlang 0.7.0-candidate.0
@domainspec-v2/cli 1.3.0
ontology-lifecycle read-only-reference manifest matches
ontology-source-consumer read-only-reference manifest matches
```

If a manifest differs, compare the selected binding, file and revision before relying on that reference. A manifest hash covers the contents of that file. It says nothing about changes to other source files or whether a runtime passed its tests.

## Where to go next

- [Try the Define example](../how-to/use-define.md) to compare a supplied export with its expected rows.
- [Inspect an application in Craft](../../../workspaces/products/craft/COMPLETE-GUIDE.md#inspect-the-source-and-selected-profiles) if you have the built tools.
- [Trace a capability to its thesis](../../../workspaces/products/ontology/docs/README.md) to see a relationship between two records instead of two software components.
