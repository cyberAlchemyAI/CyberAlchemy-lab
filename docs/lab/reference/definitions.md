[Documentation home](../README.md)

# Definitions

<a id="catalog-definitions"></a>

<a id="catalog-definitions-title"></a>

A definition gives a term meaning and scope. Begin with the introduction, then inspect the exact governing statement.

183 records

**Jump to** [A](#def-cal-definition-actor) · [B](#def-cal-definition-bounded-context) · [C](#def-cal-definition-canonical-package-home) · [D](#def-cal-definition-decision) · [E](#def-cal-definition-effect) · [F](#def-cal-definition-failure) · [G](#def-cal-definition-gate) · [H](#def-cal-definition-hypothesis) · [I](#def-cal-definition-identity-carrier) · [L](#def-cal-definition-ledger) · [M](#def-cal-definition-measurement-method) · [O](#def-cal-definition-observation) · [P](#def-cal-definition-parent-instance-authority-separation-invariant) · [R](#def-cal-definition-relation-kind) · [S](#def-cal-definition-schema) · [T](#def-cal-definition-team) · [U](#def-cal-definition-ubiquitous-language) · [V](#def-cal-definition-validation) · [W](#def-cal-definition-withdrawal-record)

<a id="def-cal-definition-actor"></a>

## Actor

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An identifiable participant in Lab activity. Concrete participants, such as people, teams or agents, use their own governed records; Actor is the general classification.

cal.definition.actor@1.0.0-candidate.1

[Read the complete Actor record](records/def-cal-definition-actor.md#def-cal-definition-actor)

<a id="def-cal-definition-admission-transaction"></a>

## Admission Transaction

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Applies an already authorized bundle of record changes together, checks its exact targets and starting state, and records the result. It adds no permission of its own.

cal.definition.admission-transaction@1.0.0-candidate.1

[Read the complete Admission Transaction record](records/def-cal-definition-admission-transaction.md#def-cal-definition-admission-transaction)

<a id="def-cal-definition-agent"></a>

## Agent

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An operational participant that works through an identified instance and session, with a job, prepared information, tools and stated permissions.

cal.definition.agent@1.0.0-candidate.1

[Read the complete Agent record](records/def-cal-definition-agent.md#def-cal-definition-agent)

<a id="def-cal-definition-agent-action"></a>

## Agent Action

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A saved record of one proposed, attempted, completed, rejected or failed operation, identifying the agent instance and session responsible.

cal.definition.agent-action@1.0.0-candidate.1

[Read the complete Agent Action record](records/def-cal-definition-agent-action.md#def-cal-definition-agent-action)

<a id="def-cal-definition-agent-assignment"></a>

## Agent Assignment

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records the job or responsibility assigned to an agent, including what it concerns, its owner, time limits, expected participation and stopping conditions.

cal.definition.agent-assignment@1.0.0-candidate.1

[Read the complete Agent Assignment record](records/def-cal-definition-agent-assignment.md#def-cal-definition-agent-assignment)

<a id="def-cal-definition-agent-capability"></a>

## Agent Capability

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Describes a class of attempts an agent can technically make, with input, output, evidence and failure requirements. Ability does not itself grant permission.

cal.definition.agent-capability@1.0.0-candidate.1

[Read the complete Agent Capability record](records/def-cal-definition-agent-capability.md#def-cal-definition-agent-capability)

<a id="def-cal-definition-agent-instance"></a>

## Agent Instance

Acceptance: Accepted · Version: `1.0.0-candidate.1`

One concrete operational agent, with its behavior profile, implementation, capabilities and accountability identified. A machine instance belongs to one session and ends with it.

cal.definition.agent-instance@1.0.0-candidate.1

[Read the complete Agent Instance record](records/def-cal-definition-agent-instance.md#def-cal-definition-agent-instance)

<a id="def-cal-definition-agent-profile"></a>

## Agent Profile

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Reusable, versioned rules for expected agent behavior, inputs, outputs, tools, evidence, escalation and stopping. The profile is saved project knowledge, not a live agent or permission grant.

cal.definition.agent-profile@1.0.0-candidate.1

[Read the complete Agent Profile record](records/def-cal-definition-agent-profile.md#def-cal-definition-agent-profile)

<a id="def-cal-definition-agent-reflection"></a>

## Agent Reflection

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A revisable diagnostic interpretation of recorded agent work and evidence. It states an interpretation for review, separately from observations, established findings or decisions.

cal.definition.agent-reflection@1.0.0-candidate.1

[Read the complete Agent Reflection record](records/def-cal-definition-agent-reflection.md#def-cal-definition-agent-reflection)

<a id="def-cal-definition-agent-session"></a>

## Agent Session

Acceptance: Accepted · Version: `1.0.0-candidate.1`

One temporary working period that identifies the agent instance, assignment, information views, policies, permissions, resources and termination conditions. It owns that instance’s working memory.

cal.definition.agent-session@1.0.0-candidate.1

[Read the complete Agent Session record](records/def-cal-definition-agent-session.md#def-cal-definition-agent-session)

<a id="def-cal-definition-append-only-event-ledger-pattern"></a>

## Append-Only Event Ledger

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An ordered event-recording pattern that retains earlier entries and records corrections as new entries. Retrying the same action must not count it twice.

cal.definition.append-only-event-ledger-pattern@1.0.0-candidate.1

[Read the complete Append-Only Event Ledger record](records/def-cal-definition-append-only-event-ledger-pattern.md#def-cal-definition-append-only-event-ledger-pattern)

<a id="def-cal-definition-artifact"></a>

## Artifact

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An identifiable, typed and versioned record produced or maintained for a purpose, with its owner, origins, lifecycle and ways to validate it stated.

cal.definition.artifact@1.0.0-candidate.1

[Read the complete Artifact record](records/def-cal-definition-artifact.md#def-cal-definition-artifact)

<a id="def-cal-definition-artifact-lifetime"></a>

## Artifact Lifetime

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Distinguishes temporary work products from standing references maintained over time. Temporary work may preserve competing interpretations; standing references must not retain live simultaneous contradictions. Recorded supersession is permitted.

cal.definition.artifact-lifetime@1.0.0-candidate.1

[Read the complete Artifact Lifetime record](records/def-cal-definition-artifact-lifetime.md#def-cal-definition-artifact-lifetime)

<a id="def-cal-definition-artifact-surface-classification"></a>

## Artifact Surface Classification

Acceptance: Accepted · Version: `1.0.0-candidate.2`

Requires every governed file to have exactly one declared role, including the package manifest itself. A folder location cannot silently determine that role.

cal.definition.artifact-surface-classification@1.0.0-candidate.2

[Read the complete Artifact Surface Classification record](records/def-cal-definition-artifact-surface-classification.md#def-cal-definition-artifact-surface-classification)

<a id="def-cal-definition-artifact-type"></a>

## Artifact Type

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The contract for records of a particular kind: their meaning bindings, designated machine format, human views and checks. Accepting the type does not accept every record using it.

cal.definition.artifact-type@1.0.0-candidate.1

[Read the complete Artifact Type record](records/def-cal-definition-artifact-type.md#def-cal-definition-artifact-type)

<a id="def-cal-definition-artifact-type-registry"></a>

## Artifact Type Registry

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The catalog identifying record-type contracts, exact source locations and whether particular versions have been accepted. It supports explicit type selection.

cal.definition.artifact-type-registry@1.0.0-candidate.1

[Read the complete Artifact Type Registry record](records/def-cal-definition-artifact-type-registry.md#def-cal-definition-artifact-type-registry)

<a id="def-cal-definition-artifact-type-request"></a>

## Artifact Type Request

Acceptance: Accepted · Version: `1.0.0-candidate.2`

A request explaining a gap when no available type contract fits. The request starts review; it does not itself supply the missing accepted type.

cal.definition.artifact-type-request@1.0.0-candidate.2

[Read the complete Artifact Type Request record](records/def-cal-definition-artifact-type-request.md#def-cal-definition-artifact-type-request)

<a id="def-cal-definition-artifact-type-resolution"></a>

## Artifact Type Resolution

Acceptance: Accepted · Version: `1.0.0-candidate.2`

Identifies a particular accepted record-type contract using an exact reference or declared identifying field. It reports unresolved or ambiguous results rather than guessing from filenames.

cal.definition.artifact-type-resolution@1.0.0-candidate.2

[Read the complete Artifact Type Resolution record](records/def-cal-definition-artifact-type-resolution.md#def-cal-definition-artifact-type-resolution)

<a id="def-cal-definition-authority"></a>

## Authority

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The scoped right or responsibility to decide what a term, rule, record, relationship, result or change may count as for a stated purpose.

cal.definition.authority@1.0.0-candidate.1

[Read the complete Authority record](records/def-cal-definition-authority.md#def-cal-definition-authority)

<a id="def-cal-definition-authority-boundary"></a>

## Authority Boundary

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records the exact limits of an owner’s decision rights. It determines what may be authorized, separately from where a workflow asks the owner.

cal.definition.authority-boundary@1.0.0-candidate.1

[Read the complete Authority Boundary record](records/def-cal-definition-authority-boundary.md#def-cal-definition-authority-boundary)

<a id="def-cal-definition-authority-claim"></a>

## Authority Claim

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A statement of a particular right or responsibility within a stated scope, with the basis needed to assess it. Stating a claim does not validate it.

cal.definition.authority-claim@1.0.0-candidate.1

[Read the complete Authority Claim record](records/def-cal-definition-authority-claim.md#def-cal-definition-authority-claim)

<a id="def-cal-definition-authority-model"></a>

## Authority Model

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Describes which kinds of records and decisions can govern a purpose, who owns them and the limits separating their authority.

cal.definition.authority-model@1.0.0-candidate.1

[Read the complete Authority Model record](records/def-cal-definition-authority-model.md#def-cal-definition-authority-model)

<a id="def-cal-definition-authority-promotion"></a>

## Authority Promotion

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A staged route from source evidence and a proposal to owner-reviewed authority. Generalizing domain work requires additional exercise, challenge and review; later adoption has its own scope.

cal.definition.authority-promotion@1.0.0-candidate.1

[Read the complete Authority Promotion record](records/def-cal-definition-authority-promotion.md#def-cal-definition-authority-promotion)

<a id="def-cal-definition-authority-surface"></a>

## Authority Surface

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An identified project document or record permitted to govern meaning, structural rules, acceptance decisions or contracts within a specified scope.

cal.definition.authority-surface@1.0.0-candidate.1

[Read the complete Authority Surface record](records/def-cal-definition-authority-surface.md#def-cal-definition-authority-surface)

<a id="def-cal-definition-axiom"></a>

## Axiom

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A foundational proposition about the world or domain that the model takes as given and builds around. It is not a requirement on the system’s behavior; revising it requires reviewing what depends on it.

cal.definition.axiom@1.0.0-candidate.1

[Read the complete Axiom record](records/def-cal-definition-axiom.md#def-cal-definition-axiom)

<a id="def-cal-definition-bounded-context"></a>

## Bounded Context

Acceptance: Accepted · Version: `2.0.0-candidate.1`

A named area of a domain model in which terms and rules have a deliberately consistent meaning. Separate Context Maps record relationships to other areas.

cal.definition.bounded-context@2.0.0-candidate.1

[Read the complete Bounded Context record](records/def-cal-definition-bounded-context.md#def-cal-definition-bounded-context)

<a id="def-cal-definition-bounded-self-application-invariant"></a>

## Bounded Self-Application Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A governed process may be applied to its own outputs only when every recursive step identifies its scope, owner, review gate, carried state or residue, how results will be recombined, and a stopping condition.

cal.definition.bounded-self-application-invariant@1.0.0-candidate.1

[Read the complete Bounded Self-Application Invariant record](records/def-cal-definition-bounded-self-application-invariant.md#def-cal-definition-bounded-self-application-invariant)

<a id="def-cal-definition-canonical-package-home"></a>

## Canonical Package Home

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The designated package containing material that changes together. Distinct capabilities, contexts, products and runtime records remain separately identified within it; other catalogs point to it rather than keeping competing master copies.

cal.definition.canonical-package-home@1.0.0-candidate.1

[Read the complete Canonical Package Home record](records/def-cal-definition-canonical-package-home.md#def-cal-definition-canonical-package-home)

<a id="def-cal-definition-canonical-package-manifest"></a>

## Canonical Package Manifest

Acceptance: Accepted · Version: `1.0.0-candidate.2`

Declares the package’s identity, what changes together, each file’s role and any nested lifecycle boundaries. Folder layout does not substitute for those declarations.

cal.definition.canonical-package-manifest@1.0.0-candidate.2

[Read the complete Canonical Package Manifest record](records/def-cal-definition-canonical-package-manifest.md#def-cal-definition-canonical-package-manifest)

<a id="def-cal-definition-canonical-representation-invariant"></a>

## Canonical Representation Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Requires one designated machine representation for each artifact and an owner-approved process-origin declaration for its kind. Generated human views do not gain independent authority, and origin assurance does not establish truth.

cal.definition.canonical-representation-invariant@1.0.0-candidate.1

[Read the complete Canonical Representation Invariant record](records/def-cal-definition-canonical-representation-invariant.md#def-cal-definition-canonical-representation-invariant)

<a id="def-cal-definition-capability-instance"></a>

## Capability Instance

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A locally owned realization of a reusable capability, explicitly linked to its parent while retaining a separate identity and authority.

cal.definition.capability-instance@1.0.0-candidate.1

[Read the complete Capability Instance record](records/def-cal-definition-capability-instance.md#def-cal-definition-capability-instance)

<a id="def-cal-definition-capability-realization-binding"></a>

## Capability Realization Binding

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Links a particular product-capability version to implementation versions and their roles, compatibility, adoption and supporting evidence. The link alone does not prove adoption, deployment or value.

cal.definition.capability-realization-binding@1.0.0-candidate.1

[Read the complete Capability Realization Binding record](records/def-cal-definition-capability-realization-binding.md#def-cal-definition-capability-realization-binding)

<a id="def-cal-definition-challenge-contract"></a>

## Challenge Contract

Acceptance: Accepted · Version: `1.0.0-candidate.1`

States who may contest which revisions, acceptable reasons and evidence, response ownership, timing and resolution rules. Filing a challenge does not automatically suspend a record.

cal.definition.challenge-contract@1.0.0-candidate.1

[Read the complete Challenge Contract record](records/def-cal-definition-challenge-contract.md#def-cal-definition-challenge-contract)

<a id="def-cal-definition-challenge-event"></a>

## Challenge Event

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records that an eligible challenger contested a particular revision under a particular Challenge Contract. It is not the resolution or an automatic change of status.

cal.definition.challenge-event@1.0.0-candidate.1

[Read the complete Challenge Event record](records/def-cal-definition-challenge-event.md#def-cal-definition-challenge-event)

<a id="def-cal-definition-claim-support-compatibility-invariant"></a>

## Claim-Support Compatibility Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A claim’s strength, status or authority effect must stay within the proof, evidence, owner decision or accepted premise offered to support it. Partial or missing support must remain explicit.

cal.definition.claim-support-compatibility-invariant@1.0.0-candidate.1

[Read the complete Claim-Support Compatibility Invariant record](records/def-cal-definition-claim-support-compatibility-invariant.md#def-cal-definition-claim-support-compatibility-invariant)

<a id="def-cal-definition-classification"></a>

## Classification

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Assigns a particular thing and version to declared categories and values. Categorizing it does not change its identity or establish cause, success or authority.

cal.definition.classification@1.0.0-candidate.1

[Read the complete Classification record](records/def-cal-definition-classification.md#def-cal-definition-classification)

<a id="def-cal-definition-classification-assignment"></a>

## Classification Assignment

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records a particular classification value for a particular subject version under an identified scheme and axis, with its basis. Correction creates a successor assignment.

cal.definition.classification-assignment@1.0.0-candidate.1

[Read the complete Classification Assignment record](records/def-cal-definition-classification-assignment.md#def-cal-definition-classification-assignment)

<a id="def-cal-definition-classification-axis"></a>

## Classification Axis

Acceptance: Accepted · Version: `1.0.0-candidate.1`

One declared question used to classify something, such as its kind or lifecycle state. Its answers have a distinct decision or checking purpose.

cal.definition.classification-axis@1.0.0-candidate.1

[Read the complete Classification Axis record](records/def-cal-definition-classification-axis.md#def-cal-definition-classification-axis)

<a id="def-cal-definition-classification-orthogonality-invariant"></a>

## Classification Orthogonality Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Requires classification questions to remain distinct, with dependencies stated explicitly. A convenient duplicate label must not become a second source of truth.

cal.definition.classification-orthogonality-invariant@1.0.0-candidate.1

[Read the complete Classification Orthogonality Invariant record](records/def-cal-definition-classification-orthogonality-invariant.md#def-cal-definition-classification-orthogonality-invariant)

<a id="def-cal-definition-classification-scheme"></a>

## Classification Scheme

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Defines the classification questions, allowed values, applicability and assignment rules. A revised scheme does not silently reinterpret older assignments.

cal.definition.classification-scheme@1.0.0-candidate.1

[Read the complete Classification Scheme record](records/def-cal-definition-classification-scheme.md#def-cal-definition-classification-scheme)

<a id="def-cal-definition-classification-value"></a>

## Classification Value

Acceptance: Accepted · Version: `1.0.0-candidate.1`

One allowed answer within a particular classification question and scheme version. A similar label elsewhere does not make it the same value.

cal.definition.classification-value@1.0.0-candidate.1

[Read the complete Classification Value record](records/def-cal-definition-classification-value.md#def-cal-definition-classification-value)

<a id="def-cal-definition-closed-authority-kind-invariant"></a>

## Closed Authority-Kind Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Requires authority-bearing kinds to belong to an explicitly closed allowed set, with an owner and declared lifecycle. A new kind is blocked pending an owner decision; the source distinguishes this rule from still-pending deterministic enforcement.

cal.definition.closed-authority-kind-invariant@1.0.0-candidate.1

[Read the complete Closed Authority-Kind Invariant record](records/def-cal-definition-closed-authority-kind-invariant.md#def-cal-definition-closed-authority-kind-invariant)

<a id="def-cal-definition-communication-preference"></a>

## Communication Preference

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records a preference about presentation, language, detail or interaction under stated conditions, including expiry and overrides. It does not grant authority or become a policy by being saved.

cal.definition.communication-preference@1.0.0-candidate.1

[Read the complete Communication Preference record](records/def-cal-definition-communication-preference.md#def-cal-definition-communication-preference)

<a id="def-cal-definition-conformance"></a>

## Conformance

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An evidence-supported statement that a particular thing meets a particular contract within stated conditions. Passing some checks does not establish broader compliance.

cal.definition.conformance@1.0.0-candidate.1

[Read the complete Conformance record](records/def-cal-definition-conformance.md#def-cal-definition-conformance)

<a id="def-cal-definition-constitution"></a>

## Constitution

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A versioned, owner-scoped rulebook for selected kinds of subject. Its requirements apply only after the exact version and scope are adopted and the subject matches its selectors; loading it into context does not adopt it.

cal.definition.constitution@1.0.0-candidate.1

[Read the complete Constitution record](records/def-cal-definition-constitution.md#def-cal-definition-constitution)

<a id="def-cal-definition-constraint-cycle-safety-invariant"></a>

## Constraint-Cycle Safety Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Forbids a connection from both constraining another subject’s values and participating in a cycle without an explicit acyclicity constraint. Proposals needing both properties must stop for schema governance and contextuality-obstruction review before influencing work.

cal.definition.constraint-cycle-safety-invariant@1.0.0-candidate.1

[Read the complete Constraint-Cycle Safety Invariant record](records/def-cal-definition-constraint-cycle-safety-invariant.md#def-cal-definition-constraint-cycle-safety-invariant)

<a id="def-cal-definition-contestability-policy"></a>

## Contestability Policy

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Declares how a governed object’s meaning, state or claims may be challenged and who handles the response.

cal.definition.contestability-policy@1.0.0-candidate.1

[Read the complete Contestability Policy record](records/def-cal-definition-contestability-policy.md#def-cal-definition-contestability-policy)

<a id="def-cal-definition-context"></a>

## Context

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A stable frame of relevance and interpretation for one purpose, anchored to exactly one product and, when applicable, one project and one goal, with explicit consumers and source rules.

cal.definition.context@1.0.0-candidate.1

[Read the complete Context record](records/def-cal-definition-context.md#def-cal-definition-context)

<a id="def-cal-definition-context-lineage-record"></a>

## Context Lineage Record

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records how an earlier context identity relates to its successors and which meanings were preserved or changed.

cal.definition.context-lineage-record@1.0.0-candidate.1

[Read the complete Context Lineage Record record](records/def-cal-definition-context-lineage-record.md#def-cal-definition-context-lineage-record)

<a id="def-cal-definition-context-map"></a>

## Context Map

Acceptance: Accepted · Version: `2.0.0-candidate.1`

Owns the declared directional relationship between particular Bounded Context versions. Those contexts do not maintain rival copies of that relationship’s membership.

cal.definition.context-map@2.0.0-candidate.1

[Read the complete Context Map record](records/def-cal-definition-context-map.md#def-cal-definition-context-map)

<a id="def-cal-definition-context-migration-manifest"></a>

## Context Migration Manifest

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A reviewable plan identifying context material to move, destinations, changes, stopping conditions and how to reverse the move.

cal.definition.context-migration-manifest@1.0.0-candidate.1

[Read the complete Context Migration Manifest record](records/def-cal-definition-context-migration-manifest.md#def-cal-definition-context-migration-manifest)

<a id="def-cal-definition-context-profile"></a>

## Context Profile

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Reusable rules for constructing and resolving contexts, including allowed anchors, sources, freshness and succession. It is not a particular product- or project-bound context or a resolved view.

cal.definition.context-profile@1.0.0-candidate.1

[Read the complete Context Profile record](records/def-cal-definition-context-profile.md#def-cal-definition-context-profile)

<a id="def-cal-definition-context-request"></a>

## Context Request

Acceptance: Accepted · Version: `1.0.0-candidate.1`

States what an identified task or consumer needs from a context, including selection and freshness conditions, without changing that context’s identity.

cal.definition.context-request@1.0.0-candidate.1

[Read the complete Context Request record](records/def-cal-definition-context-request.md#def-cal-definition-context-request)

<a id="def-cal-definition-context-view"></a>

## Context View

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The fixed information selection produced for one request at identified source versions, with exclusions and conditions for use and refresh.

cal.definition.context-view@1.0.0-candidate.1

[Read the complete Context View record](records/def-cal-definition-context-view.md#def-cal-definition-context-view)

<a id="def-cal-definition-contract"></a>

## Contract

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A versioned statement of requirements, permissions, prohibitions, interfaces, evidence and breach handling for identified parties or things. The statement is separate from its implementation or proof of compliance.

cal.definition.contract@1.0.0-candidate.1

[Read the complete Contract record](records/def-cal-definition-contract.md#def-cal-definition-contract)

<a id="def-cal-definition-coordination-context"></a>

## Coordination Context

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A saved frame for work: exactly one product, optional project and goal references, a stable purpose, intended users and source rules. It can refer to independently owned domain models without merging them.

cal.definition.coordination-context@1.0.0-candidate.1

[Read the complete Coordination Context record](records/def-cal-definition-coordination-context.md#def-cal-definition-coordination-context)

<a id="def-cav2-d20"></a>

## Craft Method

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A governed way of building systems through smaller construction steps whose results can be recombined, while preserving purpose, choices, evidence and unresolved work.

CAV2-D20@1.0.0-candidate.1

[Read the complete Craft Method record](records/def-cav2-d20.md#def-cav2-d20)

<a id="def-cal-definition-cyberalchemy-construction-method"></a>

## CyberAlchemy Construction Method

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The governed construction path from a product intent to an implementation that can be reviewed, assessed, operated and changed.

cal.definition.cyberalchemy-construction-method@1.0.0-candidate.1

[Read the complete CyberAlchemy Construction Method record](records/def-cal-definition-cyberalchemy-construction-method.md#def-cal-definition-cyberalchemy-construction-method)

<a id="def-cal-definition-cyberalchemy-repository-identity"></a>

## CyberAlchemy Repository Identity

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Identifies the earlier CyberAlchemy v2 repository candidate and its purpose of consolidating dispersed work into a reviewable base. The definition is not evidence of a completed stable release.

cal.definition.cyberalchemy-repository-identity@1.0.0-candidate.1

[Read the complete CyberAlchemy Repository Identity record](records/def-cal-definition-cyberalchemy-repository-identity.md#def-cal-definition-cyberalchemy-repository-identity)

<a id="def-cal-definition-decision"></a>

## Decision

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A recorded authority act selecting an outcome or permitted effect for specified things within stated limits. The choice and evidence that its effect occurred are separate facts.

cal.definition.decision@1.0.0-candidate.1

[Read the complete Decision record](records/def-cal-definition-decision.md#def-cal-definition-decision)

<a id="def-cal-definition-decision-bundle"></a>

## Decision Bundle

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Presents several specific decisions in one review while retaining each decision’s owner, targets and consequences. Shared presentation does not expand authority.

cal.definition.decision-bundle@1.0.0-candidate.1

[Read the complete Decision Bundle record](records/def-cal-definition-decision-bundle.md#def-cal-definition-decision-bundle)

<a id="def-cal-definition-decision-checkpoint"></a>

## Decision Checkpoint · Lab workflow

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A position in a workflow where required decisions or requests can be presented together. It determines where the question appears, not what the reviewer may authorize.

cal.definition.decision-checkpoint@1.0.0-candidate.1

[Read the complete Decision Checkpoint · Lab workflow record](records/def-cal-definition-decision-checkpoint.md#def-cal-definition-decision-checkpoint)

<a id="def-craft-definition-decision-checkpoint"></a>

## Decision Checkpoint · Craft workflow

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A position in a workflow where required decisions or requests can be presented together. It determines where the question appears, not what the reviewer may authorize.

craft.definition.decision-checkpoint@1.0.0-candidate.1

[Read the complete Decision Checkpoint · Craft workflow record](records/def-craft-definition-decision-checkpoint.md#def-craft-definition-decision-checkpoint)

<a id="def-craft-definition-decision-request-set"></a>

## Decision Request Set

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Groups specific questions for one interaction while preserving each request’s owner, scope, target and intended effect.

craft.definition.decision-request-set@1.0.0-candidate.1

[Read the complete Decision Request Set record](records/def-craft-definition-decision-request-set.md#def-craft-definition-decision-request-set)

<a id="def-cal-definition-decision-scope"></a>

## Decision Scope

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The specified subjects, actions, effects, time limits and exclusions covered by one decision. Similar names or shared ownership do not broaden it.

cal.definition.decision-scope@1.0.0-candidate.1

[Read the complete Decision Scope record](records/def-cal-definition-decision-scope.md#def-cal-definition-decision-scope)

<a id="def-cal-definition-definition"></a>

## Definition

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An owner-controlled record stating exactly what a term means, where that meaning applies and how drift can be challenged. Acceptance is separate from draft checks or explanatory wording.

cal.definition.definition@1.0.0-candidate.1

[Read the complete Definition record](records/def-cal-definition-definition.md#def-cal-definition-definition)

<a id="def-cal-definition-delegation"></a>

## Delegation

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An explicit permission from an authorized owner or principal for an agent to perform named actions within stated scope and time limits. The delegator must possess the permission being delegated.

cal.definition.delegation@1.0.0-candidate.1

[Read the complete Delegation record](records/def-cal-definition-delegation.md#def-cal-definition-delegation)

<a id="def-cal-definition-derived-refresh"></a>

## Derived Refresh

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Regenerates and validates a view from unchanged designated machine input under an exact generator binding. It creates no meaning revision, representation revision, decision or authority effect; generator changes are governed separately.

cal.definition.derived-refresh@1.0.0-candidate.1

[Read the complete Derived Refresh record](records/def-cal-definition-derived-refresh.md#def-cal-definition-derived-refresh)

<a id="def-cal-definition-discipline"></a>

## Discipline

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A recurring practice across capabilities with evidence, a steward and a hardening route. Recurrence supports review but does not itself promote the practice to authority.

cal.definition.discipline@1.0.0-candidate.1

[Read the complete Discipline record](records/def-cal-definition-discipline.md#def-cal-definition-discipline)

<a id="def-cal-definition-drift-assessment"></a>

## Drift Assessment

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Compares declared and observed versions, meanings, connections, behavior or freshness at a specified time. Finding a mismatch does not establish its cause or permission to fix it.

cal.definition.drift-assessment@1.0.0-candidate.1

[Read the complete Drift Assessment record](records/def-cal-definition-drift-assessment.md#def-cal-definition-drift-assessment)

<a id="def-cal-definition-effect"></a>

## Effect

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A stated change to state, rights, obligations, external conditions or interpretation. Intending, authorizing, attempting and observing that change are separate facts.

cal.definition.effect@1.0.0-candidate.1

[Read the complete Effect record](records/def-cal-definition-effect.md#def-cal-definition-effect)

<a id="def-cal-definition-evaluation"></a>

## Evaluation

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Executes stated checks against identified inputs and records each result, including checks that could not be evaluated.

cal.definition.evaluation@1.0.0-candidate.1

[Read the complete Evaluation record](records/def-cal-definition-evaluation.md#def-cal-definition-evaluation)

<a id="def-cal-definition-evidence"></a>

## Evidence

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Inspectable material bearing on a particular claim within stated conditions. Support or opposition must be assessed; the material does not decide acceptance by itself.

cal.definition.evidence@1.0.0-candidate.1

[Read the complete Evidence record](records/def-cal-definition-evidence.md#def-cal-definition-evidence)

<a id="def-cal-definition-evidence-set"></a>

## Evidence Set

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Organizes evidence for a stated question, including material against the conclusion and gaps in support.

cal.definition.evidence-set@1.0.0-candidate.1

[Read the complete Evidence Set record](records/def-cal-definition-evidence-set.md#def-cal-definition-evidence-set)

<a id="def-cal-definition-exact-publication-authorization-invariant"></a>

## Exact Publication Authorization Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

For private material, each source owner must authorize an exact candidate slice and its permitted use. After private generation and validation, the publishing principal separately approves the exact finished bytes, audience, channel and claim limits.

cal.definition.exact-publication-authorization-invariant@1.0.0-candidate.1

[Read the complete Exact Publication Authorization Invariant record](records/def-cal-definition-exact-publication-authorization-invariant.md#def-cal-definition-exact-publication-authorization-invariant)

<a id="def-cal-definition-experience-evidence-formation-method"></a>

## Experience Evidence Formation Method

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A route for turning interface observations and lessons into proposed reusable rules through evidence, later use, challenge and owner review.

cal.definition.experience-evidence-formation-method@1.0.0-candidate.1

[Read the complete Experience Evidence Formation Method record](records/def-cal-definition-experience-evidence-formation-method.md#def-cal-definition-experience-evidence-formation-method)

<a id="def-cal-definition-experiment-design"></a>

## Experiment Design

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The plan specifying conditions, variables, measurements, comparisons and stopping rules before an experiment is claimed to have run.

cal.definition.experiment-design@1.0.0-candidate.1

[Read the complete Experiment Design record](records/def-cal-definition-experiment-design.md#def-cal-definition-experiment-design)

<a id="def-cal-definition-experiment-run"></a>

## Experiment Run

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A record of one execution of an experiment design, including conditions, deviations and observations.

cal.definition.experiment-run@1.0.0-candidate.1

[Read the complete Experiment Run record](records/def-cal-definition-experiment-run.md#def-cal-definition-experiment-run)

<a id="def-cal-definition-failure"></a>

## Failure

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An evidence-supported inability of a particular thing and version to meet a specified requirement under stated conditions. It does not alone establish cause, blame or permission to change the system.

cal.definition.failure@1.0.0-candidate.1

[Read the complete Failure record](records/def-cal-definition-failure.md#def-cal-definition-failure)

<a id="def-cal-definition-failure-assessment"></a>

## Failure Assessment

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Examines a particular failure or group of failures, keeping occurrence, pattern, cause, impact, containment, recovery and uncertainty distinct. Recovery can coexist with an unresolved cause.

cal.definition.failure-assessment@1.0.0-candidate.1

[Read the complete Failure Assessment record](records/def-cal-definition-failure-assessment.md#def-cal-definition-failure-assessment)

<a id="def-cal-definition-failure-control-binding"></a>

## Failure Control Binding

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Associates a particular failure-pattern version with one control and its primary role: prevent, detect, contain, recover or compensate. It records intent, not proof of execution or effectiveness.

cal.definition.failure-control-binding@1.0.0-candidate.1

[Read the complete Failure Control Binding record](records/def-cal-definition-failure-control-binding.md#def-cal-definition-failure-control-binding)

<a id="def-cal-definition-failure-mode"></a>

## Failure Mode

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A reusable description of a distinct possible failure under stated conditions. It may exist before any actual failure is observed.

cal.definition.failure-mode@1.0.0-candidate.1

[Read the complete Failure Mode record](records/def-cal-definition-failure-mode.md#def-cal-definition-failure-mode)

<a id="def-cal-definition-failure-occurrence"></a>

## Failure Occurrence

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records evidence of one actual or suspected failure episode involving a particular version and requirement. The cause and wider consequences may remain uncertain.

cal.definition.failure-occurrence@1.0.0-candidate.1

[Read the complete Failure Occurrence record](records/def-cal-definition-failure-occurrence.md#def-cal-definition-failure-occurrence)

<a id="def-cal-definition-feedback-record"></a>

## Feedback Record

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A saved response such as a correction, rejection, preference or requirement change, with its source, target, time and context identified. Feedback is not automatically fact or permission.

cal.definition.feedback-record@1.0.0-candidate.1

[Read the complete Feedback Record record](records/def-cal-definition-feedback-record.md#def-cal-definition-feedback-record)

<a id="def-cal-definition-finding"></a>

## Finding

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An attributable conclusion stating what the evidence supports and its limits. It is not automatically a decision or policy.

cal.definition.finding@1.0.0-candidate.1

[Read the complete Finding record](records/def-cal-definition-finding.md#def-cal-definition-finding)

<a id="def-cal-definition-four-facet-artifact-invariant"></a>

## Four-Facet Artifact Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Requires governed actions to identify classification, schema, a human-continuation view and a machine-checkable view. Missing aspects must be recorded with an owner and whether work may continue, wait or is blocked.

cal.definition.four-facet-artifact-invariant@1.0.0-candidate.1

[Read the complete Four-Facet Artifact Invariant record](records/def-cal-definition-four-facet-artifact-invariant.md#def-cal-definition-four-facet-artifact-invariant)

<a id="def-cal-definition-gate"></a>

## Gate

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An owner-scoped checkpoint deciding or routing whether a candidate may proceed, proceed with named risk, stop or defer. Its criteria, evidence, verdicts and consequences must be explicit.

cal.definition.gate@1.0.0-candidate.1

[Read the complete Gate record](records/def-cal-definition-gate.md#def-cal-definition-gate)

<a id="def-cal-definition-generated-output"></a>

## Generated Output

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A reproducible result from exact inputs and a particular generator version, with origin and consistency checks. An explicit type contract can designate it as a canonical record; generation does not make it a second semantic authority.

cal.definition.generated-output@1.0.0-candidate.1

[Read the complete Generated Output record](records/def-cal-definition-generated-output.md#def-cal-definition-generated-output)

<a id="def-cav2-d59"></a>

## Goal

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The future result a project seeks, with the conditions and evidence its owner needs before declaring achievement.

CAV2-D59@1.0.0-candidate.1

[Read the complete Goal record](records/def-cav2-d59.md#def-cav2-d59)

<a id="def-cal-definition-govern-ux-ui-knowledge-capability"></a>

## Govern UX/UI Knowledge

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The process for retaining and reviewing interface evidence and lessons without treating appearance, screenshots or passing browser checks as proof of human experience.

cal.definition.govern-ux-ui-knowledge-capability@1.0.0-candidate.1

[Read the complete Govern UX/UI Knowledge record](records/def-cal-definition-govern-ux-ui-knowledge-capability.md#def-cal-definition-govern-ux-ui-knowledge-capability)

<a id="def-cal-definition-governance-event-history"></a>

## Governance Event History

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A history retaining complete governance observations linked to particular semantic events and upstream evidence. It records governance state; it does not create policies or decisions.

cal.definition.governance-event-history@1.0.0-candidate.1

[Read the complete Governance Event History record](records/def-cal-definition-governance-event-history.md#def-cal-definition-governance-event-history)

<a id="def-cal-definition-governance-axis-independence-invariant"></a>

## Governance-Axis Independence Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Requires kind, status, evidence confidence, commitment confidence, provenance and owner to remain distinct when they matter to a decision. One dimension cannot silently answer another: acceptance does not establish strong evidence.

cal.definition.governance-axis-independence-invariant@1.0.0-candidate.1

[Read the complete Governance-Axis Independence Invariant record](records/def-cal-definition-governance-axis-independence-invariant.md#def-cal-definition-governance-axis-independence-invariant)

<a id="def-cal-definition-governed-model"></a>

## Governed Model

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A versioned model of concepts, rules, structures or behavior with scope, owner, sources, assumptions, checks, lifecycle and challenge handling. It is not automatically an ontology, implementation or accepted truth.

cal.definition.governed-model@1.0.0-candidate.1

[Read the complete Governed Model record](records/def-cal-definition-governed-model.md#def-cal-definition-governed-model)

<a id="def-cal-definition-hypothesis"></a>

## Hypothesis

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A proposition framed so evidence can test it. It remains distinct from an assumption already chosen as a premise.

cal.definition.hypothesis@1.0.0-candidate.1

[Read the complete Hypothesis record](records/def-cal-definition-hypothesis.md#def-cal-definition-hypothesis)

<a id="def-cal-definition-identity-carrier"></a>

## Identity Carrier

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The designated record identifying one particular thing. Folder names, ownership and connections cannot silently change that identity.

cal.definition.identity-carrier@1.0.0-candidate.1

[Read the complete Identity Carrier record](records/def-cal-definition-identity-carrier.md#def-cal-definition-identity-carrier)

<a id="def-cal-definition-identity-claim"></a>

## Identity Claim

Acceptance: Accepted · Version: `1.0.0-candidate.1`

States that a reference belongs to a person and the basis for believing it. Establishing identity does not grant a role or permission.

cal.definition.identity-claim@1.0.0-candidate.1

[Read the complete Identity Claim record](records/def-cal-definition-identity-claim.md#def-cal-definition-identity-claim)

<a id="def-cal-definition-identity-lineage"></a>

## Identity Lineage

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records continuity and change across a rename or successor, with explicit ownership. Similar names or contents are insufficient to establish the same identity.

cal.definition.identity-lineage@1.0.0-candidate.1

[Read the complete Identity Lineage record](records/def-cal-definition-identity-lineage.md#def-cal-definition-identity-lineage)

<a id="def-cal-definition-identity-relation"></a>

## Identity Relation

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An explicit relationship between separately identified things. Linking them does not make them identical or transfer authority.

cal.definition.identity-relation@1.0.0-candidate.1

[Read the complete Identity Relation record](records/def-cal-definition-identity-relation.md#def-cal-definition-identity-relation)

<a id="def-cal-definition-implementation"></a>

## Implementation

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A versioned technical realization with sources, owner, interfaces, build or deployment information and evidence. Its existence does not prove live operation, compliance or value.

cal.definition.implementation@1.0.0-candidate.1

[Read the complete Implementation record](records/def-cal-definition-implementation.md#def-cal-definition-implementation)

<a id="def-cal-definition-improvement-signal"></a>

## Improvement Signal

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An identifiable indication of a possible weakness or opportunity that can be grouped, assessed and routed. It does not yet establish recurrence, cause, benefit or permission.

cal.definition.improvement-signal@1.0.0-candidate.1

[Read the complete Improvement Signal record](records/def-cal-definition-improvement-signal.md#def-cal-definition-improvement-signal)

<a id="def-cal-definition-improvement-target"></a>

## Improvement Target

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An owner-reviewed, deduplicated statement of a recurring weakness or opportunity routed into research, experiments or technical changes. It does not authorize automatic self-modification.

cal.definition.improvement-target@1.0.0-candidate.1

[Read the complete Improvement Target record](records/def-cal-definition-improvement-target.md#def-cal-definition-improvement-target)

<a id="def-cal-definition-incident"></a>

## Incident

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Coordinates response and accountability for related failures or uncertain impacts, with ownership, timeline, decisions and closure. Closing it retains evidence and unresolved obligations.

cal.definition.incident@1.0.0-candidate.1

[Read the complete Incident record](records/def-cal-definition-incident.md#def-cal-definition-incident)

<a id="def-cal-definition-intent"></a>

## Intent

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The desired outcome and constraints before a particular solution is selected.

cal.definition.intent@1.0.0-candidate.1

[Read the complete Intent record](records/def-cal-definition-intent.md#def-cal-definition-intent)

<a id="def-cal-definition-intent-resolution"></a>

## Intent Resolution

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An owner’s choice of how to address one intent and how satisfaction will be assessed. Selection does not prove delivery or authorize unrelated work.

cal.definition.intent-resolution@1.0.0-candidate.1

[Read the complete Intent Resolution record](records/def-cal-definition-intent-resolution.md#def-cal-definition-intent-resolution)

<a id="def-cal-definition-interface-claim-support-compatibility-invariant"></a>

## Interface Claim-Support Compatibility Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Browser evidence can support claims about what occurred on a page. Claims about human understanding, trust or preference need suitable human evidence.

cal.definition.interface-claim-support-compatibility-invariant@1.0.0-candidate.1

[Read the complete Interface Claim-Support Compatibility Invariant record](records/def-cal-definition-interface-claim-support-compatibility-invariant.md#def-cal-definition-interface-claim-support-compatibility-invariant)

<a id="def-cal-definition-invariant"></a>

## Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A condition the system must preserve. It constrains system behavior, separately from an axiom about the world and the rules used to enforce it.

cal.definition.invariant@1.0.0-candidate.1

[Read the complete Invariant record](records/def-cal-definition-invariant.md#def-cal-definition-invariant)

<a id="def-cal-definition-ledger"></a>

## Ledger

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An ordered collection of identifiable entries with declared entry, integrity, correction, reconciliation and retention rules. It is not inherently append-only, true or authoritative.

cal.definition.ledger@1.0.0-candidate.1

[Read the complete Ledger record](records/def-cal-definition-ledger.md#def-cal-definition-ledger)

<a id="def-cal-definition-lesson-application"></a>

## Lesson Application

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records use or deliberate non-use of one lesson version in later work. Showing, selecting, using and benefiting from the lesson are separate facts.

cal.definition.lesson-application@1.0.0-candidate.1

[Read the complete Lesson Application record](records/def-cal-definition-lesson-application.md#def-cal-definition-lesson-application)

<a id="def-cal-definition-lesson-outcome-assessment"></a>

## Lesson Outcome Assessment

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Compares a lesson’s predicted benefit and contradicting conditions with evidence from a particular application. Task completion or self-report alone does not establish benefit.

cal.definition.lesson-outcome-assessment@1.0.0-candidate.1

[Read the complete Lesson Outcome Assessment record](records/def-cal-definition-lesson-outcome-assessment.md#def-cal-definition-lesson-outcome-assessment)

<a id="def-cal-definition-measurement-method"></a>

## Measurement Method

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A reproducible procedure for measuring a property under stated conditions, with units, tools, calibration, computation and uncertainty handling identified.

cal.definition.measurement-method@1.0.0-candidate.1

[Read the complete Measurement Method record](records/def-cal-definition-measurement-method.md#def-cal-definition-measurement-method)

<a id="def-cal-definition-measurement-result"></a>

## Measurement Result

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The saved values and evidence from one execution of a particular measurement method against a particular subject version. It is separate from the method and later interpretation.

cal.definition.measurement-result@1.0.0-candidate.1

[Read the complete Measurement Result record](records/def-cal-definition-measurement-result.md#def-cal-definition-measurement-result)

<a id="def-cav2-d32"></a>

## Method

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A repeatable, governed transformation with inputs, actions and checkable results that preserves unresolved work.

CAV2-D32@1.0.0-candidate.1

[Read the complete Method record](records/def-cav2-d32.md#def-cav2-d32)

<a id="def-cal-definition-model-instance-binding"></a>

## Model Instance Binding

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records how one local model instance relates to a particular shared parent model, including inherited requirements, permitted extensions and adoption. Their identities, owners and authority remain separate.

cal.definition.model-instance-binding@1.0.0-candidate.1

[Read the complete Model Instance Binding record](records/def-cal-definition-model-instance-binding.md#def-cal-definition-model-instance-binding)

<a id="def-cal-definition-observation"></a>

## Observation

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records what was seen or measured during a Research or Experiment Run, with conditions and uncertainty, before interpreting its meaning.

cal.definition.observation@1.0.0-candidate.1

[Read the complete Observation record](records/def-cal-definition-observation.md#def-cal-definition-observation)

<a id="def-cal-definition-ontology"></a>

## Ontology

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A governed structured model of concepts, things and relationships, with rules for representation, evidence, lifecycle and use.

cal.definition.ontology@1.0.0-candidate.1

[Read the complete Ontology record](records/def-cal-definition-ontology.md#def-cal-definition-ontology)

<a id="def-cal-definition-ontology-cut"></a>

## Ontology Cut

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A rebuilt, fixed and consistent recorded ontology state at particular positions in its semantic and governance histories. It does not replace those histories as reconstruction sources.

cal.definition.ontology-cut@1.0.0-candidate.1

[Read the complete Ontology Cut record](records/def-cal-definition-ontology-cut.md#def-cal-definition-ontology-cut)

<a id="def-cal-definition-ontology-edge"></a>

## Ontology Edge

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An independently identified graph connection representing a particular global Typed Relation or a separately declared ontology-local relationship. A local edge does not become a global connection.

cal.definition.ontology-edge@1.0.0-candidate.1

[Read the complete Ontology Edge record](records/def-cal-definition-ontology-edge.md#def-cal-definition-ontology-edge)

<a id="def-cal-definition-ontology-manifest"></a>

## Ontology Manifest

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The designated identity and configuration record for an ontology, identifying its model, owners, policies, connection registry and runtime choices. It is not a snapshot of all represented objects.

cal.definition.ontology-manifest@1.0.0-candidate.1

[Read the complete Ontology Manifest record](records/def-cal-definition-ontology-manifest.md#def-cal-definition-ontology-manifest)

<a id="def-cal-definition-ontology-node"></a>

## Ontology Node

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A separately identified representation of one particular thing and version inside an ontology, with sources and governance details. It does not replace the represented thing or prove its claims.

cal.definition.ontology-node@1.0.0-candidate.1

[Read the complete Ontology Node record](records/def-cal-definition-ontology-node.md#def-cal-definition-ontology-node)

<a id="def-cal-definition-ontology-view"></a>

## Ontology View

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A fixed selection from one consistent recorded ontology state for an identified purpose and consumer, with source positions, exclusions and use and expiry conditions.

cal.definition.ontology-view@1.0.0-candidate.1

[Read the complete Ontology View record](records/def-cal-definition-ontology-view.md#def-cal-definition-ontology-view)

<a id="def-cal-definition-operational-learning-cycle"></a>

## Operational Learning Cycle

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Turns identifiable agent work into reviewed interpretations, proposed advice, later applications and outcome assessments. Improvements require their own owner-routed changes.

cal.definition.operational-learning-cycle@1.0.0-candidate.1

[Read the complete Operational Learning Cycle record](records/def-cal-definition-operational-learning-cycle.md#def-cal-definition-operational-learning-cycle)

<a id="def-cal-definition-operational-lesson"></a>

## Operational Lesson

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Versioned advice for future project work with evidence, applicability, exclusions, predicted benefit and a result that would contradict it. Saving advice does not turn it into a policy or permission.

cal.definition.operational-lesson@1.0.0-candidate.1

[Read the complete Operational Lesson record](records/def-cal-definition-operational-lesson.md#def-cal-definition-operational-lesson)

<a id="def-cal-definition-operational-observation"></a>

## Operational Observation

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A record of information observed during ordinary project work outside research or experiment-specific observations. It does not alone establish cause or the required response.

cal.definition.operational-observation@1.0.0-candidate.1

[Read the complete Operational Observation record](records/def-cal-definition-operational-observation.md#def-cal-definition-operational-observation)

<a id="def-cal-definition-parent-instance-authority-separation-invariant"></a>

## Parent-Instance Authority Separation Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Keeps the owner and authority of a shared parent model separate from those of a local instance. An explicit binding records their relationship without letting either silently rewrite the other.

cal.definition.parent-instance-authority-separation-invariant@1.0.0-candidate.1

[Read the complete Parent-Instance Authority Separation Invariant record](records/def-cal-definition-parent-instance-authority-separation-invariant.md#def-cal-definition-parent-instance-authority-separation-invariant)

<a id="def-cal-definition-person"></a>

## Person

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A human being, separately identified from accounts, roles and records describing them.

cal.definition.person@1.0.0-candidate.1

[Read the complete Person record](records/def-cal-definition-person.md#def-cal-definition-person)

<a id="def-cal-definition-person-reference"></a>

## Person Reference

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The minimum record needed to identify a person for a stated purpose, without duplicating their full identity record.

cal.definition.person-reference@1.0.0-candidate.1

[Read the complete Person Reference record](records/def-cal-definition-person-reference.md#def-cal-definition-person-reference)

<a id="def-cal-definition-policy"></a>

## Policy

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A versioned rule set issued within a particular authority scope, specifying required or prohibited actions and handling. It does not execute itself or grant authority beyond its issuer.

cal.definition.policy@1.0.0-candidate.1

[Read the complete Policy record](records/def-cal-definition-policy.md#def-cal-definition-policy)

<a id="def-cal-definition-preference-application-assessment"></a>

## Preference Application Assessment

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Checks whether a particular communication preference applies to one output, conflicts, is overridden or cannot be followed. It does not prove satisfaction or rewrite the preference.

cal.definition.preference-application-assessment@1.0.0-candidate.1

[Read the complete Preference Application Assessment record](records/def-cal-definition-preference-application-assessment.md#def-cal-definition-preference-application-assessment)

<a id="def-cal-definition-premise"></a>

## Premise

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An explicit assumption selected for the present work. It remains identified so conclusions can be revisited if it changes.

cal.definition.premise@1.0.0-candidate.1

[Read the complete Premise record](records/def-cal-definition-premise.md#def-cal-definition-premise)

<a id="def-cal-definition-principal"></a>

## Principal

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An identity recognized within a particular authentication, authorization, ownership or accountability boundary. Recognition at one boundary does not grant rights at others.

cal.definition.principal@1.0.0-candidate.1

[Read the complete Principal record](records/def-cal-definition-principal.md#def-cal-definition-principal)

<a id="def-cal-definition-principal-reference"></a>

## Principal Reference

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A minimal reference allowing a record to resolve the relevant principal identity and integrity information without copying the full identity record.

cal.definition.principal-reference@1.0.0-candidate.1

[Read the complete Principal Reference record](records/def-cal-definition-principal-reference.md#def-cal-definition-principal-reference)

<a id="def-cal-definition-product"></a>

## Product

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The continuing offering that promises value to participants. Particular projects and implementations serve it while retaining their own identities.

cal.definition.product@1.0.0-candidate.1

[Read the complete Product record](records/def-cal-definition-product.md#def-cal-definition-product)

<a id="def-cal-definition-product-capability"></a>

## Product Capability

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An outcome the product should enable for identified consumers, separate from the technology selected to provide it.

cal.definition.product-capability@1.0.0-candidate.1

[Read the complete Product Capability record](records/def-cal-definition-product-capability.md#def-cal-definition-product-capability)

<a id="def-cal-definition-product-thesis"></a>

## Product Thesis

Acceptance: Accepted · Version: `1.0.0-candidate.1`

States who the product serves, the expected value, important constraints and evidence that could change those propositions.

cal.definition.product-thesis@1.0.0-candidate.1

[Read the complete Product Thesis record](records/def-cal-definition-product-thesis.md#def-cal-definition-product-thesis)

<a id="def-cav2-d60"></a>

## Project

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A continuing coordination identity for a particular effort, keeping its goals, decisions, evidence and work together across changes to plans or files.

CAV2-D60@1.0.0-candidate.1

[Read the complete Project record](records/def-cav2-d60.md#def-cav2-d60)

<a id="def-cal-definition-project-governance-event-history"></a>

## Project Governance Event History

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Retains why particular Project State changes were accepted, linking authorization and evidence to exact change events. It does not alter the resulting state or originate authority.

cal.definition.project-governance-event-history@1.0.0-candidate.1

[Read the complete Project Governance Event History record](records/def-cal-definition-project-governance-event-history.md#def-cal-definition-project-governance-event-history)

<a id="def-cal-definition-project-semantic-event-history"></a>

## Project Semantic Event History

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Retains complete resulting Project State changes and their predecessors in order so state can be reconstructed. It records what changed, not whether the change was authorized.

cal.definition.project-semantic-event-history@1.0.0-candidate.1

[Read the complete Project Semantic Event History record](records/def-cal-definition-project-semantic-event-history.md#def-cal-definition-project-semantic-event-history)

<a id="def-cal-definition-project-state"></a>

## Project State

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The project’s saved records, definitions, decisions, evidence, histories and connections. It belongs to the project and its record owners, not private agent memory. Included records retain their own standing; accepting the state does not automatically promote its sources.

cal.definition.project-state@1.0.0-candidate.1

[Read the complete Project State record](records/def-cal-definition-project-state.md#def-cal-definition-project-state)

<a id="def-cal-definition-projection-specification"></a>

## Projection Specification

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Identifies when a concept needs a governed view to preserve its evidence, relationships, lifecycle, ownership and challenge behavior. That view does not itself decide authority.

cal.definition.projection-specification@1.0.0-candidate.1

[Read the complete Projection Specification record](records/def-cal-definition-projection-specification.md#def-cal-definition-projection-specification)

<a id="def-cal-definition-prototype-first-domainspec-construction-invariant"></a>

## Prototype-First DomainSpec Construction Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Learn with explicit prototypes, then freeze and assess a particular product only when its model is coherent. Product approval and real-world authority decisions remain separate.

cal.definition.prototype-first-domainspec-construction-invariant@1.0.0-candidate.1

[Read the complete Prototype-First DomainSpec Construction Invariant record](records/def-cal-definition-prototype-first-domainspec-construction-invariant.md#def-cal-definition-prototype-first-domainspec-construction-invariant)

<a id="def-cal-definition-provenance"></a>

## Provenance

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A traceable account of where information came from, who or what produced it and the transformations and versions involved.

cal.definition.provenance@1.0.0-candidate.1

[Read the complete Provenance record](records/def-cal-definition-provenance.md#def-cal-definition-provenance)

<a id="def-cal-definition-relation-kind"></a>

## Relation Kind

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A versioned rule for one directional connection meaning, a finite set of allowed source–target kind pairs and required additional details. Separate lists do not permit every combination.

cal.definition.relation-kind@1.0.0-candidate.1

[Read the complete Relation Kind record](records/def-cal-definition-relation-kind.md#def-cal-definition-relation-kind)

<a id="def-cal-definition-repository-migration-manifest"></a>

## Repository Migration Manifest

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An exact moving plan identifying source items, destinations, content fingerprints, collision handling and rollback scope. It neither performs nor authorizes the move.

cal.definition.repository-migration-manifest@1.0.0-candidate.1

[Read the complete Repository Migration Manifest record](records/def-cal-definition-repository-migration-manifest.md#def-cal-definition-repository-migration-manifest)

<a id="def-cal-definition-representation-revision"></a>

## Representation Revision

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A new designated machine encoding or representation contract that preserves the artifact’s accepted meaning. Earlier contents remain recorded rather than being silently overwritten.

cal.definition.representation-revision@1.0.0-candidate.1

[Read the complete Representation Revision record](records/def-cal-definition-representation-revision.md#def-cal-definition-representation-revision)

<a id="def-cal-definition-research-inquiry"></a>

## Research Inquiry

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Defines a research question, scope, source rules, method and stopping conditions before the investigation runs.

cal.definition.research-inquiry@1.0.0-candidate.1

[Read the complete Research Inquiry record](records/def-cal-definition-research-inquiry.md#def-cal-definition-research-inquiry)

<a id="def-cal-definition-research-run"></a>

## Research Run

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records what a particular research attempt actually did, with its selected inputs, method and results.

cal.definition.research-run@1.0.0-candidate.1

[Read the complete Research Run record](records/def-cal-definition-research-run.md#def-cal-definition-research-run)

<a id="def-cal-definition-residue"></a>

## Residue

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Meaningful information, distinctions or obligations that remain unresolved or were not preserved by the current representation or work.

cal.definition.residue@1.0.0-candidate.1

[Read the complete Residue record](records/def-cal-definition-residue.md#def-cal-definition-residue)

<a id="def-cal-definition-residue-escalation-method"></a>

## Residue Escalation Method

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records an unresolved gap, its evidence and owner route, then refers it to a participant able to decide or repair it.

cal.definition.residue-escalation-method@1.0.0-candidate.1

[Read the complete Residue Escalation Method record](records/def-cal-definition-residue-escalation-method.md#def-cal-definition-residue-escalation-method)

<a id="def-cal-definition-residue-measurement"></a>

## Residue Measurement

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Measures distinctions, uncertainty or information loss exposed by a declared operation. The mathematical interpretation, measure, scope and status must be stated before it influences governance.

cal.definition.residue-measurement@1.0.0-candidate.1

[Read the complete Residue Measurement record](records/def-cal-definition-residue-measurement.md#def-cal-definition-residue-measurement)

<a id="def-cal-definition-responsibility"></a>

## Responsibility

Acceptance: Accepted · Version: `1.0.0-candidate.1`

What a participant must answer for. Responsibility is distinct from permission to authorize particular actions.

cal.definition.responsibility@1.0.0-candidate.1

[Read the complete Responsibility record](records/def-cal-definition-responsibility.md#def-cal-definition-responsibility)

<a id="def-cal-definition-review"></a>

## Review

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An identifiable assessment of particular versions against stated questions, criteria and evidence. Review is separate from acceptance, execution or permission to apply changes.

cal.definition.review@1.0.0-candidate.1

[Read the complete Review record](records/def-cal-definition-review.md#def-cal-definition-review)

<a id="def-cal-definition-role"></a>

## Role

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A named position and its responsibilities, separately from the person or team occupying it.

cal.definition.role@1.0.0-candidate.1

[Read the complete Role record](records/def-cal-definition-role.md#def-cal-definition-role)

<a id="def-cal-definition-role-assignment"></a>

## Role Assignment

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records who holds a role, within which scope and time interval. It does not silently add team membership or authority.

cal.definition.role-assignment@1.0.0-candidate.1

[Read the complete Role Assignment record](records/def-cal-definition-role-assignment.md#def-cal-definition-role-assignment)

<a id="def-cal-definition-root-axis-independence-invariant"></a>

## Root-Axis Independence Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Keeps separately governed dimensions—such as status, owner, representation and validation—independently variable unless an explicit rule relates them. Advancing one must not silently advance or authorize another.

cal.definition.root-axis-independence-invariant@1.0.0-candidate.1

[Read the complete Root-Axis Independence Invariant record](records/def-cal-definition-root-axis-independence-invariant.md#def-cal-definition-root-axis-independence-invariant)

<a id="def-cal-definition-schema"></a>

## Schema

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Specifies permitted structure, fields, constraints and connections. Structural validity does not establish truth, ownership, permission or acceptance.

cal.definition.schema@1.0.0-candidate.1

[Read the complete Schema record](records/def-cal-definition-schema.md#def-cal-definition-schema)

<a id="def-cal-definition-schema-evolution-invariant"></a>

## Schema Evolution Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Requires schema changes to retain provenance and declare how mistakes will be detected, or record the unresolved validation gap and its owner.

cal.definition.schema-evolution-invariant@1.0.0-candidate.1

[Read the complete Schema Evolution Invariant record](records/def-cal-definition-schema-evolution-invariant.md#def-cal-definition-schema-evolution-invariant)

<a id="def-cal-definition-semantic-epoch"></a>

## Semantic Epoch

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An owner-selected version of an artifact’s governing meaning. A material meaning change requires a successor; changed encoding alone does not.

cal.definition.semantic-epoch@1.0.0-candidate.1

[Read the complete Semantic Epoch record](records/def-cal-definition-semantic-epoch.md#def-cal-definition-semantic-epoch)

<a id="def-cal-definition-semantic-event-history"></a>

## Semantic Event History

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Retains complete resulting meaning-bearing states for an ontology subject in order for reconstruction. Its generated snapshots do not become competing history sources.

cal.definition.semantic-event-history@1.0.0-candidate.1

[Read the complete Semantic Event History record](records/def-cal-definition-semantic-event-history.md#def-cal-definition-semantic-event-history)

<a id="def-cal-definition-semantic-primitive"></a>

## Semantic Primitive

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A base semantic kind available for building more specialized kinds under the declared model.

cal.definition.semantic-primitive@1.0.0-candidate.1

[Read the complete Semantic Primitive record](records/def-cal-definition-semantic-primitive.md#def-cal-definition-semantic-primitive)

<a id="def-cal-definition-session-memory"></a>

## Session Memory

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Temporary working information owned by exactly one agent session. It ends with that session and cannot be shared as hidden private memory with another.

cal.definition.session-memory@1.0.0-candidate.1

[Read the complete Session Memory record](records/def-cal-definition-session-memory.md#def-cal-definition-session-memory)

<a id="def-cal-definition-source"></a>

## Source

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An identifiable origin from which information or a claim was obtained, with a resolvable reference and integrity boundary. Origin alone does not establish truth, freshness or authority.

cal.definition.source@1.0.0-candidate.1

[Read the complete Source record](records/def-cal-definition-source.md#def-cal-definition-source)

<a id="def-cal-definition-source-ledgered-consolidation"></a>

## Source-Ledgered Consolidation

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Combines dispersed work while recording each source group, its authority status and its review route. Synthesis and copying do not themselves grant authority.

cal.definition.source-ledgered-consolidation@1.0.0-candidate.1

[Read the complete Source-Ledgered Consolidation record](records/def-cal-definition-source-ledgered-consolidation.md#def-cal-definition-source-ledgered-consolidation)

<a id="def-cal-definition-stable-repository"></a>

## Stable Repository

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A repository meeting declared criteria for a trustworthy, understandable and usable base. A release still needs evidence and the appropriate owner decision.

cal.definition.stable-repository@1.0.0-candidate.1

[Read the complete Stable Repository record](records/def-cal-definition-stable-repository.md#def-cal-definition-stable-repository)

<a id="def-cal-definition-stable-repository-stewardship"></a>

## Stable Repository Stewardship

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The ongoing maintenance that preserves repository clarity, trustworthy source selection and readiness after initial construction.

cal.definition.stable-repository-stewardship@1.0.0-candidate.1

[Read the complete Stable Repository Stewardship record](records/def-cal-definition-stable-repository-stewardship.md#def-cal-definition-stable-repository-stewardship)

<a id="def-cal-definition-team"></a>

## Team

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A continuing group identity that remains distinct from its changing membership.

cal.definition.team@1.0.0-candidate.1

[Read the complete Team record](records/def-cal-definition-team.md#def-cal-definition-team)

<a id="def-cal-definition-team-membership"></a>

## Team Membership

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records a person’s belonging to a team for a period, separately from their role, responsibilities or authority.

cal.definition.team-membership@1.0.0-candidate.1

[Read the complete Team Membership record](records/def-cal-definition-team-membership.md#def-cal-definition-team-membership)

<a id="def-cal-definition-tool"></a>

## Tool

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An invocable resource with a versioned interface, input and output requirements, failure limits and evidence route. Availability does not grant permission or prove successful use.

cal.definition.tool@1.0.0-candidate.1

[Read the complete Tool record](records/def-cal-definition-tool.md#def-cal-definition-tool)

<a id="def-cal-definition-traceability"></a>

## Traceability

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The ability to follow explicit links between purpose, sources, decisions, changes, results and subsequent work.

cal.definition.traceability@1.0.0-candidate.1

[Read the complete Traceability record](records/def-cal-definition-traceability.md#def-cal-definition-traceability)

<a id="def-cal-definition-typed-connection-extension-rule"></a>

## Typed Connection Extension Rule

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Specifies how new global connection kinds or permitted pairs are declared, reviewed and admitted with endpoint contracts, ownership and challenge rules. Local graph edges and endpoint registration do not create global permission.

cal.definition.typed-connection-extension-rule@1.0.0-candidate.1

[Read the complete Typed Connection Extension Rule record](records/def-cal-definition-typed-connection-extension-rule.md#def-cal-definition-typed-connection-extension-rule)

<a id="def-cal-definition-typed-coupling-invariant"></a>

## Typed Coupling Invariant

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Requires a dependency, influence, constraint or co-change between separately governed subjects to be an explicit typed relation with named endpoints, direction, meaning, owner, evidence and validation or promotion effect.

cal.definition.typed-coupling-invariant@1.0.0-candidate.1

[Read the complete Typed Coupling Invariant record](records/def-cal-definition-typed-coupling-invariant.md#def-cal-definition-typed-coupling-invariant)

<a id="def-cal-definition-typed-relation"></a>

## Typed Relation

Acceptance: Accepted · Version: `1.0.0-candidate.1`

One identified global connection between specific source and target versions under an accepted Relation Kind and allowed pair, with required details and governance. A graph projection does not create or validate it.

cal.definition.typed-relation@1.0.0-candidate.1

[Read the complete Typed Relation record](records/def-cal-definition-typed-relation.md#def-cal-definition-typed-relation)

<a id="def-cal-definition-ubiquitous-language"></a>

## Ubiquitous Language

Acceptance: Accepted · Version: `1.0.0-candidate.1`

The shared vocabulary used to discuss and build within one Bounded Context, where its meanings are deliberately consistent.

cal.definition.ubiquitous-language@1.0.0-candidate.1

[Read the complete Ubiquitous Language record](records/def-cal-definition-ubiquitous-language.md#def-cal-definition-ubiquitous-language)

<a id="def-cal-definition-user-decision-preference"></a>

## User Decision Preference · Lab workflow

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A user’s preferred review position for a particular workflow, limited to the positions that workflow permits. An invalid explicit preference blocks resolution rather than silently falling back.

cal.definition.user-decision-preference@1.0.0-candidate.1

[Read the complete User Decision Preference · Lab workflow record](records/def-cal-definition-user-decision-preference.md#def-cal-definition-user-decision-preference)

<a id="def-craft-definition-user-decision-preference"></a>

## User Decision Preference · Craft workflow

Acceptance: Accepted · Version: `1.0.0-candidate.1`

A user’s preferred review position for a particular workflow, limited to the positions that workflow permits. An invalid explicit preference blocks resolution rather than silently falling back.

craft.definition.user-decision-preference@1.0.0-candidate.1

[Read the complete User Decision Preference · Craft workflow record](records/def-craft-definition-user-decision-preference.md#def-craft-definition-user-decision-preference)

<a id="def-cal-definition-validation"></a>

## Validation

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Executes specified checks on specified inputs. Passing reports those checks, not every possible requirement or owner acceptance.

cal.definition.validation@1.0.0-candidate.1

[Read the complete Validation record](records/def-cal-definition-validation.md#def-cal-definition-validation)

<a id="def-cal-definition-validation-receipt"></a>

## Validation Receipt

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Records what was checked, against which requirements, with which tool and results. It is evidence of validation, not an approval stamp.

cal.definition.validation-receipt@1.0.0-candidate.1

[Read the complete Validation Receipt record](records/def-cal-definition-validation-receipt.md#def-cal-definition-validation-receipt)

<a id="def-cal-definition-withdrawal-record"></a>

## Withdrawal Record

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Permanently records withdrawal or retirement of an identifier, its reason, owner decision, history and any declared successor. It does not erase history, reuse the identity or automatically replace another record.

cal.definition.withdrawal-record@1.0.0-candidate.1

[Read the complete Withdrawal Record record](records/def-cal-definition-withdrawal-record.md#def-cal-definition-withdrawal-record)

<a id="def-cal-definition-work"></a>

## Work

Acceptance: Accepted · Version: `1.0.0-candidate.1`

An identified activity with purpose, owner, inputs, participants, expected result, constraints and outcome trace. It does not itself establish permission, completion or benefit.

cal.definition.work@1.0.0-candidate.1

[Read the complete Work record](records/def-cal-definition-work.md#def-cal-definition-work)

<a id="def-cal-definition-work-outcome-assessment"></a>

## Work Outcome Assessment

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Compares the stated expected result of a work item or action with evidence of the observed result. It does not by itself establish lesson value or broader product benefit.

cal.definition.work-outcome-assessment@1.0.0-candidate.1

[Read the complete Work Outcome Assessment record](records/def-cal-definition-work-outcome-assessment.md#def-cal-definition-work-outcome-assessment)

<a id="def-cal-definition-work-state-continuity-capability"></a>

## Work-State Continuity Capability

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Supports resuming work from saved state and records instead of relying on a participant’s recollection of the conversation.

cal.definition.work-state-continuity-capability@1.0.0-candidate.1

[Read the complete Work-State Continuity Capability record](records/def-cal-definition-work-state-continuity-capability.md#def-cal-definition-work-state-continuity-capability)

<a id="def-ds-d1-9"></a>

## Workflow

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Coordinates ordered operations within or across product-feature boundaries. Its evaluation can propose recovery; a separate executor invokes the specified operation bindings.

DS-D1.9@1.0.0-candidate.1

[Read the complete Workflow record](records/def-ds-d1-9.md#def-ds-d1-9)

<a id="def-cal-definition-workflow-decision-profile"></a>

## Workflow Decision Profile · Lab workflow

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Defines whether a workflow requires a person’s decision, the allowed review positions and conditions for continuation. Configuring it does not perform a decision or grant authority.

cal.definition.workflow-decision-profile@1.0.0-candidate.1

[Read the complete Workflow Decision Profile · Lab workflow record](records/def-cal-definition-workflow-decision-profile.md#def-cal-definition-workflow-decision-profile)

<a id="def-craft-definition-workflow-decision-profile"></a>

## Workflow Decision Profile · Craft workflow

Acceptance: Accepted · Version: `1.0.0-candidate.1`

Defines whether a workflow requires a person’s decision, the allowed review positions and conditions for continuation. Configuring it does not perform a decision or grant authority.

craft.definition.workflow-decision-profile@1.0.0-candidate.1

[Read the complete Workflow Decision Profile · Craft workflow record](records/def-craft-definition-workflow-decision-profile.md#def-craft-definition-workflow-decision-profile)
