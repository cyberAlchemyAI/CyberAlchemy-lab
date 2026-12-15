# Trace a real decision in the Lab

[Documentation home](README.md) · [Lab product thesis](../../product/lab/THESIS.md)

**Was the Lab's product thesis approved?** You can answer that on GitHub in three steps. No installation, account or running service is needed to read the files.

## 1. Find the claim

Open the [original thesis record](../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/instances/artifacts/product-thesis.json). Search for `lab-thesis-h1`. The idea is that making meanings and evidence explicit will save more effort than it costs.

Three fields answer different questions.

| Field | Value in this record | What it tells you |
| --- | --- | --- |
| `status` | `candidate-unadmitted` | How the file described itself when it was written. |
| `commitment_state` | `draft` | The product direction can still change. |
| `evidence_state` | `untested` | The team still needs to test the idea. |

Keep the `node_id` handy. It identifies the thesis across records.

## 2. Find the matching decision

In the [admission list](../../authority/admissions/cyberalchemy-lab-operational-foundation/v1/artifact-instance-admission.json), search for `product-thesis:cyberalchemy-lab-governed-work`. Compare its `admitted_instance_path` with the file you opened. The entry also records a SHA-256 fingerprint so you can check the exact file contents.

That entry says `admitted-current` within this foundation. The owner recorded the change separately, leaving the original file and its earlier label intact.

## 3. Check what the decision covers

Read [Decision 0071](../../docs/decisions/0071-cyberalchemy-lab-operational-foundation-admission/DECISION.md). It admitted this version of the thesis as part of the operational foundation. **The owner accepted the record. The value hypothesis remains untested.** The decision also granted no runtime activation.

For a different question, such as which project state is selected today, begin at the [current lookup](../../authority/project-state-transitions/current.json) and follow `current_project_state.path`. The number of the last decision you happened to read is a poor guide to that answer.

## Optional checks in a checkout

The workspace checks use Python 3 and `jsonschema`. Run them from the repository root with the dependencies installed, or follow the [isolated setup](runtime/quickstart.md#set-up-python). You can skip straight to the file comparison below with just the Python standard library.

```bash
python3 implementation/lab-runtime/lab.py workspace verify
python3 implementation/lab-runtime/lab.py workspace resolve product/cyberalchemy-lab
```

Look for `"status": "pass"` in the first result and `product/cyberalchemy-lab` under `primary_subject.key` in the second. These commands check workspace selection. To check the actual thesis file, run this in a Bash shell.

```bash
python3 - <<'PY'
from hashlib import sha256
from pathlib import Path
import json

root = Path("authority/admissions/cyberalchemy-lab-operational-foundation/v1")
entries = json.loads((root / "artifact-instance-admission.json").read_text())["entries"]
entry, = [e for e in entries if e["identity_ref"] == "product-thesis:cyberalchemy-lab-governed-work"]
record = Path(entry["admitted_instance_path"])
if sha256(record.read_bytes()).hexdigest() != entry["admitted_instance_sha256"]:
    raise SystemExit("The file differs from the admitted version.")
print(record, entry["lifecycle_state"])
PY
```

A match means the bytes agree with this specific decision. If the check fails, compare the checkout and the admission entry before relying on the file.

## Keep going

- [Follow the connection from a capability back to this thesis](../../workspaces/products/ontology/docs/README.md) and check the recorded relationship.
- [Read another record](how-to/read-a-record.md) to practice checking scope.
- [Follow the export incident](tutorials/incident-walkthrough.md) to see how evidence affects a proposed change.
- [Find a product workspace](../../workspaces/products/README.md) to explore its implementation.
