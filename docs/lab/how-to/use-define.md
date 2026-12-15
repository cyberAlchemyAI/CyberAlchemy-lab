# Use Define to prepare a meaning for review

[Practical guides](README.md) · [Define workspace](../../../workspaces/products/define/README.md) · [Documentation home](../README.md)

**What counts as a complete export?** Two people can count the same file and disagree if they expected different accounts, filters or source versions. Define helps a team state what should count and which evidence supports that meaning.

## 1. Find the missing row

The [example request](../../../workspaces/products/define/implementation/cli/alchlang/tests/fixtures/package/request.json) describes a synthetic investigation. Open [the supplied values](../../../workspaces/products/define/implementation/cli/alchlang/tests/fixtures/package/inputs/incident-values.json) and compare the two lists. The account is `acme`, the snapshot is `snapshot-42` and the filters select active records in region `BR`.

From the Lab repository root, you can reproduce the comparison using just Python 3.

```bash
python3 - <<'PY'
from pathlib import Path
import json

case = Path("workspaces/products/define/implementation/cli/alchlang/tests/fixtures/package")
inputs = json.loads((case / "inputs/incident-values.json").read_text())
report = json.loads((case / "report.json").read_text())
missing = set(inputs["expected_ids"]) - set(inputs["observed_ids"])
print("Missing IDs", sorted(missing))
print("Assessments executed by Define", report["assessment_execution_count"])
PY
```

The comparison prints two lines.

```text
Missing IDs ['row-5']
Assessments executed by Define 0
```

The two lines answer different questions. Python compared the identifiers just now. The [stored preparation report](../../../workspaces/products/define/implementation/cli/alchlang/tests/fixtures/package/report.json) says Define checked the supplied bindings and ran zero domain assessments. The example tests missing identifiers only. Duplicate or unexpected rows would need additional checks.

## 2. State the boundary

A reviewer can now ask three concrete questions.

| Question | Answer in this example |
| --- | --- |
| What did we expect? | Every selected identifier from the specified account, snapshot and filters. |
| What did we observe? | The supplied output lacks `row-5`. The cause remains unknown. |
| What can we do next? | Investigate with the supplied evidence. Repair and closure need separate authorization. |

Read the [investigation boundary](../../../workspaces/products/define/implementation/cli/alchlang/tests/fixtures/package/inputs/investigation-boundary.json) and [prepare a definition for review](prepare-definition.md). For a discussion of who may approve a repair, see [People and Teams](../../../workspaces/products/people-and-teams/docs/README.md).

## 3. Try the CLI in a configured checkout

The [launcher](../../../workspaces/products/define/define-alch) and [runtime](../../../workspaces/products/define/implementation/cli/alchlang/runtime/build.mjs) select Node 26.12.1 from a sibling `cyberAlchemy-v2` checkout. [CLI startup](../../../workspaces/products/define/implementation/cli/alchlang/runtime/cli.mjs) checks the selected executable even for `--help`. If the sibling runtime is missing, use the file exercise above. Setting `DEFINE_NODE` alone does not supply the pinned runtime.

In a prepared Linux environment, run these commands from the Lab root. The CLI creates a new example under a temporary directory.

```bash
CLI=./workspaces/products/define/define
"$CLI" --help
"$CLI" doctor
RUN=$(mktemp -d)
"$CLI" example --output "$RUN/example"
```

This command creates a **User Journey** example, separate from the export fixture above. For real work, choose the actual project and work context before `import-request`. Follow [semantic preparation](../../../workspaces/products/define/implementation/cli/alchlang/preparation/README.md) for questions, source evidence and revision.

## 4. Inspect the package and hand it off

| Step | What it establishes |
| --- | --- |
| `request` and `prepare` | Capture the request and produce a candidate package. |
| `inspect --package DIRECTORY` | Examine the exact package before recording a confirmation. |
| `confirm` | Record an observation bound to that package and request. |
| Owner review | Decide whether to accept the supplied meaning for a particular scope. |

The [implementation guide](../../../workspaces/products/define/implementation/cli/alchlang/README.md) documents the full command family.

## 5. Preview placement in the owning workspace

If you have a verified portable package, create `placement.json` with its absolute path and the intended workspace. This example uses Craft.

```json
{
  "package": "/absolute/path/to/verified/define-package",
  "workspace": "product/craft"
}
```

Preview the destination from the repository root.

```bash
node implementation/lab-workflows/definition-catalog/cli.mjs --file placement.json --dry-run
```

Review the selected owner and version. Running the same command without `--dry-run` writes the candidate files. The [placement workflow](../../../implementation/lab-workflows/definition-catalog/README.md) checks the owner mapping and conflicts. The workspace path follows `authority/definitions/<readable-name>/<version>/` and contains `definition.json`, `DEFINITION.md`, `field-lineage.json` and `evidence.json`.

Placement leaves acceptance, registry publication and runtime activation to their separate decisions.
