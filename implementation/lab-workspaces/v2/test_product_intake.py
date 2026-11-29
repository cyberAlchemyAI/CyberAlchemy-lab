from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest

import product_intake as api
from workspaces import ROOT, Refusal, profiles


class ProductIntake(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog, selected = profiles()
        cls.profile = selected["product/engineer-assessment"]

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.repository = self.root / "product-checkout"
        self.repository.mkdir()
        identity = {"workspace_ref": self.profile["workspace_ref"], "scope_ref": self.profile["scope_ref"],
                    "product_ref": self.profile["primary_subject"]["ref"]}
        self.metadata = {"lab_product_intake": {**identity, "directory": "inbox/batches"}, "product_ref": "identity.json"}
        self.source = self.repository / "brief.txt"
        self.source.write_text("An invitation to investigate.")
        self.product = self.repository / "identity.json"
        self.product.write_bytes(api.encoded({"product_id": identity["product_ref"]}))
        body = json.loads((ROOT / "authority/artifact-types/definition/v2/fixtures/valid/definition.json").read_bytes())
        body["scope"]["authority_scope_ref"] = identity["scope_ref"]
        body["classification"]["lifecycle_posture_ref"] = "CAL-LIFECYCLE-DEFINITION-V1:candidate-authored"
        self.item = {"kind": "definition", "key": "draft", "body": body, "carrier": "cal.artifact-type.definition/v2"}
        self.plan = {"schema_version": "ea.record-creation-plan/v1", "workspace_ref": identity["workspace_ref"],
                     "sources": [{"path": "brief.txt", "sha256": api.sha(self.source.read_bytes())}], "candidates": [self.item]}
        self.request = {**identity, "schema_version": "lab.product-intake-request/v1", "plan": self.plan,
                        "accountable_principal_ref": "principal:test"}
        self.file = self.root / "request.json"
        self.prepare()

    def prepare(self):
        self.digest = api.sha(api.encoded(self.plan))
        self.request["plan_sha256"] = self.digest
        self.metadata["lab_intake_accountable_principals"] = {self.digest: "principal:test"}
        self.write()

    def write(self):
        (self.repository / "WORKSPACE.json").write_bytes(api.encoded(self.metadata))
        self.file.write_bytes(api.encoded(self.request))

    def run_operation(self, command="intake"):
        args = SimpleNamespace(command=command, repository=self.repository, file=self.file, digest=self.digest)
        return api.intake(args, self.profile, self.catalog)

    def test_replay_after_source_moves_retains_original_drafts(self):
        accepted = self.run_operation()
        self.source.unlink()
        self.assertEqual(accepted["outcome"], "accepted")
        stored = json.loads((self.repository / accepted["receipt_path"]).read_bytes())
        self.assertEqual(self.request, stored["request"])
        receipt = stored["receipt"]
        self.assertEqual([item["sha256"] for item in receipt["items"]], [api.sha(api.encoded(self.item))])
        self.assertEqual(receipt["authority_effect"], "none")
        draft, = receipt["definition_drafts"]
        body = (self.repository / draft["path"]).read_bytes()
        self.assertEqual(body, api.encoded(self.item["body"]))
        self.assertEqual(api.sha(body), draft["sha256"])
        self.assertEqual(self.run_operation()["outcome"], "replayed")
        self.assertEqual(self.run_operation("inspect-intake")["receipt"], receipt)

    def test_racing_submissions_publish_once(self):
        with ThreadPoolExecutor(max_workers=4) as pool:
            outcomes = [result["outcome"] for result in pool.map(lambda unused: self.run_operation(), range(4))]
        self.assertCountEqual(outcomes, ["accepted", "replayed", "replayed", "replayed"])

    def test_principal_and_repository_scope_must_match_before_write(self):
        self.request["accountable_principal_ref"] = "principal:other"
        self.write()
        with self.assertRaisesRegex(Refusal, "accountable-principal-mismatch"):
            self.run_operation()
        self.request["accountable_principal_ref"] = "principal:test"
        self.metadata["lab_product_intake"]["scope_ref"] = "scope:another"
        self.write()
        with self.assertRaisesRegex(Refusal, "product-binding-mismatch"):
            self.run_operation()
        self.assertFalse((self.repository / "inbox").exists())

    def test_unnominated_batch_is_unsigned(self):
        self.request["accountable_principal_ref"] = None
        del self.metadata["lab_intake_accountable_principals"]
        self.write()
        self.assertIsNone(self.run_operation()["receipt"]["accountable_principal_ref"])

    def test_product_default_and_frozen_nomination_after_rotation(self):
        nominations = self.metadata["lab_intake_accountable_principals"] = {"default": "principal:initial"}
        self.write()
        with self.assertRaisesRegex(Refusal, "accountable-principal-mismatch"):
            self.run_operation()
        self.request["accountable_principal_ref"] = "principal:initial"
        self.write()
        receipt = self.run_operation()["receipt"]
        nominations.update({self.digest: "principal:initial", "default": "principal:successor"})
        self.write()
        self.assertEqual(self.run_operation("inspect-intake")["receipt"], receipt)
        self.assertEqual(self.run_operation()["outcome"], "replayed")
        self.request["accountable_principal_ref"] = "principal:successor"
        self.write()
        with self.assertRaisesRegex(Refusal, "accountable-principal-mismatch"):
            self.run_operation()

    def test_cut_can_be_explicitly_unassigned_under_a_default(self):
        self.metadata["lab_intake_accountable_principals"] = {"default": "principal:other", self.digest: None}
        self.request["accountable_principal_ref"] = None
        self.write()
        self.assertIsNone(self.run_operation()["receipt"]["accountable_principal_ref"])

    def test_only_definitions_resolve_to_drafts(self):
        self.plan["candidates"] += [
            {"key": "request", "kind": "record", "carrier": "cal.artifact-type.artifact-type-request/v1",
             "version": "type-request@1", "body": {"request_id": "type-request"}},
            {"key": "type", "kind": "artifact-type", "carrier": "cal.artifact-type.artifact-type/v3",
             "schema": {}, "contract": {}, "body": {"artifact_type_ref": "example.type/v1"}},
            {"key": "record", "kind": "record", "carrier": "example.type/v1",
             "version": "example.record@1", "body": {"example_id": "example.record"}},
        ]
        self.prepare()
        receipt = self.run_operation()["receipt"]
        self.assertEqual([x["category"] for x in receipt["items"]], [
            "definition-input", "artifact-type-request-input", "artifact-type-proposal", "record-input"])
        self.assertEqual([d["key"] for d in receipt["definition_drafts"]], ["draft"])

    def test_product_identity_and_candidate_standing(self):
        self.product.write_bytes(api.encoded({"product_id": "other-product"}))
        with self.assertRaisesRegex(Refusal, "product-id-mismatch"):
            self.run_operation()
        self.product.write_bytes(api.encoded({"product_id": self.profile["primary_subject"]["ref"]}))
        self.item["body"]["classification"]["lifecycle_posture_ref"] = "admitted"
        self.prepare()
        with self.assertRaisesRegex(Refusal, "candidate-standing-required"):
            self.run_operation()
        self.assertFalse((self.repository / "inbox").exists())

    def test_escape_and_symlink_traversal_are_refused(self):
        for path in ("../out", "/tmp", ".git/objects", "inbox//nested"):
            with self.subTest(path=path):
                self.metadata["lab_product_intake"]["directory"] = path
                self.write()
                with self.assertRaisesRegex(Refusal, "invalid-repository-path"):
                    self.run_operation()
        self.metadata["lab_product_intake"]["directory"] = "inbox/batches"
        self.write()
        (self.repository / "inbox").symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(OSError):
            self.run_operation()
        self.assertFalse((self.root / "batches").exists())

    def test_schema_sourced_plan_and_retained_files_are_verified(self):
        self.item["body"]["extra"] = "Contradicts the closed Definition contract."
        self.prepare()
        with self.assertRaisesRegex(Refusal, "definition-schema-invalid"):
            self.run_operation()
        del self.item["body"]["extra"]
        self.prepare()
        self.source.write_text("Different")
        with self.assertRaisesRegex(Refusal, "source-drift"):
            self.run_operation()
        self.source.write_text("An invitation to investigate.")
        draft, = self.run_operation()["receipt"]["definition_drafts"]
        (self.repository / draft["path"]).write_text("{}")
        with self.assertRaisesRegex(Refusal, "definition-draft-drift"):
            self.run_operation("inspect-intake")

    def test_leaf_symlinks_and_preexisting_conflict_are_preserved(self):
        path = self.repository / "inbox/batches" / (self.digest + ".json")
        path.parent.mkdir(parents=True)
        path.symlink_to(self.file)
        with self.assertRaises(OSError):
            self.run_operation()
        path.unlink()
        path.write_text("{}")
        with self.assertRaisesRegex(Refusal, "invalid-intake-envelope"):
            self.run_operation()
        self.assertEqual(path.read_text(), "{}")


if __name__ == "__main__":
    unittest.main()
