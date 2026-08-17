# Workflow contracts

| Workflow | Entry condition | Final deliverable | Acceptance test |
|---|---|---|---|
| platform-build | product/system implementation intent | running application, code, migrations, tests, deployment record | critical user journey works end-to-end and CI passes |
| program-90d | portfolio implementation intent | adopted MVP plus 90-day evidence report | three MVP hypotheses answered with records |
| topic-intelligence | defined domain/audience | scored topic backlog with source registry | every topic traces to dated sources; evidence and virality separated |
| evidence-research | explicit topic/claims | Evidence Cards and claim map | every material claim has scope, limits, citation, reviewer status |
| expert-crm | topic or expert scope | normalized expert records and match ranking | duplicate check, permission state, owner, source trace pass |
| interview-production | selected expert/topic | interview pack and production handoff | questions trace to claims; risks and follow-ups present |
| content-factory | approved research/interview input | master asset and derivatives | derivative claims match approved master and evidence IDs |
| compliance-review | versioned content | issue list and signed decision | risk-specific approvals bind to exact artifact hash |
| analytics-learning | published records and metrics | performance table and learning decisions | raw metrics, observation window, and decision evidence resolve |
| bd-revenue | account or inbound signal | account brief, opportunity record, next action | sourced/assisted/exposed label supported by interactions |

## Composition

Portfolio flow:

`topic-intelligence → evidence-research → expert-crm → interview-production → content-factory → compliance-review → analytics-learning → bd-revenue`

Engineering flow:

`platform-build` implements reusable capabilities for the portfolio flow. `program-90d` schedules both product increments and real operating trials.
