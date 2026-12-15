# Follow a connection from a capability to its purpose

[Ontology home](../README.md) · [Lab documentation](../../../../docs/lab/README.md)

A teammate asks why the Lab needs to preserve project knowledge between agent sessions. The product thesis explains the problem. How do you know which capability is meant to address it?

An **ontology** describes things and their relationships. For this example the things are two records, and the relationship says that a capability derives from a thesis. You can follow the connection on GitHub.

## Read the records in order

1. Open the [capability](../../../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/artifacts/product-capability.json). Its `node_id` ends in `governed-knowledge-lifecycle`. Read its acceptance conditions.
2. Open the [connection](../../../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/typed-relations/capability-derives-from-thesis.json). Under `payload`, compare `source.ref` with the capability's `node_id`. Follow `target.ref` to the [thesis](../../../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/artifacts/product-thesis.json).
3. Read the [meaning of derives-from](../../../../docs/lab/reference/records/rel-relation-derives-from.md). The connection explains where the requirement came from. Evidence that an implementation meets the requirement would answer a different question.
4. Find `capability-derives-from-thesis.json` in the [relation admission list](../../../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/typed-relation-admission.json). [Decision 0071](../../../../docs/decisions/0071-cyberalchemy-lab-operational-foundation-admission/DECISION.md) covers those exact records. Keep the `version_ref` values in view when comparing a later revision.

## Check the connection locally

From the repository root, run this with Python 3. It reads the files and checks the relationship direction and the fingerprint recorded for this connection.

```bash
python3 - <<'PY'
from pathlib import Path
from hashlib import sha256
import json

root = Path("authority/admissions/cyberalchemy-lab-operational-foundation/v1")
records = root / "instances"
edge = records / "typed-relations/capability-derives-from-thesis.json"
entries = json.loads((root / "typed-relation-admission.json").read_text())["entries"]
entry, = [e for e in entries if e["admitted_instance_path"] == str(edge)]
if sha256(edge.read_bytes()).hexdigest() != entry["admitted_instance_sha256"]:
    raise SystemExit("Relation differs from the version covered by the decision.")
link = json.loads(edge.read_text())["payload"]
for end, name in [("source", "product-capability"), ("target", "product-thesis")]:
    record = json.loads((records / "artifacts" / (name + ".json")).read_text())
    if link[end]["ref"] != record["node_id"]:
        raise SystemExit("Unexpected " + end)
print(link["source"]["kind"], link["relation_kind_ref"], link["target"]["kind"])
PY
```

Expected output is `product-capability relation.derives-from product-thesis`. To check the thesis file itself, follow the [decision walkthrough](../../../../docs/lab/quickstart.md).

To see a different kind of connection, [check the Ontology manifests referenced by Craft](../../../../docs/lab/tutorials/trace-product-connections.md#2-check-the-ontology-references).

## What happens when the map changes?

The [package description](../implementation/ontology-package/PRODUCT.md) explains how selected meanings can be packaged for inspection. The [lifecycle guide](../implementation/ontology-lifecycle/README.md) shows how a change becomes part of the history and why an earlier review stays with the version it examined. [Relationships and the wider Lab](../implementation/ontology-lifecycle/RELATIONSHIP-INTEGRATION.md) explains what the lifecycle implementation checks and what the wider Lab checks separately.

The records above belong to the Lab's operational foundation. This exercise reads them directly and does not run the Ontology software.
