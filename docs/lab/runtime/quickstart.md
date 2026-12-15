# Check a workspace and try a local change

[Lab documentation](../README.md) · [Runtime handbook](README.md) · [Runtime source](../../../implementation/lab-runtime/README.md) · [Product roadmap](../../ROADMAP.md)

**Where would a request about Craft run?** You can answer that without starting a service. First check how the repository selects a workspace. Then, if you want to see a change go through review, run a separate example in a temporary store.

Just browsing GitHub? Find `product/craft` in the [catalog](../../../implementation/lab-workspaces/v2/catalog.json) and follow its profile path. The [workspace guide](../../../implementation/lab-workspaces/v2/README.md) explains how several products can share one runtime.

## Set up Python

Use Bash on Linux or WSL from the repository root. You need Python 3 with `venv`, pip and access to a package source. These commands create an isolated environment outside the checkout. Keep the same shell open for the examples.

```bash
RUN=$(mktemp -d)
python3 -m venv "$RUN/venv"
PY="$RUN/venv/bin/python"
"$PY" -m pip install -r implementation/lab-runtime/v2/requirements.txt
```

The workspace commands import `jsonschema`. The [v2 requirements](../../../implementation/lab-runtime/v2/requirements.txt) also cover the [v1 example's dependencies](../../../implementation/lab-runtime/v1/requirements.txt). Neither exercise needs Docker or an operator account.

## 1. Check the checkout

```bash
"$PY" implementation/lab-runtime/lab.py workspace verify
"$PY" implementation/lab-runtime/lab.py workspace list
```

Look for `"status": "pass"`. The verifier checks the selected profiles, file hashes, directory layout and runtime references. Compare `workspace_profiles` with the entries under `workspaces` in the second command. The count varies by revision. Eight profiles in one checkout and ten in another can both be valid.

For the shared layout, expect `shared_runtime_targets` to be `1` and `runtime_copies` to be `0`. A passing check tells you the workspaces agree on where to run. It says nothing about your permission to act.

## 2. Follow a request to Craft

```bash
"$PY" implementation/lab-runtime/lab.py workspace inspect product/craft
"$PY" implementation/lab-runtime/lab.py workspace resolve product/craft
```

| Check | What to look for | How to interpret it |
| --- | --- | --- |
| Identity | `primary_subject.key` is `product/craft` | You selected the intended product. |
| Runtime | `placement` is `shared` and `runtime_created` is `false` | Craft uses the shared runtime. Resolving the request created no new runtime. |
| Permission | `operational_authorization` is `native-host-required` | A host still has to authorize an operation. |

For the Lab itself, replace `product/craft` with `product/cyberalchemy-lab`. To see what happens with an unknown key, run the following separately. **Expect exit code 2** and a refusal on standard error with `workspace-not-selected`. Choose a key from `workspace list` to recover.

```bash
"$PY" implementation/lab-runtime/lab.py workspace resolve product/does-not-exist
```

## 3. Try a change in a disposable store

This optional [Work example](../../../implementation/lab-runtime/local-product/run.py) uses a temporary signing key and a frozen v1 profile. It reviews one proposed Work record, changes the proposal after signing to test rejection, then submits the original. Allow a few minutes.

```bash
"$PY" implementation/lab-runtime/local-product/run.py --json
```

Read the receipt in sequence.

| Question | Expected evidence |
| --- | --- |
| Did the altered proposal change the store? | `refusal.head_unchanged` is `true`. |
| Did the original go through exactly once? | `local_sequence` is `1` and `exact_retry_idempotent` is `true`. |
| Can a new process replay it? | `fresh_process_replay` is `PASS`. |
| Did the session and temporary files go away? | `session_closed`, `short_memory_erased` and `disposable_root_removed` are all `true`. |
| Did anything change outside the example? | `repository_admission_effect` is `none` and `external_effects` is `0`. |

The example's D74 baseline and references to D75 in older guides describe earlier versions. For the repository today, follow the [Project State lookup](../../../authority/project-state-transitions/current.json). The example cannot establish that a real owner can recover their work on a configured host. That requires the [owner pilot](../../../product/lab/release-candidates/v1/PRODUCT-ACCEPTANCE.md#three-owner-journeys).

## If a check fails

- **Missing Python module** — Check `"$PY" -m pip check` and repeat the install in the same shell. A system `python3` may use different packages.
- **Profile or hash mismatch** — Compare the reported path with the catalog at the same revision. Keep the failing output for review before changing any files.
- **Timeout or interrupted run** — Record the last completed step and the error. Without a final receipt, cleanup and replay are unconfirmed. Check the temporary location before retrying.

The example removes its own store on success. The environment you created in `$RUN` is separate. When finished, print its path with `printf '%s\n' "$RUN"` and remove that temporary environment if you no longer need it.

[Review the API contracts](reference/api/README.md) · [See the proposed release checks](../../ROADMAP.md)
