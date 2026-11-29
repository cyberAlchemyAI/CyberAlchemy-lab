import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import product_admission as port
import product_intake as inbox
from workspaces import ROOT, Refusal, profiles, resolve


class ProductAdmissionPort(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        catalog, selected = profiles()
        cls.context = resolve(selected["product/engineer-assessment"], catalog)
        cls.selection = inbox.parse(port.SELECTION.read_bytes())["products"]["product/engineer-assessment"]

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.fd = os.open(self.repo, inbox.DIRECTORY_FLAGS)
        self.addCleanup(os.close, self.fd)
        identity = {k: self.selection[k] for k in inbox.IDENTITY}
        self.binding = {k: value for k, value in self.selection.items() if k != "modules"}
        self.metadata = {"lab_product_intake": {**identity, "directory": "intake"}, "product_ref": "product.json",
                         "lab_product_admission": self.binding}
        (self.repo / "product.json").write_bytes(inbox.encoded({"product_id": identity["product_ref"]}))
        self.save()

    def save(self):
        (self.repo / "WORKSPACE.json").write_bytes(inbox.encoded(self.metadata))

    def test_separately_selected_signer_and_store_must_match(self):
        identity, _, _, result = port.select_binding(self.fd, self.context, self.selection)
        self.assertEqual(identity["product_ref"], result["product_ref"])
        for field, bad in (("public_key_hex", "0" * 64), ("signer_ref", "principal:other"),
                           ("directory", "foreign/store"), ("workspace_ref", "workspace:foreign")):
            with self.subTest(field=field), patch.dict(self.binding, {field: bad}):
                self.save()
                with self.assertRaisesRegex(Refusal, "product-admission-binding-mismatch"):
                    port.select_binding(self.fd, self.context, self.selection)

    def test_all_module_bytes_checked_before_any_repository_code_runs(self):
        base = self.repo / "implementation/workspace"
        base.mkdir(parents=True)
        raw = b'raise AssertionError("code prematurely executed")\n'
        for name in port.MODULES:
            (base / (name + ".py")).write_bytes(raw)
        wrong = {port.MODULES[0]: inbox.sha(raw), port.MODULES[1]: "0" * 64}
        with self.assertRaisesRegex(Refusal, "product-writer-source-drift"):
            port.load_modules(self.fd, {"modules": wrong})

    def test_public_read_refuses_changed_writer_without_running_it(self):
        base = self.repo / "implementation/workspace"
        base.mkdir(parents=True)
        sentinel = self.repo / "untrusted-writer-ran"
        for name in port.MODULES:
            (base / (name + ".py")).write_text("from pathlib import Path\nPath(" + repr(str(sentinel)) + ").touch()\n")
        call = subprocess.run([sys.executable, str(ROOT / "implementation/lab-runtime/lab.py"), "workspace",
                               "product-admission", "inspect", "product/engineer-assessment", "--repository", str(self.repo)],
                              text=True, capture_output=True)
        self.assertEqual(call.returncode, 2, call.stderr)
        self.assertIn("product-writer-source-drift", json.loads(call.stderr)["reason"])
        self.assertFalse(sentinel.exists())

    def test_admission_requires_intake_nomination_to_match_signer(self):
        with self.assertRaisesRegex(Refusal, "product-batch-signer-mismatch"):
            port.checked_intake(self.fd, ("intake",), "a" * 64, {}, "principal:owner", {"default": "principal:other"})

    def test_admission_rechecks_the_original_source(self):
        identity = {k: self.binding[k] for k in inbox.IDENTITY}
        signer = self.binding["signer_ref"]
        source = self.repo / "source.txt"
        source.write_bytes(b"original brief")
        plan = {"schema_version": "ea.record-creation-plan/v1", "workspace_ref": identity["workspace_ref"],
                "sources": [{"path": source.name, "sha256": inbox.sha(source.read_bytes())}],
                "candidates": [{"kind": "record", "key": "example", "version": "record:test@1",
                                "carrier": "example/v1", "body": {"value": 1}}]}
        digest = inbox.sha(inbox.encoded(plan))
        request = {"schema_version": "lab.product-intake-request/v1", **identity, "plan": plan,
                   "plan_sha256": digest, "accountable_principal_ref": signer}
        batch = {"request": request, "receipt": inbox.receipt_for(request, identity, digest, ("intake",), signer)}
        (self.repo / "intake").mkdir()
        (self.repo / "intake" / (digest + ".json")).write_bytes(inbox.encoded(batch))
        self.assertEqual(port.checked_intake(self.fd, ("intake",), digest, identity, signer, {digest: signer}), batch)
        source.write_bytes(b"changed brief")
        with self.assertRaisesRegex(Refusal, "product-admission-source-drift"):
            port.checked_intake(self.fd, ("intake",), digest, identity, signer, {digest: signer})


if __name__ == "__main__":
    unittest.main()
