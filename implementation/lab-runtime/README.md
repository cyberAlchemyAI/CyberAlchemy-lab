# Lab runtime

[Run the Python walkthrough](../../docs/lab/runtime/quickstart.md) · [Workspace model](../lab-workspaces/v2/README.md) · [Runtime handbook](../../docs/lab/runtime/README.md)

Start with the question you need to answer. A workspace lookup, a temporary transaction and an operation against a configured host use different inputs.

| Question | Start here | What to check |
| --- | --- | --- |
| Where does a product request go? | [Python launcher](lab.py) and [catalog](../lab-workspaces/v2/catalog.json) | Use `workspace verify`, `list`, `inspect` and `resolve`. Check the selected key, runtime and authorization requirement. |
| Can I test rejection and replay locally? | [Disposable Work example](local-product/run.py) | The script uses a fixture key and a temporary store. Read the [expected receipt](../../docs/lab/runtime/quickstart.md#3-try-a-change-in-a-disposable-store). |
| Which version did Decision 0075 cover? | [Scope and reviewed files](ADMISSION.md) and [v1 operator guide](v1/README.md) | Compare exact files and requirements. The example uses its historical D74 source profile. |
| What does the separate v2 implementation cover? | [v2 guide](v2/README.md) and [review](v2/REVIEW.md) | Match the reviewed version to its profile and evidence. The workspace model also uses the label v2. These versions refer to different components. |
| Which workflow handles shared definitions and records? | [Workflow selection](shared-workflow.json) and [verification report](../../work/plans/shared-definitions-records-r5/REPORT.md) | Follow the recorded decision, paths and digests before relying on any local installation. |

The handbook preserves earlier installation results. For current repository state, start with the [Project State lookup](../../authority/project-state-transitions/current.json). For proposed work, see the [product roadmap](../../docs/ROADMAP.md).
