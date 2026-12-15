# Agent Reasoning Engine (ARE)

[Architecture overview](../architecture.md) · [Guide contents](README.md) · [Resume agent work](../how-to/resume-agent-work.md)

Imagine an investigator asks an agent to find a missing row. The next day, a different session receives the message “continue.” What should it carry forward? Can it still use yesterday's evidence? Can it now edit the customer's data?

**ARE helps an agent keep track of the objective, the evidence behind a decision and what remains unresolved.** It also checks whether a previous step belongs to the request being handled now. A saved investigation can help a new session understand the task. Permission to change customer data is a separate question.

## What does the engine keep?

| Item | Example from the investigation | When to revisit it |
| --- | --- | --- |
| Objective | Explain which row is missing. | The user changes the question to how to repair the export. |
| Evidence | The supplied output lacks `row-5` at `snapshot-42`. | The account, filters, snapshot or available sources change. |
| Open question | Why did the export omit the row? | A new observation supports or contradicts a proposed cause. |
| Next action | Compare the export with the source snapshot. | The assignment ends, the context expires or a different action is proposed. |

This table illustrates a handoff, not an ARE input schema. [Check the actual export data](../how-to/use-define.md) with Python or read [what survives a Lab session](agents-and-memory.md). The runnable example below uses ARE's own sample request.

## A decision you can reproduce

The sample asks the engine to explain repository routing. It requests no changes. The engine selects an explanation route and returns a **receipt**, a record identifying the request, session and decision. The next step uses that receipt to prepare context.

| Step | What changes | Observed result |
| --- | --- | --- |
| Route the sample request | No earlier receipt is supplied. | `CA2-ROUTE-UNDERSTAND` with a write limit of `none`. |
| Request context | Supply the receipt with the same request and session. | ARE returns a context envelope, the selected information for the step. |
| Try a different session | Change only the session ID and reuse the receipt. | ARE blocks the request with `cli.predecessor-binding-mismatch`. |

The last row explains why a handoff needs two steps. Preserve the useful evidence, then establish a valid route and context for the new session. Copying an old receipt cannot do both.

## Run the exercise locally

**Availability.** The public Lab guides can be read without ARE. The tested implementation was a separate local product workspace reporting `0.10.0-rc.1`. Run these steps only in a checkout that includes `workspaces/products/agent-reasoning-engine/implementation/run.mjs` and its imported source. The public documentation does not bundle the engine.

### 1. Check the environment

Run from the Lab repository root in Bash on Linux or WSL. Keep the same shell for the following commands. The launcher expects Node **26.8.1**. If it is installed elsewhere, set `ARE_NODE` to the absolute path of that executable.

```bash
ARE=workspaces/products/agent-reasoning-engine/implementation
export ARE_NODE="${ARE_NODE:-$HOME/.local/bin/node}"
"$ARE_NODE" --version
"$ARE_NODE" "$ARE/run.mjs" doctor --json
```

Look for `v26.8.1`, `status` equal to `PASS` and `node.exact_match` equal to `true`. If the launcher or runtime is absent, use the result table above. This example needs neither a live model nor a running gateway.

### 2. Compare two sessions

This code reads the shipped fixture, makes three local CLI calls and checks the results. It leaves the original request file unchanged.

```bash
"$ARE_NODE" --input-type=module <<'JS'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { readFileSync } from 'node:fs'

const root = 'workspaces/products/agent-reasoning-engine/implementation'
const example = root + '/source/cyberAlchemy-v2/agent-routing/capabilities/are-cli/route.example.json'
const request = JSON.parse(readFileSync(example, 'utf8'))

function decide(step, input) {
  const run = spawnSync(process.execPath, [root + '/run.mjs', 'decide', step],
    { input: JSON.stringify(input), encoding: 'utf8' })
  if (!run.stdout) throw run.error ?? new Error(run.stderr)
  return JSON.parse(run.stdout)
}

const route = decide('route', request)
assert.equal(route.kind, 'direct')
console.log('Route', route.route_contract.route_id, route.route_contract.write_ceiling)

const next = { ...request, previous_receipt: route.receipt }
const same = decide('context', next)
assert.equal(same.ok, true)
console.log('Same session', same.result.context_envelope.schema_version)

const changed = decide('context', { ...next, session_id: request.session_id + '-other' })
assert.equal(changed.kind, 'block')
assert.deepEqual(changed.reason_codes, ['cli.predecessor-binding-mismatch'])
console.log('Other session', changed.kind, changed.reason_codes[0])
JS
```

