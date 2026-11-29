# Find and pick up work

Use the current Lab workspace context to find the Product and its two Projects. Goals G01–G06 belong to Research; G07–G08 belong to GTM. A Goal states a desired result and its acceptance evidence. A task is a bounded Work item contributing to one Project and its declared Goals.

From this Product home:

```sh
python3 implementation/context.py list --kind projects
python3 implementation/context.py list --kind goals --project project:ea-research-001
python3 implementation/context.py list --kind tasks --ready
python3 implementation/context.py list --kind tasks --journey post-hire-followup --ready
python3 implementation/context.py show post-hire-followup
python3 implementation/context.py show WORK_ID
```

Read the complete task contract before selecting work. Check its expected result, allowed scope, prerequisites, source versions, output artifacts, acceptance criteria and validation commands. Historical task identifiers remain discoverable, but their old status is source history rather than proof of present readiness or completion. Only explicitly Ready, publishable tasks appear under `--ready`.

`pickup_work_ref` identifies the designated next task for a journey. Other linked tasks can provide useful history or dependencies. `show <journey-id>` gives the pickup task and its existing Goal refs. `show <work-id>` gives the exact normal, recovery and handoff scenario references when the Work item binds a walkthrough. The proposed buyer acquisition route has its own gap task. Find it with `list --kind tasks --journey buyer-acquisition --ready`.

Pick a task through the connected Linear collaboration workflow. Confirm its assignee and current status there before starting. The Linear integration maintains operational assignment and progress separately from the canonical Product/Goal owner routes. This context CLI is intentionally read-only for task selection and does not create a competing claim ledger.

With a fresh Linear observation snapshot, add `--operational` to a journey task list or to `show`:

```sh
python3 implementation/context.py list --kind tasks --journey post-hire-followup --ready --operational
python3 implementation/context.py show WORK_ID --operational
```

The `operational.items` map is keyed by canonical Work ID and contains the verified Linear issue URL, assignee and status when the adapter observed them. Use the issue URL to pick up unassigned work in Linear. The observation window is 24 hours. If it expires, refresh the Linear pull and import it again. Planning queries still work without `--operational`.

Return the agreed artifacts and verification evidence for review. Completing an issue does not by itself establish that a research Goal was achieved or that the Product's hiring-value claims are supported. Preserve negative results and unresolved questions.

The source is refreshed explicitly:

```sh
python3 implementation/context.py refresh --source-root /absolute/path/to/engineer-assessment
python3 implementation/context.py validate --source-root /absolute/path/to/engineer-assessment
```

The operator imports the adapter's latest readback using the current source and exact Linear workspace/team UUIDs:

```sh
python3 implementation/context.py observe-linear \
  --source-root /absolute/path/to/engineer-assessment \
  --snapshot /absolute/path/to/linear-observations.json \
  --workspace-id WORKSPACE_UUID --team-id TEAM_UUID
```

The shared Lab's native review, authorization and application gates continue to control any future native effect. Neither a workspace profile, a source import, a task assignment nor a Linear status provides that authorization.
