---
name: medical-growth-os
description: Engineer and operate an evidence-governed Medical Growth OS for “医见中国/China Med Lens”, brain-health brands, medical-content teams, expert networks, and pharma/device B2B growth. Trigger for requests to design or build the software platform; write a PRD or architecture; create database/API/UI/Agent workflows; run a 30/90-day implementation; research a medical-content topic; build Evidence Cards; manage expert CRM or interviews; produce or repurpose medical content; perform compliance review; connect content analytics to qualified leads and revenue; or resume any of these long-running tasks across sessions. Route each request to the smallest matching workflow. Do not trigger for personal diagnosis or treatment decisions, generic health Q&A, or ordinary non-medical copywriting.
---

# Medical Growth OS

Use this Skill as an engineering and operating harness, not as a static strategy document.

<HARD-GATE>
1. Run `workflow_router.py` before planning. Execute only the selected workflow unless the user explicitly requests a portfolio program.
2. Run `doctor.py` before a workflow that needs external systems. Prefer an available native tool, then a connected MCP/app, then CLI/API, then browser UI.
3. Read project state before every action. Never infer completion from chat history.
4. Create the declared artifact, validate it, and record its hash before completing a step.
5. Keep medical conclusions, R3/R4 compliance, expert outreach, pricing, proposals, patient-sensitive data, and publication behind named human gates.
6. Keep editorial evidence independent from sponsor or sales demands.
7. On failure, pass structured issues into the retry. After three failed attempts, block only the affected workflow and preserve other workflows.
</HARD-GATE>

## 1. Route the request

```powershell
python "$SKILL_ROOT/scripts/workflow_router.py" --request "$USER_REQUEST"
```

Read [references/trigger-routing.md](references/trigger-routing.md) for trigger precedence and [references/workflows-index.md](references/workflows-index.md) for workflow contracts.

If the router returns `primary: null`, stop this Skill and handle the request with the appropriate general or clinical-information workflow.

Supported workflows:

| ID | Purpose |
|---|---|
| `platform-build` | Engineer the application: discovery, PRD, architecture, data, APIs, UI, Agents, integrations, QA, deployment |
| `program-90d` | Run the staged 90-day MVP implementation and adoption program |
| `topic-intelligence` | Build source registries, opportunity radar, and prioritized topic backlog |
| `evidence-research` | Convert claims into reviewable Evidence Cards |
| `expert-crm` | Build expert records, matching, relationship stages, and approved outreach drafts |
| `interview-production` | Produce expert briefs, interview packs, capture plans, and post-interview handoff |
| `content-factory` | Create master content and channel-specific derivatives |
| `compliance-review` | Apply medical, advertising, platform, disclosure, and privacy gates |
| `analytics-learning` | Import performance, evaluate hooks/retention, and update learning records |
| `bd-revenue` | Build account intelligence, opportunities, proposals, and auditable content influence |

## 2. Bootstrap or resume

```powershell
python "$SKILL_ROOT/scripts/scaffold_project.py" --project-dir "$PROJECT_DIR"
python "$SKILL_ROOT/scripts/orchestrator.py" init --project-dir "$PROJECT_DIR" --workflow WORKFLOW_ID
python "$SKILL_ROOT/scripts/orchestrator.py" next --project-dir "$PROJECT_DIR" --workflow WORKFLOW_ID
```

`next` returns one machine-readable action with required inputs, references, output path, human gate, and checker. Do not manually skip the action.

## 3. Load only workflow-specific instructions

- Software/platform engineering: [references/workflow-platform-build.md](references/workflow-platform-build.md)
- 90-day program: [references/workflow-program-90d.md](references/workflow-program-90d.md)
- Intelligence and evidence: [references/workflow-research.md](references/workflow-research.md)
- Experts and interviews: [references/workflow-experts.md](references/workflow-experts.md)
- Content and compliance: [references/workflow-content.md](references/workflow-content.md)
- Analytics, BD, and revenue: [references/workflow-growth.md](references/workflow-growth.md)
- MCP/apps/CLI/tool routing: [references/integration-matrix.md](references/integration-matrix.md)
- Entities and cross-system IDs: [references/domain-model.md](references/domain-model.md)
- Human approval boundaries: [references/human-gates.md](references/human-gates.md)
- Verification and recovery: [references/verification-rules.md](references/verification-rules.md)
- Worker/checker contracts: [references/agent-contracts.md](references/agent-contracts.md)

## 4. Execute and verify

Create the output at the exact path returned by `next`, then run:

```powershell
python "$SKILL_ROOT/scripts/validate_artifact.py" --project-dir "$PROJECT_DIR" --workflow WORKFLOW_ID --step STEP_ID
python "$SKILL_ROOT/scripts/orchestrator.py" set --project-dir "$PROJECT_DIR" --workflow WORKFLOW_ID --step STEP_ID --status PASS --output OUTPUT_PATH
```

For independent judgment, use a checker that returns issues only. For large batches, write the progress cursor and return `PARTIAL`. Resume only after structural validation.

## 5. Completion

A workflow is complete only when:

- all selected steps pass deterministic validation;
- required human approvals identify approver, decision, timestamp, and artifact hash;
- external writes are verified in the destination system;
- the workflow acceptance test in [references/workflows-index.md](references/workflows-index.md) passes;
- state, artifacts, integration receipts, and logs remain sufficient to resume in a new conversation.
