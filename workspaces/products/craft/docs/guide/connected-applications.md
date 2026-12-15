# Can support still use this answer?

[Craft guides](../README.md) · [AlchLang](alchlang.md) · [Profiles](alchlang-profiles.md)

A customer asks how long a warranty lasts. The proposed answer says **12 months** and cites document 41. The model also saw document 42. What happens if the reader loses access to 42, even though the answer only cites 41?

In Craft's [permissioned RAG example](../../implementation/cli/examples/technical-profile-source/permissioned-rag-application-example/README.md), the answer must be withheld. The model could have used information from either document. Checking only the visible citation would miss part of the evidence.

**Retrieval-augmented generation (RAG)** gives a model retrieved material to help it answer. In this example, permissions matter when the material is used and again when a downstream application tries to use the result.

## Follow the connections

The [system source](../../implementation/cli/examples/technical-profile-source/connected-operations-example/system.alch) describes six applications. Each dependency names a consumer, the producer it needs and the contract for the read.

| Consumer | What it needs | Who owns that information |
| --- | --- | --- |
| RAG | The active document index | [Knowledge ingestion](../../implementation/cli/examples/technical-profile-source/knowledge-ingestion-application-example/README.md) |
| Support | A released answer with citations | [Permissioned RAG](../../implementation/cli/examples/technical-profile-source/permissioned-rag-application-example/README.md) |
| Marketing | Current contact preferences | [CRM](../../implementation/cli/examples/technical-profile-source/crm-application-example/README.md) |

Invoice processing is independent. A document access problem can stop a support reply while an unrelated invoice proceeds.

In `system.alch` the direction can be surprising. In `Edge(source="support", sourcePort="rag", target="rag", targetPort="answer", ...)`, **support asks RAG** for an answer. The information travels back to support. Connecting the two applications gives support a way to ask. RAG still checks whether it can release the result.

## Read the decision in AlchLang

Three parts of the [business source](../../implementation/cli/examples/technical-profile-source/permissioned-rag-application-example/business.alch) explain the warranty example.

1. `PermittedContext` selects the evidence marked as permitted.
2. `ContextCurrent` checks whether that selection still includes every item the model saw.
3. `AnswerEligibility` chooses a rejection reason or allows the answer. `ValidateAnswer` enforces that choice.

```alch
rule ContextCurrent:
  input request ReviewRequest
  expression length(PermittedContext(request)) == length(request.evidenceContext)
```

The Rule compares two counts. It cannot establish that an identity is genuine or that an access record is fresh. For that, the application relies on the [protected Entry](../../implementation/cli/examples/technical-profile-source/permissioned-rag-application-example/entries.alch) and the services that own the documents and their release. The Entry requires an authenticated customer with `knowledge.ask`. Document access is checked separately.

## Compare the cases without installing Craft

Open the [eight synthetic cases](../../implementation/cli/examples/technical-profile-source/permissioned-rag-application-example/fixtures/business-cases.json), or run this from the Lab repository root with Python 3.

```bash
python3 - <<'PY'
import json
from pathlib import Path

examples = Path("workspaces/products/craft/implementation/cli/examples/technical-profile-source")
cases = json.loads((examples / "permissioned-rag-application-example/fixtures/business-cases.json").read_text())
for case in cases:
    request = case["input"]
    denied = [item["sourceId"] for item in request["evidenceContext"] if not item["permitted"]]
    result = case["expected"]
    print(case["id"], "cited", request["proposal"]["citationIds"], "denied", denied,
          "expected", result.get("code", result["kind"]))
PY
```

Compare these rows. The command displays the expected results stored in the cases. It does not execute the policy.

| Case | What to notice | Expected result |
| --- | --- | --- |
| `permitted-independent-document-editions` | Document 41 is at version 3 and document 42 is at version 7. Both are permitted. | The answer is returned. |
| `uncited-context-not-permitted` | One item in the model's context is denied, even though it is absent from the citations. | `context-denied` |
| `invalid-citation` | The citation fails the supporting evidence check. | `citation-invalid` |
| `unsupported-answer` | The separate answer assessment fails. | `unsupported-answer` |

The policy checks retrieval availability before the context, then missing evidence or a refusal, an injection flag, citations and finally answer support. If two checks fail, the first matching case determines the reason.

## Where the application profile fits

- **Behavior** lives in `business.alch`. Change the decision there if the business requires a new rejection rule.
- **Access** is declared in `entries.alch`. The host supplies an actual identity and the underlying services evaluate permissions.
- **Construction** uses the [application profile](../../implementation/cli/examples/technical-profile-source/permissioned-rag-application.profile.json) and its [AlchLang mapping](../../implementation/cli/examples/technical-profile-source/permissioned-rag-application.alch) to select how to build the supported application.
- **Connections** live in [system.alch](../../implementation/cli/examples/technical-profile-source/connected-operations-example/system.alch). The [system project](../../implementation/cli/examples/technical-profile-source/connected-operations-example/system-project.json) identifies the applications to assemble.

## What if access changes after approval?

The [connected recovery test](../../implementation/verification/connected-applications-recovery.test.mjs) includes a case named `source-revoked-independent-branch`. It approves a proposed support reply, changes access to an uncited document and tries to continue. The test expects no support write, no new paid answer and one successful, independent invoice action. This is a separate integration scenario from the eight business cases above.

The [Customer Success example](../../implementation/cli/examples/technical-profile-source/customer-success-example/README.md) makes another useful distinction. A review request can contain well-formed citations supplied by a person. To establish that the answer came from the generated RAG application, the connected path reads the released answer and source editions before invoking the protected review.

These examples use local fixtures. Evaluating a live connector, a real identity system or a model's answer quality requires separate checks.

[Return to the renewal walkthrough](../../COMPLETE-GUIDE.md) · [Choose an implementation profile](alchlang-profiles.md)
