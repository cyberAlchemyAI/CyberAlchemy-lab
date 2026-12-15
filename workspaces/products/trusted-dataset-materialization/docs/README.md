# When can an export become a trusted dataset?

[Dataset workspace](../README.md) · [Lab documentation](../../../../docs/lab/README.md)

Imagine a job that turns an account export into a dataset used for reporting. It reads a fixed snapshot, writes some rows and stops. Can a second run safely skip the rows it already read?

**Only a checkpoint backed by durable publication can justify advancing the source position** under the proposed design. A file that happens to exist after a crash is insufficient evidence.

## Read the proposed behavior

Open the [product reference](../product/product-source.ref.json). Its selector `/product` points to the `product` section of the [import result](../../../../evidence/migrations/cyberalchemy-v2-to-lab/executions/0032-trusted-dataset-product-import/result.json). In the same file, look for `capability.acceptance_conditions`.

| Situation | What the design calls for | Why it matters |
| --- | --- | --- |
| A required row is missing | Stop before publication if validation fails. | Reports should not silently consume an incomplete dataset. |
| A process stops during a write | Reconstruct the next step from the accepted run history. | A partial file cannot tell you what was accepted. |
| The same output is retried | Identify it by content and make a repeated publication safe. | Retrying should not create a second logical result. |
| Publication completes | Confirm the output is durable before accepting a new source checkpoint. | An early checkpoint could skip data after a restart. |

**Lineage** is the trail from a dataset version back to the inputs and steps that produced it. The proposed run history keeps control events and references to data. The dataset bytes are stored separately.

## Check the scope of the evidence

Read `status`, `operational_use_authorized` and `notes` in the [import result](../../../../evidence/migrations/cyberalchemy-v2-to-lab/executions/0032-trusted-dataset-product-import/result.json). The record describes an imported candidate. It records no dataset publication, runtime execution or deployment. The [import verification](../../../../evidence/migrations/cyberalchemy-v2-to-lab/executions/0032-trusted-dataset-product-import/verification.json) concerns the migration.

The table describes expected behavior. Demonstrating it would require a run with named inputs, a validation result, the published output's identity and recovery evidence.

## Try a smaller question

[Compare the expected and observed rows](../../../../docs/lab/how-to/use-define.md) with a small synthetic example. That exercise helps you define one possible validation condition. The dataset workspace has no dependency on that example.
