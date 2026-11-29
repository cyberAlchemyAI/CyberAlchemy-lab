# Shared workspace runtime model v2

The current Lab runtime selects this contract through ../CURRENT.json. The Lab root and six Product homes use the same eight responsibilities: product, project, work, authority, ontology, architecture, implementation and docs. Product-owned source stays in its Product home; shared operations stay in the Lab.

A Product profile selects one Product scope and zero or more linked Projects. A Project profile selects one Project and may refer to a Product or another purpose. A Goal or Work item retains its existing Project membership. Product-wide operations need no fabricated Project. No standalone Project workspace is currently provisioned.

## Unsigned Product intake

The shared Lab can accept a source-bound batch into a Product's own checkout and create individually addressable Definition drafts there.

```sh
python3 implementation/lab-runtime/lab.py workspace intake product/engineer-assessment --repository "$product_checkout" --file request.json
python3 implementation/lab-runtime/lab.py workspace inspect-intake product/engineer-assessment --repository "$product_checkout" --digest "$plan_sha256"
```

The Product checkout declares `lab_product_intake` in `WORKSPACE.json`. Its `workspace_ref`, `product_ref`, and `scope_ref` must match the selected Lab Product profile. Its `directory` is relative to the checkout. The top-level `product_ref` points to the local Product document whose `product_id` corroborates that identity. An optional `lab_intake_accountable_principals` map selects the nominee for this Product's local intake. A plan digest in the map takes precedence over its `default` entry. JSON null denotes an unassigned batch. When rotating a default, retain each previously accepted batch's original nominee under its plan digest so its frozen receipt can still be inspected and replayed.

An intake request has `schema_version: lab.product-intake-request/v1`, the three Product identity fields, `plan`, `plan_sha256`, and `accountable_principal_ref`. The plan carries its schema version, workspace identity, original source paths and SHA-256 hashes, and candidate entries. Each input includes its key, kind, carrier and body. Record inputs specify a version. Definition and Artifact Type versions can be derived from their bodies. Artifact Type proposals also include their schema and contract. Hashes of JSON values use UTF-8, sorted keys, two-space indentation, literal Unicode, and a trailing newline.

On first submission Lab checks the source files in the checkout. It validates each Definition against its registered Definition/v2 schema, candidate posture, version, and Product scope. It writes content-addressed Definition draft bodies and atomically publishes the frozen request and receipt at `<directory>/<plan_sha256>.json`. Inspection and exact retries verify the frozen receipt and draft bodies. The receipt lists the submitted Definition inputs, Artifact Type requests, type proposals, and record inputs. Definitions have standing `unsigned-pending-admission`. Type proposals and record inputs stay queued for the native admission and creation routes. The recorded nomination has no signature or authority effect.

### Repository Product admissions

Engineer Assessment selects its signed Product store at `workspaces/product/admissions`. Its normal `ea.py records` command supplies the ARE evidence and submits the exact accepted intake to the shared Lab workspace command. The Product writer validates the definitions and type schemas before creating typed records. The signed standing belongs to the selected Product repository. The [writer selection](product-admission-writers.json) binds the workspace, Product, scope, store directory, public signing key and both repository implementation modules.

Use the read commands from the Lab checkout:

```sh
python3 implementation/lab-runtime/lab.py workspace product-admission status product/engineer-assessment --repository ../engineer-assessment
python3 implementation/lab-runtime/lab.py workspace product-admission inspect product/engineer-assessment --repository ../engineer-assessment --version EXACT_VERSION
```

The `init` operation binds signed genesis to the provisioned Ed25519 key. The `apply` operation requires `--digest`, `--authorization`, and `--key-file`. Inspection verifies the signed ledger using the public key. The private key stays outside the checkout. A writer or signing-key change requires a corresponding Lab selection update.

Profiles and their authority/workspace-model-binding.json selections use model version lab-workspace-model/v2. Unknown revisions refuse; migrate_v1 performs an explicit Project-only conversion while preserving identity and Goal membership. The current Craft Product profile retains its earlier workspace reference and embeds the existing Craft Project.

From the Lab root:

    python3 implementation/lab-runtime/lab.py workspace verify
    python3 implementation/lab-runtime/lab.py workspace list
    python3 implementation/lab-runtime/lab.py workspace resolve product/craft
    python3 implementation/lab-runtime/lab.py workspace dispatch product/craft --operation verify

All seven local profiles reference the same existing native v2 host. Resolve performs no installation. Specialization is bounded configuration and can use that same host. An explicitly selected dedicated target is optional; this migration creates none.

Dispatch executes the existing native host, rather than reimplementing its authority checks. Source-only reads use an ephemeral uninitialized store selection so they cannot accidentally read the operator's default private store. Project-owned commands require a selected Project, an explicit store and an exact native_store_bindings catalog selection. A binding names workspace_ref, project_ref, store_path and native_scope_ref. Native sealed-store replay must independently confirm the scope, Project and current source cut before existing review/authorize/apply gates run. There are no newly granted permissions or automatically provisioned stores.

The semantic successor was captured, prepared, inspected, materialized and reconstructed by the actual Define CLI. Native semantic admission remains distinct from selecting this executable configuration contract.

The current entrypoint requires an explicit workspace context for its operations. Low-level native Project-protocol compatibility is available through --native-project-protocol or the versioned native v2 entrypoint; it is not an implicit workspace conversion. Parent model, profile schema, Definition and local profile bindings are checked by exact SHA-256. Changing a selected profile requires an updated exact binding and an explicit successor revision.