The expected output is:

```text
Route CA2-ROUTE-UNDERSTAND none
Same session are.context-envelope/v1
Other session block cli.predecessor-binding-mismatch
```

The last line is the expected rejection. If the **same-session** step fails instead, check that the request and receipt came from the same run and that you have the matching source version.

### 3. Check what happens after a restart

A different test covers saving a plan and recovering it later. The fixture has a parent plan, an active task and an unresolved question about handing off that task. It verifies the source fingerprint and thread identity, saves a checkpoint and tests recovery with an outdated predecessor.

```bash
"$ARE_NODE" --test \
  "$ARE/source/cyberAlchemy-v2/implementation/agent-reasoning-engine/packages/reasoning-state-runtime/test/plan-context.test.mjs"
```

The documented run passed three tests. They cover plan validation, checkpoint recovery and the size limits of a larger plan. The stale predecessor check prevents a later update from silently continuing from an obsolete plan.

### 4. Change the source behind a decision

What if the agent resumes correctly but the policy has changed? Imagine a hold that counted against an eligibility claim under policy version 1. This is **counterevidence**, information that weighs against the claim. Should the agent automatically reuse that hold under version 2?

The next exercise writes one entry to an in-memory ledger and asks the same question twice. It uses short fixture labels for the two policy fingerprints. The only input that changes is which fingerprint is current.

```bash
"$ARE_NODE" --input-type=module <<'JS'
import assert from 'node:assert/strict'
const product = './workspaces/products/agent-reasoning-engine/implementation/source/cyberAlchemy-v2'
const {
  createReasoningStateLedger,
  appendReasoningCounterevidence,
  selectReusableCounterevidence
} = await import(product + '/implementation/agent-reasoning-engine/packages/reasoning-state-runtime/index.mjs')

const ledger = createReasoningStateLedger({ ledger_id: 'reasoning:counterevidence' })
const claim_ref = 'claim:eligible'
const source_identity = 'source:policy'
const added = appendReasoningCounterevidence(ledger, {
  claim_ref, source_identity, source_digest: 'digest:v1',
  evidence_ref: 'evidence:defeater', content: { defeater: 'hold' }
})
assert.equal(added.ok, true)
for (const source_digest of ['digest:v1', 'digest:v2']) {
  const result = selectReusableCounterevidence(ledger, {
    claim_ref, current_sources: [{ source_identity, source_digest }]
  })
  assert.equal(result.ok, true)
  console.log(source_digest, result.value.selected.length,
              result.value.invalidated[0]?.reason ?? 'current')
}
JS
```

```text
digest:v1 1 current
digest:v2 0 counterevidence.source-changed
```

The middle number counts entries selected for reuse. After the change, zero are selected. **That leaves eligibility unresolved.** A reviewer still needs to check what the new policy says about the hold. This is also why an export result for `snapshot-42` cannot settle a claim about a newer snapshot.

## Where Craft and ARE meet

Craft includes an [AlchLang contract for ARE's Module Port](../../../workspaces/products/craft/implementation/alchlang-extensions/are-module-port-v1/module-port.alch). It describes how a set of modules should be connected and identified. The [contract notes](../../../workspaces/products/craft/implementation/alchlang-extensions/are-module-port-v1/README.md) explain what its tests cover.

The ARE router can ask whether a required capability is available before selecting a route. Availability tells the router whether it can consider the capability. A separate decision governs whether a particular action may run. The sample above exercises routing and context checks only.

## Limits of this example

The local health check, receipt exercise, plan tests and evidence selection exercise passed. A separate `interaction demo --json` run stopped with `requirements.shared-context-budget-exceeded`. That demo uses a different path. The checks above leave conversational learning, live provider behavior and end-to-end handoff between the Lab and ARE unverified.

[Check a handoff in the Lab](../how-to/resume-agent-work.md) · [Explore operational learning](operational-learning.md) · [Return to the architecture guide](../architecture.md)
