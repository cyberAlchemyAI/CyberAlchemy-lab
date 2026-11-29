"""Dispatch local Product admissions to the independently selected repository writer."""
import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path
from types import ModuleType

# lab.py starts this worker in isolated mode. Only the selected Lab package is
# added to its import path. Repository modules below execute from verified bytes.
HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE))

import product_intake as inbox
from workspaces import ROOT, need, profiles, resolve


MODULES = ("product_admission_contracts", "product_admission_store")
SELECTION = HERE / "product-admission-writers.json"


def explicit_path(path):
    normalized = Path(os.path.abspath(path))
    need(Path(path).resolve(strict=True) == normalized, "symlink-in-explicit-path")
    return normalized


def load_modules(root, selection):
    pins = selection["modules"]
    need(isinstance(pins, dict) and set(pins) == set(MODULES), "invalid-product-writer-selection")
    sources = {}
    for name in MODULES:
        path = ("implementation", "workspace", name + ".py")
        raw = inbox.original(root, path)
        need(inbox.sha(raw) == pins[name], "product-writer-source-drift:" + name)
        sources[name] = compile(raw, "lab-verified:" + "/".join(path), "exec", dont_inherit=True)
    modules = []
    for name in MODULES:
        module = ModuleType(name)
        module.__file__ = sources[name].co_filename
        sys.modules[name] = module
        exec(sources[name], module.__dict__)
        modules.append(module)
    return tuple(modules)


def select_binding(root, context, selection):
    need(context["workspace_kind"] == "product" and context["project_ref"] is None, "product-scope-required")
    identity, intake_dir, owners = inbox.binding(root, context)
    workspace = inbox.parse(inbox.original(root, ("WORKSPACE.json",)))
    binding = workspace.get("lab_product_admission")
    expected = {field: selection[field] for field in (*inbox.IDENTITY, "directory", "signer_ref", "public_key_hex")}
    need(isinstance(binding, dict) and all(binding.get(key) == value for key, value in expected.items())
         and all(binding[key] == value for key, value in identity.items()), "product-admission-binding-mismatch")
    need(inbox.HEX.fullmatch(expected["public_key_hex"]), "invalid-product-signing-public-key")
    inbox.relative(binding["directory"])
    return identity, intake_dir, owners, expected


def checked_intake(root, intake_dir, digest, identity, signer, owners):
    need(isinstance(digest, str) and inbox.HEX.fullmatch(digest), "invalid-product-intake-digest")
    nominated = owners.get(digest, owners.get("default"))
    need(nominated == signer, "product-batch-signer-mismatch")
    batch = inbox.inspect(root, (*intake_dir, digest + ".json"), identity, digest, nominated)
    for draft in batch["receipt"]["definition_drafts"]:
        raw = inbox.original(root, inbox.relative(draft["path"]))
        need(inbox.sha(raw) == draft["sha256"], "product-definition-draft-drift")
    for source in batch["request"]["plan"]["sources"]:
        raw = inbox.original(root, inbox.relative(source["path"]))
        need(inbox.sha(raw) == source["sha256"], "product-admission-source-drift:" + source["path"])
    return batch


def admit(args, root, filesystem, repo, target, contracts, store, key):
    identity, directory, owners, binding = target
    batch = checked_intake(root, directory, args.digest, identity, binding["signer_ref"], owners)
    projection = store.inspect(repo, expected_binding=binding)["objects"]
    current = [{k: obj[k] for k in ("kind", "version", "candidate")} for obj in projection.values()]
    objects = contracts.prepare_objects(repo, ROOT, envelope=batch, current_objects=current)
    intake_sha = inbox.sha(inbox.encoded(batch))
    auth = inbox.parse(inbox.original(filesystem, inbox.absolute_parts(explicit_path(args.authorization))))
    expected = {**identity, "signer_ref": binding["signer_ref"], "plan_sha256": args.digest,
                "intake_sha256": intake_sha, "target_versions": [obj["version"] for obj in objects],
                "schema_version": "ea.product-admission-decision/v1", "route_id": "CA2-ROUTE-GOVERNANCE",
                "operation": "admit-product-batch", "decision": "authorize-exact-product-batch"}
    need(isinstance(auth, dict) and all(auth.get(k) == v for k, v in expected.items()),
         "governance-decision-product-or-target-mismatch")
    return store.apply(repo, plan_sha256=args.digest, intake_sha256=intake_sha, governance=auth,
                       objects=objects, private_key_path=key, expected_binding=binding)


def dispatch(args):
    catalog, selected = profiles()
    need(args.workspace in selected, "workspace-not-selected")
    context = resolve(selected[args.workspace], catalog)
    selections = inbox.parse(SELECTION.read_bytes())
    need(selections.get("schema_version") == "lab.product-admission-writers/v1", "invalid-product-writer-registry")
    selection = selections["products"].get(args.workspace)
    need(isinstance(selection, dict), "product-admission-writer-not-selected")
    repo = explicit_path(args.repository)
    filesystem = os.open("/", inbox.DIRECTORY_FLAGS)
    try:
        with inbox.directory(filesystem, inbox.absolute_parts(repo)) as root:
            target = select_binding(root, context, selection)
            contracts, store = load_modules(root, selection)
            if args.action in ("init", "apply"):
                key = explicit_path(args.key_file)
                need(not key.is_relative_to(repo), "external-signing-key-required")
                if args.action == "init":
                    return store.provision(repo, key, expected_binding=target[3])
                return admit(args, root, filesystem, repo, target, contracts, store, key)
            if args.action == "inspect":
                return store.inspect(repo, args.version, expected_binding=target[3])
            projection = store.inspect(repo, expected_binding=target[3])
            return {**{k: projection[k] for k in ("binding", "head", "sequence")},
                    "counts": dict(Counter(row["kind"] for row in projection["objects"].values()))}
    finally:
        os.close(filesystem)


def main(argv):
    parser = argparse.ArgumentParser(prog="lab.py workspace product-admission")
    sub = parser.add_subparsers(dest="action", required=True)
    for action in ("init", "apply", "inspect", "status"):
        command = sub.add_parser(action)
        command.add_argument("workspace")
        command.add_argument("--repository", required=True, type=Path)
        if action in ("init", "apply"):
            command.add_argument("--key-file", required=True, type=Path)
        if action == "apply":
            command.add_argument("--digest", required=True)
            command.add_argument("--authorization", required=True, type=Path)
        if action == "inspect":
            command.add_argument("--version")
    args = parser.parse_args(argv)
    try:
        result = dispatch(args)
    except (ValueError, OSError, KeyError) as exc:
        print(json.dumps({"result": "REFUSED", "reason": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
