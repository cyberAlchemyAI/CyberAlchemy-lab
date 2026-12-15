[Documentation home](README.md)

<a id="start-here"></a>

CyberAlchemy Lab / Getting started

# Start here

Begin with the ideas behind knowledge and work in the Lab, then follow the parts you need in more detail.

5 minute read · No prior knowledge of the Lab required

<a id="organize-knowledge"></a>

<a id="organize-knowledge-title"></a>

## Organize knowledge and work

CyberAlchemy organizes knowledge and work. It connects meaning, purpose, performed work and possible next changes. A returning person or agent has records to examine instead of reconstructing everything from conversations.

Consider an incomplete export report. We need a meaning for “complete,” permission for relevant data, an inspectable comparison and a response decision. The Lab gives each responsibility a place in the same project knowledge.

The guide follows the fictional [Northstar incident](guide/authority.md#opening-incident-case-title). This page introduces the concepts used in that investigation.

<a id="definitions-first"></a>

<a id="definitions-first-title"></a>

## Begin with what the words mean

A definition states meaning and boundaries. An [accepted exact version](reference/records/def-cal-definition-definition.md#def-cal-definition-definition) is a basic unit of authority over meaning within an accountable owner’s declared purpose and scope.

For this export, completeness requires every selected identifier from the declared account, filters and fixed snapshot in the saved output. That examines identifier coverage. Value accuracy and data-access permission need their own requirements.

**[Definition](reference/records/def-cal-definition-definition.md#def-cal-definition-definition)**

States a term’s meaning and where that meaning applies.

**[Artifact Type](reference/records/def-cal-definition-artifact-type.md#def-cal-definition-artifact-type)**

Sets the contract for a kind of record, including its meaning bindings, format and validation requirements.

**[Artifact](reference/records/def-cal-definition-artifact.md#def-cal-definition-artifact)**

An identifiable, typed and versioned record—for example, this particular investigation’s Work record.

Connections also have rules. An [Ontology View](reference/records/def-cal-definition-ontology-view.md#def-cal-definition-ontology-view) displays selected subjects and relationships while retaining identities and the sources it depends on.

[Explore meanings, record formats and connections →](guide/records-and-connections.md#records)

<a id="three-questions"></a>

<a id="three-questions-title"></a>

## Ask three governance questions

Authority, provenance and lifecycle make different parts of the investigation explicit.

**[Authority](guide/authority.md#governance) What governs meaning and action?**

The accepted completeness criterion governs the assessment. A separate, scoped permission determines what the agent may inspect or change.

**[Provenance](guide/provenance.md#evidence) Where did this come from?**

Identify the source snapshot, account, filters, output, comparison method and recorded result that support the omission claim.

**[Lifecycle](guide/lifecycle.md#change) What can change from here?**

The definition, proposed code and incident each have their own state and requirements for change. A proposed fix proceeds through its assessment and owner decision.

The three questions stay with the work. Evidence supports a scoped conclusion, permission governs an action, and a transition records a resulting state.

<a id="purpose-and-work"></a>

<a id="purpose-and-work-title"></a>

## Connect the need to the work

Purpose, promised outcome and particular effort need separate identities. Follow those responsibilities through the incident.

1. **Intent · the need** — Customers need their complete eligible data. [Intent Resolution](reference/records/def-cal-definition-intent-resolution.md#def-cal-definition-intent-resolution) selects a response and a way to assess whether it satisfies that need.
2. **Product · the promise of value** — The platform promises eligible export through a Product Capability. Particular implementations realize the outcome.
3. **Project and Goal · the coordinated effort** — The repair Project coordinates the effort. Its Goal states the outcome and evidence needed for achievement.
4. **Work · the bounded job** — Investigate the reported omission, using named inputs, constraints and expected results.
5. **Agent Assignment · the participant’s job** — Assignment binds the agent to investigation. Permission comes separately from the applicable authority or delegation.

[Follow the need into the investigation →](guide/intent-product-project.md#purpose)

<a id="agent-continuity"></a>

<a id="agent-continuity-title"></a>

## Let knowledge outlast the agent session

An [Agent Session](reference/records/def-cal-definition-agent-session.md#def-cal-definition-agent-session) is temporary. Context View supplies task information, while Ontology View selects relevant concepts and connections. Both identify source versions, limits and refresh conditions.

[Project State](reference/records/def-cal-definition-project-state.md#def-cal-definition-project-state) supplies continuity through saved meanings, records, decisions, evidence, connections and histories. Working memory belongs to one session. When that machine session ends, its instance ends too. A later agent recovers durable knowledge through fresh checked views.

The identifier comparison can survive the session, so another agent can inspect its basis and continue investigating cause. A saved lesson can also be examined through later use and benefit evidence.

[Follow an agent’s session and handoff →](guide/agents-and-memory.md#agent)

<a id="craft-in-the-lab"></a>

<a id="craft-in-the-lab-title"></a>

## Use Craft for the software design

Craft is the software-design Product within the Lab. Its tools express responsibilities, architecture constraints and supported construction from model to code.

Craft separates a **Rule**’s condition, a **Calculation**’s derived value, a **Query**’s retrieval and an **Operation**’s state change. In its capacity example, the classifier accepts only a request strictly below supplied capacity. Reserving capacity is a separate Operation.

The Craft model describes design and implementation. Lab records connect that work to purpose, ownership, evidence and decisions. Generated code and checks can be Work outputs, with acceptance and deployment governed through their own authority routes.

[Read how Craft fits into the Lab →](craft/model.md#governance)

<a id="choose-your-path"></a>

<a id="choose-your-path-title"></a>

## Choose your next reading

- [Read the Lab product thesis](../../product/lab/THESIS.md) for the problem the team is trying to solve.
- [Follow the Northstar investigation](tutorials/incident-walkthrough.md) from the first report to review.
- [Open the complete guide](guide/README.md) to explore the model chapter by chapter.
