# Who can approve the repair?

[People and Teams home](../README.md) · [Lab documentation](../../../../docs/lab/README.md)

In the Lab's [fictional export incident](../../../../docs/lab/tutorials/incident-walkthrough.md), a team investigates missing rows. Imagine that Alex joins the team, compares the files and finds a missing row. Can Alex authorize a change to customer data?

**Team membership alone cannot answer that question.** A useful handoff keeps the following facts separate.

| Question | What to look for | What it tells you |
| --- | --- | --- |
| Who is involved? | [Person](../../../../docs/lab/reference/records/def-cal-definition-person.md) and [Team](../../../../docs/lab/reference/records/def-cal-definition-team.md) | Which participant and group the record concerns. |
| Is Alex on the team? | [Team membership](../../../../docs/lab/reference/records/def-cal-definition-team-membership.md) | The connection between the person and the team for the relevant period. |
| In what capacity? | [Role assignment](../../../../docs/lab/reference/records/def-cal-definition-role-assignment.md) | Whether Alex is acting as investigator, reviewer or in another role. |
| What does Alex owe the team? | [Responsibility](../../../../docs/lab/reference/records/def-cal-definition-responsibility.md) | Which work or result Alex is expected to provide. |
| Who may authorize this change? | [Authority](../../../../docs/lab/guide/authority.md) and any [delegation](../../../../docs/lab/reference/records/def-cal-definition-delegation.md) | Which decision or action is covered, for which scope and under what limits. |

## Write a handoff the next person can use

For this illustration, the only evidence available is a team assignment and permission to investigate. A useful note would read as follows.

> Alex compared the supplied files and found one missing row. The assignment covers investigation. The service owner still needs to decide whether to authorize a repair. Keep the incident open until the repair result and closure decision are recorded.

If a new agent takes over, [check its current permission and context](../../../../docs/lab/how-to/resume-agent-work.md) before continuing. An old handoff explains the earlier work. It cannot grant the new agent permission.

## What this repository contains

The [model reference](../ontology/model-source.ref.json) points to a [retained domain model](../../../../evidence/migrations/cyberalchemy-v2-to-lab/executions/0072-people-teams-context-import/ontology.json). Its `boundaries` describe what was imported. The concept references and relation identifiers describe a model, with no real people, team roster or permissions assigned to Alex. The example above is fictional.

For the product's intended audience and assumptions, read the [workspace thesis](../authority/records/product-thesis-people-and-teams-workspace-operating/1-0-0-workspace-1/RECORD.md).
