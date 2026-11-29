"""A shared Lab inbox for unsigned inputs retained in the selected Product's checkout."""
from contextlib import contextmanager
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import stat
import sys
from functools import lru_cache

from jsonschema import Draft202012Validator
from workspaces import ROOT, need, profiles, resolve


HEX = re.compile(r"[0-9a-f]{64}")
IDENTITY = ("workspace_ref", "product_ref", "scope_ref")
REQUEST_FIELDS = {*IDENTITY, "schema_version", "plan_sha256", "plan", "accountable_principal_ref"}
DIRECTORY_FLAGS = os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY


def encoded(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def parse(raw):
    def unique(pairs):
        result = {}
        for name, value in pairs:
            need(name not in result, "duplicate-json-key")
            result[name] = value
        return result
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique)


def relative(ref):
    need(isinstance(ref, str) and ref and not ref.startswith("/") and "\\" not in ref, "invalid-repository-path")
    parts = tuple(ref.split("/"))
    need(all(part not in ("", ".", "..", ".git") for part in parts), "invalid-repository-path")
    return parts


@contextmanager
def directory(parent, parts, *, create=False):
    """Resolve every component without following symlinks, including during publication."""
    fd = os.dup(parent)
    try:
        for part in parts:
            if create:
                try:
                    os.mkdir(part, mode=0o755, dir_fd=fd)
                    os.fsync(fd)
                except FileExistsError:
                    pass
            child = os.open(part, DIRECTORY_FLAGS, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd
    finally:
        os.close(fd)


def original(root, parts):
    need(bool(parts), "regular-file-required")
    with directory(root, parts[:-1]) as parent:
        file_fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        with os.fdopen(file_fd, "rb") as stream:
            need(stat.S_ISREG(os.fstat(file_fd).st_mode), "regular-file-required")
            return stream.read()


def absolute_parts(path):
    path = Path(path).absolute()
    need(".." not in path.parts, "invalid-absolute-path")
    return path.parts[1:]


def binding(root, context):
    workspace = parse(original(root, ("WORKSPACE.json",)))
    need(isinstance(workspace, dict), "repository-workspace-required")
    configured = workspace.get("lab_product_intake")
    need(isinstance(configured, dict) and set(configured) == {*IDENTITY, "directory"}, "repository-intake-binding-required")
    identity = {"workspace_ref": context["workspace_ref"], "product_ref": context["primary_subject"]["ref"],
                "scope_ref": context["scope_ref"]}
    need(all(configured[k] == v for k, v in identity.items()), "repository-product-binding-mismatch")
    product = parse(original(root, relative(workspace.get("product_ref"))))
    need(isinstance(product, dict) and product.get("product_id") == identity["product_ref"], "repository-product-id-mismatch")
    nominations = workspace.get("lab_intake_accountable_principals", {})
    need(isinstance(nominations, dict), "invalid-product-principal-bindings")
    return identity, relative(configured["directory"]), nominations


@lru_cache(maxsize=1)
def definition_contract():
    registry = parse((ROOT / "authority/admissions/governance-transaction-surface/v1/registries/artifact-type-registry.json").read_bytes())
    carrier = "cal.artifact-type.definition/v2"
    contract = next((entry for entry in registry["admitted_contracts"] if entry["artifact_type_ref"] == carrier), None)
    schema_path = "authority/artifact-types/definition/v2/schema.json"
    need(contract is not None and contract["schema_path"] == schema_path, "definition-carrier-schema-unavailable")
    raw = (ROOT / schema_path).read_bytes()
    need(sha(raw) == contract["schema_sha256"], "definition-carrier-schema-drift")
    return contract["schema_sha256"], Draft202012Validator(parse(raw))


def item_binding(item, scope):
    need(isinstance(item, dict) and all(isinstance(item.get(k), str) and item[k].strip()
         for k in ("key", "kind", "carrier")), "invalid-product-input")
    body = item.get("body")
    need(isinstance(body, dict), "product-input-body-required")
    kind = item["kind"]
    if kind == "artifact-type":
        need(isinstance(item.get("schema"), dict) and isinstance(item.get("contract"), dict), "artifact-type-proposal-material-required")
        version = body.get("artifact_type_ref")
        category = "artifact-type-proposal"
    elif kind == "record":
        version = item.get("version")
        category = ("artifact-type-request-input" if item["carrier"] == "cal.artifact-type.artifact-type-request/v1"
                    else "record-input")
    else:
        need(kind == "definition", "unknown-product-input-kind")
        need(item["carrier"] == "cal.artifact-type.definition/v2", "unsupported-definition-carrier")
        schema_digest, validator = definition_contract()
        error = next(validator.iter_errors(body), None)
        need(error is None, "definition-schema-invalid" + (":" + error.json_path if error else ""))
        need(body["schema_digest"] == schema_digest and body["classification"]["artifact_type_ref"] == item["carrier"],
             "definition-schema-binding-mismatch")
        need(body["classification"]["lifecycle_posture_ref"] == "CAL-LIFECYCLE-DEFINITION-V1:candidate-authored",
             "definition-candidate-standing-required")
        need(body["scope"]["authority_scope_ref"] == scope, "definition-product-scope-mismatch")
        version = body["definition_id"] + "@" + body["version"]
        category = "definition-input"
    need(isinstance(version, str) and version.strip() and item.get("version", version) == version, "product-input-version-mismatch")
    return {**{k: item[k] for k in ("key", "kind", "carrier")}, "version": version, "category": category, "sha256": sha(encoded(item))}


def receipt_for(request, identity, digest, target, nominated):
    need(isinstance(request, dict) and set(request) == REQUEST_FIELDS and
         request["schema_version"] == "lab.product-intake-request/v1", "invalid-product-intake-request")
    need(all(request[k] == v for k, v in identity.items()), "request-product-binding-mismatch")
    principal = request["accountable_principal_ref"]
    need(principal is None or isinstance(principal, str) and re.fullmatch(r"principal:[A-Za-z0-9][A-Za-z0-9_.:@-]*", principal),
         "invalid-accountable-principal")
    need(principal == nominated, "product-intake-accountable-principal-mismatch")
    plan = request["plan"]
    need(isinstance(plan, dict) and plan.get("workspace_ref") == identity["workspace_ref"] and
         isinstance(plan.get("schema_version"), str) and plan["schema_version"], "invalid-product-intake-plan")
    need(request["plan_sha256"] == digest == sha(encoded(plan)), "product-intake-plan-digest-mismatch")
    candidates = plan.get("candidates")
    need(isinstance(candidates, list) and candidates, "product-inputs-required")
    items = [item_binding(item, identity["scope_ref"]) for item in candidates]
    for key in ("key", "version"):
        need(len({item[key] for item in items}) == len(items), "duplicate-product-input-" + key)
    sources = plan.get("sources")
    need(isinstance(sources, list) and sources, "product-plan-sources-required")
    for source in sources:
        need(isinstance(source, dict) and isinstance(source.get("sha256"), str) and HEX.fullmatch(source["sha256"]), "invalid-product-source")
        relative(source.get("path"))
    need(len({s["path"] for s in sources}) == len(sources), "duplicate-product-source")
    drafts = []
    for item in candidates:
        if item["kind"] == "definition":
            body_sha = sha(encoded(item["body"]))
            drafts.append({"key": item["key"], "path": "/".join((*target, "definition-drafts", body_sha + ".json")),
                           "sha256": body_sha, "status": "unsigned-pending-admission"})
    return {"schema_version": "lab.product-intake-receipt/v1", **identity, "plan_sha256": digest,
            "accountable_principal_ref": principal, "status": "unsigned-product-inputs",
            "authority_effect": "none", "items": items, "definition_drafts": drafts}


def inspect(root, parts, identity, digest, nominated):
    raw = original(root, parts)
    batch = parse(raw)
    need(isinstance(batch, dict) and set(batch) == {"request", "receipt"}, "invalid-intake-envelope")
    receipt = receipt_for(batch["request"], identity, digest, parts[:-1], nominated)
    need(receipt == batch["receipt"] and raw == encoded(batch), "product-intake-envelope-drift")
    return batch


def publish(fd, filename, raw):
    # Linking a complete, flushed file makes the first accepted request immutable on retry.
    temporary = ".intake-" + secrets.token_hex(16)
    file_fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644, dir_fd=fd)
    try:
        with os.fdopen(file_fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(temporary, filename, src_dir_fd=fd, dst_dir_fd=fd, follow_symlinks=False)
        except FileExistsError:
            return False
        os.fsync(fd)
        return True
    finally:
        os.unlink(temporary, dir_fd=fd)


def retain_drafts(root, target, envelope):
    drafts = envelope["receipt"]["definition_drafts"]
    if drafts:
        candidates = {item["key"]: item for item in envelope["request"]["plan"]["candidates"]}
        with directory(root, (*target, "definition-drafts"), create=True) as fd:
            for draft in drafts:
                raw = encoded(candidates[draft["key"]]["body"])
                name = draft["sha256"] + ".json"
                publish(fd, name, raw)
                need(original(fd, (name,)) == raw, "product-definition-draft-conflict")


def intake(args, profile, catalog):
    context = resolve(profile, catalog)
    need(context["workspace_kind"] == "product" and context["placement"] == "shared", "shared-product-workspace-required")
    filesystem = os.open("/", DIRECTORY_FLAGS)
    try:
        with directory(filesystem, absolute_parts(args.repository)) as root:
            identity, target, nominations = binding(root, context)
            submitting = args.command == "intake"
            if submitting:
                request = parse(original(filesystem, absolute_parts(args.file)))
                need(isinstance(request, dict), "invalid-product-intake-request")
                digest = request.get("plan_sha256")
            else:
                digest = args.digest
            need(isinstance(digest, str) and HEX.fullmatch(digest), "invalid-product-intake-digest")
            path = (*target, digest + ".json")
            nominated = nominations.get(digest, nominations.get("default"))
            if submitting:
                envelope = {"request": request, "receipt": receipt_for(request, identity, digest, target, nominated)}
            try:
                batch = inspect(root, path, identity, digest, nominated)
                outcome = "replayed" if submitting else "inspected"
            except FileNotFoundError:
                need(submitting, "product-intake-not-found")
                for source in request["plan"]["sources"]:
                    raw = original(root, relative(source["path"]))
                    need(sha(raw) == source["sha256"], "product-intake-source-drift:" + source["path"])
                retain_drafts(root, target, envelope)
                with directory(root, target, create=True) as fd:
                    created = publish(fd, path[-1], encoded(envelope))
                batch = inspect(root, path, identity, digest, nominated)
                outcome = "accepted" if created else "replayed"
            need(not submitting or batch == envelope, "product-intake-conflict")
            for draft in batch["receipt"]["definition_drafts"]:
                need(sha(original(root, relative(draft["path"]))) == draft["sha256"], "product-definition-draft-drift")
            return {"outcome": outcome, "receipt_path": "/".join(path), "receipt": batch["receipt"], "authority_effect": "none"}
    finally:
        os.close(filesystem)


def main(argv):
    parser = argparse.ArgumentParser(prog="lab.py workspace", description="Retain or inspect unsigned Product inputs")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("intake", "inspect-intake"):
        command = commands.add_parser(name)
        command.add_argument("workspace")
        command.add_argument("--repository", required=True, type=Path)
        if name == "intake":
            command.add_argument("--file", required=True, type=Path)
        else:
            command.add_argument("--digest", required=True)
    args = parser.parse_args(argv)
    try:
        catalog, selected = profiles()
        need(args.workspace in selected, "workspace-not-selected")
        result = intake(args, selected[args.workspace], catalog)
    except (OSError, ValueError, KeyError) as error:
        print(json.dumps({"result": "REFUSED", "reason": str(error), "authority_effect": "none"}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0
